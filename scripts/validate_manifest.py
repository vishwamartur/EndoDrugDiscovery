from pathlib import Path
import csv
from collections import Counter, defaultdict

p = Path(__file__).resolve().parents[1] / 'metadata' / 'GSE213216_sample_manifest.csv'
with p.open(newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 49, f'Expected 49 atlas samples, found {len(rows)}'
for field in ('sample_id', 'geo_id'):
    vals = [r[field] for r in rows]
    assert len(vals) == len(set(vals)), f'Duplicate {field}'
classes = Counter(r['major_class'] for r in rows)
endo = [r for r in rows if r['major_class'] == 'Endometrioma']
ovary = [r for r in rows if r['major_class'] == 'Ovary']
endo_patients = sorted({r['patient_id'] for r in endo})
ovary_patients = sorted({r['patient_id'] for r in ovary})
assert len(endo) == 8 and len(endo_patients) == 7
assert len(ovary) == 4 and len(ovary_patients) == 4
print(f'PASS: {len(rows)} unique samples; {len({r["patient_id"] for r in rows})} patients')
print(f'Endometrioma: {len(endo)} libraries / {len(endo_patients)} patients: {", ".join(endo_patients)}')
print(f'Unaffected ovary: {len(ovary)} libraries / {len(ovary_patients)} patients: {", ".join(ovary_patients)}')
print('Class counts:', dict(classes))
