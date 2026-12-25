"""Small offline tests for the Kaggle portfolio sync helpers."""
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).with_name("sync_kaggle.py")
spec = importlib.util.spec_from_file_location("sync_kaggle", SCRIPT)
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class SyncHelpersTest(unittest.TestCase):
    def test_bool_parser(self):
        self.assertTrue(sync.as_bool("true"))
        self.assertFalse(sync.as_bool("false"))
        self.assertIsNone(sync.as_bool("unknown"))

    def test_slugify(self):
        self.assertEqual(sync.slugify("Santa 2026: Elf Calculator"), "santa-2026-elf-calculator")

    def test_competition_sources(self):
        metadata = {"competition_sources": ["kaggle.com/competitions/santa-2026"]}
        self.assertEqual(sync.extract_competitions(metadata), ["santa-2026"])

    def test_visibility_fails_closed(self):
        self.assertIsNone(sync.metadata_public_status({}))
        self.assertFalse(sync.metadata_public_status({"is_private": "true"}))
        self.assertTrue(sync.metadata_public_status({"is_private": "false"}))


if __name__ == "__main__":
    unittest.main()
