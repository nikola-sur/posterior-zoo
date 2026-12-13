# Hourglass orientations of a plane quadrangulation: complete finite target, not an observable calculation.
# Source: https://doi.org/10.46298/dmtcs.1376
# Each configuration gives 58 edge reversals in graph() order: 0 keeps a→b, 1 reverses it. All 243 valid degree-constrained orientations have equal probability.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import states, probabilities

with pm.Model() as model:
    # The categorical variable selects a complete configuration, not an observable.
    state_index = pm.Categorical("state_index", p=probabilities)
    configuration = pm.Deterministic("configuration", pt.as_tensor_variable(states)[state_index])
