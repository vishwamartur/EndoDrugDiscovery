# Selective GSE213216 ovarian matrix retrieval

The complete GEO supplementary archive is approximately 15.7 GB. This project now includes a selective downloader that consults the official GEO MINiML metadata and downloads only individual sample supplementary archives for the manifest's **Endometrioma** and **Ovary** classes.

## Run

```bash
python -m pip install -r requirements-analysis.txt
python scripts/download_gse213216_ovarian.py --metadata-only
python scripts/download_gse213216_ovarian.py
```

The first command writes an availability audit without downloading count matrices. The second downloads only per-sample supplementary `.tar.gz` files and extracts only Cell Ranger's filtered feature-barcode H5 or filtered Matrix Market files. It does not fetch FASTQ reads, molecule-information files, spatial images, or the full 15.7 GB archive.

Output is written under `data/GSE213216_ovarian/`; these research data are excluded from Git commits. The sample audit is saved as `sample_download_audit.csv`.

## Important availability caveat

Not every GEO record has a processed count matrix. The two additional endometrioma records GSM6634272 and GSM6634273 are listed in GEO without supplementary processed matrices; the script records missing files rather than silently substituting raw reads. The original GSM6574509 sample has a supplementary archive, but a recent reanalysis reports only six stromal cells after QC in that sample, so its stromal pseudobulk may not be usable. See the GEO sample records and the independent GSE213216 reanalysis.

## Next step: annotation

These filtered 10x matrices are **not cell-type annotated**. They must undergo QC, integration and cell-type annotation before the existing pseudobulk scripts can be run. Do not set every cell to a guessed cell type. Retain per-cell sample/patient labels throughout, and perform donor-level pseudobulk only after annotation is reviewed.

## Source records

- GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216
- GEO MINiML: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216&targ=self&form=xml&view=full
- Atlas workflow: https://lawrenson-lab.github.io/AtlasEndometriosis/
- Independent sample-level audit/reanalysis: https://github.com/DanielleLevy/EndoSignature-Net


## Expected ovarian sample availability from the published GEO audit

| Tissue class | GSM IDs | Processed-matrix status |
|---|---|---|
| Endometrioma | GSM6574509 | Archive exists; independent reanalysis reported only 6 stromal cells after QC |
| Endometrioma | GSM6634272, GSM6634273 | No processed supplementary matrix listed; raw-read reprocessing would be a separate project |
| Endometrioma | GSM6574516, GSM6574519, GSM6574525, GSM6574533, GSM6574546 | Processed sample archives available |
| Unaffected ovary | GSM6574513, GSM6574538, GSM6574540, GSM6574545 | Processed sample archives available |

This yields five endometrioma donors with processed matrices that may support stromal pseudobulk, plus four unaffected-ovary donors, before applying per-cell-type minimum-cell thresholds. GSM6574509 can be retained for non-stromal cell populations if its cell counts support them. The downloader uses GEO MINiML at runtime and records actual availability in its audit CSV; this table is a published-source expectation, not a substitute for a successful local download.
