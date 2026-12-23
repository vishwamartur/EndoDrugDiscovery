#!/usr/bin/env python3
"""Download only filtered 10x matrices for ovarian samples in the project manifest."""
from __future__ import annotations

import argparse
import csv
import hashlib
from html.parser import HTMLParser
import shutil
import tarfile
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlparse

GEO = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE213216&targ=self&form=xml&view=full"
NS = {"g": "http://www.ncbi.nlm.nih.gov/geo/info/MINiML"}
EXPECTED = {"Endometrioma", "Ovary"}


def node_text(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and destination.stat().st_size:
        return
    url = url.replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/")
    request = urllib.request.Request(
        url, headers={"User-Agent": "EndoDrugDiscovery/0.1 research workflow"}
    )
    partial = destination.with_suffix(destination.suffix + ".partial")
    retryable_http = {408, 425, 429, 500, 502, 503, 504}
    last_error = None
    try:
        for attempt in range(6):
            try:
                with urllib.request.urlopen(request, timeout=120) as response, partial.open("wb") as out:
                    shutil.copyfileobj(response, out, length=8 * 1024 * 1024)
                if partial.stat().st_size == 0:
                    raise RuntimeError(f"Empty download: {url}")
                partial.replace(destination)
                return
            except urllib.error.HTTPError as exc:
                last_error = exc
                if exc.code not in retryable_http or attempt == 5:
                    raise
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = exc
                if attempt == 5:
                    raise
            partial.unlink(missing_ok=True)
            time.sleep(min(2 ** attempt, 30))
        raise RuntimeError(f"Download failed after retries: {url}") from last_error
    finally:
        partial.unlink(missing_ok=True)


def archive_filename(url: str, gsm: str) -> str:
    parsed = urlparse(url)
    query_file = parse_qs(parsed.query).get("file", [""])[0]
    name = Path(query_file or parsed.path).name
    return name if name.endswith((".tar.gz", ".tgz")) else f"{gsm}.tar.gz"


def safe_extract_matrix(archive: Path, outdir: Path) -> list[Path]:
    """Extract only filtered 10x matrix payloads; ignore all other archive members."""
    outdir.mkdir(parents=True, exist_ok=True)
    wanted = {
        "filtered_feature_bc_matrix.h5",
        "barcodes.tsv.gz",
        "features.tsv.gz",
        "matrix.mtx.gz",
    }
    with tarfile.open(archive, "r:gz") as tf:
        members = [
            member for member in tf.getmembers()
            if member.isfile() and Path(member.name).name in wanted
        ]
        h5 = [member for member in members if Path(member.name).name == "filtered_feature_bc_matrix.h5"]
        chosen = h5[:1] if h5 else members
        extracted = []
        for member in chosen:
            name = Path(member.name).name
            target_dir = outdir if name.endswith(".h5") else outdir / "filtered_feature_bc_matrix"
            target_dir.mkdir(parents=True, exist_ok=True)
            target = target_dir / name
            if not target.exists() or not target.stat().st_size:
                source = tf.extractfile(member)
                if source is None:
                    continue
                partial = target.with_suffix(target.suffix + ".partial")
                with source, partial.open("wb") as output:
                    shutil.copyfileobj(source, output, length=8 * 1024 * 1024)
                partial.replace(target)
            extracted.append(target)

    if not extracted:
        raise RuntimeError(f"No filtered 10x matrix found in {archive.name}")
    names = {path.name for path in extracted}
    if "matrix.mtx.gz" in names:
        expected = {"barcodes.tsv.gz", "features.tsv.gz", "matrix.mtx.gz"}
        if not expected.issubset(names):
            raise RuntimeError(f"Incomplete filtered Matrix Market set in {archive.name}")
    return extracted


def sample_metadata(sample) -> dict:
    """Read MINiML metadata using local element names across nested Channel layouts."""
    characteristics = {}
    sources = []
    supplementary = []
    for item in sample.iter():
        local_name = item.tag.rsplit("}", 1)[-1].lower().replace("_", "-")
        raw_tag = item.attrib.get("tag", "").strip().lower()
        key = raw_tag.rstrip(":").strip()
        # MINiML uses Characteristics elements (often nested inside Channel).
        # Accept any tagged element to tolerate schema/export variants.
        if key:
            characteristics[key] = node_text(item)
        if local_name in {"source", "source-name"}:
            value = node_text(item)
            if value:
                sources.append(value)
        if local_name in {"supplementary-data", "supplementary-file"}:
            value = node_text(item)
            if value:
                supplementary.append(value)

    source = sources[0] if sources else ""
    tissue = characteristics.get("tissue", "").strip()
    if not tissue:
        source_token = source.split(",")[0].strip()
        if source_token.casefold() in {"endometrioma", "ovary"}:
            tissue = source_token

    urls = [
        url for url in supplementary
        if ".tar.gz" in url.lower() or ".tgz" in url.lower()
    ]
    return {"tissue": tissue, "source": source, "urls": urls}



def parse_soft_sample(text: str) -> dict:
    """Parse the official per-sample GEO SOFT text record as a MINiML fallback."""
    source = ""
    characteristics = []
    urls = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("!Sample_source_name_ch1 ="):
            source = line.split("=", 1)[1].strip()
        elif line.startswith("!Sample_characteristics_ch1 ="):
            characteristics.append(line.split("=", 1)[1].strip())
        elif line.startswith("!Sample_supplementary_file ="):
            value = line.split("=", 1)[1].strip()
            if value:
                urls.append(value)
    tissue = ""
    for item in characteristics:
        key, separator, value = item.partition(":")
        if separator and key.strip().casefold() == "tissue":
            tissue = value.strip()
            break
    if not tissue:
        first = source.split(",")[0].strip()
        if first.casefold() in {"endometrioma", "ovary"}:
            tissue = first
    return {
        "tissue": tissue,
        "source": source,
        "urls": [url for url in urls if ".tar.gz" in url.lower() or ".tgz" in url.lower()],
    }


def resolve_sample_supplementary_urls(gsm: str, values: list[str]) -> list[str]:
    """Resolve GEO SOFT filenames to their canonical per-GSM FTP URLs."""
    prefix = gsm[:-3] + "nnn"
    base = f"https://ftp.ncbi.nlm.nih.gov/geo/samples/{prefix}/{gsm}/suppl/"
    resolved = []
    for value in values:
        item = value.strip()
        if not item or item.casefold() == "none":
            continue
        if item.startswith(("https://", "http://", "ftp://")):
            url = item
        else:
            filename = Path(urlparse(item).path or item).name
            if not filename:
                continue
            url = base + filename
        if url.lower().endswith((".tar.gz", ".tgz")):
            resolved.append(url.replace("ftp://ftp.ncbi.nlm.nih.gov/", "https://ftp.ncbi.nlm.nih.gov/"))
    return resolved


class _HrefCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag.casefold() == "a":
            href = dict(attrs).get("href", "")
            if href:
                self.hrefs.append(href)


def fetch_geo_supplementary_urls(gsm: str) -> list[str]:
    """Discover actual processed archives from the official per-GSM GEO FTP listing."""
    prefix = gsm[:-3] + "nnn"
    base = f"https://ftp.ncbi.nlm.nih.gov/geo/samples/{prefix}/{gsm}/suppl/"
    request = urllib.request.Request(
        base, headers={"User-Agent": "EndoDrugDiscovery/0.1 research workflow"}
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            payload = response.read().decode("utf-8", errors="replace")
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError):
        return []
    parser = _HrefCollector()
    parser.feed(payload)
    urls = []
    for href in parser.hrefs:
        url = urljoin(base, href)
        name = Path(urlparse(url).path).name.casefold()
        if name.endswith((".tar.gz", ".tgz")) and urlparse(url).netloc == "ftp.ncbi.nlm.nih.gov":
            urls.append(url)
    return sorted(set(urls))


def fetch_soft_sample(gsm: str) -> dict:
    """Fetch a single GSM's official SOFT record when family MINiML parsing is empty."""
    url = (
        "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?"
        f"acc={gsm}&targ=self&form=text&view=full"
    )
    request = urllib.request.Request(
        url, headers={"User-Agent": "EndoDrugDiscovery/0.1 research workflow"}
    )
    retryable_http = {408, 425, 429, 500, 502, 503, 504}
    last_error = None
    for attempt in range(6):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                payload = response.read().decode("utf-8", errors="replace")
            if "!Sample_" not in payload:
                raise RuntimeError(f"Unexpected GEO SOFT response for {gsm}")
            return parse_soft_sample(payload)
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code not in retryable_http or attempt == 5:
                raise
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = exc
            if attempt == 5:
                raise
        time.sleep(min(2 ** attempt, 30))
    raise RuntimeError(f"Could not retrieve SOFT metadata for {gsm}") from last_error


def tissue_matches(sample: dict, row: dict) -> bool:
    """Harmonize GEO's generic lesion label only when manifest anatomy is ovarian cyst."""
    expected = row["major_class"].strip().casefold()
    tissue = sample.get("tissue", "").strip().casefold()
    source = sample.get("source", "").split(",")[0].strip().casefold()
    if expected == "ovary":
        return tissue == "ovary" or tissue.startswith("ovary (") or source == "ovary"
    if expected == "endometrioma":
        if tissue == "endometrioma" or source == "endometrioma":
            return True
        anatomy = row.get("anatomic_annotation", "").casefold()
        return tissue == "endometriosis" and "ovarian cyst" in anatomy
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("metadata/GSE213216_sample_manifest.csv"))
    parser.add_argument("--outdir", type=Path, default=Path("data/GSE213216_ovarian"))
    parser.add_argument("--miniml", type=Path, default=Path("data/source/GSE213216_family.xml"))
    parser.add_argument("--metadata-only", action="store_true")
    args = parser.parse_args()

    args.miniml.parent.mkdir(parents=True, exist_ok=True)
    if not args.miniml.exists():
        fetch(GEO, args.miniml)

    root = ET.parse(args.miniml).getroot()
    geo = {}
    for sample in root.findall(".//g:Sample", NS):
        gsm = sample.attrib.get("iid", "")
        geo[gsm] = sample_metadata(sample)

    with args.manifest.open(newline="", encoding="utf-8") as handle:
        manifest = list(csv.DictReader(handle))
    selected = [row for row in manifest if row["major_class"] in EXPECTED]
    records = []

    for row in selected:
        gsm = row["geo_id"]
        sample = geo.get(gsm)
        # The current family MINiML export may omit/reshape Channel fields. Fall
        # back to the sample's canonical GEO SOFT record instead of silently
        # marking every sample as a mismatch.
        if sample is None or (not sample.get("tissue") and not sample.get("source")) or not sample.get("urls"):
            # MINiML may contain tissue labels but omit the sample-level supplementary filename.
            # SOFT is therefore also required when archive metadata is missing.
            soft_sample = fetch_soft_sample(gsm)
            if soft_sample.get("tissue") or soft_sample.get("source") or soft_sample.get("urls"):
                sample = soft_sample
                metadata_source = "GEO_SOFT_fallback"
            else:
                metadata_source = "MINiML_incomplete_SOFT_empty"
        else:
            metadata_source = "MINiML"

        sample_urls = resolve_sample_supplementary_urls(gsm, sample.get("urls", []))
        if not sample_urls:
            sample_urls = fetch_geo_supplementary_urls(gsm)
            if sample_urls:
                metadata_source = "GEO_FTP_directory_fallback"
        if not sample.get("tissue") and not sample.get("source"):
            urls, status = [], "metadata_unavailable"
        elif not tissue_matches(sample, row):
            urls, status = [], "metadata_mismatch"
        elif not sample_urls:
            urls, status = [], "no_processed_supplementary_archive"
        else:
            urls, status = sample_urls, "metadata_available"

        record = {
            "geo_id": gsm,
            "patient_id": row["patient_id"],
            "sample_id": row["sample_id"],
            "major_class": row["major_class"],
            "geo_tissue": sample["tissue"] if sample else "",
            "geo_source": sample["source"] if sample else "",
            "metadata_source": metadata_source,
            "download_url": urls[0] if urls else "",
            "status": status,
            "matrix_files": "",
            "archive_bytes": "",
            "archive_sha256": "",
        }

        if urls and not args.metadata_only:
            url = urls[0]
            archive = args.outdir / "archives" / archive_filename(url, gsm)
            fetch(url, archive)
            record["archive_bytes"] = str(archive.stat().st_size)
            record["archive_sha256"] = sha256_file(archive)
            paths = safe_extract_matrix(archive, args.outdir / "matrices" / gsm)
            record["matrix_files"] = ";".join(str(path) for path in paths)
            record["status"] = "matrix_ready"

        records.append(record)
        print(f"{gsm}: {record['status']} (GEO tissue={record['geo_tissue']!r}, source={record['geo_source']!r})", flush=True)

    args.outdir.mkdir(parents=True, exist_ok=True)
    report = args.outdir / "sample_download_audit.csv"
    with report.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(f"Selected ovarian libraries: {len(records)}")
    print(f"Matrix-ready libraries: {sum(row['status'] == 'matrix_ready' for row in records)}")
    print(f"Audit: {report}")


if __name__ == "__main__":
    main()
