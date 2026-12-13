# Project brief

The goal is a public, paper-backed visual catalogue of distributions that are hard to explore globally. The audience includes Bayesian researchers choosing experiments, sampler authors and instructors. The inspiration is Surjanovic and Bingham's Virtual Library of Simulation Experiments at SFU. Make browsing useful across disciplines and geometries. Keep the catalogue sampler-neutral. Pigeons versus Stan is one application.

## Start here

Read README.md, run python manage.py check and open a local preview. Check gallery filters, search, save, detail navigation, alternate figures and downloads on desktop and narrow screens. Preserve a baseline. The current milestone is a local handoff. Wait for the user to start the scientific expansion. Keep the private preview and any future public release separate. Review licensing before redistribution.

## Scientific priorities for the next milestone

The key figure is the most important part of each entry. Start with an inventory of all 160 entries. At handoff 27 lead with density, likelihood or draws, 24 with mass or marginals, 14 with published summaries, 41 with structure or inputs and 54 with diagnostics. There are 174 views, 94 Stan programs, 55 data files and 29 support bundles. Separate vetted cases from literature leads. Preserve filters by subject, geometry, dimension, evidence and availability.

Prioritize replacing diagnostic-only figures with informative posterior views. Keep useful diagnostics as secondary views. Prefer exact normalized marginals, enumerated probability mass, independent reference draws or appropriately validated archived samples. For phylogenetic cases consider split frequencies and tree islands. For physics consider order-parameter distributions. For orbits consider period aliases and joint marginals. Show why exploration is hard. A conditional slice can hide or exaggerate mass. Label fixed coordinates, transformations, provenance, sample quality and uncertainty. Never present a schematic, initialization, likelihood slice or trapped chain as a posterior sample. Keep the distinction between constructed targets and applied posteriors.

Each page should connect the figure to scientific background, a specific target, original paper and data, difficulty evidence, implementation and reproducibility notes. Verify fidelity against primary sources. Record exact citations, license, parameters, seed and generation commands. Track missing evidence explicitly. Some Stan programs compute exact sums or local transitions and some require native code. Avoid describing these as standalone NUTS benchmarks. Compare algorithms on matched costs and meaningful global observables with defensible references. Keep ties and inconclusive results visible.
