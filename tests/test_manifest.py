import csv
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "metadata" / "GSE213216_sample_manifest.csv"

class ManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with MANIFEST.open(newline="", encoding="utf-8") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_expected_sample_and_patient_counts(self):
        self.assertEqual(len(self.rows), 49)
        self.assertEqual(len({r["patient_id"] for r in self.rows}), 21)

    def test_geo_and_sample_ids_unique(self):
        for field in ("geo_id", "sample_id"):
            values = [r[field] for r in self.rows]
            self.assertEqual(len(values), len(set(values)))

    def test_primary_groups_are_patient_aware(self):
        endo = [r for r in self.rows if r["major_class"] == "Endometrioma"]
        ovary = [r for r in self.rows if r["major_class"] == "Ovary"]
        self.assertEqual(len(endo), 8)
        self.assertEqual(len({r["patient_id"] for r in endo}), 7)
        self.assertEqual(len(ovary), 4)
        self.assertEqual(len({r["patient_id"] for r in ovary}), 4)

    def test_group_counts(self):
        counts = Counter(r["major_class"] for r in self.rows)
        self.assertEqual(counts["Eutopic Endometrium"], 10)
        self.assertEqual(counts["Endometriosis"], 23)
        self.assertEqual(counts["No endometriosis detected"], 4)

if __name__ == "__main__":
    unittest.main()