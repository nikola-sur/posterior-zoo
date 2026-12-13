# Multi-object tracking
# Source: https://people.eecs.berkeley.edu/~sastry/pubs/Pdfs%20of%202009/OhMarkov2009.pdf
# Complete joint assignment distribution. Row normalizers are constants; repeated positive assignments have zero probability.
import pymc as pm
import pytensor.tensor as pt
import numpy as np
from data_pymc import probabilities

with pm.Model() as model:
    # Zero denotes a missed detection; 1..16 select observed points.
    assignment = pm.Categorical("assignment", p=probabilities, shape=5,
                                initval=np.zeros(5, dtype="int64"))
    distinct = pt.stack([pt.eq(assignment[i], 0) | pt.eq(assignment[j], 0)
                         | pt.neq(assignment[i], assignment[j])
                         for i in range(5) for j in range(i+1,5)])
    pm.Potential("one_observation_per_target", pt.switch(pt.all(distinct), 0.0, -np.inf))
