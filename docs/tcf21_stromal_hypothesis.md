# TCF21-associated stromal state: new literature milestone

## New evidence

Li et al. (2026), *Frontiers in Cell and Developmental Biology*, integrated clinical characterization of 150 patients with GSE179640/GSE213216 single-cell data, spatial transcriptomics, tissue immunofluorescence, RT-qPCR, and lesion-derived cell experiments. They describe a fib-TCF21-associated stromal state marked by **TCF21, NEXN, IFI44L, WNT2B and SPRR2F**.

The authors report that TCF21 silencing in lesion-derived endometrial stromal cells was associated with reduced EdU incorporation, Transwell traversal and 3D spheroid growth. This adds functional perturbation evidence beyond expression association.

Sources:
- https://pubmed.ncbi.nlm.nih.gov/43061089/
- https://doi.org/10.3389/fcell.2026.1979976
- https://pmc.ncbi.nlm.nih.gov/articles/PMC13781894/

## What this does and does not establish

**Supports:** a TCF21-associated stromal state is biologically relevant to endometriosis-associated stromal behavior and merits independent analysis in our ovarian dataset.

**Does not establish:** that TCF21 is a validated drug target; that inhibiting it shrinks ovarian endometriomas in vivo; that its effect is specific to ovarian lesions; that it directly controls ferroptosis or another regulated-cell-death mechanism; or that inhibition is safe for normal ovarian stroma, follicular support cells or fertility.

The paper itself notes that its perturbation work did not directly test regulated-cell-death execution or prove a causal TCF21-to-inflammatory-cytokine relationship. Its GSE213216 localization is anatomically heterogeneous, so a signal in the atlas cannot be assumed to be endometrioma-specific.

## How EndoDrugDiscovery will test it

1. In our curated GSE213216 subset, quantify the five-gene signature separately in endometrioma stromal cells and unaffected-ovary stromal populations.
2. Do not transfer endometrial cell labels directly to ovarian samples; use the ovarian marker panel and preserve an Uncertain category.
3. Aggregate raw counts by patient × tissue × reviewed cell type. The two endometrioma libraries from patient 2 are raw-read-only and are not independent processed samples.
4. Test whether TCF21 and its four supporting genes co-localize in a distinct stromal state, rather than relying on TCF21 alone.
5. Compare the state with proliferation, ECM/remodeling, interferon, IL6/JAK/STAT3, complement and regulated-cell-death gene-set scores.
6. Evaluate normal-ovary stromal and follicular cell expression as a safety warning, not as a direct toxicity measurement.
7. Only if the signal replicates should we investigate upstream regulators or tractable downstream dependencies. TCF21 is a transcription factor and may be difficult to inhibit selectively with a small molecule.

## Updated research priority

TCF21-associated stromal state becomes a **high-priority biological hypothesis** alongside USP33–LATS1–YAP and the SLC1A5/GPX4 ferroptosis axis. It is not yet a high-confidence drug target. We should not collapse the three mechanisms into one pathway without data.


## Related mechanistic evidence

A separate March 2026 *Nature Communications* study provides a downstream TCF21–LIMK2–cofilin mechanism and mouse-model intervention evidence. See [TCF21–LIMK2 axis](tcf21_limk2_axis.md). The two studies support complementary biology; they do not prove that LIMK2 mediates all features of the fib-TCF21 state.
