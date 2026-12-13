"""Four unknown sensors and two fixed anchors. All fourteen observed/non-observed edges contribute.

Model definition only. Fixed inputs are in data_pymc.py.
"""
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import FIRST, SECOND, MEASURED, ANCHORS, PRIOR_SD, DETECTION_SCALE, DISTANCE_SD


def build_model():
    with pm.Model() as model:
        coordinates = pm.Normal("coordinates", 0, PRIOR_SD, shape=(4, 2))
        positions = pt.concatenate([coordinates, ANCHORS], axis=0)
        delta = positions[FIRST] - positions[SECOND]
        squared_distance = pt.sum(delta**2, axis=1)
        log_detect = -squared_distance / (2 * DETECTION_SCALE**2)
        observed = MEASURED > 0
        pm.Potential("network", pt.sum(log_detect[observed]) +
                     pt.sum(pt.log(-pt.expm1(log_detect[~observed]))))
        pm.Normal("distances", pt.sqrt(squared_distance[observed]), DISTANCE_SD,
                  observed=MEASURED[observed])
    return model
