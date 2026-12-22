# Per-sample ovarian single-cell QC

After downloading and assembling the sample matrices, run:

```bash
python scripts/qc_ovarian_anndata.py
```

Defaults: 200–6,000 detected genes per cell and no more than 20% mitochondrial counts. Thresholds are explicit command-line arguments and are written into the output object's metadata. The script processes each GEO library separately, preserves the raw count layer, and writes a per-sample retention summary.

Outputs:
- `data/GSE213216_ovarian_qc.h5ad`
- `data/GSE213216_ovarian_qc_summary.csv`

This is a transparent secondary QC pass, not raw-droplet filtering. It does not remove predicted doublets, normalize, integrate, cluster or assign cell types. Samples with fewer than 200 retained cells are flagged for review, not silently deleted. For GSM6574509, expect low stromal cell yield based on the independent published reanalysis; assess other cell populations separately.

Before annotation, inspect gene-symbol and mitochondrial annotation, sample retention, cell-cycle/dissociation stress and donor representation. Do not run pseudobulk while cell types remain unannotated.
