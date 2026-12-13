# One-tree CFN posterior with a uniform prior over all 15 unrooted topologies.
# Use a discrete update for topology alongside a continuous branch-length kernel.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from data_pymc import FREQUENCY, RATE, CHANGED

with pm.Model() as model:
    topology = pm.Categorical("topology", p=np.full(15, 1/15))
    branch = pm.Exponential("branch", lam=RATE, shape=7)
    # Stable transition probabilities, even for very short branches.
    flip = -pt.expm1(-2*branch)/2
    changed = pt.as_tensor_variable(CHANGED)[topology]
    log_terms = pt.sum(pt.where(changed, pt.log(flip), pt.log1p(-flip)), axis=2)
    # Sum the eight internal assignments; the middle root has probability 1/2.
    log_probability = pm.math.logsumexp(log_terms, axis=1) - np.log(2)
    pm.Potential("alignment", pt.sum(FREQUENCY * log_probability))
