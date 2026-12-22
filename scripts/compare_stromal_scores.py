#!/usr/bin/env python3
"""Compare patient-level stromal signature scores: endometrioma vs unaffected ovary.

Uses exact donor-label permutation tests, patient bootstrap confidence intervals,
and BH correction. This is exploratory inference for small, independent cohorts.
"""
from __future__ import annotations
import argparse
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd

GROUP_A = "Endometrioma"
GROUP_B = "Ovary"

def exact_permutation_test(a: np.ndarray, b: np.ndarray) -> tuple[float, float]:
    """Two-sided exact permutation p-value for difference in means."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    if not len(a) or not len(b):
        raise ValueError("Both groups must contain at least one patient")
    pooled = np.concatenate([a, b])
    n_a = len(a)
    observed = float(a.mean() - b.mean())
    extreme = 0
    total = 0
    for idx in combinations(range(len(pooled)), n_a):
        mask = np.zeros(len(pooled), dtype=bool)
        mask[list(idx)] = True
        diff = float(pooled[mask].mean() - pooled[~mask].mean())
        extreme += abs(diff) >= abs(observed) - 1e-12
        total += 1
    return observed, extreme / total

def bootstrap_ci(a: np.ndarray, b: np.ndarray, *, iterations=10000, seed=20261222):
    rng = np.random.default_rng(seed)
    draws_a = rng.choice(np.asarray(a, dtype=float), (iterations, len(a)), replace=True).mean(axis=1)
    draws_b = rng.choice(np.asarray(b, dtype=float), (iterations, len(b)), replace=True).mean(axis=1)
    delta = draws_a - draws_b
    return float(np.quantile(delta, .025)), float(np.quantile(delta, .975))

def bh_adjust(p_values):
    p = np.asarray(p_values, dtype=float)
    n = len(p)
    order = np.argsort(p)
    adjusted = np.empty(n, dtype=float)
    running = 1.0
    for rank_idx in range(n - 1, -1, -1):
        original_idx = order[rank_idx]
        rank = rank_idx + 1
        running = min(running, p[original_idx] * n / rank)
        adjusted[original_idx] = min(1.0, running)
    return adjusted

def compare_scores(frame: pd.DataFrame, *, min_donors=3, iterations=10000, seed=20261222):
    required = {"patient_id", "major_class", "cell_type", "n_cells", "n_libraries"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    score_cols = [c for c in frame.columns if c.startswith("score_")]
    if not score_cols:
        raise ValueError("No score_* columns found")
    data = frame[frame.major_class.isin([GROUP_A, GROUP_B])].copy()
    if data.empty:
        raise ValueError("No Endometrioma/Ovary rows found")
    if data.duplicated(["patient_id", "major_class", "cell_type"]).any():
        raise ValueError("Expected one aggregated row per patient × tissue × cell type")
    results = []
    for cell_type, sub in data.groupby("cell_type", sort=True):
        ids_a = set(sub.loc[sub.major_class.eq(GROUP_A), "patient_id"].astype(str))
        ids_b = set(sub.loc[sub.major_class.eq(GROUP_B), "patient_id"].astype(str))
        overlap = ids_a & ids_b
        if overlap:
            raise ValueError(f"Patients occur in both comparison groups for {cell_type}: {sorted(overlap)}")
        for score in score_cols:
            a = pd.to_numeric(sub.loc[sub.major_class.eq(GROUP_A), score], errors="coerce").dropna().to_numpy()
            b = pd.to_numeric(sub.loc[sub.major_class.eq(GROUP_B), score], errors="coerce").dropna().to_numpy()
            if len(a) < min_donors or len(b) < min_donors:
                continue
            delta, p = exact_permutation_test(a, b)
            lo, hi = bootstrap_ci(a, b, iterations=iterations, seed=seed)
            results.append({
                "cell_type": cell_type, "signature": score,
                "n_endometrioma_patients": len(a), "n_ovary_patients": len(b),
                "mean_endometrioma": float(a.mean()), "mean_ovary": float(b.mean()),
                "difference_endometrioma_minus_ovary": delta,
                "bootstrap_95ci_low": lo, "bootstrap_95ci_high": hi,
                "exact_permutation_p": p,
                "endometrioma_median": float(np.median(a)), "ovary_median": float(np.median(b)),
                "endometrioma_total_cells": int(sub.loc[sub.major_class.eq(GROUP_A), "n_cells"].sum()),
                "ovary_total_cells": int(sub.loc[sub.major_class.eq(GROUP_B), "n_cells"].sum()),
            })
    out = pd.DataFrame(results)
    if out.empty:
        raise ValueError(f"No cell-type/signature comparison met min_donors={min_donors} in both groups")
    out["BH_q_value"] = bh_adjust(out.exact_permutation_p.to_numpy())
    out["interpretation"] = "Exploratory donor-level association; not causal target validation or drug response"
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, default=Path("results/stromal_program_patient_scores.csv"))
    p.add_argument("--output", type=Path, default=Path("results/endometrioma_vs_ovary_stromal_scores.csv"))
    p.add_argument("--min-donors", type=int, default=3)
    p.add_argument("--bootstrap-iterations", type=int, default=10000)
    p.add_argument("--seed", type=int, default=20261222)
    args = p.parse_args()
    if args.min_donors < 2 or args.bootstrap_iterations < 100:
        raise SystemExit("--min-donors must be >=2 and bootstrap iterations >=100")
    frame = pd.read_csv(args.input)
    result = compare_scores(frame, min_donors=args.min_donors,
                            iterations=args.bootstrap_iterations, seed=args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(args.output, index=False)
    print(result.to_string(index=False))
    print(f"\nWrote {args.output}")
    print("Exact permutations shuffle patient labels, never individual cells. Interpret wide intervals and small donor counts cautiously.")

if __name__ == "__main__":
    main()
