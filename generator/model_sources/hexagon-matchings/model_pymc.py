# Hexagon matchings: complete finite target, not an observable calculation.
# Source: https://arxiv.org/abs/1404.4249
# Each configuration is a 0/1 indicator for each edge in graph(). All 463 perfect or near-perfect matchings have equal probability.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import states, probabilities

with pm.Model() as model:
    # The categorical variable selects a complete configuration, not an observable.
    state_index = pm.Categorical("state_index", p=probabilities)
    configuration = pm.Deterministic("configuration", pt.as_tensor_variable(states)[state_index])
