# Posterior Zoo

A paper-backed visual catalogue of challenging distributions.

Website: https://nikola-sur.github.io/posterior-zoo/

## Local preview

Run `python3 manage.py check --public`, then
`python3 -m http.server 8000 --bind 127.0.0.1 --directory dist`.

## Reproducible calculations

Install `requirements.txt`, then run `python -m unittest discover -s tests`
and `python -m generator.reference_checks --all`.
These finite reference calculations are not sampler benchmarks.

## Model explanations

Each model page includes an introduction and rendered equations. Some complex models retain explicitly identified source-defined ingredients. Run `python generator/model_specifications.py` to rebuild the explanations and `node tests/check_math.cjs` to validate every equation.

## Publication

GitHub Actions validates this snapshot and deploys `dist/` to GitHub Pages.
Read RIGHTS.md and THIRD_PARTY_NOTICES.md for reuse information.
