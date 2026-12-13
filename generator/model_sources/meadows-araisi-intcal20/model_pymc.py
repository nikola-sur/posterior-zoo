# Continuous-year catalogue reconstruction; this is not the full OxCal program.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import DATA

with pm.Model() as model:
    year = pm.Uniform("year", lower=1, upper=1950, initval=833)
    age = 1950 - year + np.asarray(DATA["gap"])
    lo = pt.cast(pt.floor(age), "int64")
    weight = age - lo
    mean = pt.as_tensor_variable(np.asarray(DATA["cal_mu"]))
    sd = pt.as_tensor_variable(np.asarray(DATA["cal_sd"]))
    mu = (1-weight)*mean[lo] + weight*mean[lo+1]
    curve_sd = (1-weight)*sd[lo] + weight*sd[lo+1]
    pm.Normal("radiocarbon_age", mu=mu,
              sigma=pt.sqrt(curve_sd**2 + np.asarray(DATA["r_sd"])**2),
              observed=np.asarray(DATA["r_mean"]))
