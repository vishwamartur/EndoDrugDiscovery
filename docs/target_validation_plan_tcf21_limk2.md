# Target-validation plan: TCF21–LIMK2–cofilin

## Purpose and decision

Determine whether the TCF21–LIMK2–cofilin pathway is a reproducible, lesion-relevant stromal dependency in ovarian endometrioma, and whether a downstream intervention can be separated from normal ovarian and uterine functions. This is a preclinical research plan, not a treatment protocol.

**Current status:** mechanistic hypothesis supported by patient-derived stromal-cell and mouse-model findings in a 2026 study. Ovarian-endometrioma-specific dependency, selective LIMK2 pharmacology, human efficacy, tissue exposure and reproductive safety are not established. The source study itself calls for additional pharmacological safety, tissue-specificity and off-target evaluation. TCF21 also has important roles in uterine development in the mouse model, so systemic TCF21 suppression is not an acceptable default therapeutic assumption.

## Work package 1 — Human tissue specificity

### Questions

1. Is TCF21/LIMK2 pathway activity enriched in endometrioma stromal cells relative to unaffected ovary stromal cells?
2. Is any signal specific to ovarian endometrioma, or shared with peritoneal/deep lesions and eutopic endometrium?
3. Does the signal persist across donors and independent datasets?

### Analysis

- Start with GSE213216; preserve donor as the biological replicate and distinguish library from participant.
- Compare reviewed stromal/fibroblast cells only after annotation review. Keep endometrioma, unaffected ovary, other ectopic lesions and eutopic endometrium as separate groups.
- Use raw integer counts for donor × tissue × cell-type pseudobulk. Do not treat cells as independent replicates.
- Report donor-level expression distributions, effect sizes, confidence intervals, missingness, cell counts per donor and multiple-testing correction.
- Replicate in GSE179640 where the tissue and cell annotations permit. Document unmatched donors and platform/batch differences.
- Measure TCF21 and LIMK2 RNA separately from downstream pathway activity; RNA alone does not establish kinase activity.

### Go/no-go

Proceed only if the effect is directionally consistent across datasets, not driven by one donor, and distinguishable from a generic lesion-stromal signature. If the endometrioma-versus-unaffected-ovary contrast is weak or underpowered, classify ovarian specificity as unresolved rather than borrowing significance from lesion-versus-eutopic comparisons.

## Work package 2 — Protein and pathway confirmation

### Measurements

- Localize TCF21 and LIMK2 protein in lesion stromal cells and matched tissue context using validated antibodies and appropriate positive/negative controls.
- Measure phospho-cofilin (Ser3) and total cofilin; record the phospho/total ratio.
- Quantify F-actin/G-actin balance and focal-adhesion/cytoskeletal organization using orthogonal imaging or biochemical assays.
- Include cell identity markers and assess epithelial, endothelial and immune compartments separately.

### Interpretation

A change in RNA score is not target engagement. A credible pathway readout requires protein-level localization and a coherent change in phospho-cofilin/actin biology after perturbation.

## Work package 3 — Causal perturbation in patient-derived stromal models

### Experimental design

- Use multiple independent patient-derived endometrioma stromal cultures; donor is the biological replicate.
- Include non-lesional ovarian stromal cells where feasible, plus eutopic endometrial stromal cells as a distinct comparator.
- Perturb TCF21 and LIMK2 independently using at least two orthogonal approaches (for example CRISPRi and RNA interference), with non-targeting controls.
- Include rescue experiments with perturbation-resistant wild-type LIMK2 and a kinase-inactive control to test whether kinase function is required.
- Measure cell viability/proliferation, migration, matrix invasion and 3D spheroid/organoid-associated phenotypes. Normalize motility/invasion to viable cell number to avoid mistaking cytotoxicity for anti-invasive activity.
- Measure phospho-cofilin, total cofilin and F/G-actin alongside phenotypes.

### Controls

- Non-targeting guide/siRNA and vehicle controls.
- Positive assay controls appropriate to each endpoint.
- Independent guide/siRNA sequences and blinded image quantification.
- Batch-balanced donor processing and pre-specified exclusion rules.

### Go/no-go

Advance only if independent perturbations reproduce the phenotype, pathway readouts move in the predicted direction, and rescue restores the phenotype. If only TCF21 perturbation works but LIMK2 perturbation/rescue does not, the proposed LIMK2 dependency is not established.

## Work package 4 — Ovarian and reproductive safety gate

This gate is mandatory before any compound is called a fertility-conscious lead.

- Test normal ovarian somatic-cell models, including granulosa cells, alongside lesion-derived cells.
- Assess viability, proliferation, steroidogenic function and stress responses over concentration and exposure-time ranges.
- Where justified and ethically approved, assess oocyte maturation and early embryo development in validated specialist models; do not infer safety from granulosa-cell viability alone.
- Evaluate uterine/endometrial stromal function because TCF21 biology is relevant to uterine development and endometrial function.
- Include reversibility/washout studies and compare lesion-effective exposures with ovarian/uterine no-effect exposures.

**Stop rule:** any reproducible impairment of oocyte maturation, embryo development, granulosa function or endometrial stromal function blocks advancement until a credible tissue-selective strategy and adequate safety margin are demonstrated.

## Work package 5 — Compound qualification

No current LIMK probe is a therapeutic lead.

For each future compound, require:

1. Biochemical potency against LIMK1 and LIMK2 measured side-by-side.
2. Kinome/off-target selectivity and counterscreens for known non-kinase effects.
3. Cellular target engagement and phospho-cofilin response at non-cytotoxic concentrations.
4. Concentration-response and time-course in lesion-derived stromal cells.
5. Exposure and pharmacokinetics sufficient to relate in vivo dosing to cellular potency.
6. Reproductive and ovarian safety testing as described above.

LIMKi3/BMS-5 remains a mechanistic probe only: it inhibits both LIMK isoforms and published reproductive studies raise concern. TH-257 and LIJTF500025 are reference probes without direct endometriosis efficacy or established reproductive safety. MDI-114215 is LIMK1-selective rather than a direct LIMK2 test. LX7101 and FRAX486 have co-target activity that confounds LIMK attribution.

## Parallel interpretation: Core4

TNXB, SULF1, PHLDB2 and FN1 should be treated as an exploratory stromal remodelling signature, not four validated drug targets. Its strongest published validation is lesion-versus-eutopic endometrium; the non-lesional pelvic/ovarian comparison within participants with endometriosis was not significant. Prioritize spatial/protein localization and functional matrix assays before considering any component for target nomination.

## Decision outcomes

- **Advance biological validation:** donor-replicated, ovarian-relevant pathway signal plus protein/pathway confirmation.
- **Advance target validation:** orthogonal perturbation and rescue support causal dependency.
- **Advance compound qualification:** selective target engagement, exposure and a reproductive-safety margin.
- **Stop or re-scope:** signal is not ovarian-specific, effects are cytotoxic/non-specific, rescue fails, or ovarian/reproductive safety is compromised.

## Key sources

- TCF21/LIMK2 endometriosis and uterine-development study (2026): https://www.nature.com/articles/s41467-026-69551-5
- Open-access full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13076621/
- Core4 secondary single-cell analysis (2026): https://doi.org/10.3389/fgene.2026.1887968
- GSE213216 sample and dataset metadata: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216

All findings remain preclinical. This plan does not establish clinical benefit or justify patient use of research compounds.
