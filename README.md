# EndoDrugDiscovery

**Computational research project exploring non-hormonal, fertility-conscious therapeutic hypotheses for endometriosis, with ovarian endometrioma as the first tissue-specific focus.**

> **Research only — not a medical product or treatment recommendation.** No compound in this repository is established as a cure for endometriosis. Do not self-medicate with research compounds. Patient care decisions belong with a qualified gynaecologist.

## Project status

| Workstream | Status | Evidence boundary |
|---|---|---|
| Literature and pathway hypothesis review | Initial review assembled | Preclinical findings are not clinical efficacy |
| GSE213216 sample manifest | Curated, 49 samples / 21 patients | Manifest validated; expression matrices not yet analysed |
| Candidate target panel | Expanded multi-pathway gene panel + compound triage | Hypotheses only; no validated therapeutic target |
| Selective ovarian GEO retrieval | Implemented; metadata and supplementary-file fallback fixes committed; rerun in progress | GEO MINiML omitted per-sample archive links even when tissue metadata existed; SOFT fallback now runs when archive metadata is missing and resolves filenames through the official GSM supplementary directory; no matrix result is claimed until the rerun completes |
| Donor-aware analysis plan | Implemented as reproducible workflow | Requires cell QC and reviewed cell-type annotation |
| Differential expression / pseudobulk | Pipeline implemented; **not run** | Awaiting successful matrix retrieval, QC and reviewed cell-type labels; no biological result claimed |
| Target/compound evidence product | Blueprint, claim-level target ledger, compound ledger, rule-based compound gates and target-nomination gates implemented | No additive score; explicit reproductive-safety, target-fit and disease-evidence gates; no candidate is promoted without target engagement, selectivity and reproductive-safety evidence |
| Compound evidence triage | Implemented as `scripts/prioritize_compounds.py` | Produces gated dispositions, not efficacy rankings; no hit or drug candidate is claimed |
| Compound screening / docking | **Not run** | No hit or drug candidate is claimed |
| Experimental / clinical validation | Not started | Requires independent laboratory and clinical work |

## Research question

Can ovarian endometrioma tissue show reproducible, cell-type-specific vulnerabilities involving TCF21–LIMK2–cofilin cytoskeletal remodelling, Hippo/YAP signalling, ferritinophagy/ferroptosis resistance, hypoxia/metabolism, or lesion-associated immune signalling, while sparing normal ovarian cell populations?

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

2026 evidence now prioritizes two complementary stromal hypotheses: the **TCF21–LIMK2–cofilin axis** and the **Core4 remodelling module** (TNXB, SULF1, PHLDB2, FN1), independently benchmarked in a December 2026 secondary analysis. Core4's strongest validation is ectopic lesion versus eutopic endometrium; its non-lesional comparison was not significant within participants with endometriosis, so ovarian-endometrioma specificity is unproven. See [Core4 evidence and limits](docs/core4_stromal_remodelling.md). The TCF21–LIMK2 study reports cell and mouse-model evidence for cytoskeletal remodelling; a separate November 2026 study describes the fib-TCF21 state (TCF21, NEXN, IFI44L, WNT2B, SPRR2F). See [the TCF21–LIMK2 mechanistic note](docs/tcf21_limk2_axis.md), [the fib-TCF21 state note](docs/tcf21_stromal_hypothesis.md), the [November 2026 TCF21 evidence update](docs/recent_tcf21_evidence_review.md), and the staged [TCF21–LIMK2 target-validation plan](docs/target_validation_plan_tcf21_limk2.md). The updated stromal scoring selector explicitly includes reviewed `fib-TCF21` labels; regression tests cover ovarian tissue restriction and fail-closed annotation handling.

