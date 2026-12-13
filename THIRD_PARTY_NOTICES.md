# Third-party notices

## Ten-spin Ising coefficients

David Layden (2023), *Quantum-enhanced Markov chain Monte Carlo*, Zenodo, version 1: https://doi.org/10.5281/zenodo.7799889. License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The deposit license was rechecked on 2026-12-13.

The ten local fields and nine nonzero couplings were transcribed to eight decimal places from `code+data/experiments/problem_inst.pickle`. Deposit archive MD5: `5976aeb6f929c82d0fbe44c19bfd361d`; original instance-file SHA-256 recorded by the local audit: `632053c47b32ae04585e31c69075d0117ab1d0ffd14c19209d8c33bbf73f2db4`.

Changes: this catalogue independently enumerates the classical state probabilities, produces new plots and transforms the coefficients into an auxiliary Gaussian Stan representation. The transformed input is embedded in the standalone sampling programs under `dist/sampling/physics-layden-10/`; numeric transcription and enumeration are in `generator/enrich_figures.py`. No quantum-proposal dataset or original software is included. These changes do not imply endorsement by the original author. See the linked license for attribution and reuse terms.

## Published aggregate evidence

The HD 73526 evidence numbers are factual Table 5 summaries from P. C. Gregory (2005), *A Bayesian Analysis of Extrasolar Planet Data for HD 73526*, doi:10.1086/432594. The new plot is independently drawn; the original paper figure and velocity dataset are not redistributed. The sensitivity envelope is a catalogue calculation, not a published confidence interval.

The DS1 split summaries and their empirical limitations are attributed on the entry page. Optional verification scripts fetch upstream files from their cited locations; this repository does not redistribute alignments or trees. Other component decisions remain in RIGHTS.md.

## Mathematical typesetting

KaTeX 0.19.1 is vendored from the official npm package (https://registry.npmjs.org/katex/-/katex-0.19.1.tgz). Copyright Khan Academy and other contributors, MIT license. The bundled license is retained in `dist/vendor/katex/LICENSE`. The JavaScript, stylesheet and fonts are served locally; no external typesetting service receives page content.
