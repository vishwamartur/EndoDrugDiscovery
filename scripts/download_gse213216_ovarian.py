#!/usr/bin/env python3
"""Download only the GSE213216 ovarian samples and extract filtered 10x matrices.

This intentionally does not download the 15.7 GB series archive. It reads the
official GEO MINiML metadata, selects only Endometrioma and Ovary GSM records
present in the project manifest, and downloads each available per-sample
supplementary archive. Raw sequencing reads and Visium files are not downloaded.
"""
from __future__ import annotations
import argparse, csv, hashlib, shutil, tarfile, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

GEO = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216&targ=self&form=xml&view=full"
NS = {"g": "http://www.ncbi.nlm.nih.gov/geo/info/MINiML"}
EXPECTED = {"Endometrioma", "Ovary"}

def text(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""

def sha256_file(path):\n    digest = hashlib.sha256()\n    with path.open("rb") as handle:\n        for chunk in iter(lambda: handle.read(8 * 1024 * 1024), b""):\n            digest.update(chunk)\n    return digest.hexdigest()\n\ndef fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size:
        return
    url = url.replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")\n    req = urllib.request.Request(url, headers={"User-Agent": "EndoDrugDiscovery/0.1 research workflow"})
    tmp = dest.with_suffix(dest.suffix + ".partial")
    try:
        with urllib.request.urlopen(req, timeout=90) as response, tmp.open("wb") as out:
            shutil.copyfileobj(response, out, length=8 * 1024 * 1024)
        if tmp.stat().st_size == 0:
            raise RuntimeError(f"Empty download: {url}")
        tmp.replace(dest)
    finally:
        tmp.unlink(missing_ok=True)

def safe_extract_matrix(archive, outdir):
    """Extract only filtered 10x matrix payloads; never extract arbitrary tar paths."""
    outdir.mkdir(parents=True, exist_ok=True)
    wanted = {"filtered_feature_bc_matrix.h5", "barcodes.tsv.gz", "features.tsv.gz", "matrix.mtx.gz"}
    extracted = []
    with tarfile.open(archive, "r:gz") as tf:
        members = [m for m in tf.getmembers() if m.isfile() and Path(m.name).name in wanted]
        h5 = [m for m in members if Path(m.name).name == "filtered_feature_bc_matrix.h5"]
        chosen = h5[:1] if h5 else members
        for member in chosen:
            name = Path(member.name).name
            # Keep MTX files together in a dedicated directory.
            target_dir = outdir if name.endswith(".h5") else outdir / "filtered_feature_bc_matrix"
            target_dir.mkdir(parents=True, exist_ok=True)
            target = target_dir / name
            if target.exists() and target.stat().st_size:
                extracted.append(target)
                continue
            source = tf.extractfile(member)
            if source is None:
                continue
            tmp = target.with_suffix(target.suffix + ".partial")
            with source, tmp.open("wb") as dest:
                shutil.copyfileobj(source, dest, length=8 * 1024 * 1024)
            tmp.replace(target)
            extracted.append(target)
    if not extracted:
        raise RuntimeError(f"No filtered 10x matrix found in {archive.name}")
    if any(p.name.endswith(".mtx.gz") for p in extracted):
        expected = {"barcodes.tsv.gz", "features.tsv.gz", "matrix.mtx.gz"}
        if expected - {p.name for p in extracted}:
            raise RuntimeError(f"Incomplete filtered Matrix Market set in {archive.name}")
    return extracted

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest", type=Path, default=Path("metadata/GSE213216_sample_manifest.csv"))
    p.add_argument("--outdir", type=Path, default=Path("data/GSE213216_ovarian"))
    p.add_argument("--miniml", type=Path, default=Path("data/source/GSE213216_family.xml"))
    p.add_argument("--metadata-only", action="store_true", help="Audit GEO availability without downloading archives")
    args = p.parse_args()
    args.miniml.parent.mkdir(parents=True, exist_ok=True)
    if not args.miniml.exists():
        fetch(GEO, args.miniml)
    root = ET.parse(args.miniml).getroot()
    geo = {}
    for sample in root.findall(".//g:Sample", NS):
        gsm = sample.attrib.get("iid", "")
        chars = {x.attrib.get("tag", "").strip().lower(): text(x) for x in sample.findall(".//g:Characteristics", NS)}
        tissue = chars.get("tissue", "").strip()
        supp = [text(x) for x in sample.findall("g:Supplementary-Data", NS) if text(x)]
        geo[gsm] = {"patient_id": chars.get("patient id", ""), "tissue": tissue,
                    "urls": [x for x in supp if ".tar.gz" in x.lower()]}
    with args.manifest.open(newline="", encoding="utf-8") as f:
        manifest = list(csv.DictReader(f))
    selected = [r for r in manifest if r["major_class"] in EXPECTED]
    records = []
    for row in selected:
        gsm = row["geo_id"]
        rec = geo.get(gsm)
        if not rec:
            status, urls = "missing_from_MINiML", []
        elif rec["tissue"] != row["major_class"]:
            status, urls = "metadata_mismatch", []
        elif not rec["urls"]:
            status, urls = "no_processed_supplementary_archive", []
        else:
            urls = rec["urls"]
            status = "metadata_available"
        record = {"geo_id": gsm, "patient_id": row["patient_id"], "sample_id": row["sample_id"],
                  "major_class": row["major_class"], "geo_tissue": rec["tissue"] if rec else "",
                  "download_url": urls[0] if urls else "", "status": status, "matrix_files": "", "archive_bytes": "", "archive_sha256": ""}
        if urls and not args.metadata_only:
            url = urls[0]
            filename = Path(urlparse(url).path).name or f"{gsm}.tar.gz"
            archive = args.outdir / "archives" / filename
            fetch(url, archive)
            paths = safe_extract_matrix(archive, args.outdir / "matrices" / gsm)
            record["matrix_files"] = ";".join(str(x) for x in paths)
            record["status"] = "matrix_ready"
        records.append(record)
        print(f"{gsm}: {record['status']}", flush=True)
    args.outdir.mkdir(parents=True, exist_ok=True)
    report = args.outdir / "sample_download_audit.csv"
    with report.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader(); writer.writerows(records)
    print(f"Selected libraries: {len(records)}")
    print(f"Matrix-ready libraries: {sum(r['status']=='matrix_ready' for r in records)}")
    print(f"Audit: {report}")

if __name__ == "__main__":
    main()
