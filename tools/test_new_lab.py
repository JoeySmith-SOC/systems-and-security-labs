"""Run from the root with python3 -m unittest discover -s tools."""
from pathlib import Path
import tempfile
import unittest

from new_lab import create


class NewLabTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "templates").mkdir()
        (self.root / "labs").mkdir()
        (self.root / "templates" / "lab.md").write_text("# {{TITLE}}", encoding="utf-8")

    def test_title_and_directories(self):
        path = create(self.root, "access-reviews", "Access reviews")
        self.assertEqual((path / "README.md").read_text(), "# Access reviews")
        for name in ("tests", "examples", "docs", "data"):
            self.assertTrue((path / name).is_dir())

    def test_no_overwrite(self):
        path = create(self.root, "cloud", "Cloud")
        with self.assertRaises(FileExistsError):
            create(self.root, "cloud", "Replacement")
        self.assertEqual((path / "README.md").read_text(), "# Cloud")

    def test_invalid_path_and_title(self):
        for slug in ("", ".", "..", "../outside", "a/b", "x--y", "X", "composite name"):
            with self.assertRaises(ValueError):
                create(self.root, slug, "Example")
        with self.assertRaises(ValueError):
            create(self.root, "new", "multiple\nlines")
        self.assertEqual(list((self.root / "labs").iterdir()), [])
