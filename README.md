# Posterior Zoo

A paper-backed visual catalogue of challenging distributions.

Website: https://nikola-sur.github.io/posterior-zoo/

## Local preview

Run `python3 manage.py check --public`, then
`python3 -m http.server 8000 --bind 127.0.0.1 --directory dist`.

## Model code and data

Each model page provides language tabs for the available implementations, with model definitions and fixed inputs shown separately. Copy the code and data directly into your preferred framework. These tabs do not include sampling drivers or CSV-export scripts. Implementations are still being added; unavailable definitions are explicitly identified.

Save each pair using the filenames shown in its tab. Some data definitions fetch and verify original source inputs; Stan preparation files named `data_stan.py` expose a `STAN_DATA` dictionary instead of bundled JSON. Required native libraries and coordinate conventions are stated in the code.

The current definitions were checked with CmdStan 2.40, Turing 0.49 (Julia 1.13) and PyMC 6.5. These checks verify model construction and target calculations, not convergence of a particular sampler.

## Reproducible calculations

Install `requirements.txt`, then run `python -m unittest discover -s tests`
and `python -m generator.reference_checks --all`.
These finite reference calculations are not sampler benchmarks.

## Model explanations

Each model page includes an introduction and rendered equations. Some complex models retain explicitly identified source-defined ingredients. Run `python generator/model_specifications.py` to rebuild the explanations and `node tests/check_math.cjs` to validate every equation.

## Publication

GitHub Actions validates this snapshot and deploys `dist/` to GitHub Pages.
Read RIGHTS.md and THIRD_PARTY_NOTICES.md for reuse information.

## Citation and attribution

When using this catalogue’s implementations, figures or explanations, cite both Posterior Zoo and the original model/paper/data sources listed on the relevant entry. The catalogue citation does not replace the original researchers’ work.

Surjanovic, N. (2026). *Posterior Zoo: A visual catalogue of challenging distributions* [Website and software]. https://nikola-sur.github.io/posterior-zoo/

```bibtex
@misc{surjanovic2026posteriorzoo,
  author = {Surjanovic, Nikola},
  title = {{Posterior Zoo}: A visual catalogue of challenging distributions},
  year = {2026},
  howpublished = {Website and software},
  url = {https://nikola-sur.github.io/posterior-zoo/}
}
```

See CITATION.cff for machine-readable metadata. For reproducibility, also record the implementation filename and repository commit you used.
