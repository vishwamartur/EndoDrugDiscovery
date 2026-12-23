import io, tempfile, tarfile, unittest, urllib.error
from unittest import mock
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from download_gse213216_ovarian import safe_extract_matrix, sample_metadata, fetch, NS, tissue_matches, parse_soft_sample, resolve_sample_supplementary_urls, fetch_geo_supplementary_urls
import xml.etree.ElementTree as ET

class FilteredMatrixTests(unittest.TestCase):

    def test_parse_official_geo_soft_sample_fields(self):
        soft = """^SAMPLE = GSM6574509
!Sample_source_name_ch1 = Endometrioma, scRNAseq
!Sample_characteristics_ch1 = patient id: 1
!Sample_characteristics_ch1 = tissue: Endometrioma
!Sample_characteristics_ch1 = anatomic location: Left ovary
!Sample_supplementary_file = GSM6574509_sample1.tar.gz
"""
        parsed = parse_soft_sample(soft)
        self.assertEqual(parsed["tissue"], "Endometrioma")
        self.assertEqual(parsed["source"], "Endometrioma, scRNAseq")
        self.assertEqual(len(parsed["urls"]), 1)
        resolved = resolve_sample_supplementary_urls("GSM6574509", parsed["urls"])
        self.assertEqual(
            resolved,
            ["https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6574nnn/GSM6574509/suppl/GSM6574509_sample1.tar.gz"],
        )

    def test_resolves_filename_and_preserves_absolute_geo_url(self):
        filename = "GSM6574509_sample1.tar.gz"
        absolute = "ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6574nnn/GSM6574509/suppl/GSM6574509_sample1.tar.gz"
        resolved = resolve_sample_supplementary_urls("GSM6574509", [filename, absolute, "none"])
        self.assertEqual(len(resolved), 2)
        self.assertTrue(all(url.startswith("https://") for url in resolved))

    def test_discovers_archives_from_official_geo_ftp_directory(self):
        listing = b'<html><a href="GSM6574509_sample1.tar.gz">archive</a><a href="README.txt">readme</a><a href="../">parent</a></html>'
        with mock.patch("download_gse213216_ovarian.urllib.request.urlopen", return_value=io.BytesIO(listing)):
            urls = fetch_geo_supplementary_urls("GSM6574509")
        self.assertEqual(urls, ["https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6574nnn/GSM6574509/suppl/GSM6574509_sample1.tar.gz"])

    def test_generic_endometriosis_label_matches_ovarian_cyst_manifest(self):
        sample = {"tissue": "Endometriosis", "source": "Endometriosis, scRNAseq"}
        row = {"major_class": "Endometrioma", "anatomic_annotation": "Ovarian cyst (L)"}
        self.assertTrue(tissue_matches(sample, row))

    def test_generic_endometriosis_label_does_not_match_peritoneal_lesion(self):
        sample = {"tissue": "Endometriosis", "source": "Endometriosis, scRNAseq"}
        row = {"major_class": "Endometrioma", "anatomic_annotation": "Posterior cul de sac"}
        self.assertFalse(tissue_matches(sample, row))

    def test_ovary_laterality_suffix_is_accepted(self):
        sample = {"tissue": "Ovary (L)", "source": "Ovary, scRNAseq"}
        row = {"major_class": "Ovary", "anatomic_annotation": "Ovary (L)"}
        self.assertTrue(tissue_matches(sample, row))


    def test_fetch_retries_transient_502(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / "metadata.xml"
            transient = urllib.error.HTTPError("https://example.org", 502, "Bad Gateway", {}, None)
            with mock.patch("download_gse213216_ovarian.urllib.request.urlopen",
                            side_effect=[transient, io.BytesIO(b"<ok/>")]) as opened, \
                 mock.patch("download_gse213216_ovarian.time.sleep"):
                fetch("https://example.org", destination)
            self.assertEqual(opened.call_count, 2)
            self.assertEqual(destination.read_bytes(), b"<ok/>")

    def test_parses_singular_miniml_characteristic_and_archive(self):
        xml = """<Sample xmlns="http://www.ncbi.nlm.nih.gov/geo/info/MINiML" iid="GSM6574509">
          <Source>Endometrioma, scRNAseq</Source>
          <Sample-Characteristics>
            <Characteristic tag="tissue">Endometrioma</Characteristic>
          </Sample-Characteristics>
          <Supplementary-Data type="file">ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM657nnn/GSM6574509/suppl/GSM6574509_sample1.tar.gz</Supplementary-Data>
        </Sample>"""
        sample = ET.fromstring(xml)
        parsed = sample_metadata(sample)
        self.assertEqual(parsed["tissue"], "Endometrioma")
        self.assertEqual(len(parsed["urls"]), 1)
        self.assertTrue(parsed["urls"][0].endswith(".tar.gz"))


    def test_parses_nested_channel_source_characteristics_and_archive(self):
        xml = """<Sample xmlns="http://www.ncbi.nlm.nih.gov/geo/info/MINiML" iid="GSM6574509">
          <Channel>
            <Source>Endometrioma, scRNAseq</Source>
            <Characteristics tag="tissue">Endometrioma</Characteristics>
            <Supplementary-Data type="file">ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM657nnn/GSM6574509/suppl/GSM6574509_sample1.tar.gz</Supplementary-Data>
          </Channel>
        </Sample>"""
        sample = ET.fromstring(xml)
        parsed = sample_metadata(sample)
        self.assertEqual(parsed["tissue"], "Endometrioma")
        self.assertEqual(parsed["source"], "Endometrioma, scRNAseq")
        self.assertEqual(len(parsed["urls"]), 1)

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
