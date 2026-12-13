# Pedigree genotypes: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1186/1297-9686-33-4-337
# Each configuration contains mother, father and untyped-child genotypes: 0=aa,1=Aa,2=AA. Weights include founder allele frequency 0.75 and 17 AA plus 17 Aa observed offspring.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import states, probabilities

with pm.Model() as model:
    # The categorical variable selects a complete configuration, not an observable.
    state_index = pm.Categorical("state_index", p=probabilities)
    configuration = pm.Deterministic("configuration", pt.as_tensor_variable(states)[state_index])
