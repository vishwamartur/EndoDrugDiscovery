# Core4 stromal-remodelling module: independent evidence and project test

## Published evidence

Song et al., *Frontiers in Genetics* (11 December 2026), performed a secondary single-cell analysis using GSE179640 (discovery), GSE213216 (primary validation) and GSE214411 (exploratory eutopic-only comparison).

They selected a four-gene module:
- **TNXB** — extracellular-matrix organization / adhesion modulation.
- **SULF1** — heparan-sulfate editing and extracellular growth-factor modulation.
- **PHLDB2** — adhesion and cytoskeletal/perivascular biology.
- **FN1** — fibronectin-integrin matrix signalling.

In GSE213216, the study compared 28 ectopic lesion libraries from 12 participants with 9 eutopic libraries from 9 participants. Participant-level stromal Core4 scores were higher in lesions (difference 0.46; mixed-model estimate 0.49, 95% CI 0.35–0.64; adjusted p=1.6×10⁻⁷). The module exceeded many size-matched random modules, but ranked only in the top 4.3% of a functionally constrained one-gene-per-axis null, a modest margin.

The authors report that the lesion-versus-non-lesional pelvic/ovarian contrast was significant in the overall comparison, but **did not hold within the subgroup of non-lesional samples from participants who had endometriosis** (model estimate 0.12, 95% CI −0.07 to 0.32; p=0.20). This weakens disease-specific interpretation of the module for the ovarian question. The study does not establish ovarian-endometrioma specificity, a causal target, a validated biomarker, or drug sensitivity.

Primary source:
- https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2026.1887968/full
- DOI: https://doi.org/10.3389/fgene.2026.1887968

## How EndoDrugDiscovery will use Core4

The project now includes these genes in `metadata/target_panel.csv` and the patient-level scoring workflow.

Run after downloading, QC and reviewing cell-type annotations:

```bash
python scripts/score_tcf21_limk2_programs.py \
  --input data/GSE213216_ovarian_qc.h5ad \
  --output results/stromal_program_patient_scores.csv
```

The script computes exploratory expression scores for:
- fib-TCF21 state;
- TCF21–LIMK2/cytoskeletal context;
- actin/adhesion context;
- Core4 stromal remodelling.

It aggregates repeated libraries within patient × tissue × cell type. It does not infer causal effects, and its output is not a differential-expression test. The four-gene Core4 score should be treated as exploratory, especially if fewer than all four genes are detected.

## Prespecified interpretation rules

1. Primary tissue-specific question: endometrioma stromal cells versus unaffected-ovary stromal cells, if sufficient independent patients and reviewed cell counts remain after QC.
2. Secondary context only: compare the Core4 programme with other lesion/eutopic results reported in the publication. Do not claim replication of lesion-versus-eutopic effects from an ovarian-only subset.
3. Never pool peritoneal lesions, ovarian endometriomas, eutopic endometrium and unaffected ovary into a single binary disease/control contrast.
4. Preserve donor as the independent unit; repeated libraries are pooled within donor and tissue class.
5. Report patient-level points, effect estimates and uncertainty. With very small donor numbers, descriptive estimates are not confirmatory inference.
6. Compare normal ovary cell populations as a safety-context analysis, not as proof of safety.
7. A high Core4 score is not evidence that inhibiting TNXB, SULF1, PHLDB2 or FN1 will be therapeutic. Functional perturbation and normal-tissue safety are required.

## Project decision

Core4 remains a **candidate stromal-remodelling signature** for exploratory ovarian tissue analysis. It is not evidence of an ovarian-endometrioma-specific vulnerability. The module is not a drug target and no compound is nominated from this evidence.
