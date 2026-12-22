# Ovarian-aware cell annotation panel

This panel is a starting point for broad lineage annotation of GSE213216 ovarian samples. It is based on published human ovary single-cell studies, not a validated classifier. Use module scores and marker co-expression, inspect cluster-level differential markers, and label ambiguous populations as `Uncertain`.

## Why this is required

The GSE213216 reanalysis found weak out-of-domain transfer of cell labels from an endometrial reference to unaffected-ovary samples, including an implausibly large mast-cell assignment. Ovarian cell identity must therefore be checked independently rather than inherited from an endometrial reference.

## Recommended annotation order

1. Identify broad immune, endothelial, mural, epithelial, and stromal lineages.
2. Subcluster stromal and mural cells only after checking the marker boundary.
3. Identify follicular lineages (granulosa, theca, oocyte) only where coherent marker modules support them.
4. Retain rare or low-quality populations as Uncertain rather than forcing a label.
5. Report marker detection fractions by sample and patient, not only pooled UMAPs.

The CSV contains positive markers, boundary markers, interpretation notes and source papers. Single genes such as STAR, DCN, ACTA2 or KIT are not sufficient alone.

## Important caveats

- Granulosa and oocyte cells may be absent from ovarian cortex or endometrioma dissociations; absence is not proof of biological absence.
- Theca/stromal and pericyte/smooth-muscle boundaries are difficult and may require finer marker panels or spatial validation.
- Ovarian surface epithelium is often under-captured; do not assume every KRT-positive cluster is ovarian surface epithelium.
- Cell annotations are descriptive, not causal target evidence.
- Normal ovarian cell types are essential safety comparators when prioritizing lesion-directed mechanisms.

## References

- Fan et al., 2019, *Nature Communications*, single-cell reconstruction of follicular remodeling in the human adult ovary.
- Magdalena et al., 2020, *Nature Communications*, single-cell analysis of human ovarian cortex.
- Fonseca et al., 2024, *Cellular atlas of the human ovary using morphologically guided spatial transcriptomics and single-cell sequencing*.
- 2026 adult ovarian cortex single-cell and spatial atlas review.
