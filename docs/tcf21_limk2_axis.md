# TCF21–LIMK2–cofilin axis: mechanistic evidence update

## Why this changes the research priority

A March 5, 2026 *Nature Communications* study reported that TCF21 promotes endometriosis-associated stromal-cell behaviour through transcriptional activation of LIMK2 and actin-cytoskeleton remodelling.

The study integrated epigenomic and transcriptomic analysis of patient-derived ectopic stromal cells, identified TCF21-bound genomic regions, and validated LIMK2/cofilin pathway effects. It reported increased invasion and adhesion associated with TCF21–LIMK2–cofilin signalling. In a surgically induced mouse model, depletion of Tcf21 in eutopic stromal cells alleviated endometriotic lesions. In a complementary model with increased TCF21 activity, the experimental LIM kinase inhibitor LIMKi 3 mitigated disease incidence.

Primary source:
- Wang et al., *Nature Communications* (2026), “TCF21 promotes epithelial-to-mesenchymal transition and cytoskeleton reorganization in uterine development and endometriosis.”
- https://www.nature.com/articles/s41467-026-69551-5
- https://pmc.ncbi.nlm.nih.gov/articles/PMC13076621/

## Interpretation

This is stronger target-mechanism evidence than a transcriptomic association alone: it includes transcriptional target mapping, cell perturbation and mouse-model intervention.

The most useful drug-discovery implication is that **LIMK2 may be a more tractable downstream intervention point than TCF21 itself**, because TCF21 is a transcription factor. LIMKi 3 is a research compound, not an approved endometriosis medicine and not a clinical candidate based on this study.

The study also reports uterine dysplasia and endometrial epithelial-to-mesenchymal changes following uterine-specific Tcf21 knockout during development. This is a major warning against assuming that sustained or systemic TCF21 suppression is safe. The biology is context- and timing-dependent.

## Relationship to the November 2026 fib-TCF21 paper

The November 2026 *Frontiers in Cell and Developmental Biology* study described a fib-TCF21-associated stromal state marked by TCF21, NEXN, IFI44L, WNT2B and SPRR2F. It reported reductions in proliferation, migration and spheroid growth after TCF21 silencing in lesion-derived cells, but did not directly establish regulated-cell-death execution or in-vivo lesion efficacy.

These studies are complementary but not interchangeable:
- March 2026: TCF21 transcriptional control of LIMK2/cofilin and cytoskeletal behaviour, including mouse-model intervention.
- November 2026: TCF21-associated stromal state and heterogeneous death/inflammation signatures.

Do not infer that LIMK2 mediates every phenotype in the fib-TCF21 state without direct perturbation evidence.

## Project validation plan

1. Extend the candidate panel with LIMK2, LIMK1, CFL1, SSH1 and SSH2 as pathway-context genes.
2. In GSE213216, quantify TCF21-state and actin-remodelling transcripts separately in ovarian endometrioma stromal cells and unaffected-ovary stromal cells.
3. Aggregate by patient and reviewed cell type. Do not treat cells or repeated libraries as independent patients.
4. Compare TCF21-high versus TCF21-low stromal states using donor-level summaries and uncertainty intervals.
5. Inspect the LIMK2/CFL1 pathway only as a transcript-level hypothesis. Standard scRNA-seq cannot determine LIMK2 kinase activity or cofilin phosphorylation.
6. Evaluate expression in normal ovarian stromal, granulosa and theca populations as an initial safety flag; this is not a toxicity assay.
7. If the pathway replicates, consider selective LIMK2 pharmacology, kinase selectivity, target engagement and reproductive safety as separate future workstreams.

## Current priority

- **High biological priority:** TCF21-associated stromal programme.
- **High downstream target hypothesis:** LIMK2.
- **Mechanistic readout:** cofilin/actin-cytoskeleton remodelling.
- **Not a validated therapy:** LIMKi 3.
- **Not established:** human efficacy, ovarian endometrioma-specific efficacy, fertility safety or long-term uterine safety.


## Drug-probe and reproductive-safety triage

LIMKi 3/BMS-5 is a dual LIMK1/2 research probe, not a treatment lead. Independent reproductive studies report impaired porcine oocyte maturation and disrupted mouse embryo cleavage/compaction after LIMK1/2 inhibition. LIMK2 biology also intersects with spermatogenesis and platelet function. These findings make reproductive safety an early gating criterion. See [LIMK inhibitor triage](limk_inhibitor_triage.md) and [the compound comparison CSV](../metadata/limk_inhibitor_triage.csv).

A future programme should validate LIMK2 dependency and target engagement before selecting an isoform-selective compound. Require p-cofilin, F/G-actin, kinase selectivity, granulosa/oocyte/embryo safety and systemic exposure data. Local delivery is only a hypothesis, not an established way to avoid reproductive toxicity.
