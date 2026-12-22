import tempfile, tarfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from download_gse213216_ovarian import safe_extract_matrix

class FilteredMatrixTests(unittest.TestCase):
    def test_filtered_h5_preferred_over_raw_h5(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); archive=root/"x.tar.gz"; files=[]
            for name in ["filtered_feature_bc_matrix.h5","raw_feature_bc_matrix.h5"]:
                f=root/name; f.write_bytes(name.encode()); files.append(f)
            with tarfile.open(archive,"w:gz") as tf:
                for f in files: tf.add(f,arcname="sample/outs/"+f.name)
            result=safe_extract_matrix(archive,root/"out")
            self.assertEqual([p.name for p in result],["filtered_feature_bc_matrix.h5"])
            self.assertFalse((root/"out"/"raw_feature_bc_matrix.h5").exists())
    def test_rejects_archive_without_filtered_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); archive=root/"x.tar.gz"; f=root/"noise.txt"; f.write_text("x")
            with tarfile.open(archive,"w:gz") as tf: tf.add(f,arcname="noise.txt")
            with self.assertRaises(RuntimeError): safe_extract_matrix(archive,root/"out")
if __name__=="__main__": unittest.main()
