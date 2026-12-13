# Order-three Latin squares: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1002/(SICI)1520-6610(1996)4:6%3C405::AID-JCD3%3E3.0.CO;2-J
# Each configuration is the nine cells in row-major order, using symbols 0,1,2. All 12 labeled squares have equal probability.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import states, probabilities

with pm.Model() as model:
    # The categorical variable selects a complete configuration, not an observable.
    state_index = pm.Categorical("state_index", p=probabilities)
    configuration = pm.Deterministic("configuration", pt.as_tensor_variable(states)[state_index])
