# Bird band-reading errors: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1111/biom.12333
# Each configuration gives counts in histories() order. The 120 configurations have equal probability; observed histories all have count 1 and false negatives balance false positives.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import states, probabilities

with pm.Model() as model:
    # The categorical variable selects a complete configuration, not an observable.
    state_index = pm.Categorical("state_index", p=probabilities)
    configuration = pm.Deterministic("configuration", pt.as_tensor_variable(states)[state_index])
