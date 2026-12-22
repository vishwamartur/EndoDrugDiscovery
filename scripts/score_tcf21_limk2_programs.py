#!/usr/bin/env python3
"""Score exploratory TCF21/LIMK2 stromal transcriptional programmes.

Scores are expression summaries, not measurements of kinase activity,
cofilin phosphorylation, target dependency, or drug response.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import scanpy as sc
import pandas as pd

SIGNATURES = {
    "fib_TCF21_state": ["TCF21", "NEXN", "IFI44L", "WNT2B", "SPRR2F"],
    "TCF21_LIMK2_axis": ["TCF21", "LIMK2", "CFL1", "LIMK1", "SSH1", "SSH2"],
    "actin_adhesion_context": ["LIMK2", "CFL1", "LIMK1", "SSH1", "SSH2", "ACTB", "ACTG1", "VCL", "PXN", "ITGA5", "FN1"],
    "Core4_stromal_remodelling": ["TNXB", "SULF1", "PHLDB2", "FN1"],
}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=Path("data/GSE213216_ovarian_qc_annotated.h5ad"))
    p.add_argument("--output",type=Path,default=Path("results/stromal_program_patient_scores.csv"))
    p.add_argument("--min-cells",type=int,default=20)
    p.add_argument("--min-genes-per-signature",type=int,default=3)
    args=p.parse_args()
    if args.min_cells < 1: raise SystemExit("--min-cells must be positive")
    adata=sc.read_h5ad(args.input)
    required={"patient_id","geo_id","major_class","cell_type"}
    missing=required-set(adata.obs.columns)
    if missing: raise SystemExit(f"Missing obs columns: {sorted(missing)}")
    if "counts" not in adata.layers: raise SystemExit("Missing raw UMI counts in layers['counts']")
    labels=adata.obs.cell_type.astype(str).str.strip().str.lower()
    if labels.isin({"unannotated","unknown","uncertain","nan",""}).all():
        raise SystemExit("No reviewed cell types found. Annotate ovarian cells before scoring.")
    adata.X=adata.layers["counts"].copy()
    adata.var_names=adata.var_names.astype(str)
    adata.var_names_make_unique()
    sc.pp.normalize_total(adata,target_sum=1e4)
    sc.pp.log1p(adata)
    score_names=[]
    for name,genes in SIGNATURES.items():
        present=[g for g in genes if g in adata.var_names]
        if len(present)<args.min_genes_per_signature:
            print(f"SKIP {name}: only {len(present)} genes detected ({present})")
            continue
        sc.tl.score_genes(adata,gene_list=present,score_name=f"score_{name}",use_raw=False)
        score_names.append(f"score_{name}")
        print(f"{name}: {len(present)}/{len(genes)} genes scored: {', '.join(present)}")
    if not score_names: raise SystemExit("No signature met --min-genes-per-signature")
    obs=adata.obs[["patient_id","geo_id","major_class","cell_type"]+score_names].copy()
    obs["patient_id"]=obs.patient_id.astype(str)
    obs["geo_id"]=obs.geo_id.astype(str)
    obs["major_class"]=obs.major_class.astype(str)
    obs["cell_type"]=obs.cell_type.astype(str)
    keys=["patient_id","major_class","cell_type"]
    grouped=obs.groupby(keys,observed=True)
    summary=grouped[score_names].mean().reset_index()
    counts=grouped.size().rename("n_cells").reset_index()
    samples=grouped.geo_id.nunique().rename("n_libraries").reset_index()
    summary=summary.merge(counts,on=keys).merge(samples,on=keys)
    summary=summary[summary.n_cells>=args.min_cells].copy()
    summary["min_cells_threshold"]=args.min_cells
    summary["score_interpretation"]="Exploratory normalized RNA expression score; not pathway activity or target engagement"
    args.output.parent.mkdir(parents=True,exist_ok=True)
    summary.to_csv(args.output,index=False)
    print(f"Wrote {args.output}: {len(summary)} patient × tissue × cell-type rows")
    print("Repeated libraries are pooled within patient/tissue/cell type; patients remain the inference unit.")

if __name__=="__main__": main()
