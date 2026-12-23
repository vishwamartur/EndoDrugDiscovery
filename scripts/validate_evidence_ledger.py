#!/usr/bin/env python3
"""Validate the structured, claim-level research evidence ledger."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = {
    "claim_id", "target_or_module", "claim_type", "mechanism", "evidence_level",
    "model_context", "reported_observation", "ovarian_endometrioma_specificity",
    "clinical_efficacy", "reproductive_safety", "main_limitation", "source_url",
    "project_disposition",
}
ALLOWED_LEVELS = {"E1", "E2", "E3", "E4", "E5"}


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            return ["Evidence ledger has no header"]
        missing = REQUIRED - set(reader.fieldnames)
        if missing:
            return [f"Missing columns: {', '.join(sorted(missing))}"]
        rows = list(reader)
    if not rows:
        return ["Evidence ledger has no claim records"]
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        claim_id = (row.get("claim_id") or "").strip()
        if not claim_id:
            errors.append(f"Line {line}: missing claim_id")
        elif claim_id in seen:
            errors.append(f"Line {line}: duplicate claim_id {claim_id}")
        seen.add(claim_id)
        for field in REQUIRED - {"claim_id", "evidence_level", "source_url"}:
            if not (row.get(field) or "").strip():
                errors.append(f"Line {line}: missing {field}")
        levels = [part.strip() for part in (row.get("evidence_level") or "").split(";") if part.strip()]
        if not levels or any(level not in ALLOWED_LEVELS for level in levels):
            errors.append(f"Line {line}: invalid evidence_level {row.get('evidence_level')!r}")
        parsed = urlparse((row.get("source_url") or "").strip())
        if parsed.scheme != "https" or not parsed.netloc:
            errors.append(f"Line {line}: source_url must be an HTTPS URL")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("metadata/candidate_evidence_ledger.csv"))
    args = parser.parse_args()
    errors = validate(args.input)
    if errors:
        raise SystemExit("Evidence ledger validation failed:\n- " + "\n- ".join(errors))
    print(f"PASS: validated evidence ledger at {args.input}")


if __name__ == "__main__":
    main()
