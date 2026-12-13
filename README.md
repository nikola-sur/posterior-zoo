# Posterior Zoo

A public, paper-backed visual catalogue of distributions that are difficult to explore globally, for Bayesian researchers, sampler authors and instructors. The catalogue remains sampler-neutral. Read AGENTS.md for scientific standards.

The 160 entries separate documented cases (the internal `vetted` status) from literature leads. These labels are catalogue classifications; each entry has a separately scoped audit. Filters cover subject, geometry, dimension, evidence and download availability. Figures explicitly distinguish posterior mass, conditional views, inputs, summaries and diagnostics.

## Local preview

Run `python3 manage.py check`, then `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist` and open http://127.0.0.1:8000/. No frontend build or dependency installation is required. Relative asset URLs support GitHub Pages project paths.

`dist/index.html`, `dist/app.js` and `dist/style.css` are editable frontend source. Scientific changes belong in `generator/`, with provenance preserved. `docs/figure-inventory.csv` reviews all entries; `docs/figure-review.json` summarizes priorities. Read RIGHTS.md and the per-entry publication review before redistribution.

## Reproduce the new figures

Create a virtual environment and install `requirements.txt`. Run `python generator/improve_figures.py`, `python generator/enrich_figures.py`, `python generator/benchmarks.py`, then `python generator/audit_entries.py`, `python generator/catalogue_audit.py` and `python generator/publication.py --inventory`. Run `python -m unittest discover -s tests`. The figures use exact finite enumeration, analytic Gaussian conditioning and a clearly labeled archived empirical split summary. Values and provenance are in `dist/figure-data/`.

The original full rebuild requires the separately retained local `pigeons-stan-reproducibility.zip`. With that archive available, `python manage.py rebuild` writes `regenerated/` for review. The research archive, raw inputs and support bundles are absent from the public repository. No sampler runs are needed for the new views.

## GitHub Pages

The Pages workflow validates the public snapshot and deploys only `dist/` from `main`. The intended address is https://nikola-sur.github.io/posterior-zoo/. Choose GitHub Actions as the Pages source.

The original private preview remains separate. The local handoff baseline and archive stay in local Git history. `python generator/publication.py --stage public-release` creates a reviewed snapshot in a fresh directory; never push the full local handoff history to the public remote. The public snapshot includes reviewed downloads and source links for withheld implementations.

## Worked examples and benchmark evidence

The Start here and benchmark pages are temporarily hidden from the website; their code and data are retained for later restoration. Old page links return to the catalogue. The preserved Start here page selects ten examples with explicit probability views and provenance. The benchmark explorer exposes all 71 archived NUTS comparison configurations, actual CPU ratios and individual seeds. See docs/benchmark-methods.md for timing conventions, unscored references and interpretation limits. No new sampler runs were performed for this release.

For DS1, `python generator/ds1_reference.py --workdir /tmp/zoo-ds1` optionally fetches upstream reference trees and recomputes the split frequencies. Network access and upstream availability are required; the reference is empirical. Do not add `--mrbayes` unless you intend to run the separate sampling experiment. Raw tree files stay outside the public repository.

## Check ten finite references

Ten entry pages have a **Reproduce the reference** section, expected numeric outputs and a downloadable audit. The Reproducibility filter finds them via **Runnable reference check**. These are reference calculations, not sampler benchmarks; the historical orbital entry only normalizes published approximate evidence.

From a checkout, use Python 3.11+ (validated with 3.14):

```sh
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m generator.reference_checks --all
# Or select one entry and save its computed values:
python -m generator.reference_checks --case hexagon-matchings --output result.json
```

Success prints `PASS` for each case and exits with status 0. A changed value, missing field or changed shape fails the check. Expectations are frozen in `generator/inputs/entry-audits.json`; running a check never updates them. No sampler runs, external data downloads or random seeds are involved. The source functions reconstruct finite targets; the quadrangulation calculation also checks an independent degree-constraint enumeration. See `docs/reference-audit.md` for scope and remaining work.

## Independent entry review

The 2026-12-13 audit covers all 160 entries. Read `docs/independent-audit.md`; downloadable per-entry records are `dist/catalogue-audit.csv` and `dist/catalogue-audit.json`. Citation identity was checked for every entry, scientific presentation was reviewed, eight additional mathematical quantities were independently recomputed, and ten existing reference regressions passed. This does **not** certify all source claims or reproduce all scientific experiments; 142 entries have no new numerical reference check in this pass.

Run `python -m generator.independent_math` for the eight independent calculations. The publication workflow runs the scientific tests and all ten reference recipes before deployment. `manage.py check` also rejects stale audit records when reviewed scientific fields change. Source corrections and individual review notes are stored under `generator/inputs/` and reapplied during a full rebuild.

The frontend uses local system fonts, relative asset URLs and no third-party scripts. It supports keyboard navigation, a skip link, a keyboard-contained mobile filter panel, printable detail pages, citation/permalink copying and visible figure-type labels. Start here and benchmark navigation remain hidden.
