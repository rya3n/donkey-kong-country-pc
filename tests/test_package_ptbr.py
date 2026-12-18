"""The private game directory and the archive have different contents."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from scripts.package_ptbr import FOLDER, GAME, GUIDE, NOTICES, ROM, digest, stage


class PortablePackageTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def package(self, exe=b"test-exe", rom=b"private-cartridge", notices=b"test"):
        return stage(self.root, exe, rom, expected_exe=digest(b"test-exe"),
                     expected_rom=digest(b"private-cartridge"), notices=notices)

    def test_archive_only_contains_executable_instructions_and_notices(self):
        (self.root / "save.srm").write_bytes(b"progress")
        out = self.package()
        self.assertEqual({p.name for p in (out / "Jogar").iterdir()}, {GAME, ROM})
        self.assertEqual((out / "Jogar" / ROM).read_bytes(), b"private-cartridge")
        with ZipFile(next(out.glob("*.zip"))) as archive:
            self.assertEqual(archive.namelist(), [f"{FOLDER}/{GAME}", f"{FOLDER}/{NOTICES}", f"{FOLDER}/{GUIDE}"])
            self.assertEqual(archive.read(f"{FOLDER}/{NOTICES}"), b"test")
            self.assertEqual(archive.read(f"{FOLDER}/{GAME}"), b"test-exe")
            guide = archive.read(f"{FOLDER}/{GUIDE}").decode("utf-8-sig")
            self.assertIn(ROM, guide)
            self.assertIn(digest(b"test-exe"), guide)

    def test_rejects_mismatched_inputs_before_writing(self):
        for mismatch in ({"rom": b"wrong revision"}, {"exe": b"older build"},
                         {"notices": b""}, {"notices": b"another version"}):
            with self.subTest(mismatch=mismatch), self.assertRaises(ValueError):
                self.package(**mismatch)
        self.assertFalse(list(self.root.iterdir()))

    def test_existing_package_is_never_replaced(self):
        save = self.package() / "Jogar" / "data" / "save.srm"
        save.parent.mkdir()
        save.write_bytes(b"progress")
        with self.assertRaises(FileExistsError):
            self.package()
        self.assertEqual(save.read_bytes(), b"progress")
