# Data dictionary and provenance

## GSE213216 sample manifest

`metadata/GSE213216_sample_manifest.csv` is a curated sample-level manifest based on the original endometriosis atlas metadata. It is not an expression matrix.

| Field | Meaning |
|---|---|
| `patient_id` | Donor/patient identifier used in the source atlas |
| `sample_id` | Atlas sample/library label |
| `major_class` | Broad tissue class used for this project |
| `anatomic_annotation` | Source anatomical annotation |
| `geo_id` | GEO sample accession (GSM) |

The manifest includes 49 libraries and 21 distinct patients. Validate exact sample mapping against the current GEO metadata and source atlas before any analysis. A patient may contribute more than one library.

## Group labels

- `Endometrioma`: ovarian endometrioma samples.
- `Ovary`: unaffected ovary samples in the atlas metadata; this is the primary comparator, with only four donors.
- `Eutopic Endometrium`: endometrium from participants with endometriosis; not a normal ovary control.
- `Endometriosis`: other endometriosis lesion sites.
- `No endometriosis detected`: sampled sites where endometriosis was not detected; do not relabel as healthy controls without source confirmation.

## Provenance

Source accession: GSE213216. Processed object portal: AtlasEndometriosis. This repository stores a derived manifest for reproducibility and does not redistribute the large processed expression objects.
