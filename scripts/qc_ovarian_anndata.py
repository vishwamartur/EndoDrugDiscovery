#!/usr/bin/env python3
"""Run transparent per-sample cell QC on the ovarian AnnData object.

The script filters only cells using explicit gene-count and mitochondrial
thresholds. It preserves raw UMI counts and records per-sample retention.
It does not perform doublet removal, integration, clustering, or annotation.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import scanpy as sc
import anndata as ad

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=Path("data/GSE213216_ovarian_annotated.h5ad"))
    p.add_argument("--output",type=Path,default=Path("data/GSE213216_ovarian_qc.h5ad"))
    p.add_argument("--summary",type=Path,default=Path("data/GSE213216_ovarian_qc_summary.csv"))
    p.add_argument("--min-genes",type=int,default=200)
    p.add_argument("--max-genes",type=int,default=6000)
    p.add_argument("--max-pct-mito",type=float,default=20.0)
    args=p.parse_args()
    if not 0 <= args.max_pct_mito <= 100: raise SystemExit("--max-pct-mito must be 0..100")
    source=ad.read_h5ad(args.input)
    if "counts" not in source.layers: raise SystemExit("Missing raw UMI counts layer: layers['counts']")
    if not {"geo_id","patient_id","major_class"}.issubset(source.obs.columns):
        raise SystemExit("Input is missing required GEO/patient/tissue metadata")
    source.X=source.layers["counts"].copy()
    source.var["mt"]=source.var_names.astype(str).str.upper().str.startswith("MT-")
    if not source.var["mt"].any():
        raise SystemExit("No MT- gene symbols detected; verify gene-symbol annotation before mitochondrial QC")
    filtered=[]
    rows=[]
    for gsm in sorted(source.obs.geo_id.astype(str).unique()):
        sample=source[source.obs.geo_id.astype(str)==gsm].copy()
        sc.pp.calculate_qc_metrics(sample,qc_vars=["mt"],percent_top=None,log1p=False,inplace=True)
        before=sample.n_obs
        median_genes_before=float(sample.obs.n_genes_by_counts.median()) if before else None
        median_pct_mito_before=float(sample.obs.pct_counts_mt.median()) if before else None
        keep=(sample.obs.n_genes_by_counts>=args.min_genes)&(sample.obs.n_genes_by_counts<=args.max_genes)&(sample.obs.pct_counts_mt<=args.max_pct_mito)
        sample=sample[keep].copy()
        rows.append({
            "geo_id":gsm,
            "patient_id":str(source.obs.loc[source.obs.geo_id.astype(str)==gsm,"patient_id"].iloc[0]),
            "major_class":str(source.obs.loc[source.obs.geo_id.astype(str)==gsm,"major_class"].iloc[0]),
            "cells_before":int(before),
            "cells_after":int(sample.n_obs),
            "retained_pct":round(100*sample.n_obs/before,2) if before else 0,
            "median_genes_before":median_genes_before,
            "median_pct_mito_before":median_pct_mito_before,
            "median_genes_after":float(sample.obs.n_genes_by_counts.median()) if sample.n_obs else None,
            "min_genes":args.min_genes,
            "max_genes":args.max_genes,
            "max_pct_mito":args.max_pct_mito,
            "status":"pass" if sample.n_obs>=200 else "review_low_cell_yield",
        })
        if sample.n_obs: filtered.append(sample)
        print(f"{gsm}: {before:,} -> {sample.n_obs:,} cells",flush=True)
    if not filtered: raise SystemExit("No cells passed QC")
    result=ad.concat(filtered,join="outer",merge="same",index_unique=None)
    result.X=result.layers["counts"].copy()
    result.uns["qc_policy"]={"min_genes":args.min_genes,"max_genes":args.max_genes,"max_pct_mito":args.max_pct_mito,"doublets_removed":False}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.summary.parent.mkdir(parents=True,exist_ok=True)
    result.write_h5ad(args.output,compression="gzip")
    pd.DataFrame(rows).to_csv(args.summary,index=False)
    print(f"QC object: {args.output}; cells retained: {result.n_obs:,}; samples: {result.obs.geo_id.nunique()}")

if __name__=="__main__": main()
