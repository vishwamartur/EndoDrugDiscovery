# Evidence update: TCF21-associated stromal state (November 2026)

## Newly published study

Li et al., *Frontiers in Cell and Developmental Biology* (published 5 November 2026), integrated a retrospective cohort of 150 histopathologically confirmed endometriosis patients with public single-cell datasets GSE179640 and GSE213216, spatial transcriptomics, tissue immunofluorescence, RT-qPCR and TCF21-silencing experiments.

Primary source:
- DOI: https://doi.org/10.3389/fcell.2026.1979976
- Full text: https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2026.1979976/full

## Findings relevant to this project

- The study resolved multiple stromal/mural states, including a fib-TCF21-associated state.
- Its five-gene state signature is **TCF21, NEXN, IFI44L, WNT2B and SPRR2F**. The current `fib_TCF21_state` signature in `scripts/score_tcf21_limk2_programs.py` uses these same five genes.
- The study reports heterogeneous cell-death and inflammatory transcriptional programmes across stromal states. The fib-TCF21 state did not show a uniform increase across every regulated-cell-death programme.
- TCF21 silencing was associated with reduced EdU incorporation, Transwell traversal and 3D spheroid growth in the tested cell models.
- Spatial data included GEO samples GSM6690475 and GSM6690476.

## What this does and does not establish

This strengthens the rationale to study TCF21-associated stromal biology. It does **not** establish:
- an ovarian-endometrioma-specific TCF21 dependency;
- that LIMK2 mediates the observed TCF21-silencing phenotype;
- a validated patient-selection biomarker;
- a safe pharmacological intervention or a fertility-preserving treatment;
- a clinical benefit in patients.

The study's TCF21 perturbation is not equivalent to selective LIMK2 inhibition. The reported cell-model assays do not establish in-vivo lesion regression or reproductive safety. The study also uses GSE213216, which overlaps with our planned primary dataset; it is not an independent cohort-level replication of our future GSE213216 analysis.

## Implementation consequence

The project now explicitly supports author-style `fib-TCF21` cell labels in the ovarian stromal scoring selector. A regression test ensures that:
1. `fib-TCF21` and conventional stromal/fibroblast labels are selected in endometrioma/ovary only;
2. unannotated/unknown labels are excluded;
3. non-ovarian tissues remain excluded from the ovarian-specific score.

The scoring remains descriptive RNA expression. It is not a measurement of TCF21 protein activity, LIMK2 kinase activity, cell-death execution, target engagement or drug response.

## Next experiments/analyses to prioritize

1. Obtain and audit the author-processed GSE213216 Seurat object; preserve original barcodes and labels.
2. Quantify the five-gene state score at donor × tissue × cell-type level, retaining endometrioma and unaffected ovary separately.
3. Compare endometrioma with unaffected ovary only where enough independent donors and reviewed stromal cells remain; otherwise report descriptive donor-level results and the power limitation.
4. Test whether LIMK2/CFL1/cofilin-related expression is associated with the fib-TCF21 state, without calling that kinase activation.
5. Keep protein-level phospho-cofilin, perturbation/rescue and ovarian/reproductive safety as separate future validation gates.
