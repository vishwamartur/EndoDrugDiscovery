# GitHub-hosted ovarian data retrieval

A manually triggered GitHub Actions workflow can run the selective GEO downloader and, optionally, construct and QC the sparse AnnData object. It keeps downloaded archives and matrices out of Git history.

## Run it

1. Open the repository's **Actions** tab.
2. Select **Retrieve and QC ovarian GEO data**.
3. Choose **Run workflow** on the `main` branch.
4. Leave `run_qc` enabled to build the AnnData objects and run per-sample QC.
5. When complete, open the workflow run's **Artifacts** section and download `gse213216-ovarian-retrieval-<run-id>`.

The workflow has a six-hour job limit. It downloads only processed ovarian Endometrioma/Ovary sample archives exposed by GEO, writes a sample-level audit with archive byte counts and SHA-256 checksums, then (when enabled) creates:
- `GSE213216_ovarian_annotated.h5ad`: sparse combined raw-count object; cell types remain unannotated.
- `GSE213216_ovarian_qc.h5ad`: per-sample QC-filtered raw-count object.
- `GSE213216_ovarian_qc_summary.csv`: per-sample retention and QC thresholds.
- `sample_download_audit.csv`: metadata availability, download status and checksums.

Artifacts are retained for seven days and are not committed to the repository. GitHub-hosted runner storage, network availability, GEO rate limits, and artifact size limits may still prevent completion. A failed download must be treated as a failed acquisition, not as evidence that a sample has no data. Inspect the audit and job logs.

## After retrieval

Do not treat the automated QC object as analysis-ready for target claims. Review sample metadata, verify the count layer, examine per-sample QC and doublets, and manually review ovarian cell identities using [the marker panel](../metadata/ovarian_cell_marker_panel.csv) and [annotation guidance](ovarian_cell_annotation.md). Only reviewed stromal/fibroblast cells should enter the existing donor-level signature scoring and comparison scripts. Keep patient as the biological replicate.

The workflow does not assign cell types, normalize/integrate data, perform differential expression, dock compounds, or validate drug targets. A successful run establishes data retrieval and QC execution only.
