# Validation of the second public update

- Eight scientific tests pass, including independent explicit-spin enumeration for a small Potts target, archived Ising reference checks, numerical integration of the Gaussian-mixture marginal, rational pedigree constraints and alias sensitivity bounds.
- Full rebuild from the locally preserved research archive succeeds: 160 entries and 377 local assets checked. The three new figure files match the full rebuild byte for byte.
- Public snapshot checks pass: 160 entries, 182 views, 28 Stan programs, 27 data inputs and eleven figure-value exports. No support ZIPs or research archive are included.
- Every one of the 71 benchmark configurations has eight seed records. Their CPU and error medians reproduce the archived values. Four outdated total-variation labels were corrected without changing scores.
- Browser checks cover desktop and 390px mobile layouts; benchmark target/cost/reference filters, numerical ties, missing references, shared URLs across reloads, guide navigation, new implementation display, saved entries and figure-value discovery. No JavaScript errors or horizontal page overflow were observed in these checks.

These checks validate calculations, exports and interface behavior. They do not establish that every literature lead is a faithful benchmark, resolve all upstream licenses, or independently certify the convergence of archived reference chains. No new sampler jobs were run.

## Ten-reference update

- Eleven scientific tests pass; new checks independently enumerate Q1 binary orientations and confirm that output-shape changes and lost rare-state probabilities fail validation.
- All ten reference recipes pass both in the working tree and from the isolated public snapshot, using the installed pinned dependencies. The public runner needs no private archive or raw input bundle. Fresh dependency installation on other platforms was not tested.
- The public snapshot has 160 entries and 264 validated assets, including ten expected-result/audit JSON files. Source and publication checks retain the reviewed download allowlist.
- Browser checks cover the new filter (ten results), search, detail navigation, saving/removing an entry, alternate figures, expanded reproduction instructions and the hidden benchmark route. At a 390px viewport, code blocks scroll internally and the document does not overflow. No JavaScript console errors were observed.
- No plots or sampler results were regenerated in this pass. Two literature leads remain leads, and the orbital evidence remains labeled approximate.
