"""Contract tests for the synchronous Rev 1 DSP ring target override."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent.parent
REV1_AUDIO_CMAKE = ROOT / "cmake" / "Rev1Audio.cmake"
CMAKELISTS = ROOT / "CMakeLists.txt"
UPSTREAM_RTL = ROOT / "upstream" / "snesrecomp" / "runner" / "src" / "common_rtl.c"


def simulate_sync_ring(target: int, frames: int = 3000, burst_at: int = 500, burst_size: int = 0):
    """Mirror rtl_render_native() under Rev1Step's synchronous 60.0988 Hz cadence."""
    occ_ema = -1.0
    phase = 0.0
    avail = 0
    frac = 0.0
    underflows = 0
    min_post_boot_margin = 10**9
    servo = 1.0
    for f in range(frames):
        prod = 521 if f == 0 else (540 if f <= 20 else 534)
        if burst_size and f == burst_at:
            prod += burst_size
        avail += prod
        frac += 32040.0 / 60.0988
        req = int(frac)
        frac -= req
        if occ_ema < 0.0:
            occ_ema = float(avail)
        else:
            occ_ema += 0.05 * (float(avail) - occ_ema)
        err = (occ_ema - float(target)) / float(target)
        servo = max(0.995, min(1.005, 1.0 + 0.05 * err))
        need = int(phase + (req - 1) * servo) + 2
        if avail < need:
            underflows += 1
            usable = max(0, int((avail - 2 - phase) / servo) + 1) if avail >= 2 else 0
            usable = min(usable, req)
        else:
            usable = req
            if f >= 1:
                min_post_boot_margin = min(min_post_boot_margin, avail - need)
        if usable > 0:
            consumed = phase + usable * servo
            retire = int(consumed)
            avail -= retire
            phase = consumed - retire
    return dict(
        steady_avail=avail,
        steady_ms=avail / 32.04,
        min_post_boot_margin=min_post_boot_margin,
        underflows=underflows,
        steady_servo=servo,
    )


class Rev1AudioRingTests(unittest.TestCase):
    def _extract_target(self) -> int:
        text = REV1_AUDIO_CMAKE.read_text(encoding="utf-8")
        matches = re.findall(r"#define RTL_AUDIO_TARGET_NATIVES\s+(\d+)u\b", text)
        self.assertEqual(len(matches), 2, "Expected anchor and replacement RTL_AUDIO_TARGET_NATIVES values")
        self.assertEqual(int(matches[0]), 2136)
        return int(matches[1])

    def test_cmake_wiring_and_target_bounds(self):
        self.assertIn("include(cmake/Rev1Audio.cmake)", CMAKELISTS.read_text(encoding="utf-8"))
        target = self._extract_target()
        # Must stay above one native block (534) + interpolation guard, yet far below
        # the async-callback 4-block cushion (2136) so standing ring latency is < 2 ms.
        self.assertGreaterEqual(target, 544)
        self.assertLessEqual(target, 600)

    def test_upstream_anchor_is_unique_when_present(self):
        if not UPSTREAM_RTL.is_file():
            self.skipTest("Pinned upstream checkout not present")
        cmake_text = REV1_AUDIO_CMAKE.read_text(encoding="utf-8")
        anchor_match = re.search(r'set\(audio_ring_target\s+"([^"]+)"\)', cmake_text)
        self.assertIsNotNone(anchor_match)
        rtl_text = UPSTREAM_RTL.read_text(encoding="utf-8")
        self.assertEqual(rtl_text.count(anchor_match.group(1)), 1)

    def test_synchronous_occupancy_eliminates_standing_latency_without_starvation(self):
        target = self._extract_target()
        baseline = simulate_sync_ring(2136)
        fixed = simulate_sync_ring(target)
        # Baseline async target holds ~52 ms in the DSP ring; synchronous target holds < 2 ms.
        self.assertGreater(baseline["steady_ms"], 50.0)
        self.assertLess(fixed["steady_ms"], 2.0)
        self.assertEqual(fixed["underflows"], 1)  # Frame 0 silent reset only.
        self.assertGreaterEqual(fixed["min_post_boot_margin"], 8)
        # Must survive large SPC bank-upload bursts without post-burst underflow.
        for burst in (200, 650, 1500):
            after_burst = simulate_sync_ring(target, burst_size=burst)
            self.assertEqual(after_burst["underflows"], 1)
            self.assertGreaterEqual(after_burst["min_post_boot_margin"], 8)


if __name__ == "__main__":
    unittest.main()
