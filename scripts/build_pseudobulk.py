#!/usr/bin/env python3
"""Create patient-level pseudobulk counts from an annotated GSE213216 h5ad.

The input must retain raw UMI counts. Cells are aggregated by patient, tissue
class, and cell type; multiple libraries from one patient are combined so they
do not become artificial biological replicates.
"""
from __future__ import annotations
import argparse, re
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import sparse

def aggregate_pseudobulk(counts, obs: pd.DataFrame, genes, *, group_cols, min_cells=20):
    """Sum cell-level raw counts into donor-level pseudobulk columns."""
    if counts.shape[0] != len(obs) or counts.shape[1] != len(genes):
        raise ValueError("Counts dimensions do not match observation/gene metadata")
    if not set(group_cols).issubset(obs.columns):
        raise ValueError(f"Missing grouping columns: {sorted(set(group_cols)-set(obs.columns))}")
    if sparse.issparse(counts):
        matrix = counts.tocsr()
        if matrix.data.size and (np.any(matrix.data < 0) or not np.allclose(matrix.data, np.round(matrix.data))):
            raise ValueError("Input matrix must contain non-negative integer raw counts")
    else:
        matrix = np.asarray(counts)
        if np.any(matrix < 0) or not np.allclose(matrix, np.round(matrix)):
            raise ValueError("Input matrix must contain non-negative integer raw counts")
    work = obs.reset_index(drop=True).copy()
    if work[group_cols].isna().any().any():
        raise ValueError("Grouping metadata contains missing values; filter or repair annotations first")
    grouped = work.groupby(group_cols, observed=True, sort=True).indices
    matrices, metadata, qc = [], [], []
    for key, idx in grouped.items():
        key = key if isinstance(key, tuple) else (key,)
        idx = np.asarray(idx, dtype=int)
        values = {col: val for col, val in zip(group_cols, key)}
        pb_id = "PB_" + "_".join(re.sub(r"[^A-Za-z0-9.-]+", "-", str(v)).strip("-") for v in key)
        qc.append({"pseudobulk_id": pb_id, **values, "n_cells": int(len(idx)), "included": bool(len(idx) >= min_cells)})
        if len(idx) < min_cells:
            continue
        summed = np.asarray(matrix[idx].sum(axis=0)).ravel().astype(np.int64)
        matrices.append(summed)
        metadata.append({"pseudobulk_id": pb_id, **values, "n_cells": int(len(idx))})
    if not matrices:
        raise ValueError("No donor/cell-type groups passed min_cells; lower threshold only with justification")
    count_frame = pd.DataFrame(np.vstack(matrices).T, index=pd.Index(genes, name="gene"),
                               columns=[m["pseudobulk_id"] for m in metadata])
    return count_frame, pd.DataFrame(metadata), pd.DataFrame(qc)

def parse_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True, type=Path, help="Annotated .h5ad object")
    p.add_argument("--manifest", type=Path, default=Path("metadata/GSE213216_sample_manifest.csv"))
    p.add_argument("--outdir", type=Path, default=Path("data/analysis/pseudobulk"))
    p.add_argument("--sample-col", default="geo_id", help="obs column containing GEO GSM ID or manifest sample_id")
    p.add_argument("--manifest-key", choices=["geo_id", "sample_id"], default="geo_id")
    p.add_argument("--celltype-col", default="cell_type")
    p.add_argument("--counts-layer", default="counts", help="AnnData layer containing raw counts")
    p.add_argument("--use-raw", action="store_true", help="Use adata.raw.X as raw counts")
    p.add_argument("--x-is-raw-counts", action="store_true", help="Explicitly assert adata.X contains raw counts")
    p.add_argument("--min-cells", type=int, default=20)
    p.add_argument("--classes", nargs="+", default=["Endometrioma", "Ovary"])
    return p.parse_args()

def main():
    args = parse_args()
    try:
        import anndata as ad
    except ImportError as exc:
        raise SystemExit("Install dependencies with: pip install -r requirements-analysis.txt") from exc
    if sum([args.use_raw, args.x_is_raw_counts, args.counts_layer != "counts"]) > 1:
        raise SystemExit("Choose only one raw-count source: --counts-layer, --use-raw, or --x-is-raw-counts")
    adata = ad.read_h5ad(args.input)
    if args.use_raw:
        if adata.raw is None: raise SystemExit("AnnData raw slot is missing")
        matrix, genes = adata.raw.X, adata.raw.var_names.astype(str)
    elif args.x_is_raw_counts:
        matrix, genes = adata.X, adata.var_names.astype(str)
    else:
        if args.counts_layer not in adata.layers:
            raise SystemExit(f"Raw-count layer '{args.counts_layer}' missing. Do not use normalized X as counts.")
        matrix, genes = adata.layers[args.counts_layer], adata.var_names.astype(str)
    if args.sample_col not in adata.obs:
        raise SystemExit(f"obs column '{args.sample_col}' not found; available: {list(adata.obs.columns)}")
    if args.celltype_col not in adata.obs:
        raise SystemExit(f"obs column '{args.celltype_col}' not found; provide curated cell-type annotations")
    manifest = pd.read_csv(args.manifest, dtype=str)
    manifest = manifest[manifest.major_class.isin(args.classes)].copy()
    obs = adata.obs.copy().reset_index(drop=True)
    obs["_cell_idx"] = np.arange(len(obs), dtype=int)
    obs["_sample_key"] = obs[args.sample_col].astype(str)
    manifest[args.manifest_key] = manifest[args.manifest_key].astype(str)
    obs = obs.merge(manifest[[args.manifest_key, "patient_id", "sample_id", "major_class"]],
                    left_on="_sample_key", right_on=args.manifest_key, how="inner", validate="many_to_one")
    if obs.empty: raise SystemExit("No cells matched the curated manifest; check --sample-col and --manifest-key")
    obs = obs[obs[args.celltype_col].notna()].copy()
    obs["cell_type"] = obs[args.celltype_col].astype(str)
    obs = obs[obs.cell_type.str.strip().ne("") & obs.cell_type.ne("nan")].copy()
    unreviewed = obs.cell_type.str.strip().str.lower().isin({"unannotated", "unknown", "uncertain", "na", "none"})
    n_unreviewed = int(unreviewed.sum())
    obs = obs[~unreviewed].copy()
    if obs.empty:
        raise SystemExit("All matched cells are unannotated/uncertain. Complete and review ovarian cell-type annotation before pseudobulk.")
    print(f"Excluded unreviewed cells: {n_unreviewed:,}; retained reviewed cells: {len(obs):,}")
    matrix = matrix[obs["_cell_idx"].to_numpy(dtype=int)]
    counts, meta, qc = aggregate_pseudobulk(matrix, obs, genes,
        group_cols=["patient_id", "major_class", "cell_type"], min_cells=args.min_cells)
    args.outdir.mkdir(parents=True, exist_ok=True)
    counts.to_csv(args.outdir / "pseudobulk_counts.tsv", sep="\t")
    meta.to_csv(args.outdir / "pseudobulk_metadata.csv", index=False)
    qc.to_csv(args.outdir / "pseudobulk_cell_counts_qc.csv", index=False)
    print(f"Matched cells: {len(obs):,}")
    print(f"Pseudobulk samples retained: {len(meta)}")
    print(f"Patients represented: {meta.patient_id.nunique()}")
    print(f"Outputs: {args.outdir.resolve()}")

if __name__ == "__main__":
    main()
