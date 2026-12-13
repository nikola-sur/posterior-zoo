# A discrete calendar-date posterior, not a continuous Stan surrogate.
import pymc as pm
import pytensor.tensor as pt
from data_pymc import LOW, HIGH, MEAN, SD, AGE

with pm.Model() as model:
    year = pm.DiscreteUniform("year", lower=LOW, upper=HIGH)
    pm.Normal("radiocarbon_age", mu=pt.as_tensor_variable(MEAN)[year-LOW],
              sigma=pt.as_tensor_variable(SD)[year-LOW], observed=AGE)
