# Project status — 2026-12-22

## Completed

- Initial literature hypothesis map assembled.
- GSE213216 49-library project manifest curated.
- Expanded multi-pathway target panel packaged, including TCF21–LIMK2 and Core4 stromal-remodelling genes.
- Donor-aware pseudobulk and edgeR workflow implemented.
- Selective per-sample GEO downloader implemented for Endometrioma and Ovary classes.
- Sparse AnnData builder implemented; raw counts are preserved and cell labels remain unannotated.
- Per-sample secondary QC pipeline implemented with explicit gene-count and mitochondrial thresholds; doublets are not automatically removed.
- Ovarian-aware marker panel and annotation guidance added.
- Pseudobulk workflow excludes unreviewed/uncertain cell labels rather than mixing them with curated cell types.
- TCF21-associated stromal-state hypothesis added from a November 2026 study.
- March 2026 TCF21–LIMK2–cofilin mechanistic evidence reviewed and documented, including mouse-model intervention.
- Patient-level exploratory TCF21/LIMK2, actin/adhesion and published Core4 stromal-remodelling gene-set scoring script added; it now restricts scoring to reviewed stromal/fibroblast cells from Endometrioma/Ovary classes. Requires downloaded expression data.
- Core4 evidence from a December 2026 independent secondary analysis documented; its strongest validation is lesion-versus-eutopic. The lesion-versus-non-lesional contrast was not significant within the subgroup with endometriosis, limiting ovarian-disease specificity.
- LIMK inhibitor landscape triaged; LIMKi 3 retained as a research probe only because reproductive-development studies raise oocyte/embryo safety concerns.
- Filtered-matrix extraction, donor-level aggregation, ovarian scoring-filter and target-panel CSV-integrity unit tests included. Pipeline input/output defaults are aligned.
- GitHub Actions syntax compilation, manifest validation and unit tests passed on QC-pipeline commit `4b2b5ad8b3728f67cebbdf0c2f81a9773b4fea77`.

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

1. TCF21–LIMK2–cofilin axis (high-priority preclinical mechanism; human therapeutic efficacy and reproductive safety unproven).
2. Core4 stromal-remodelling module (TNXB, SULF1, PHLDB2, FN1; computationally benchmarked for lesion-versus-eutopic separation, not a causal or ovarian-specific target).
3. USP33–LATS1–YAP/TEAD and ferritinophagy/ferroptosis regulation.
4. SLC1A5–c-MYC–ROS/glutamine metabolism as a ferroptosis sensitivity axis.
5. GPX4/SLC7A11 antioxidant defence.
6. Hypoxia/glycolysis and EPHA2/EPHA4 as secondary lesion biology.
7. CSF1R macrophage signalling as a secondary immune hypothesis.

## Immediate next milestone

Download only the 10 processed ovarian sample archives (six endometrioma and four unaffected-ovary libraries), combine them into sparse AnnData with raw counts preserved, audit cell yields, and annotate with an ovarian-aware marker panel. Do not nominate a drug until target direction, independent replication and reproductive safety are better supported. LIMK inhibition now has an explicit early oocyte/embryo safety gate.

See [Core4 stromal-remodelling evidence](core4_stromal_remodelling.md), [corrected ovarian stromal scoring workflow](tcf21_limk2_scoring.md), [LIMK inhibitor triage](limk_inhibitor_triage.md), [TCF21–LIMK2 mechanism](tcf21_limk2_axis.md), [TCF21 stromal-state hypothesis](tcf21_stromal_hypothesis.md), [patient-level scoring](tcf21_limk2_scoring.md) and [ovarian-aware cell annotation](ovarian_cell_annotation.md).