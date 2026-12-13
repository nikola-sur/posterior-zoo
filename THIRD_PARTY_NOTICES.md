# Third-party notices

## Ten-spin Ising coefficients

David Layden (2023), *Quantum-enhanced Markov chain Monte Carlo*, Zenodo, version 1: https://doi.org/10.5281/zenodo.7799889. License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The deposit license was rechecked on 2026-12-13.

The ten local fields and nine nonzero couplings were transcribed to eight decimal places from `code+data/experiments/problem_inst.pickle`. Deposit archive MD5: `5976aeb6f929c82d0fbe44c19bfd361d`; original instance-file SHA-256 recorded by the local audit: `632053c47b32ae04585e31c69075d0117ab1d0ffd14c19209d8c33bbf73f2db4`.

Changes: this catalogue independently enumerates the classical state probabilities, produces new plots and transforms the coefficients into an auxiliary Gaussian Stan representation. The transformed input is embedded in the model definitions under `generator/model_sources/physics-layden-10/`; numeric transcription and enumeration are in `generator/enrich_figures.py`. No quantum-proposal dataset or original software is included. These changes do not imply endorsement by the original author. See the linked license for attribution and reuse terms.

## Published aggregate evidence

The HD 73526 evidence numbers are factual Table 5 summaries from P. C. Gregory (2005), *A Bayesian Analysis of Extrasolar Planet Data for HD 73526*, doi:10.1086/432594. The new plot is independently drawn; the original paper figure is not redistributed. The model-data tabs include the 18 published velocity measurements. The sensitivity envelope is a catalogue calculation, not a published confidence interval.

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

## Calibration models

