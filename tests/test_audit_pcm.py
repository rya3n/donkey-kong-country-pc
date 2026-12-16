"""Synthetic stereo signals. No ROM or extracted audio required."""
import hashlib
from pathlib import Path
import tempfile
import unittest

try:
    import numpy as np
except ImportError:
    np = None
else:
    from scripts.audit_pcm import audit, scan


@unittest.skipIf(np is None, "NumPy is required for offline audio screening")
class AuditTests(unittest.TestCase):
    def test_needle_at_block_boundary_and_both_channels(self):
        data = np.zeros((256, 2), dtype="<i2")
        data[64] = (2000, -2000)
        data[128:130, 0] = (600, 1800)
        data[191, 1] = -850
        self.assertEqual(scan(data, block=64), ([64, 129, 191], [], 2000, 0))
        self.assertEqual(scan(data, block=64), scan(data))

    def test_steady_tone_and_level_change(self):
        data = np.zeros((4096, 2), dtype="<i2")
        data[:, 0] = np.sin(np.arange(len(data)) * 0.7) * 7000
        data[1024:, 1] = 5000
        self.assertEqual(scan(data)[:2], ([], []))

    def test_silence_requires_abrupt_edges_on_both_sides(self):
        data = np.zeros((500, 2), dtype="<i2")
        data[65:129] = 900
        data[255:320] = -510
        data[310:312] = 0
        data[320] = -32768
        data[321] = 32767
        self.assertEqual(scan(data, block=64)[1:], ([(129, 126)], 32768, 4))

    def test_gap_starts_on_first_pair_of_second_frame(self):
        with tempfile.TemporaryDirectory() as folder:
            pcm, index = Path(folder) / "audio.pcm", Path(folder) / "audio.csv"
            data = np.full((192, 2), 800, dtype="<i2")
            data[64:96] = 0
            data[128:159] = 0  # Below the gap threshold.
            data.tofile(pcm)
            index.write_text("frame,samples\n1,64\n2,128\n")
            report = audit(index, pcm)
            self.assertEqual(report["abrupt_silences"], [
                dict(frame=2, sample=64, seconds=0.001998, length=32)])
            self.assertEqual(report["counters"], {})
            self.assertEqual(scan(data, block=32), scan(data))

    def test_incomplete_pair_and_missing_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            pcm, index = Path(folder) / "audio.pcm", Path(folder) / "audio.csv"
            index.write_text("frame,samples\n1,1\n")
            for n in (0, 2, 5):
                pcm.write_bytes(bytes(n))
                with self.assertRaisesRegex(ValueError, "stereo pairs"):
                    audit(index, pcm)
            pcm.write_bytes(bytes(4))
            index.write_text("frame\n1\n")
            with self.assertRaisesRegex(ValueError, "samples column"):
                audit(index, pcm)

    def test_counters_index_and_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            pcm, index = Path(folder) / "audio.pcm", Path(folder) / "audio.csv"
            data = np.zeros((128, 2), dtype="<i2")
            data[64, 0] = -1200
            data.tofile(pcm)
            index.write_text("frame,samples,underflow\n1,64,1\n2,64,1\n")
            result = audit(index, pcm)
            first = hashlib.sha256(bytes(32) + data[:64].tobytes()).digest()
            self.assertEqual(result["audio_chain_sha256"],
                             hashlib.sha256(first + data[64:].tobytes()).hexdigest())
            self.assertEqual(result["impulses"][0]["frame"], 2)
            self.assertEqual(result["events"], [
                dict(frame=1, counter="underflow", delta=1, peak=0)])
            for rows in ("1,64,1\n", "1,64,1\n2,65,1\n", "1,64,1\n3,64,1\n",
                         "1,64,1\n2,64,0\n"):
                index.write_text("frame,samples,underflow\n" + rows)
                with self.assertRaises(ValueError):
                    audit(index, pcm)
