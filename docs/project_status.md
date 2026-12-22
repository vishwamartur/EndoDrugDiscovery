# Project status — 2026-12-22

## Completed

- Initial literature hypothesis map assembled.
- GSE213216 49-library project manifest curated.
- 15-node candidate target panel packaged.
- Donor-aware pseudobulk and edgeR workflow implemented.
- Selective per-sample GEO downloader implemented for Endometrioma and Ovary classes.
- Safe extraction of filtered 10x H5 or Matrix Market matrices implemented.
- Unit tests cover donor aggregation, count validation, and filtered-matrix extraction.
- GitHub Actions validation passed on commit `f5609eabed82c610973903eca38f72a7bbca51db`.

## Data availability findings

- The curated target comparison contains 8 endometrioma libraries from 7 patients and 4 unaffected-ovary libraries from 4 patients.
- GEO records GSM6634272 and GSM6634273 are endometrioma samples without processed supplementary count matrices; they cannot be included in this processed-matrix workflow unless raw reads are independently reprocessed.
- GSM6574509 has a processed archive, but an independent reanalysis reports only six stromal cells after QC in that sample. It may be excluded from stromal pseudobulk but could still contribute to other cell populations if their cell counts pass QC.
- Therefore, the current processed-matrix stromal comparison may have at most 5 endometrioma patients versus 4 unaffected-ovary patients, before further QC and cell-type minimum-cell filters.
- No expression matrices have yet been downloaded or analysed in this environment.

## Not completed

- Run the selective downloader and verify actual file availability / checksums.
- QC, integrate and annotate the individual 10x matrices.
- Confirm raw UMI counts, sample labels, cell-type labels and donor mapping.
- Run donor-level pseudobulk differential expression.
- Validate findings in independent datasets.
- Perform compound target engagement, selectivity, docking or virtual screening.
- Perform laboratory validation, reproductive toxicity assessment or clinical testing.

## Current leading hypotheses (not validated targets)

1. USP33–LATS1–YAP/TEAD and ferritinophagy/ferroptosis regulation.
2. SLC1A5–c-MYC–ROS/glutamine metabolism as a ferroptosis sensitivity axis.
3. GPX4/SLC7A11 antioxidant defence.
4. Hypoxia/glycolysis and EPHA2/EPHA4 as secondary lesion biology.
5. CSF1R macrophage signalling as a secondary immune hypothesis.

## Immediate next milestone

Download only the available ovarian sample archives, generate an availability/QC report, and create a sample-level AnnData object with raw counts preserved. Then annotate cell populations and run donor-level pseudobulk. Do not nominate a drug until target direction, independent replication and normal-ovary safety are better supported.
