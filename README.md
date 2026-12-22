# EndoDrugDiscovery

**Computational research project exploring non-hormonal, fertility-conscious therapeutic hypotheses for endometriosis, with ovarian endometrioma as the first tissue-specific focus.**

> **Research only — not a medical product or treatment recommendation.** No compound in this repository is established as a cure for endometriosis. Do not self-medicate with research compounds. Patient care decisions belong with a qualified gynaecologist.

## Project status

| Workstream | Status | Evidence boundary |
|---|---|---|
| Literature and pathway hypothesis review | Initial review assembled | Preclinical findings are not clinical efficacy |
| GSE213216 sample manifest | Curated, 49 samples / 21 patients | Manifest validated; expression matrices not yet analysed |
| Candidate target panel | 15 genes/pathway nodes | Hypothesis list, not validated targets |
| Selective ovarian GEO retrieval | Implemented; CI passed | Downloads per-sample filtered 10x matrices; data not yet downloaded here |
| Donor-aware analysis plan | Implemented as reproducible workflow | Requires cell QC and reviewed cell-type annotation |
| Differential expression / pseudobulk | Pipeline implemented; **not run** | No expression matrix is bundled; no biological result claimed |
| Compound screening / docking | **Not run** | No hit or drug candidate is claimed |
| Experimental / clinical validation | Not started | Requires independent laboratory and clinical work |

## Research question

Can ovarian endometrioma tissue show reproducible, cell-type-specific vulnerabilities involving Hippo/YAP signalling, ferritinophagy/ferroptosis resistance, hypoxia/metabolism, or lesion-associated immune signalling, while sparing normal ovarian cell populations?

## First dataset: GSE213216

- GEO: [GSE213216](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216)
- Processed atlas portal: [AtlasEndometriosis](https://lawrenson-lab.github.io/AtlasEndometriosis/)
- Curated manifest: [metadata/GSE213216_sample_manifest.csv](metadata/GSE213216_sample_manifest.csv)
- 49 tissue libraries from 21 patients in the curated analysis manifest.
- Ovarian endometrioma: 8 libraries from **7 patients**.
- Unaffected ovary: 4 libraries from 4 patients.
- Eutopic endometrium: 10 libraries; this is not a normal-ovary comparator.
- Other endometriosis lesions: 23 libraries.
- Sites with no endometriosis detected: 4; these are not automatically equivalent to healthy controls.

The endometrioma-versus-unaffected-ovary comparison is exploratory and underpowered. One patient contributes two endometrioma libraries. Biological replication is at the patient level, not the cell or library level.

## Candidate biology

2026 evidence now prioritizes the TCF21–LIMK2–cofilin axis: TCF21 transcriptionally activates LIMK2-associated cytoskeletal remodelling, with cell and mouse-model evidence. A separate November 2026 study describes the fib-TCF21 state (TCF21, NEXN, IFI44L, WNT2B, SPRR2F). See [the mechanistic evidence note](docs/tcf21_limk2_axis.md) and [the stromal-state evidence note](docs/tcf21_stromal_hypothesis.md). The initial panel also includes USP33–LATS1–YAP/TAZ, ferritinophagy and ferroptosis defence (GPX4, SLC7A11, NCOA4, FTH1), hypoxia/glycolysis (HIF1A, SLC2A1), miR-21/CDC25A, EPHA2/EPHA4 and CSF1R. See [metadata/target_panel.csv](metadata/target_panel.csv) and [docs/literature_review.md](docs/literature_review.md).

These are **research hypotheses**. RNA abundance does not establish protein activity, pathway flux, target dependency, drug response, or ovarian safety.

## Reproducibility

Run the manifest checks from the repository root:

```bash
python scripts/validate_manifest.py
python -m unittest discover -s tests -v
```

The checks validate manifest structure and expected group counts. Pseudobulk unit tests verify donor-level aggregation, minimum-cell filtering, and rejection of normalized non-integer matrices. They do not analyse biological expression data.

## Patient-level pseudobulk workflow

A selective GEO downloader for the ovarian subset is available in [docs/selective_gse213216_data_access.md](docs/selective_gse213216_data_access.md); it downloads per-sample filtered 10x matrices rather than the full 15.7 GB archive. The reproducible AnnData-to-pseudobulk and edgeR workflow is available in [docs/gse213216_pseudobulk_workflow.md](docs/gse213216_pseudobulk_workflow.md). It collapses repeated libraries within patient and tissue class, analyses cell types separately, and requires at least 3 independent patients per group. The downloader and extraction tests are implemented. The matrices have not yet been downloaded in this environment, and the workflow has not been run on the study object. Run `python scripts/build_ovarian_anndata.py` after downloading to assemble sparse matrices with raw counts preserved, then `python scripts/qc_ovarian_anndata.py` for per-sample secondary QC. QC does not remove doublets or assign cell types. Cell-type labels remain unannotated until reviewed. Run `python scripts/build_ovarian_anndata.py` after download to combine the filtered matrices without normalization. Three GEO records (GSM6634272–GSM6634274) are raw-read-only without processed count matrices; two are endometrioma samples and one is eutopic endometrium. GSM6574509 has a processed archive but a later reanalysis reported only six stromal cells after QC. The sparse AnnData builder preserves raw counts and leaves cell types unannotated until reviewed.

Per-sample QC is documented in [docs/ovarian_single_cell_qc.md](docs/ovarian_single_cell_qc.md). An ovarian-aware marker panel and annotation guidance are available in [metadata/ovarian_cell_marker_panel.csv](metadata/ovarian_cell_marker_panel.csv) and [docs/ovarian_cell_annotation.md](docs/ovarian_cell_annotation.md). The pseudobulk script refuses to run while every cell remains unannotated.

## Data and privacy

The repository includes public dataset metadata and research notes only. Do not commit identifiable patient information, private pathology reports, medical records, credentials, API tokens, or private clinical datasets. Patient-specific reports supplied in a chat are deliberately excluded from this public research repository.

Processed expression objects are hosted by the original atlas; they are not copied into this repository. Check original data terms and cite the source when using them. The project does not currently contain expression matrices.

## Roadmap

1. Retrieve the processed GSE213216 object and verify sample-to-patient mappings against GEO and the original atlas.
2. Confirm count layer, cell annotations, sample exclusions, and donor metadata before analysis.
3. Build patient × tissue × cell-type pseudobulk counts; handle repeated samples from the same patient.
4. Compare endometrioma with unaffected ovary within matched cell populations, with uncertainty and multiple-testing correction.
5. Evaluate normal ovarian-cell expression and cell composition separately.
6. Replicate promising signals in independent lesion datasets and orthogonal assays.
7. Only after target validation, assess selective compounds, off-target risks, pharmacology, reproductive toxicity, and experimental feasibility.

## Disclaimer

This is an academic-style computational research repository. It is not medical advice, a clinical decision-support system, or evidence that any proposed intervention is safe or effective. Endometriosis has no universally established permanent cure. Experimental compounds discussed in the literature are not approved treatments for this purpose.