Other hypotheses include USP33–LATS1–YAP/TAZ, ferritinophagy/ferroptosis defence (GPX4, SLC7A11, NCOA4, FTH1), hypoxia/glycolysis (HIF1A, SLC2A1), miR-21/CDC25A, EPHA2/EPHA4 and CSF1R. See [metadata/target_panel.csv](metadata/target_panel.csv) and [docs/literature_review.md](docs/literature_review.md). A separate ovarian-focused 2025 single-cell/spatial multi-omics cohort (three endometriomas and three ovarian-cortex controls; 41,434 cells) adds compartment-specific hypotheses around epithelial CLDN7/VCAN, perivascular THBS1 and mesenchymal adhesion/metabolic context. Raw-data accessions and evidence limits are documented in [the ovarian endometrioma multi-omics review](docs/ovarian_endometrioma_multiomics_2025.md); this small cohort is a potential independent replication resource, not a validated drug-target screen.

These are **research hypotheses**. RNA abundance does not establish protein activity, pathway flux, target dependency, drug response, or ovarian safety. The project now uses explicit [target nomination and progression gates](docs/target_nomination_gates.md): evidence provenance, ovarian-tissue relevance, donor-level replication, causal dependency, target engagement/selectivity and reproductive safety must be assessed separately. A strong expression signal cannot compensate for a failed safety or target-engagement gate.

## Reproducibility

Run the manifest and evidence checks from the repository root:

```bash
python scripts/validate_manifest.py
python -m unittest discover -s tests -v
python scripts/validate_evidence_ledger.py
python scripts/prioritize_compounds.py
```

The checks validate manifest structure and expected group counts. Pseudobulk unit tests verify donor-level aggregation, minimum-cell filtering, and rejection of normalized non-integer matrices. They do not analyse biological expression data.

## Patient-level pseudobulk workflow

A selective GEO downloader for the ovarian subset is available in [docs/selective_gse213216_data_access.md](docs/selective_gse213216_data_access.md); it retrieves per-sample filtered 10x matrices rather than the full series archive. Run `python scripts/build_ovarian_anndata.py` after download, then `python scripts/qc_ovarian_anndata.py`. These steps preserve raw UMI counts and perform transparent per-sample secondary QC; they do not remove doublets or assign cell types. Review cell identities using the ovarian-aware [marker panel](metadata/ovarian_cell_marker_panel.csv) and [annotation guidance](docs/ovarian_cell_annotation.md). For the original atlas cell labels, follow the [processed-data provenance and annotation gate](docs/gse213216_pseudobulk_workflow.md) and obtain the [authors' processed Seurat object](https://cedars.app.box.com/s/1ks3eyzlpjbrseefw3j4k7nx6p2ut02); do not infer cell types from raw matrices without review. The donor-aware pseudobulk workflow is documented in [docs/gse213216_pseudobulk_workflow.md](docs/gse213216_pseudobulk_workflow.md).

After reviewed cell-type annotation, run `python scripts/score_tcf21_limk2_programs.py` to generate exploratory patient-level TCF21/LIMK2, actin/adhesion and Core4 scores restricted to reviewed ovarian stromal/fibroblast cells. Then run `python scripts/compare_stromal_scores.py` for exact donor-label permutation tests, patient-bootstrap intervals and BH-adjusted exploratory comparisons. See [scoring documentation](docs/tcf21_limk2_scoring.md) and [Core4 evidence](docs/core4_stromal_remodelling.md). These RNA scores do not measure kinase activity, cofilin phosphorylation, target engagement or therapeutic response. The matrices have not yet been downloaded or analysed in this environment; no expression result or drug candidate is claimed.

LIMK inhibitors are not presumed fertility-safe. LIMKi 3 is retained as a mechanistic research probe only; published oocyte and early-embryo studies raise reproductive-development concerns. See [LIMK inhibitor triage](docs/limk_inhibitor_triage.md) and [compound comparison](metadata/limk_inhibitor_triage.csv).
A GitHub-hosted retrieval workflow is documented in [the Actions workflow guide](docs/github_ovarian_data_workflow.md). Recent runs have executed but failed before AnnData construction because the downloader did not capture sample supplementary filenames from GEO MINiML. The SOFT fallback and per-GSM filename resolver are now implemented and being re-tested. No downloaded expression dataset or biological result is claimed until the new run completes and its audit is reviewed.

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

This is an academic-style computational research repository. It is not medical advice, a clinical decision-support system, or evidence that any proposed intervention is safe or effective. Endometriosis has no universally established permanent cure. Experimental compounds discussed in the literature are not approved treatment.
