# Posterior Zoo

A public, paper-backed visual catalogue of distributions that are difficult to explore globally, for Bayesian researchers, sampler authors and instructors. The catalogue remains sampler-neutral. Read AGENTS.md for scientific standards.

The 160 entries separate vetted cases from literature leads. Filters cover subject, geometry, dimension, evidence and download availability. Figures explicitly distinguish posterior mass, conditional views, inputs, summaries and diagnostics.

## Local preview

Run `python3 manage.py check`, then `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist` and open http://127.0.0.1:8000/. No frontend build or dependency installation is required. Relative asset URLs support GitHub Pages project paths.

`dist/index.html`, `dist/app.js` and `dist/style.css` are editable frontend source. Scientific changes belong in `generator/`, with provenance preserved. `docs/figure-inventory.csv` reviews all entries; `docs/figure-review.json` summarizes priorities. Read RIGHTS.md and the per-entry publication review before redistribution.

## Reproduce the new figures

Create a virtual environment and install `requirements.txt`. Run `python generator/improve_figures.py`, then `python generator/publication.py --inventory`. Run `python -m unittest discover -s tests`. The figures use exact finite enumeration, analytic Gaussian conditioning and a clearly labeled archived empirical split summary. Values and provenance are in `dist/figure-data/`.

The original full rebuild requires the separately retained local `pigeons-stan-reproducibility.zip`. With that archive available, `python manage.py rebuild` writes `regenerated/` for review. The research archive, raw inputs and support bundles are absent from the public repository. No sampler runs are needed for the new views.

## GitHub Pages

The Pages workflow validates the public snapshot and deploys only `dist/` from `main`. The intended address is https://nikola-sur.github.io/posterior-zoo/. Choose GitHub Actions as the Pages source.

The original private preview remains separate. The local handoff baseline and archive stay in local Git history. `python generator/publication.py --stage public-release` creates a reviewed snapshot in a fresh directory; never push the full local handoff history to the public remote. The public snapshot includes reviewed downloads and source links for withheld implementations.
