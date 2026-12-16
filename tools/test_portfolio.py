import json
import unittest
from check_portfolio import ROOT, validate


class IndexTest(unittest.TestCase):
    def setUp(self):
        self.index = json.loads((ROOT / "portfolio/published.json").read_text())

    def test_index(self):
        self.assertEqual(validate(self.index), len(self.index["labs"]))

    def test_reject_unreviewed_or_unsafe_text(self):
        for field, value in [("reviewed", False), ("slug", "../private"), ("url", "elsewhere"),
                             ("title", "a@example.invalid"), ("summary", "<script>"),
                             ("summary", "Call 1234567"), ("slug", "missing-lab-test-fixture")]:
            with self.subTest(field=field):
                data = dict(self.index, labs=[dict(self.index["labs"][0], **{field: value})])
                with self.assertRaises(ValueError):
                    validate(data)

    def test_duplicate(self):
        self.index["labs"] *= 2
        with self.assertRaises(ValueError):
            validate(self.index)
