# Target nomination and progression gates

## Purpose

This document defines the evidence required before a biological hypothesis in EndoDrugDiscovery can become a therapeutic target or compound programme. It is designed to prevent expression-only associations, lesion-versus-eutopic signatures, and attractive preclinical probes from being mistaken for validated disease-modifying opportunities.

The initial disease context is **ovarian endometrioma**, compared separately with unaffected ovary. Peritoneal and deep lesions, eutopic endometrium, and unaffected peritoneum are distinct contexts and must not be pooled as interchangeable controls.

## Evidence gates

| Gate | Required evidence | Minimum acceptable record | Failure disposition |
|---|---|---|---|
| G0 — Claim provenance | Traceable source and precise claim | DOI/PMID/GEO accession, model, tissue, species, intervention, endpoint | Exclude untraceable claim |
| G1 — Disease and tissue relevance | Evidence in the intended lesion and comparator context | Endometrioma vs unaffected ovary; donor/sample counts and tissue provenance | Retain as general endometriosis hypothesis only |
| G2 — Cell-state localization | Relevant cell population identified | Marker-reviewed cell annotation; patient-level prevalence and expression summaries | Do not infer cell-specific target |
| G3 — Human replication | Independent human evidence | Independent cohort or dataset with direction and uncertainty reported | Remain exploratory |
| G4 — Causal dependency | Perturbation changes a disease-relevant phenotype | Genetic perturbation plus rescue or orthogonal pharmacology; relevant stromal/epithelial/immune model | Association/signature only |
| G5 — Mechanistic direction | Direction and pathway activity established | Protein/activity or functional readout where RNA is an inadequate proxy | No inhibitor/agonist direction assigned |
| G6 — Modality and selectivity | Intervention engages the intended target | Biochemical/cellular target engagement, selectivity against close paralogues and off-target panel | Probe only; no lead nomination |
| G7 — Normal-tissue safety | Therapeutic window in relevant normal tissues | Normal ovarian somatic-cell and reproductive-function assessment appropriate to modality | Hold or stop if safety margin is absent |
| G8 — Translational readiness | Exposure, delivery, durability and patient-relevant endpoint are plausible | PK/PD and delivery rationale; lesion and normal-tissue exposure; reproducible efficacy | No development-candidate claim |

## Progression states

- **HYPOTHESIS:** plausible mechanism or literature signal; one or more early gates remain untested.
- **COMPUTATIONALLY_SUPPORTED:** reproducible donor-level signal in the intended tissue context, with QC, provenance, uncertainty and independent replication addressed. This state does not establish causality.
- **PRECLINICALLY_SUPPORTED:** causal perturbation and orthogonal target-engagement evidence in relevant models, with a credible normal-tissue safety assessment.
- **LEAD-ELIGIBLE:** selective modality, exposure and safety window support further translational development. This is not equivalent to clinical efficacy.
- **HOLD / STOP:** a defined safety, selectivity, reproducibility or tissue-specificity failure blocks progression.

Do not collapse these states into a single numeric score. A high score on expression or literature volume must never compensate for a failed reproductive-safety or target-engagement gate.

## Analysis rules for this project

1. The biological replicate is the patient/donor, not the cell, library, or sequencing lane. Aggregate cells to donor-level pseudobulk within reviewed cell types before inferential testing.
2. Preserve patient mapping, tissue class, lesion site, laterality, raw-count provenance, batch, and missingness. Do not silently merge paired samples or treat multiple samples from one patient as independent donors.
3. Keep ovarian endometrioma, unaffected ovary, eutopic endometrium, peritoneal lesions, deep lesions, and unaffected peritoneum separate in primary analyses.
4. Report effect size, uncertainty interval, adjusted p-value, number of donors, and number of contributing libraries. Show donor-level distributions; do not use cell count as the inferential sample size.
5. Expression is not activity. Examples: YAP1 requires localisation/TEAD activity context; LIMK2 requires kinase/cofilin phosphorylation readouts; GPX4/SLC7A11 expression does not measure ferroptosis sensitivity; NCOA4/FTH1 expression does not measure ferritinophagy flux.
6. A pathway signature is not a drug target. Core4 (TNXB, SULF1, PHLDB2, FN1) may describe a stromal remodelling state; it does not establish that inhibiting any component will treat disease.
7. Pharmacological evidence must be checked against genetic perturbation and selectivity. A dual LIMK1/2 probe cannot establish LIMK2-specific causality.
8. Any mechanism that could impair ovarian reserve, follicular development, oocyte maturation, fertilisation, implantation, or embryonic development receives an explicit reproductive-safety hold until a credible therapeutic window is demonstrated.
9. Cell-line, animal, and computational findings must be labelled by model. None alone establishes human efficacy or a cure.
10. No compound is recommended for self-treatment. Candidate compounds in this repository are research hypotheses or probes unless explicitly supported by later translational evidence.

## Current application to leading hypotheses

| Hypothesis | Current state | Main unresolved gates |
|---|---|---|
| TCF21–LIMK2–cofilin | HYPOTHESIS / preclinical mechanism | Endometrioma-specific human dependency, LIMK2-specific engagement, normal uterine/ovarian and reproductive safety |
| Core4 stromal module | Exploratory signature | Independent ovarian comparator replication, causal component testing; not a target by itself |
| USP33–LATS1–YAP/TEAD | HYPOTHESIS | Independent human replication, cell-specific causality, pathway activity and modality safety |
| SLC1A5–glutamine/ROS–ferroptosis | HYPOTHESIS | Context/direction resolution, normal ovarian-cell safety, target engagement |
| GPX4/SLC7A11 redox defence | HYPOTHESIS | Functional ferroptosis window that spares normal ovarian tissue |
| CSF1R macrophage signalling | HYPOTHESIS | Cell-specific benefit and systemic immune-safety margin |

## Required reporting template for each target

Every target dossier should record:

- Intended disease context and comparator tissue
- Human datasets, accessions, sample counts and donor counts
- Cell type and annotation confidence
- Donor-level effect size, uncertainty and multiple-testing method
- Independent replication status
- Causal perturbation and rescue evidence
- Target-engagement and selectivity evidence
- Normal ovarian and reproductive-safety evidence
- Model limitations and conflicting findings
- Current progression state, failed gates and next decisive experiment

The project should advance a target only when the next experiment can discriminate between a disease dependency and a correlated tissue-remodelling marker.
