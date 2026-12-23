import csv
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_evidence_ledger import validate


class EvidenceLedgerTests(unittest.TestCase):
    def test_project_ledger_passes_validation(self):
        self.assertEqual(validate(ROOT / "metadata" / "candidate_evidence_ledger.csv"), [])

    def test_duplicate_claim_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ledger.csv"
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "claim_id", "target_or_module", "claim_type", "mechanism", "evidence_level",
                    "model_context", "reported_observation", "ovarian_endometrioma_specificity",
                    "clinical_efficacy", "reproductive_safety", "main_limitation", "source_url",
                    "project_disposition",
                ])
                writer.writeheader()
                row = {key: "documented" for key in writer.fieldnames}
                row.update({"claim_id": "same", "evidence_level": "E3", "source_url": "https://example.org/source"})
                writer.writerow(row)
                writer.writerow(row)
            errors = validate(path)
            self.assertTrue(any("duplicate claim_id" in error for error in errors))

    def test_unknown_evidence_level_is_rejected(self):
        path = ROOT / "metadata" / "candidate_evidence_ledger.csv"
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "ledger.csv"
            text = path.read_text(encoding="utf-8").replace("E3;E4", "E0", 1)
            copy.write_text(text, encoding="utf-8")
            self.assertTrue(any("invalid evidence_level" in error for error in validate(copy)))


if __name__ == "__main__":
    unittest.main()
