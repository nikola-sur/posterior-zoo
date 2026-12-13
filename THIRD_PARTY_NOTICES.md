# Third-party notices

## Ten-spin Ising coefficients

David Layden (2023), *Quantum-enhanced Markov chain Monte Carlo*, Zenodo, version 1: https://doi.org/10.5281/zenodo.7799889. License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The deposit license was rechecked on 2026-12-13.

The ten local fields and nine nonzero couplings were transcribed to eight decimal places from `code+data/experiments/problem_inst.pickle`. Deposit archive MD5: `5976aeb6f929c82d0fbe44c19bfd361d`; original instance-file SHA-256 recorded by the local audit: `632053c47b32ae04585e31c69075d0117ab1d0ffd14c19209d8c33bbf73f2db4`.

Changes: this catalogue independently enumerates the classical state probabilities, produces new plots and transforms the coefficients into an auxiliary Gaussian Stan representation. The transformed input is embedded in the model definitions under `generator/model_sources/physics-layden-10/`; numeric transcription and enumeration are in `generator/enrich_figures.py`. No quantum-proposal dataset or original software is included. These changes do not imply endorsement by the original author. See the linked license for attribution and reuse terms.

## Published aggregate evidence

The HD 73526 evidence numbers are factual Table 5 summaries from P. C. Gregory (2005), *A Bayesian Analysis of Extrasolar Planet Data for HD 73526*, doi:10.1086/432594. The new plot is independently drawn; the original paper figure and velocity dataset are not redistributed. The sensitivity envelope is a catalogue calculation, not a published confidence interval.

The DS1 split summaries and their empirical limitations are attributed on the entry page. Optional verification scripts fetch upstream files from their cited locations; this repository does not redistribute alignments or trees. Other component decisions remain in RIGHTS.md.

## Mathematical typesetting

KaTeX 0.19.1 is vendored from the official npm package (https://registry.npmjs.org/katex/-/katex-0.19.1.tgz). Copyright Khan Academy and other contributors, MIT license. The bundled license is retained in `dist/vendor/katex/LICENSE`. The JavaScript, stylesheet and fonts are served locally; no external typesetting service receives page content.

## Simulation-based inference benchmark inputs

The two-moons and SLCP observation-1 vectors come from [sbibm](https://github.com/sbi-benchmark/sbibm/tree/f0bc44039e6b7e095c18d4e9e64819d75be76587), pinned revision `f0bc44039e6b7e095c18d4e9e64819d75be76587`. The model definitions are independent implementations of the pinned mathematical potentials. The two-moons target retains that potential's radial convention; it is not silently replaced with the simulator-induced density. Input formatting has changed. The upstream MIT notice follows:

Copyright 2020 Jan-Matthis Lueckmann, Jan Boelts, David S. Greenberg, Pedro J. Gonçalves, Jakob H. Macke

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Boltzmann Generators potential parameters

Frank Noé, Simon Olsson, Jonas Köhler and Hao Wu, *Boltzmann Generators*, version 1.0, [Zenodo 3242635](https://doi.org/10.5281/zenodo.3242635), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Müller potential and dimer/solvent parameters are reformatted in `generator/model_sources/noe-mueller-2d/` and `generator/model_sources/noe-dimer36-solvent/`. These are new mathematical implementations, not copies of the original software. The dimer target uses the executable NumPy/Monte Carlo wall coefficient 200 and no label restraint, as specified in the catalogue. No training data or trained network is redistributed. These changes do not imply endorsement by the authors.

## Sensor-network inputs

Hyungsuk Tak, Xiao-Li Meng and David A. van Dyk, supplementary material for *A Repelling–Attracting Metropolis Algorithm for Multimodality*, [Figshare version 2](https://doi.org/10.6084/m9.figshare.5727080.v2), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The fixed network and fourteen observed distances are reformatted for the independently written definitions in `generator/model_sources/tak-sensors-6/`. Both detected edges and observed nonedges are modeled; original source software is not included. These changes do not imply endorsement by the authors.

## Range-only robot graph

The synthetic graph inputs are from [NSFG](https://github.com/MarineRoboticsGroup/nsfg/tree/1fa85e8912e0ead1669a702ebc608b3731641687), `example/simulated_dataset/SingleRobotRangeOnly/seed1/factor_graph.fg`, restricted to the first three poses and their ranges. The catalogue independently implements the factors and reformats these numerical inputs. The original software is not copied.

MIT License — Copyright (c) 2022 Massachusetts Institute of Technology.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Radiata pine sufficient statistics

The seven numerical sufficient statistics for the 42-specimen Radiata example were independently recomputed from the [pinned RcppSMC CSV](https://github.com/eddelbuettel/rcppsmc/blob/c4770cdd20eadd88fef3d4796c1bcd46930d2aa8/inst/rawdata/radiata-data.csv). The raw dataset and upstream code are not redistributed. The model and prior attribution is Carlin and Chib (1995), *Bayesian Model Choice via Markov Chain Monte Carlo Methods*, [doi:10.1111/j.2517-6161.1995.tb02042.x](https://doi.org/10.1111/j.2517-6161.1995.tb02042.x).

## EPRV3 synthetic radial velocities

The 200 synthetic radial-velocity observations for dataset 4 come from the EPRV3 Evidence Challenge, under the MIT License. Copyright (c) 2017 EPRV3EvidenceChallenge. The MIT permission notice and warranty disclaimer reproduced above also apply to this component. The definitions independently implement the challenge’s primary priors and fixed Gaussian-process kernel; inputs are reformatted. The exact source revision is retained in the model/data comments.

## SUR profile-likelihood sufficient statistics

The SUR model uses ten independently recomputed cross-product statistics of the eight simulated observations printed in the ALPS v0.3-5 vignette, [Zenodo 23136961](https://doi.org/10.5281/zenodo.23136961), attributed to Drton and Richardson (2004), [doi:10.1093/biomet/91.2.383](https://doi.org/10.1093/biomet/91.2.383). The original GPL-2.0-or-later ALPS implementation and vignette are not redistributed. The new definitions implement the stated profile-likelihood density directly.

## Ballnus benchmark observations

Ballnus, Hug, Hatz, Görlitz, Hasenauer and Theis (2017), [doi:10.1186/s12918-017-0433-1](https://doi.org/10.1186/s12918-017-0433-1). The original supplementary data files `M1a_data.mat` and `M5_data.mat` were converted to arrays/JSON without changing their numerical values. The article's data are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The model definitions are independently written; the authors’ software is not redistributed.
