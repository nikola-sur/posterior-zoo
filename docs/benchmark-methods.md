# Reading the benchmark evidence

The public explorer exports 71 CPU-calibrated configurations for 69 targets from the existing handoff results. There are 57 scored configurations (55 distinct targets); 14 have no defensible scored reference. Fifteen configurations tie numerically at tolerance 1e-12. Centered and noncentered controls remain separate. The wider archive has paired experiments on 89 entries, including deterministic calculations and native local transitions that are not NUTS benchmarks.

## Quantities and costs

Scores are medians across four independent seeds for the stated scientific observable. A vector reference uses half L1 across coordinates; other losses use the stated scalar units. Errors from different rows cannot be pooled or ranked on a common scale. A tie can reflect shared failure to leave an initial basin. Reference quality may be exact, numerical, empirical or approximate; inspect the reference note and catalogue limitations.

CPU time includes NUTS warmup and sampling, and all Pigeons replicas and adaptation in a warm Julia process. Compilation, startup and the additional calibration pilot are excluded. NUTS lengths were calibrated from measured pilot and Pigeons costs; bounds and changing per-step costs prevent exact equality. The explorer defaults to a factor-of-two realized median cost window and provides a stricter factor-of-1.25 option. Neither filter establishes equal hardware-independent work.

Each expanded result shows all eight seed records, estimates, errors, retained draw counts, CPU seconds and NUTS divergences. Ranges or four runs are not confidence intervals. No significance test or universal sampler winner is claimed. Published reference uncertainty is not incorporated into the archived error numbers.

## Reproduction

Run `python3 generator/benchmarks.py` using only the standard library. The frozen CSVs in `generator/inputs/benchmarks/` retain original comparisons and their per-seed numerical records. The exporter asserts that the eight runs reproduce each exported CPU and error median, so units, parameterization controls and seed matching cannot silently drift. The public JSON and CSV contain no raw posterior coordinates.

No new sampling, rescoring, significance testing or scientific reference certification was performed for this export. A future experiment should prerecord its observable and tolerance, validate a global reference, report all computational overheads separately, and retain multiple budgets and independent initializations. The archived software versions are recorded in benchmarks.json.

## Unit-label correction

Four original vector-loss rows were already exported as total variation on the 0–1 scale, but their inherited label still said “times 100.” The public JSON and CSV correct that label to “total variation (0–1)”; numeric scores are unchanged. The frozen input retains the original label for auditability.
