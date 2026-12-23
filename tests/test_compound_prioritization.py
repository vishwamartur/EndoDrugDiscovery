import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from prioritize_compounds import evaluate


class CompoundPrioritizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.errors = evaluate(ROOT / "metadata" / "compound_evidence_ledger.csv")
        cls.by_id = {row["compound_id"]: row for row in cls.rows}

    def test_ledger_is_complete_and_evaluable(self):
        self.assertEqual(self.errors, [])
        self.assertEqual(len(self.rows), 6)

    def test_limki3_is_blocked_by_reproductive_safety(self):
        self.assertEqual(self.by_id["LIMKi3_BMS5"]["decision"], "HOLD_REPRODUCTIVE_SAFETY")

    def test_limk1_selective_probe_is_not_a_limk2_candidate(self):
        self.assertEqual(self.by_id["MDI114215"]["decision"], "TARGET_MISMATCH")

    def test_no_direct_disease_evidence_means_tool_reference_only(self):
        self.assertEqual(self.by_id["TH257"]["decision"], "TOOL_REFERENCE_ONLY")

    def test_dual_target_rock_probe_is_reference_only(self):
        self.assertEqual(self.by_id["LX7101"]["decision"], "REFERENCE_ONLY_SELECTIVITY_GAP")


if __name__ == "__main__":
    unittest.main()
