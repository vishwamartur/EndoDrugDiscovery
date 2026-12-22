# Ovarian stromal programme scoring

After selective matrix download, AnnData construction, per-sample QC and manual ovarian-aware annotation, run:

```bash
python scripts/score_tcf21_limk2_programs.py \
  --input data/GSE213216_ovarian_qc.h5ad \
  --output results/stromal_program_patient_scores.csv
```

The script selects only reviewed cell labels matching `(stromal|fibroblast)` in the two ovarian tissue classes: `Endometrioma` and `Ovary`. Unannotated, unknown, uncertain, epithelial, immune, endothelial and non-ovarian cells are excluded. Change `--cell-type-pattern` only when the annotation vocabulary justifies it.

It calculates exploratory Scanpy scores for:
- `fib_TCF21_state`: TCF21, NEXN, IFI44L, WNT2B, SPRR2F.
- `TCF21_LIMK2_axis`: TCF21, LIMK2, CFL1, LIMK1, SSH1, SSH2.
- `actin_adhesion_context`: LIMK/cofilin and actin/adhesion context genes.
- `Core4_stromal_remodelling`: TNXB, SULF1, PHLDB2 and FN1.

The output is aggregated by patient × tissue class × cell type, with repeated libraries pooled within the same patient/tissue/cell type. Groups below 20 cells are omitted by default. The four-gene Core4 score is skipped unless at least three genes are detected by default; gene detection and missingness must be reported.

## Interpretation

These are descriptive normalized-RNA scores, not differential-expression tests. They do not measure TCF21 protein activity, LIMK2 kinase activity, cofilin phosphorylation, actin dynamics, target dependency, drug response or toxicity.

Core4's published external validation is primarily ectopic lesion versus eutopic endometrium. The paper reports that its contrast with non-lesional pelvic/ovarian tissue was not significant when restricted to participants with endometriosis. It therefore does not establish ovarian-endometrioma specificity. See [Core4 evidence and limitations](core4_stromal_remodelling.md).

The ovarian comparator has only four donors in the curated manifest, and endometrioma samples have limited donor-level representation. Treat all findings as exploratory and show patient-level points rather than treating cells as independent observations. Normal-ovary expression is a safety-context flag, not a reproductive toxicology assay.


## Donor-level endometrioma-versus-ovary comparison

After producing the patient-level score table, run:

```bash
python scripts/compare_stromal_scores.py \
  --input results/stromal_program_patient_scores.csv \
  --output results/endometrioma_vs_ovary_stromal_scores.csv
```

For each cell type and signature, this performs an exact two-sided permutation test by shuffling **patient labels**, not cells; reports the difference in mean patient score, a patient-bootstrap 95% interval, group medians, donor counts, and BH-adjusted q-values across reported comparisons. It refuses to compare a patient appearing in both tissue groups and requires at least three independent donors per group by default.

The manifest currently has 7 endometrioma donors and 4 unaffected-ovary donors, with no matched donor pairs in these two groups. This is a small, unbalanced, independent-donor comparison. Exact p-values are coarse; bootstrap intervals may be wide; cell-type-specific donor counts may fall below the minimum. Do not interpret a nominal p-value as validation, and do not use a non-significant result as evidence of equivalence. This exploratory score comparison is not a substitute for count-based differential expression with an appropriately specified model and independent replication.