The Turin and Stonehenge single-date definitions are catalogue reconstructions attributed to Damon et al. (1989) and Bronk Ramsey (2009). Their data tabs fetch the official IntCal20 curve or the pinned IntCal04 numeric table and verify SHA-256 before parsing; calibration tables are not redistributed. Cite Reimer et al. (2020), [doi:10.1017/RDC.2020.41](https://doi.org/10.1017/RDC.2020.41), or Reimer et al. (2004), [doi:10.1017/S0033822200032999](https://doi.org/10.1017/S0033822200032999), as appropriate. The Āraiši reconstruction fetches the supplementary measurements from Meadows et al. (2023), [doi:10.1017/RDC.2023.24](https://doi.org/10.1017/RDC.2023.24), retaining the eight non-outlier paired measurements of the selected supplementary model. Its continuous-year interpolation is a catalogue adaptation, not a redistribution of the authors' OxCal code.

## Molecular model definitions

The BPTI definition fetches the PDB from Noé et al.'s [Zenodo 3242635](https://doi.org/10.5281/zenodo.3242635) deposit, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It independently constructs the stated OpenMM system and exposes its energy and forces through PyMC. The archive and PDB are not redistributed. Translation is removed and rotations are retained; no training data or learned generator is included.

The alanine dipeptide definitions independently implement the ff96/OBC1 system used by *Flow Annealed Importance Sampling Bootstrap*, [arXiv:2208.01893](https://arxiv.org/abs/2208.01893). Numerical topology coefficients are reformatted from [OpenMMTools revision f6fe77ad09a1122ffe87e29e5b76a4c2761b5be2](https://github.com/choderalab/openmmtools/tree/f6fe77ad09a1122ffe87e29e5b76a4c2761b5be2); the new coordinate chart includes its rotational and chirality Jacobian. Reference coordinates define that chart and are not posterior samples. The upstream notice follows:

MIT License

Copyright (c) 2015-2019 Chodera lab // Memorial Sloan Kettering Cancer Center

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Recovered astronomical and field-data examples

The Q0957 model reformats the 57 paired observations from Tak, Meng and van Dyk’s [RAM supplementary archive, Figshare version 2](https://doi.org/10.6084/m9.figshare.5727080.v2), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The new model evaluates the original stationary Ornstein–Uhlenbeck likelihood directly; the authors’ implementation is not copied.

The Gliese 229 kernel-phase inputs are derived from the original [Zenodo 13851639 deposit](https://doi.org/10.5281/zenodo.13851639), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite the original study and deposit authors linked on the entry. The new definitions preserve the kernel-phase-only configuration and source priors; radial-velocity-only parameters are integrated out. These adaptations do not imply endorsement by the source authors.

The Plaza1 model reformats the first 22 poses and their 26 range measurements from the [NSFG repository](https://github.com/MarineRoboticsGroup/nsfg/tree/1fa85e8912e0ead1669a702ebc608b3731641687). The MIT notice above applies (Copyright © 2022 Massachusetts Institute of Technology); also cite the original Plaza field dataset linked on the entry. No NSFG implementation is copied.

The 82 galaxy velocities reproduce the factual numerical observations in Peter Green’s `Nmix/galx.dat`, used by Richardson and Green (1997), including the value 26.960. Cite the original study and its astronomical data sources. These are independently authored mixture definitions; no Nmix software is included or relicensed.

The GalaxyField47 data definitions fetch the original image and uncertainty arrays from the pinned RJObject source and verify their hashes. The new model independently implements the documented hierarchical image model. Neither the original image files nor the GPL source implementation are redistributed.
## Additional independently implemented model definitions

The model definitions below are independently written. Where a data snippet fetches an author artifact, it verifies the pinned artifact or canonical numeric-table hash and reads only the required observations. It does not execute downloaded author programs. The downloaded raw datasets are not included in this repository.

Fetch-only data sources:

- Green coal-mining changepoints: Peter J. Green's original `Cpt.zip`, https://people.maths.bris.ac.uk/~mapjg/Cpt/Cpt.zip. Only `coal.dat` is read. Author code and its educational/noncommercial terms are not replaced by this project's license.
- Jackman Senate ideal points: Voteview's 105th Senate vote and member CSV files, https://voteview.com/data. Original numeric records are retrieved directly and hash verified.
- Herbst–Schorfheide stylized DSGE: https://edherbst.net/code/ss-example.zip; only the first 200 rows of `ss-example/libex/data.txt` are read. MATLAB code is neither executed nor redistributed.
- Shestopaloff absolute-Poisson path: arXiv 1602.06030v2 ancillary `anc/abs_15_500.mat`, https://export.arxiv.org/e-print/1602.06030v2. Source archive and numeric ancillary file are separately hash verified.
- Unknown-fisher and moss-frog latent-ID data: https://github.com/paul-vdb/latentIDPaper/tree/c679eb10d426e19ee84e9bcd2e1de0c8cb2116c5/data. Only the pinned R-data observations are decoded using the independently installed `rdata` library; no R source is run or rehosted.
- Whiteley well-log reconstruction: `welldata.rda` from https://github.com/cran/changepoint.influence/tree/005893795b802de5541b8a52e912a21e3ca1c434/data. The retained row indices are independently recovered from the original figure; centering/scaling and the uniform initial-regime reconstruction are explicit.
- Chicken population structure: Rosenberg laboratory's author genotype table, https://rosenberglab.stanford.edu/poultry.html. A canonical-table hash verifies the observations. The independently specified published-prior sensitivity variant is not a claim about unreported historical STRUCTURE defaults.
- Lindsten leverage-volatility reconstruction: daily S&P 500 closes from Yahoo Finance for 2013-10-31 through 2014-03-31. Source metadata, a date/cent-price hash, and a full-precision numeric hash identify the input. This is an explicit catalogue reconstruction, not the unreleased original paper vendor file.
- Bognanni–Herbst regime-switching VAR: pinned author numeric CSV, https://github.com/eph/smc-msvar/blob/f7b41b80703d5561a70d1edb5c545ce96398e513/smc_msvar/sz_2008_joe_data.csv. The archived-code prior variant is explicitly identified.

Redistributed independent numeric reconstructions/simulation output:

- Fasiolo, Pya and Wood (2016), https://doi.org/10.1214/15-STS534: 49 parameter-dependent Ricker counts reconstructed from the vector likelihood illustration. The uniform log-growth prior is supplied by the catalogue. No source paper figure or author program is reproduced, and these are not claimed to be an original raw-data posterior.
- Jylänki, Vanhatalo and Vehtari (2011), https://jmlr.org/papers/v12/jylanki11a.html: 62 observations digitized from Figure 1, with an independently computed fixed-hyperparameter covariance factor. No GPstuff source is copied. The fixed, low-rank reconstruction differs from the paper's hyperparameter-integrated posterior.
- Kastner, Frühwirth-Schnatter and Lopes (2017), https://doi.org/10.1080/10618600.2017.1322091: frozen synthetic observations generated for the documented seed-1 example with `factorstochvol` 0.8.3 and R RNG version 3.3.2. The original generator archive is https://ndownloader.figshare.com/files/8244962 (package license GPL >= 2). No package program is included; the independently prepared numeric simulation output and independent model definitions are supplied. The archived simulator hash was reverified; generation was not rerun in this completion pass.

## Recovered discrete and latent-variable examples

The Neyman–Scott definitions implement the collapsed partition convention in Wang et al.’s [NeymanScottProcesses.jl revision 838505cb924e6f2bc8a2e80a16b2e4e24d7596e2](https://github.com/lindermanlab/NeymanScottProcesses.jl/tree/838505cb924e6f2bc8a2e80a16b2e4e24d7596e2). The 178 synthetic seed-1 observations are reformatted; the boundary approximation is stated explicitly. MIT License, Copyright (c) 2023 Anthony Degleris. The full MIT permission notice and warranty disclaimer reproduced above apply to this component.

The MNIST and Austen LDA definitions preserve the configurations in [Yao’s Multimodal-stacking-code revision e698da0ccea048f526356822f423aebbacaf7c2f](https://github.com/yao-yl/Multimodal-stacking-code/tree/e698da0ccea048f526356822f423aebbacaf7c2f). MIT License, Copyright (c) 2020 Yuling Yao. The full MIT permission notice and warranty disclaimer reproduced above apply to these components. The MNIST input and Austen corpus are fetched from their pinned sources; they are not bundled. The LDA training-membership bitmask was independently regenerated with the documented R seed.

The DS1 and DS6 alignment fetchers cite Whidden and Matsen and the pinned [vbpi-nf alignment source](https://github.com/zcrabbit/vbpi-nf/tree/ba68c5d3beba22c94aa79f68ee0631f6d222432b). No alignments or trees are redistributed. The CD25(500) RBM data tab fetches Salakhutdinov and Murray’s original checkpoint; no weights are redistributed. The entity-linkage data tab fetches the original `multilink` RData; upstream `multilink`, by Serge Aleshin-Guendel, is licensed GPL-3. The mathematical model is independently implemented and the upstream software is not copied.

Gridlandia independently constructs the 40×40 graph and uses the configuration from Najt, DeFord and Solomon, [doi:10.1103/PhysRevE.104.064130](https://doi.org/10.1103/PhysRevE.104.064130), [source revision 4ead56ae187f32149f7e24ed3bdd459278b6f89f](https://github.com/ElleNajt/Code_For_Empirical-Sampling-of-Connected-Graph-Partitions-for-Redistricting/tree/4ead56ae187f32149f7e24ed3bdd459278b6f89f). No upstream source or dataset is copied.

The LDA Stan structure is adapted from [posteriorDB revision 91027f9cdd13b7e76283fec3f2898f59d4b83ec4](https://github.com/stan-dev/posteriordb/tree/91027f9cdd13b7e76283fec3f2898f59d4b83ec4). Its BSD 3-Clause notice follows:

BSD 3-Clause License

Copyright (c) 2011-2024, Stan Developers and their Assignees
All rights reserved.

Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:

* Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.

* Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.

* Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
