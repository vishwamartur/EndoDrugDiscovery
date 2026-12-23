#!/usr/bin/env python3
"""Apply transparent evidence gates to the compound ledger; intentionally no numeric ranking."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

REQUIRED = {
    "compound_id", "target_profile", "endometriosis_model_evidence",
    "isoform_or_target_selectivity", "reproductive_safety_status",
    "target_engagement_status", "exposure_status", "clinical_efficacy_status",
    "known_limitation", "source_urls", "project_disposition",
}


def classify(row: dict[str, str]) -> tuple[str, str, str]:
    safety = row["reproductive_safety_status"].strip().casefold()
    selectivity = row["isoform_or_target_selectivity"].strip().casefold()
    disease = row["endometriosis_model_evidence"].strip().casefold()
    engagement = row["target_engagement_status"].strip().casefold()
    exposure = row["exposure_status"].strip().casefold()
    if safety in {"known_reproductive_concern", "unacceptable"}:
        decision = "HOLD_REPRODUCTIVE_SAFETY"
        reason = "Published reproductive-safety concern blocks advancement in a fertility-conscious pathway."
    elif "not_limk2" in selectivity or selectivity == "reported_limk1_selective_but_not_limk2":
        decision = "TARGET_MISMATCH"
        reason = "Reported target profile does not directly test the LIMK2 hypothesis."
    elif "multi_target" in selectivity or "dual_limk_rock" in selectivity:
        decision = "REFERENCE_ONLY_SELECTIVITY_GAP"
        reason = "Co-target activity prevents clean attribution to the intended LIMK mechanism."
    elif disease == "no_direct_endometriosis_evidence":
        decision = "TOOL_REFERENCE_ONLY"
        reason = "No direct endometriosis model evidence is recorded."
    else:
        decision = "PRECLINICAL_ONLY_NOT_A_LEAD"
        reason = "Disease-model evidence exists, but clinical efficacy is not established."
    gaps = []
    if engagement not in {"demonstrated", "confirmed"}:
        gaps.append("target engagement")
    if exposure not in {"characterized", "adequate"}:
        gaps.append("relevant-tissue exposure")
    if safety in {"unknown", "not_assessed", "not_established"}:
        gaps.append("reproductive safety")
    if row["clinical_efficacy_status"].strip().casefold() in {"none_established", "none", "not_established"}:
        gaps.append("human efficacy")
    return decision, reason, "; ".join(gaps) if gaps else "none recorded by these gates"


def evaluate(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    errors: list[str] = []
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            return [], ["Compound ledger has no header"]
        missing = REQUIRED - set(reader.fieldnames)
        if missing:
            return [], [f"Missing columns: {', '.join(sorted(missing))}"]
        rows = list(reader)
    if not rows:
        return [], ["Compound ledger has no records"]
    seen = set()
    output = []
    for line, row in enumerate(rows, start=2):
        compound = (row.get("compound_id") or "").strip()
        if not compound:
            errors.append(f"Line {line}: missing compound_id")
            continue
        if compound in seen:
            errors.append(f"Line {line}: duplicate compound_id {compound}")
            continue
        seen.add(compound)
        for field in REQUIRED - {"compound_id", "source_urls"}:
            if not (row.get(field) or "").strip():
                errors.append(f"Line {line}: missing {field}")
        decision, reason, gaps = classify(row)
        output.append({"compound_id": compound, "decision": decision, "reason": reason, "evidence_gaps": gaps})
    return output, errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("metadata/compound_evidence_ledger.csv"))
    parser.add_argument("--output", type=Path, default=Path("reports/compound_triage_report.csv"))
    args = parser.parse_args()
    rows, errors = evaluate(args.input)
    if errors:
        raise SystemExit("Compound triage failed:\n- " + "\n- ".join(errors))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["compound_id", "decision", "reason", "evidence_gaps"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"PASS: evaluated {len(rows)} compounds; wrote {args.output}")
    for row in rows:
        print(f"{row['compound_id']}: {row['decision']} — {row['reason']}")


if __name__ == "__main__":
    main()
