import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from score_tcf21_limk2_programs import select_stromal_ovarian_cells


class TCF21CellSelectionTests(unittest.TestCase):
    def test_includes_fib_tcf21_and_stromal_labels_only_in_ovarian_groups(self):
        obs = pd.DataFrame({
            "major_class": [
                "Endometrioma", "Ovary", "Endometrioma",
                "Endometriosis", "Eutopic Endometrium", "Ovary"
            ],
            "cell_type": [
                "fib-TCF21", "Fibroblast", "Unannotated",
                "fib-TCF21", "Stromal", "Unknown"
            ],
        })
        keep = select_stromal_ovarian_cells(obs)
        self.assertEqual(keep.tolist(), [True, True, False, False, False, False])

    def test_missing_annotation_columns_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "Missing required annotation columns"):
            select_stromal_ovarian_cells(pd.DataFrame({"major_class": ["Ovary"]}))

    def test_custom_pattern_is_respected(self):
        obs = pd.DataFrame({
            "major_class": ["Endometrioma", "Ovary"],
            "cell_type": ["fib-TCF21", "Perivascular"],
        })
        keep = select_stromal_ovarian_cells(obs, r"(?:fib-TCF21|perivascular)")
        self.assertEqual(keep.tolist(), [True, True])


if __name__ == "__main__":
    unittest.main()
