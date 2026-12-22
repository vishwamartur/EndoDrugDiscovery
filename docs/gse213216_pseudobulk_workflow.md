# GSE213216: patient-level pseudobulk workflow

## Scope

This workflow is designed for the exploratory ovarian endometrioma-versus-unaffected-ovary comparison in the curated manifest. It keeps the 8 endometrioma libraries (7 patients) separate from the 4 ovary libraries (4 patients), then aggregates multiple libraries from the same patient within each cell type. The independent biological unit is the patient, not the cell or library.

## Data input requirements

Use an annotated AnnData `.h5ad` object derived from the original processed Seurat atlas. It must contain:
- raw integer UMI counts in `layers['counts']` (preferred), `raw.X`, or explicitly asserted `X`;
- a sample annotation column containing GEO GSM IDs (default `geo_id`);
- cell-type labels (default `cell_type`);
- full gene feature names.

The script joins cells to `metadata/GSE213216_sample_manifest.csv`; only `Endometrioma` and `Ovary` are included by default. The manifest's `Ovary` samples are the study's unaffected-ovary group. Do not substitute eutopic endometrium or peritoneal samples.

Processed atlas portal: https://lawrenson-lab.github.io/AtlasEndometriosis/  
GEO accession: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216

## Install and run

```bash
python -m pip install -r requirements-analysis.txt
python scripts/build_pseudobulk.py \
  --input data/GSE213216_annotated.h5ad \
  --manifest metadata/GSE213216_sample_manifest.csv \
  --sample-col geo_id --celltype-col cell_type \
  --counts-layer counts --min-cells 20

# Requires R and Bioconductor edgeR
Rscript scripts/run_edger_pseudobulk.R \
  data/analysis/pseudobulk/pseudobulk_counts.tsv \
  data/analysis/pseudobulk/pseudobulk_metadata.csv \
  data/analysis/pseudobulk/edger
```

If the source object uses different observation-column names, set `--sample-col` and `--celltype-col`. If it has no raw count layer, inspect its provenance; do not use normalized/log-transformed values as count input. Use `--use-raw` or `--x-is-raw-counts` only after confirming those slots contain raw integer UMI counts.

## Statistical safeguards

- Libraries from one patient are merged before inference; no cell-level pseudoreplication.
- Cell types are analysed separately.
- A cell type is tested only if at least 3 independent patients remain in each group.
- edgeR TMM normalization and quasi-likelihood testing are used on raw pseudobulk sums.
- Global BH correction is applied across tested genes and cell types.
- The cohort is small and exploratory. Report effect sizes and donor counts; nominal p-values are not target validation.
- RNA abundance does not prove protein activity, pathway flux, causal dependency, compound response, or ovarian safety.
- Cell composition and differential expression are distinct questions and should be reported separately.

## Outputs

- `pseudobulk_counts.tsv`: genes × patient/cell-type pseudobulk samples.
- `pseudobulk_metadata.csv`: one row per independent patient/cell-type group.
- `pseudobulk_cell_counts_qc.csv`: cell counts and inclusion decisions, including excluded groups.
- `edger/edger_pseudobulk_results.csv`: exploratory differential-expression results.

No biological result is claimed until a real annotated object has been processed successfully.
