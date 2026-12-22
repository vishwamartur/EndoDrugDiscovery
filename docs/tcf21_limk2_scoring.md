# TCF21–LIMK2 expression-program scoring

After downloading, QC and independently reviewing ovarian cell-type annotations, run:

```bash
python scripts/score_tcf21_limk2_programs.py
```

Default input: `data/GSE213216_ovarian_qc_annotated.h5ad`

Default output: `results/tcf21_limk2_patient_scores.csv`

The script calculates exploratory Scanpy gene-set scores for:
- `fib_TCF21_state`: TCF21, NEXN, IFI44L, WNT2B, SPRR2F.
- `TCF21_LIMK2_axis`: TCF21, LIMK2, CFL1, LIMK1, SSH1, SSH2.
- `actin_adhesion_context`: LIMK/cofilin and actin/adhesion context genes.\n- `Core4_stromal_remodelling`: TNXB, SULF1, PHLDB2 and FN1, an independently published 2026 stromal module. See [Core4 evidence and interpretation](core4_stromal_remodelling.md).

It normalizes a working copy of raw counts, then reports patient × tissue × cell-type mean scores. Repeated libraries from the same patient are pooled within the grouping; cells are not treated as independent replicates. Groups below 20 cells are omitted by default and the threshold can be changed.

**Interpretation boundary:** RNA gene-set scores do not measure TCF21 protein activity, LIMK2 kinase activity, cofilin phosphorylation, actin dynamics, target dependency, drug response or toxicity. They are prioritization readouts only. The input must contain reviewed cell-type annotations; the script intentionally stops if all labels are Unannotated/Unknown/Uncertain.

The normal-ovary comparison is a safety flag only. Granulosa/theca/stromal expression patterns do not replace functional reproductive toxicology.
