# Full child partition, including label 0 for background. N available parent labels
# impose no truncation; the falling-factorial correction removes label multiplicity.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor.compile.ops import wrap_py
from data_pymc import X, N, H, BACKGROUND, LOG_FACTORIAL

@wrap_py(itypes=[pt.lvector], otypes=[pt.dscalar])
def partition_weight(assignment):
    occupied = np.unique(assignment[assignment > 0])
    result = BACKGROUND[np.sum(assignment == 0)]
    result += LOG_FACTORIAL[N-len(occupied)] - LOG_FACTORIAL[N]
    for label in occupied:
        points = X[assignment == label]
        centered = points-points.mean(axis=0)
        scatter = 0.001*np.eye(2) + centered.T@centered
        result += H[len(points)] - (5+len(points))/2*np.linalg.slogdet(scatter)[1]
    return np.array(result)

with pm.Model() as model:
    assignment = pm.DiscreteUniform("assignment", 0, N, shape=N)
    pm.Potential("collapsed_partition", partition_weight(assignment))
