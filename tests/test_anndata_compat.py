import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_ovarian_anndata import make_h5ad_compatible


class FakeAnnData:
    def __init__(self):
        obs_index = pd.Index(["GSM1_A", "GSM2_B"], dtype="string")
        var_index = pd.Index(["GENE1"], dtype="string")
        self.obs = pd.DataFrame(
            {
                "geo_id": pd.array(["GSM1", "GSM2"], dtype="string"),
                "patient_id": pd.array(["P1", "P2"], dtype="string"),
                "sample_id": pd.Categorical(
                    ["Sample1", "Sample2"],
                    categories=pd.Index(["Sample1", "Sample2"], dtype="string"),
                ),
            },
            index=obs_index,
        )
        self.var = pd.DataFrame(
            {"feature_type": pd.array(["Gene Expression"], dtype="string")},
            index=var_index,
        )


class AnnDataCompatibilityTests(unittest.TestCase):
    def test_nullable_strings_are_converted_to_hdf5_compatible_objects(self):
        obj = make_h5ad_compatible(FakeAnnData())
        self.assertEqual(str(obj.obs.index.dtype), "object")
        self.assertEqual(str(obj.var.index.dtype), "object")
        self.assertEqual(str(obj.obs["geo_id"].dtype), "object")
        self.assertEqual(str(obj.obs["patient_id"].dtype), "object")
        self.assertEqual(str(obj.obs["sample_id"].dtype), "object")
        self.assertEqual(obj.obs["sample_id"].tolist(), ["Sample1", "Sample2"])
        self.assertEqual(str(obj.var["feature_type"].dtype), "object")
        self.assertEqual(obj.obs["geo_id"].tolist(), ["GSM1", "GSM2"])


if __name__ == "__main__":
    unittest.main()
