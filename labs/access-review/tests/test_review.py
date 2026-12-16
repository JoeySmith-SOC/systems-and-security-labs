import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from review import report, review


class AccessReview(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "data/snapshot.json").read_text())
        self.accounts = self.data["accounts"]

    def test_mismatch_categories(self):
        self.assertEqual(review(self.data), [
            ("A02", "export", "excess"),
            ("A03", "view", "inactive access"),
            ("A04", "edit", "missing"),
            ("A05", "export", "approved exception"),
            ("A06", "edit", "expired exception")])

    def test_read_only_and_repeatable(self):
        original = json.dumps(self.data)
        self.assertEqual(report(self.data) + "\n", (ROOT / "examples/review.md").read_text())
        self.assertEqual(json.dumps(self.data), original)
        self.accounts.reverse()
        self.assertEqual(len(review(self.data)), 5)
        self.assertEqual(review(self.data)[0][0], "A02")

    def test_inactive_overrides_exception(self):
        self.accounts[4]["status"] = "inactive"
        self.assertIn(("A05", "export", "inactive access"), review(self.data))

    def test_expiry_is_inclusive(self):
        self.data["as_of"] = "2026-12-20"
        self.assertIn(("A05", "export", "approved exception"), review(self.data))
        self.data["as_of"] = "2026-12-21"
        self.assertIn(("A05", "export", "expired exception"), review(self.data))

    def test_reject_ambiguous_accounts(self):
        self.accounts.append(self.accounts[0])
        with self.assertRaises(ValueError):
            review(self.data)

    def test_reject_unmapped_values(self):
        for key in ["role", "status"]:
            old = self.accounts[0][key]
            self.accounts[0][key] = "unknown"
            with self.assertRaises(ValueError):
                review(self.data)
            self.accounts[0][key] = old

    def test_missing_approval(self):
        self.accounts[-1]["exceptions"][0]["approval"] = "  "
        with self.assertRaises(ValueError):
            review(self.data)

    def test_no_discrepancies(self):
        self.data["accounts"] = self.accounts[:1]
        self.assertEqual(review(self.data), [])
