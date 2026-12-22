import sys
import unittest
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import sparse
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_pseudobulk import aggregate_pseudobulk

class PseudobulkTests(unittest.TestCase):
    def setUp(self):
        self.x = sparse.csr_matrix([[1,0,2],[2,1,0],[3,0,1],[0,4,1],[1,1,1]])
        self.obs = pd.DataFrame({
            "patient_id":["1","1","1","2","3"],
            "major_class":["Endometrioma","Endometrioma","Endometrioma","Ovary","Ovary"],
            "cell_type":["Stromal"]*5,
        })
    def test_sums_cells_by_patient_not_library(self):
        counts, meta, qc = aggregate_pseudobulk(self.x, self.obs, ["A","B","C"],
            group_cols=["patient_id","major_class","cell_type"], min_cells=1)
        row = meta.index[meta.patient_id == "1"][0]
        col = meta.loc[row, "pseudobulk_id"]
        self.assertEqual(counts[col].tolist(), [6,1,3])
        self.assertEqual(int(meta.loc[row,"n_cells"]), 3)
    def test_min_cells_excludes_small_groups_and_records_qc(self):
        _, meta, qc = aggregate_pseudobulk(self.x, self.obs, ["A","B","C"],
            group_cols=["patient_id","major_class","cell_type"], min_cells=2)
        self.assertEqual(set(meta.patient_id), {"1"})
        self.assertEqual(int((~qc.included).sum()), 2)
    def test_rejects_non_integer_normalized_values(self):
        with self.assertRaises(ValueError):
            aggregate_pseudobulk(np.array([[0.2,1.4]]), pd.DataFrame({"g":["a"]}), ["A","B"],
                group_cols=["g"], min_cells=1)
    def test_rejects_missing_group_metadata(self):
        with self.assertRaises(ValueError):
            aggregate_pseudobulk(np.array([[1],[2]]), pd.DataFrame({"g":["a",None]}), ["A"],
                group_cols=["g"], min_cells=1)

if __name__ == "__main__":
    unittest.main()
