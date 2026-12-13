# Validation of the second public update

- Eight scientific tests pass, including independent explicit-spin enumeration for a small Potts target, archived Ising reference checks, numerical integration of the Gaussian-mixture marginal, rational pedigree constraints and alias sensitivity bounds.
- Full rebuild from the locally preserved research archive succeeds: 160 entries and 377 local assets checked. The three new figure files match the full rebuild byte for byte.
- Public snapshot checks pass: 160 entries, 182 views, 28 Stan programs, 27 data inputs and eleven figure-value exports. No support ZIPs or research archive are included.
- Every one of the 71 benchmark configurations has eight seed records. Their CPU and error medians reproduce the archived values. Four outdated total-variation labels were corrected without changing scores.
- Browser checks cover desktop and 390px mobile layouts; benchmark target/cost/reference filters, numerical ties, missing references, shared URLs across reloads, guide navigation, new implementation display, saved entries and figure-value discovery. No JavaScript errors or horizontal page overflow were observed in these checks.

These checks validate calculations, exports and interface behavior. They do not establish that every literature lead is a faithful benchmark, resolve all upstream licenses, or independently certify the convergence of archived reference chains. No new sampler jobs were run.
