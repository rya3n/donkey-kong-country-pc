"""Screen an indexed 32,040 Hz stereo capture for review. Requires NumPy.

Input: audio.csv (one-based frame,samples) and signed little-endian audio.pcm.
Optional cumulative DSP counters: dropped, audible, underflow. No sound is
exported. A flag locates a candidate, not a verdict about its audibility.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

RATE = 32040
CONTEXT = 24
COUNTERS = ("dropped", "audible", "underflow")


def impulses(channel):
    """Find short excursions that return to the surrounding waveform."""
    curve = np.abs(np.diff(channel, n=2))
    pos = np.flatnonzero(curve > 320) + 1
    pos = pos[(pos >= CONTEXT) & (pos < len(channel) - CONTEXT)]
    pos = pos[(curve[pos - 1] > curve[pos - 2]) & (curve[pos - 1] >= curve[pos])]
    # Require a sharp, isolated bend, not an ongoing percussive passage.
    nearby = np.zeros_like(pos, dtype=np.int32)
    for distance in range(5, 21):
        np.maximum(nearby, curve[pos - 1 - distance], out=nearby)
        np.maximum(nearby, curve[pos - 1 + distance], out=nearby)
    pos = pos[curve[pos - 1] > 6 * (nearby + 20)]
    # Extrapolate from both sides. A step to a new level is not a needle.
    left = (channel[pos - 3] - channel[pos - 5]) / 2
    right = (channel[pos + 5] - channel[pos + 3]) / 2
    before = channel[pos - 3] + 3 * left
    after = channel[pos + 3] - 3 * right
    height = np.abs(channel[pos] - (before + after) / 2)
    keep = ((height > 260) & (curve[pos - 1] > 0.86 * height)
            & (np.abs(before - after) < 0.35 * height)
            & (np.abs(left - right) < 0.22 * height)
            & (np.maximum(np.abs(left), np.abs(right)) < 0.55 * height))
    return pos[keep]


def active(segment):
    """Require several nonquiet pairs so two isolated spikes do not imply a gap."""
    levels = np.abs(segment.astype(np.int32)).max(axis=1)
    return np.count_nonzero(levels > 128) >= 8


def scan(pcm, block=262144):
    """Overlap blocks for the detector and carry silence across boundaries."""
    candidates, gaps = [], []
    peak = clipped = 0
    start = None
    for offset in range(0, len(pcm), block):
        lo, end = max(0, offset - CONTEXT), min(offset + block, len(pcm))
        data = pcm[lo:end + CONTEXT].astype(np.int32)
        for channel in range(2):
            positions = impulses(data[:, channel]) + lo
            candidates.extend(int(i) for i in positions[(positions >= offset) & (positions < end)])
        core = data[offset - lo:end - lo]
        clipped += int(np.count_nonzero((core == -32768) | (core == 32767)))
        levels = np.abs(core).max(axis=1)
        peak = max(peak, int(levels.max()))
        quiet = levels <= 2
        for i in np.flatnonzero(np.diff(quiet, prepend=start is not None)):
            if quiet[i]:
                start = offset + int(i)
            else:
                stop = offset + int(i)
                if (start > 0 and stop - start >= 32 and levels[i] > 256
                        and np.abs(pcm[start - 1].astype(np.int32)).max() > 256
                        and active(pcm[max(0, start - 32):start])
                        and active(pcm[stop:stop + 32])):
                    gaps.append((start, stop - start))
                start = None
    return sorted(set(candidates)), gaps, peak, clipped


def audit(index: Path, source: Path):
    size = source.stat().st_size
    if not size or size % 4:
        raise ValueError("Expected complete stereo pairs")
    pcm = np.memmap(source, dtype="<i2", mode="r").reshape(-1, 2)
    ends, events = [], []
    chain = bytes(32)
    offset = 0
    with index.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = set(reader.fieldnames or ())
        if not {"frame", "samples"} <= fields:
            raise ValueError("Missing frame or samples column")
        counters = {k: 0 for k in COUNTERS if k in fields}
        for row in reader:
            frame, count = int(row["frame"]), int(row["samples"])
            if frame != len(ends) + 1 or count < 1 or offset + count > len(pcm):
                raise ValueError(f"Invalid index or truncated audio at frame {frame}")
            chunk = pcm[offset:offset + count]
            chain = hashlib.sha256(chain + chunk.tobytes()).digest()
            for name in counters:
                value = int(row[name])
                if value < counters[name]:
                    raise ValueError(f"Counter {name} decreased at frame {frame}")
                if value > counters[name]:
                    events.append(dict(frame=frame, counter=name, delta=value - counters[name],
                                       peak=int(np.abs(chunk.astype(np.int32)).max())))
                    counters[name] = value
            offset += count
            ends.append(offset)
    if offset != len(pcm):
        raise ValueError("PCM extends beyond index")
    positions, gaps, peak, clipped = scan(pcm)
    boundaries = np.asarray(ends)

    def location(i):
        return dict(frame=int(boundaries.searchsorted(i, side="right")) + 1,
                    sample=i, seconds=round(i / RATE, 6))

    return dict(frames=len(ends), stereo_pairs=offset, audio_chain_sha256=chain.hex(),
                peak=peak, full_scale_values=clipped, counters=counters, events=events,
                impulses=[location(i) for i in positions],
                abrupt_silences=[dict(**location(i), length=n) for i, n in gaps])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path)
    parser.add_argument("pcm", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.index, args.pcm), indent=2))
    except (OSError, TypeError, ValueError) as error:
        parser.error(str(error))
