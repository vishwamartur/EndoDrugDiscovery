# EndoDrugDiscovery research product blueprint

## Product objective

Build a reproducible, evidence-auditable research workbench for non-hormonal endometriosis drug discovery, initially focused on ovarian endometrioma. The product is for research teams, not patients or clinical decision-making.

## Core user workflow

1. **Dataset intake** — register GEO accession, sample, donor, tissue site, assay, raw/processed status, source URL, licence/terms and checksum.
2. **Quality and provenance** — validate donor mapping, count layer, annotation review, sample exclusions, missingness and batch structure. Preserve immutable source metadata.
3. **Disease biology** — analyse cell-type-specific expression, donor-level pseudobulk, pathway programs and lesion-versus-ovary contrasts. Separate endometrioma, other ectopic lesions, eutopic endometrium and unaffected ovary.
4. **Target evidence** — store one evidence record per claim, not one opaque score per gene. Record model, species, perturbation, comparator, sample size, endpoint, effect direction, limitations and primary source.
5. **Compound evidence** — connect compounds to targets with biochemical potency, isoform selectivity, cellular target engagement, disease-model efficacy, exposure, off-targets and reproductive safety.
6. **Prioritisation** — produce a transparent research-priority queue with hard safety/evidence gates and visible uncertainty. A high expression score or docking score cannot override missing target engagement or reproductive safety.
7. **Validation planning** — generate the next discriminating experiment and its controls for each hypothesis.

## Minimum data model

### Dataset and sample
- dataset_id, sample_id, donor_id, tissue_site, disease_status, assay, species
- raw_or_processed, matrix_type, normalization, annotation_version
- source_url, source_date, checksum, license_or_terms
- inclusion_status, exclusion_reason, reviewer_status

### Target evidence record
- target_id, claim_id, mechanism, cell_type, tissue_site
- evidence_level, model, species, n_biological_replicates
- perturbation, comparator, endpoint, effect_direction
- primary_source, limitations, replication_status
- ovarian_specificity, normal_ovary_expression, reproductive_safety_status

### Compound evidence record
- compound_id, target_id, assay_type, potency_value, potency_units
- isoform_selectivity, target_engagement, off_target_profile
- disease_model, in_vivo_exposure, reproductive_toxicity
- human_efficacy_status, source, disposition

## Evidence levels

- **E1 — Clinical:** human clinical efficacy/safety data in the intended disease.
- **E2 — Human cohort:** independent human tissue cohorts with donor-level replication.
- **E3 — Human experimental:** perturbation in patient-derived cells or organoids.
- **E4 — Animal:** intervention in a relevant disease model.
- **E5 — Computational:** expression association, pathway inference, network analysis or docking.

Evidence levels are descriptive, not additive points. Multiple weak computational signals do not become clinical evidence. For each claim, retain the exact experimental context and limitations.

## Non-negotiable analysis rules

- Donor/patient is the biological replicate; cells and libraries are not independent donors.
- Do not pool endometrioma with peritoneal lesions or eutopic endometrium.
- Report patient-level estimates and uncertainty; flag underpowered comparisons.
- Preserve raw integer counts and distinguish them from normalized values or FPKM.
- Distinguish target expression from protein activity, target dependency and drug response.
- Treat normal ovarian cell populations as a safety context, not proof of reproductive safety.
- No compound advances to a therapeutic-lead label without selectivity, target engagement, exposure and reproductive-safety evidence.
- Do not infer a cure, clinical benefit or suitability for self-treatment from preclinical data.

## First research modules

1. **Stromal remodelling:** TCF21–LIMK2–cofilin, Core4 (TNXB/SULF1/PHLDB2/FN1), ECM and adhesion.
2. **Cell survival/redox:** USP33–LATS1–YAP/TAZ, GPX4/SLC7A11/NCOA4/FTH1 and SLC1A5-associated ferroptosis response.
3. **Hypoxia/metabolism:** HIF1A, SLC2A1 and glycolytic response.
4. **Immune/angiogenesis:** CSF1R macrophage context, EPHA2/EPHA4 and vascular signalling.

These are hypotheses for comparative testing, not a validated target list.

## Release gates

- **Research prototype:** dataset provenance, reproducible QC, donor-aware summaries and evidence ledger.
- **Target-validation prototype:** replicated donor-level signal plus cell-type localization and orthogonal protein/functional evidence.
- **Compound-screening prototype:** target engagement, selectivity, dose-response, off-target assessment and ovarian-cell safety panel.
- **External research release:** versioned data sources, methods, limitations, reproducible outputs and no unsupported clinical claims.
