# Forbidden-diagonal tables: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1080/00949650410001690079
# Each configuration is a nine-cell count table in row-major order. Both unit-margin, diagonal-zero tables have equal probability.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import states, probabilities

with pm.Model() as model:
    # The categorical variable selects a complete configuration, not an observable.
    state_index = pm.Categorical("state_index", p=probabilities)
    configuration = pm.Deterministic("configuration", pt.as_tensor_variable(states)[state_index])
