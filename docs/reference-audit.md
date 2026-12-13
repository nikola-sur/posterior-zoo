# Ten reference calculations reviewed, 2026-12-13

This pass reviews finite target definitions, reference calculations and their interpretation. It does not certify all 78 vetted records or reproduce every archived sampler experiment. Existing vetted/lead classifications are unchanged. No new sampler runs were performed.

Each selected entry publishes its precise target, method, expected output, source locator, limitations, dependencies and command. The frozen manifest is `generator/inputs/entry-audits.json`; public receipts are `dist/reference-checks/`. `generator/audit_entries.py` applies the manifest during a full rebuild, avoiding manual-only catalogue edits. The runner exits unsuccessfully if a value, field or shape changes. Relative tolerance is 1e-9 with no absolute tolerance, so a tiny positive reference mass cannot silently become zero.

| Entry | Calculation checked | Interpretation boundary |
|---|---|---|
| Forbidden diagonal | Two permutation tables, no degree-two connection | Degree-three moves remove the reducibility |
| Latin squares, order three | 12 labeled squares, no proper intercalates | Not a failure claim about the enlarged-state Jacobson–Matthews algorithm |
| Nuclear family | Rational parental joint posterior | Rare probabilities remain positive; no fresh retrieval of upstream Table VII |
| Hexagon matchings | 463 perfect or near-perfect matchings | Uniform Broder law differs from JSV reweighting |
| Quadrangulation | 243 orientations, checked by independent degree constraints | Selected n=6 remains a lead; no new measured mixing time |
| Skinny triangulations | Integer weighted-path midpoint marginal | Selected 1×12 case remains a lead; finite mixing evidence still needed |
| Single-scan association | Exact sum over 310294 partial assignments | Calibration instance, not proof of macroscopic multimodality |
| Four-color Potts | Count convolution and capped-partition check | Original spin mass, not an auxiliary conditional slice |
| Ten-spin Ising | All 1024 configurations | Exact for transcribed coefficients, not a quantum-proposal replication |
| HD 73526 | Normalize three published M1s evidences | Historical conditional approximation; sensitivity envelope has no coverage interpretation |

## Source scope

The finite target definitions and figure receipts already in the project provide the starting point. This pass also consulted the Aoki–Takemura author report, Felsner–Heldt arXiv v3, Caputo et al. arXiv v2, Oh–Russell–Sastry primary paper, and Gregory's historical manuscript. The Gregory Table 5 numbers and equation 28 distinguish within-M1s normalization from the model averaging in equation 30. No new data or paper figures were redistributed. The pedigree receipt explicitly flags that its upstream table was not freshly retrieved. Other source locators document the existing provenance rather than asserting a new full-paper audit.

## Next scientific work

Prioritize remaining diagnostic and structure-only lead figures once a matched target and defensible reference can be established. DS6 needs regional topological probabilities rather than a cover-time proxy; Blume–Capel needs a fully specified finite system and histogram reference. Avoid using archived trapped-chain output as posterior truth. For the two combinatorial leads, add and validate the exact intended transition kernel before measuring finite-run exploration. The guide and benchmark pages remain hidden.
