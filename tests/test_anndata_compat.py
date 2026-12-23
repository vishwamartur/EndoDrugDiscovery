import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_ovarian_anndata import make_h5ad_compatible


class FakeAnnData:
    def __init__(self):
        self.obs = pd.DataFrame(
            {"geo_id": pd.Series(["GSM1", "GSM2"], dtype="string"),
             "patient_id": pd.Series(["P1", "P2"], dtype="string")},
            index=pd.Index(["GSM1_A", "GSM2_B"], dtype="string"),
        )
        self.var = pd.DataFrame(
            {"feature_type": pd.Series(["Gene Expression"], dtype="string")},
            index=pd.Index(["GENE1"], dtype="string"),
        )


class AnnDataCompatibilityTests(unittest.TestCase):
    def test_nullable_strings_are_converted_to_hdf5_compatible_objects(self):
        obj = make_h5ad_compatible(FakeAnnData())
        self.assertEqual(str(obj.obs.index.dtype), "object")
        self.assertEqual(str(obj.var.index.dtype), "object")
        self.assertEqual(str(obj.obs["geo_id"].dtype), "object")
        self.assertEqual(str(obj.obs["patient_id"].dtype), "object")
        self.assertEqual(str(obj.var["feature_type"].dtype), "object")
        self.assertEqual(obj.obs["geo_id"].tolist(), ["GSM1", "GSM2"])


if __name__ == "__main__":
    unittest.main()
