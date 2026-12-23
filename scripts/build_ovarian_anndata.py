#!/usr/bin/env python3
"""Build a sparse AnnData object from selectively downloaded ovarian 10x matrices.

Raw integer UMI counts are retained in layers['counts']; no normalization,
integration, or cell-type labels are invented. Cell annotations are intentionally
left blank for expert review before pseudobulk.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from scipy import sparse


def make_h5ad_compatible(adata):
    """Normalize pandas extension strings before writing with AnnData 0.10/0.11.

    AnnData versions before 0.12 reject pandas nullable StringArray columns and
    indexes unless an experimental setting is enabled. Convert only string
    extension dtypes to ordinary Python-object strings; preserve missing values.
    """
    adata.obs.index = pd.Index(adata.obs.index.astype(str).tolist(), dtype=object)
    adata.var.index = pd.Index(adata.var.index.astype(str).tolist(), dtype=object)
    for frame in (adata.obs, adata.var):
        for column in frame.columns:
            dtype = frame[column].dtype
            # Concatenating per-sample AnnData objects can produce categoricals
            # whose category index itself uses pandas StringDtype. AnnData's
            # HDF5 writer rejects that extension-backed category representation.
            if isinstance(dtype, (pd.StringDtype, pd.CategoricalDtype)):
                frame[column] = frame[column].astype(object)
    return adata


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--audit", type=Path, default=Path("data/GSE213216_ovarian/sample_download_audit.csv"))
    p.add_argument("--manifest", type=Path, default=Path("metadata/GSE213216_sample_manifest.csv"))
    p.add_argument("--output", type=Path, default=Path("data/GSE213216_ovarian_annotated.h5ad"))
    args = p.parse_args()
    try:
        import anndata as ad
        import scanpy as sc
    except ImportError as exc:
        raise SystemExit("Install with: pip install -r requirements-analysis.txt") from exc

    audit = pd.read_csv(args.audit, dtype=str).fillna("")
    manifest = pd.read_csv(args.manifest, dtype=str)
    meta = manifest.set_index("geo_id")
    ready = audit[audit.status.eq("matrix_ready")]
    if ready.empty:
        raise SystemExit("No matrix_ready rows in audit; run the downloader first")

    objects = []
    for _, row in ready.iterrows():
        gsm = row.geo_id
        if gsm not in meta.index:
            raise SystemExit(f"{gsm} missing from manifest")
        paths = [Path(x) for x in row.matrix_files.split(";") if x]
        h5 = next((x for x in paths if x.suffix == ".h5"), None)
        if h5:
            obj = sc.read_10x_h5(h5, gex_only=True)
        else:
            mtx = next((x.parent for x in paths if x.name == "matrix.mtx.gz"), None)
            if mtx is None:
                raise SystemExit(f"No H5 or Matrix Market path for {gsm}")
            obj = sc.read_10x_mtx(mtx, var_names="gene_symbols", make_unique=True)

        # Keep a stable, unique feature index for cross-sample concatenation.
        obj.var_names = obj.var_names.astype(str)
        obj.var_names_make_unique(join="-")
        if sparse.issparse(obj.X):
            obj.X = obj.X.tocsr()
            values = obj.X.data
            if values.size and ((values < 0).any() or not (values == values.round()).all()):
                raise SystemExit(f"{gsm}: input matrix is not raw non-negative integer counts")
        else:
            import numpy as np
            if (obj.X < 0).any() or not np.allclose(obj.X, np.round(obj.X)):
                raise SystemExit(f"{gsm}: input matrix is not raw non-negative integer counts")
            obj.X = sparse.csr_matrix(obj.X)

        obj.layers["counts"] = obj.X.copy()
        sample = meta.loc[gsm]
        obj.obs["geo_id"] = str(gsm)
        obj.obs["sample_id"] = str(sample.sample_id)
        obj.obs["patient_id"] = str(sample.patient_id)
        obj.obs["major_class"] = str(sample.major_class)
        obj.obs["cell_type"] = "Unannotated"
        obj.obs_names = [f"{gsm}_{barcode}" for barcode in obj.obs_names.astype(str)]
        objects.append(obj)
        print(f"{gsm}: {obj.n_obs:,} cells × {obj.n_vars:,} genes", flush=True)

    combined = ad.concat(objects, join="outer", merge="same", index_unique=None)
    combined.X = combined.layers["counts"].copy()
    combined.uns["project_note"] = (
        "Raw filtered 10x UMI counts; no normalization, integration or cell-type "
        "annotation has been performed. Duplicate gene symbols are disambiguated "
        "with suffixes in var_names; source feature identifiers remain in var."
    )
    make_h5ad_compatible(combined)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    combined.write_h5ad(args.output, compression="gzip")
    print(
        f"Wrote {args.output} — {combined.n_obs:,} cells, {combined.n_vars:,} genes, "
        f"{combined.obs.geo_id.nunique()} samples"
    )


if __name__ == "__main__":
    main()
