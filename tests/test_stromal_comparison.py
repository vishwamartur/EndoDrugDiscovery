import sys
import unittest
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compare_stromal_scores import exact_permutation_test, bh_adjust, compare_scores

class StromalComparisonTests(unittest.TestCase):
    def test_exact_permutation_uses_donor_values(self):
        delta, p = exact_permutation_test(np.array([5., 6., 7.]), np.array([1., 2., 3.]))
        self.assertAlmostEqual(delta, 4.0)
        self.assertGreaterEqual(p, 0.0)
        self.assertLessEqual(p, 1.0)

    def test_bh_adjustment_is_monotonic_in_sorted_p_values(self):
        q = bh_adjust([0.01, 0.04, 0.03])
        self.assertTrue(np.all(q >= 0))
        self.assertTrue(np.all(q <= 1))
        self.assertLessEqual(q[0], q[2])
        self.assertLessEqual(q[2], q[1])

    def test_requires_independent_donors(self):
        frame = pd.DataFrame({
            "patient_id": ["p1", "p2", "p3", "p1", "p4", "p5"],
            "major_class": ["Endometrioma"] * 3 + ["Ovary"] * 3,
            "cell_type": ["Ovarian stromal fibroblast"] * 6,
            "n_cells": [30] * 6, "n_libraries": [1] * 6,
            "score_test": [1., 2., 3., 4., 5., 6.]
        })
        with self.assertRaises(ValueError):
            compare_scores(frame, min_donors=2, iterations=100)

    def test_returns_patient_level_comparison(self):
        frame = pd.DataFrame({
            "patient_id": ["e1", "e2", "e3", "o1", "o2", "o3"],
            "major_class": ["Endometrioma"] * 3 + ["Ovary"] * 3,
            "cell_type": ["Ovarian stromal fibroblast"] * 6,
            "n_cells": [30] * 6, "n_libraries": [1] * 6,
            "score_test": [5., 6., 7., 1., 2., 3.]
        })
        result = compare_scores(frame, min_donors=3, iterations=200)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0].n_endometrioma_patients, 3)
        self.assertEqual(result.iloc[0].n_ovary_patients, 3)
        self.assertGreater(result.iloc[0].difference_endometrioma_minus_ovary, 0)

if __name__ == "__main__":
    unittest.main()
