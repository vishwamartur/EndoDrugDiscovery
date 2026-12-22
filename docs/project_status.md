# Project status — 2026-12-22

## Completed

- Initial literature hypothesis map assembled.
- GSE213216 49-library project manifest curated.
- 15-node candidate target panel packaged.
- Donor-aware pseudobulk and edgeR workflow implemented.
- Selective per-sample GEO downloader implemented for Endometrioma and Ovary classes.
- Sparse AnnData builder implemented; raw counts are preserved and cell labels remain unannotated.
- Per-sample secondary QC pipeline implemented with explicit gene-count and mitochondrial thresholds; doublets are not automatically removed.
- Ovarian-aware marker panel and annotation guidance added.
- Pseudobulk workflow now refuses to run if all cells remain unannotated.
- TCF21-associated stromal-state hypothesis added from a November 2026 study.
- Filtered-matrix extraction and donor-level aggregation unit tests included.
- GitHub Actions syntax compilation, manifest validation and unit tests passed on earlier code commits; the latest QC-pipeline commit is awaiting its CI run.

## Corrected data availability

- The curated comparison contains 8 endometrioma libraries from 7 patients and 4 unaffected-ovary libraries from 4 patients.
- Three GEO records (GSM6634272, GSM6634273, GSM6634274) have raw reads but no processed count matrices. Two are endometrioma samples from patient 2; GSM6634274 is eutopic endometrium and not in the ovarian comparison.
- Six endometrioma libraries have processed archives. GSM6574509 had only six stromal cells after QC in an independent reanalysis, leaving at most five endometrioma patients with usable stromal profiles versus four unaffected-ovary patients, before project-specific QC.
- The independent reanalysis also found poor transfer of endometrial cell labels to ovary, including implausible mast-cell assignments. Our cell annotations must therefore be independently marker-validated.
- No expression matrices have yet been downloaded or analysed in this environment.

## Not completed

- Run selective downloader and verify actual file availability / checksums.
- Perform cell QC, doublet review and cell-type annotation.
- Confirm raw UMI counts, sample labels and patient mapping.
- Run donor-level pseudobulk differential expression.
- Validate findings in independent datasets.
- Perform compound target engagement, selectivity, docking or virtual screening.
- Perform laboratory validation, reproductive toxicity assessment or clinical testing.

## Current leading hypotheses (not validated targets)

1. TCF21-associated fibrotic stromal state (new high-priority biology hypothesis; not yet a validated drug target).
2. USP33–LATS1–YAP/TEAD and ferritinophagy/ferroptosis regulation.
3. SLC1A5–c-MYC–ROS/glutamine metabolism as a ferroptosis sensitivity axis.
4. GPX4/SLC7A11 antioxidant defence.
5. Hypoxia/glycolysis and EPHA2/EPHA4 as secondary lesion biology.
6. CSF1R macrophage signalling as a secondary immune hypothesis.

## Immediate next milestone

Download only the 10 processed ovarian sample archives (six endometrioma and four unaffected-ovary libraries), combine them into sparse AnnData with raw counts preserved, audit cell yields, and annotate with an ovarian-aware marker panel. Do not nominate a drug until target direction, independent replication and normal-ovary safety are better supported.

See [TCF21 stromal hypothesis](tcf21_stromal_hypothesis.md) and [ovarian-aware cell annotation](ovarian_cell_annotation.md).