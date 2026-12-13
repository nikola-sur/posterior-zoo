# Independent catalogue audit — 13 December 2026

All **160 entries** received a citation-identity check and an individual review of target description, figure interpretation, reference claims and stated limitations. The complete findings are in `dist/catalogue-audit.csv` and `dist/catalogue-audit.json`.

This is an assistant-conducted review using evidence independent of the original catalogue verdicts, not external peer review. Citation identity does not prove scientific correctness. Eight reference quantities were recomputed with new implementations; ten existing reference regressions were rerun. The remaining 142 entries did not receive a new numerical reference calculation. No sampler runs or all-model native compilation were performed. Full source-to-code fidelity, historical datasets, global convergence and unresolved reuse rights remain open where recorded.

## Findings and corrections

Seventeen entries received corrections or clarifications. Material changes include:

- **Ricker:** added the reconstruction’s uniform prior on log(r) over [2.2,4.2], which was present in the implementation metadata but absent from the entry specification.
- **GW190521:** corrected the narrative from 12 to 13 sampled parameters to agree with the archived HDF/configuration and displayed dimension.
- **Q0957 and coal changepoints:** aligned the reference text with the numerical values actually plotted and disclosed finite-resolution accuracy. Neither value is exact.
- **Five-taxon phylogeny:** disclosed the benchmark seed and branch priors, the single dominant topology and importance ESS as low as 1.16 for rare-topology calculations. The plot cannot establish balanced multimodality or certified rare probabilities.
- **APOGEE:** moved from documented case to literature lead because its recorded likelihood replay differs by as much as 2.90 log units and its 60 reference draws provide little rare-branch precision. A bibliography match does not resolve this discrepancy.
- **Tortoise, thornbill and diffusion MRI:** classified as likelihood studies because the cited examples do not specify complete Bayesian targets with the required priors.
- **Inpainting:** reconciled the reference text with the frozen-input analytic calculation; retained the small difference from an earlier numeric fixture explicitly.
- **Citations:** reconciled the flower DOI’s title with its manuscript version, corrected two journal years, added the thesis year to both microlensing entries, and matched the NASA report title.

The [flower arXiv record](https://arxiv.org/abs/2009.00471), [Vehtari publication list](https://users.aalto.fi/~ave/publications.html), [Shestopaloff publication list](https://utstat.utoronto.ca/~alexander/) and [NASA report record](https://ntrs.nasa.gov/citations/20160005898) support the bibliographic corrections. Raw bibliographic facts and provider URLs are frozen in `generator/inputs/citation-audit.json`. Crossref supplied most DOI metadata; DataCite supplied arXiv/thesis metadata; the [Dagstuhl record](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX-RANDOM.2018.52) resolved the six-vertex citation that Crossref did not return. Entries without a DOI were checked on primary JMLR, PMLR, arXiv, NOAA or NASA pages.

## Numerical checks

`python -m generator.independent_math` uses new calculations separate from the plotting code:

| Target | Checked quantity | Method |
|---|---|---|
| Six-petal flower | Cartesian normalizer, 18205.5004393 | Radial and angular quadrature including Jacobian |
| Neal’s funnel | 95.5807045 expected lower-tail draws out of 2000 | Normal marginal |
| Many-well, 32D | log Z = 164.695675313 | One-dimensional quadrature and product factorization |
| Four-branch failure | Conditional linear-tail probability 0.605697842 | Disjoint normal-coordinate integration |
| Cityscapes flips | Minimum mask mass 0.0047328709863 | Independent product-Bernoulli calculation |
| Eight schools | P(tau < 1) = 0.199900849 | Direct Gaussian covariance marginalization and scale integration |
| Cauchy location | Left mass 0.00000170652415 | Piecewise full-line quadrature of frozen observations |
| Seven-vertex graphs | P(E ≥ 11) = 0.482766147 | Fresh enumeration of all 2,097,152 graphs |

These calculations validate the stated finite targets or observables; they do not prove fidelity of every upstream data transformation or all sampler implementations. The ten prior reference regressions retain their existing scope, including approximate published orbital evidence.

## Publication controls

The public UI uses **Documented case** for the original `vetted` classification to avoid implying independent certification. There are 77 documented cases and 83 literature leads after the APOGEE correction. Each detail page exposes a review note and separately identifies citation checking and numerical validation.

The audit stores hashes of the reviewed scientific fields. Publication validation rejects records that have changed without rebuilding the audit. This is a consistency safeguard, not an automatic scientific reviewer: changing a formula still requires updating the evidence and review notes deliberately. The GitHub Pages workflow runs the scientific tests, reference regressions and public-asset checks before deployment. Raw research archives and uncleared downloads stay outside public history.
