# Ovarian endometrioma multi-omics evidence review (Qi et al., 2025)

## Study and dataset

Qi et al., *Nature Communications* 16, 11539 (published 22 November 2025; version of record 29 December 2025), profiled ovarian endometriomas and unaffected ovarian cortex using single-cell RNA sequencing, GeoMx Digital Spatial Profiler whole-transcriptome assays (DSP-WTA), and MALDI mass-spectrometry imaging.

Primary article: https://doi.org/10.1038/s41467-025-66706-8
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12749035/
Raw-data accessions reported by the authors:
- scRNA-seq: HRA009006 (Genome Sequence Archive / NGDC)
- DSP-WTA: HRA010960 (Genome Sequence Archive / NGDC)
- MALDI-MSI: https://metaspace2020.org/project/yu-2025
Analysis code: https://github.com/ycli1995/scRNAseq20250408
Zenodo: https://doi.org/10.5281/zenodo.17421060

The single-cell atlas retained 41,434 high-quality cells from three endometrioma samples and three unaffected ovarian-cortex samples. The study also reports six DSP-WTA samples. This is a small, single-centre discovery cohort; the number of samples is not a substitute for independent patient-level replication. Verify the repository's sample-to-patient mapping and data-access terms before downloading or integrating the raw data.

## Findings that matter to EndoDrugDiscovery

- Cell populations included mesenchymal, perivascular, epithelial, endothelial, myeloid and T/NK compartments.
- Epithelial-domain adhesion markers included CLDN3, CLDN4, CLDN7 and VCAN; CLDN7 and VCAN were highlighted by integration with the single-cell epithelial analysis.
- XBP1 was also highlighted as an epithelial marker in the study's integrated findings.
- THBS1 was highlighted in perivascular cells.
- Spatial metabolomics described altered cytochrome-P450, lipoprotein-particle and cholesterol-metabolism signals in mesenchymal regions.
- The study supports cell-compartment-specific hypotheses rather than a single universal endometrioma target.

## Interpretation and limits

This study is directly relevant to ovarian endometrioma, unlike studies pooling multiple lesion sites. It provides an additional ovarian-focused dataset and spatial context for epithelial adhesion, extracellular-matrix interaction, perivascular biology and mesenchymal metabolism.

It does **not** establish:
- a causal dependency on CLDN7, VCAN, XBP1 or THBS1;
- that inhibiting any of these genes reduces lesions;
- a validated drug, target-engagement mechanism or patient-selection biomarker;
- efficacy or safety in humans, or preservation of ovarian reserve/fertility.

The scRNA-seq cohort is only three endometrioma and three control samples. Differential expression and cell-composition results must be evaluated at patient/sample level, not by treating thousands of cells as independent biological replicates. Spatial regions/AOIs are nested within patients and must not be counted as independent patients. The authors' own filtering included gene-count, UMI, mitochondrial and doublet filters; our reanalysis must record which filters can be reproduced from deposited data.

## Consequence for the project

1. Add HRA009006 and HRA010960 to the external-data acquisition queue, after verifying public access, metadata and sample-level files.
2. Keep this cohort separate from GSE213216 in the evidence ledger and analysis design.
3. Prioritize epithelial CLDN7/VCAN and mesenchymal ECM/adhesion modules as *descriptive replication hypotheses*, not nominated drug targets.
4. Assess XBP1 and THBS1 only within their reported cell compartments.
5. Compare spatial metabolite claims against transcriptomic proxies cautiously; gene expression cannot establish enzyme activity or metabolite flux.
6. Require donor-level effect sizes, uncertainty, multiplicity control and independent validation before target nomination.

No compound is nominated from this paper. This review does not change the project's safety gates or the hold on LIMK inhibitors as therapeutic candidates.
