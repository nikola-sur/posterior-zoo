"""Exact current catalogue reconstruction: deterministic Ricker with Poisson noise.
Process noise is zero; observation noise remains. Chaotic rounding matters.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor import scan
from data_pymc import COUNTS, INITIAL_POPULATION, OBSERVATION_SCALE, LOG_R_LOW, LOG_R_HIGH

def build_model():
    with pm.Model() as model:
        log_r=pm.Uniform("log_r",LOG_R_LOW,LOG_R_HIGH)
        def step(previous,rate): return previous+rate-pt.exp(previous)
        log_n,_=scan(step,outputs_info=pt.as_tensor_variable(np.log(INITIAL_POPULATION)),non_sequences=[log_r],n_steps=len(COUNTS),strict=True)
        pm.Poisson("counts",mu=OBSERVATION_SCALE*pt.exp(log_n),observed=COUNTS)
    return model
