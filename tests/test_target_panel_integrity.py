import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TargetPanelIntegrityTests(unittest.TestCase):
    def test_target_panel_has_one_header_and_unique_genes(self):
        path = ROOT / "metadata" / "target_panel.csv"
        with path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertTrue(rows)
        genes = [row["target_or_gene"] for row in rows]
        self.assertEqual(len(genes), len(set(genes)))
        self.assertNotIn("target_or_gene", genes)
        with path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                self.assertEqual(len(row), 5)
                self.assertTrue(all(value is not None for value in row.values()))

    def test_core4_genes_are_in_target_panel(self):
        path = ROOT / "metadata" / "target_panel.csv"
        with path.open(newline="", encoding="utf-8") as handle:
            genes = {row["target_or_gene"] for row in csv.DictReader(handle)}
        self.assertTrue({"TNXB", "SULF1", "PHLDB2", "FN1"}.issubset(genes))

if __name__ == "__main__":
    unittest.main()
