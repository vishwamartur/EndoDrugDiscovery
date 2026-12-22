import tempfile, tarfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from download_gse213216_ovarian import safe_extract_matrix

class SelectiveExtractionTests(unittest.TestCase):
    def test_extracts_only_filtered_h5(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); src=root/"sample.tar.gz"
            payload=root/"outs"/"filtered_feature_bc_matrix.h5"; payload.parent.mkdir()
            payload.write_bytes(b"test-h5")
            other=root/"outs"/"raw_feature_bc_matrix.h5"; other.write_bytes(b"raw")
            with tarfile.open(src,"w:gz") as tf:
                tf.add(payload,arcname="sample/outs/filtered_feature_bc_matrix.h5")
                tf.add(other,arcname="sample/outs/raw_feature_bc_matrix.h5")
            got=safe_extract_matrix(src,root/"out")
            self.assertEqual([p.name for p in got],["filtered_feature_bc_matrix.h5"])
            self.assertFalse((root/"out"/"raw_feature_bc_matrix.h5").exists())
    def test_fails_if_no_filtered_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); src=root/"empty.tar.gz"; f=root/"other.txt"; f.write_text("x")
            with tarfile.open(src,"w:gz") as tf: tf.add(f,arcname="other.txt")
            with self.assertRaises(RuntimeError): safe_extract_matrix(src,root/"out")

if __name__=="__main__": unittest.main()
