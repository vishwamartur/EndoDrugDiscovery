import sys
import unittest
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from score_tcf21_limk2_programs import select_stromal_ovarian_cells

class OvarianScoringFilterTests(unittest.TestCase):
    def test_selects_only_reviewed_ovarian_stromal_cells(self):
        obs = pd.DataFrame({
            "major_class": ["Endometrioma", "Ovary", "Ovary", "Endometriosis", "Endometrioma", "Ovary"],
            "cell_type": ["Ovarian stromal fibroblast", "Stromal fibroblast", "Unannotated",
                          "Stromal fibroblast", "Epithelial", "Uncertain"]
        })
        keep = select_stromal_ovarian_cells(obs)
        self.assertEqual(keep.tolist(), [True, True, False, False, False, False])

    def test_rejects_missing_annotation_columns(self):
        with self.assertRaises(ValueError):
            select_stromal_ovarian_cells(pd.DataFrame({"cell_type": ["Stromal fibroblast"]}))

if __name__ == "__main__":
    unittest.main()
