import contextlib
from dataclasses import replace
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lab

FIXTURE = lab.DATA.read_text(encoding="utf-8")
EXAMPLES = lab.DATA.parents[1] / "examples"


class QueueTest(unittest.TestCase):
    def setUp(self):
        self.rows = lab.load()
        self.verified = next(r for r in self.rows if r.id == "LAB-15")

    def reject(self, text):
        with tempfile.TemporaryDirectory() as td:
            file = Path(td, "input.csv")
            file.write_text(text, encoding="utf-8")
            with self.assertRaises(ValueError):
                lab.load(file)

    def test_order_uses_context(self):
        self.assertEqual([r.id for r in self.rows],
                         ["LAB-12", "LAB-15", "LAB-14", "LAB-11", "LAB-13"])

    def test_tie_break_is_stable(self):
        a = self.verified
        self.assertLess(a.priority(), replace(a, id="LAB-99").priority())

    def test_each_proof_is_required(self):
        self.assertEqual(self.verified.review()[0], "Verified")
        for k in ("fresh_check", "covered", "cleared", "healthy"):
            with self.subTest(proof=k):
                self.assertEqual(replace(self.verified, **{k: False}).review()[0], "Hold")

    def test_stopgap_is_not_closure(self):
        self.assertEqual(replace(self.verified, change="mitigated").review()[0], "Mitigated")

    def test_failed_coverage_is_not_a_clean_assessment(self):
        self.assertEqual(self.rows[2].review(), ("Hold", "Restore coverage and repeat the assessment."))

    def test_rejects_duplicate(self):
        self.reject(FIXTURE + FIXTURE.splitlines()[1] + "\n")

    def test_rejects_missing_data(self):
        for invalid in ("", FIXTURE.splitlines()[0], FIXTURE.replace("critical", ""),
                        FIXTURE.replace("owner,", "team,"), FIXTURE + "extra\n"):
            self.reject(invalid)

    def test_rejects_invalid_values(self):
        for value in ("11", "NaN", "9.12", "-1.0", "10.1", "40.0"):
            self.reject(FIXTURE.replace("10.0", value))
        for k, value in (("Storage", "=SUM(A1)"), ("yes", "unknown"),
                         ("moderate", "n/a"), ("isolated", "guest"),
                         ("planned", "done"), ("LAB-11", "missing")):
            self.reject(FIXTURE.replace(k, value))

    def test_report_reproducible(self):
        self.assertEqual(lab.report(self.rows), (EXAMPLES / "queue.md").read_text(encoding="utf-8"))

    def test_cli_on_failure(self):
        with patch.object(sys, "argv", ["lab.py", "triage"]), \
             patch.object(lab, "load", side_effect=ValueError("invalid")), \
             contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(lab.main(), 1)


@unittest.skipUnless(os.name == "posix" and hasattr(os, "fchmod"), "POSIX needed")
class ModeTest(unittest.TestCase):
    def test_rollback_cleanup_and_read(self):
        evidence = lab.permissions()
        self.assertEqual([s["mode"] for s in evidence["steps"]], ["0644", "0600", "0644", "0600"])
        self.assertTrue(all(evidence[k] for k in ("removed", "owner_read", "content_preserved")))
        self.assertEqual(evidence, json.loads((EXAMPLES / "permissions.json").read_text()))

    def test_failed_change_cleans_up(self):
        with tempfile.TemporaryDirectory() as parent:
            with patch.object(tempfile, "tempdir", parent), \
                 patch.object(os, "fchmod", side_effect=PermissionError("test")):
                with self.assertRaises(PermissionError):
                    lab.permissions()
            self.assertEqual(list(Path(parent).iterdir()), [])

    def test_unapplied_mode_cannot_pass(self):
        with patch.object(os, "fchmod", return_value=None):
            with self.assertRaises(RuntimeError):
                lab.permissions()


if __name__ == "__main__":
    unittest.main()
