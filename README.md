# Posterior Zoo

A paper-backed visual catalogue of challenging distributions.

Website: https://nikola-sur.github.io/posterior-zoo/

## Local preview

Run `python3 manage.py check --public`, then
`python3 -m http.server 8000 --bind 127.0.0.1 --directory dist`.

## Generate samples

Each model page offers the tested frameworks available for that exact target. Download a standalone program from **Generate samples**, install its listed dependencies and run the displayed command. Model inputs are embedded and output is a CSV of full states/parameters. MCMC output may mix poorly; these targets are deliberately difficult. Direct samplers are labeled separately.

Some entries still lack complete runnable implementations. Source links remain available; a reference expectation calculator is not offered as a sampler.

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
