# Selective GSE213216 ovarian matrix retrieval

The GSE213216 series-level archive is approximately 15.7 GB, but GEO exposes individual sample supplementary archives. This project downloader reads official GEO MINiML metadata and downloads only the manifest's **Endometrioma** and **Ovary** samples. It does not download the full series archive or raw FASTQ reads.

## Run

```bash
python -m pip install -r requirements-analysis.txt
python scripts/download_gse213216_ovarian.py --metadata-only
python scripts/download_gse213216_ovarian.py
python scripts/build_ovarian_anndata.py
python scripts/qc_ovarian_anndata.py
```

The metadata-only command writes an availability audit without downloading matrices. The downloader uses per-sample GEO supplementary archives, converts NCBI FTP links to HTTPS, extracts only filtered 10x H5 or filtered Matrix Market files, and records archive byte size and streaming SHA-256 checksum. It excludes raw matrices, molecule-information files and spatial image payloads.

Output is written under `data/GSE213216_ovarian/`; downloaded data are excluded from Git. The AnnData builder writes `data/GSE213216_ovarian_annotated.h5ad`, combines the selected sample matrices sparsely and preserves raw UMI counts in `layers['counts']`. The QC step writes `data/GSE213216_ovarian_qc.h5ad` and a per-sample retention report. It leaves cell types marked `Unannotated`; it does not invent cell labels or normalize/integrate expression. Manually review cell identities with the ovarian-aware [marker panel](../metadata/ovarian_cell_marker_panel.csv) and [annotation guidance](ovarian_cell_annotation.md) before signature scoring or pseudobulk.

## Corrected sample-level availability

The 49-library curated manifest includes 8 endometrioma libraries from 7 patients and 4 unaffected-ovary libraries from 4 patients. Three records (GSM6634272, GSM6634273 and GSM6634274) are raw-read-only and have no processed supplementary count matrix. Of those, two are endometrioma samples from patient 2; the third is an eutopic-endometrium sample and is outside this ovarian comparison. Thus, six endometrioma libraries have processed archives; GSM6574509 has only six stromal cells after QC in an independent reanalysis, leaving at most five endometrioma donors for a stromal comparison against four unaffected-ovary donors before applying our own QC thresholds.

| Class | GSM IDs | Notes |
|---|---|---|
| Endometrioma | GSM6574509 | Archive exists; six stromal cells after QC in independent reanalysis |
| Endometrioma | GSM6634272, GSM6634273 | Raw-read-only; no processed matrix |
| Endometrioma | GSM6574516, GSM6574519, GSM6574525, GSM6574533, GSM6574546 | Five other processed endometrioma libraries |
| Unaffected ovary | GSM6574513, GSM6574538, GSM6574540, GSM6574545 | Four processed ovary libraries |
| Eutopic endometrium | GSM6634274 | Raw-read-only; not part of the ovarian comparison |

This availability table is a published-source audit, not a substitute for a successful local download. The downloader records actual file availability and checksum.

## Statistical and annotation safeguards

- Patient, not cell or library, is the biological replicate.
- Multiple samples from the same patient are collapsed before inference within tissue and cell type.
- Cell type annotations are not transferred blindly from an endometrial reference to ovary. The independent reanalysis documented poor out-of-domain label transfer for unaffected-ovary cells and implausible mast-cell assignments.
- Perform sample-level QC, doublet review, and marker-panel annotation before pseudobulk.
- The small donor counts make this exploratory; no gene expression result is a validated drug target.

## Sources

- GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216
- GEO sample GSM6574509: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6574509
- Independent reanalysis: https://github.com/DanielleLevy/EndoSignature-Net
