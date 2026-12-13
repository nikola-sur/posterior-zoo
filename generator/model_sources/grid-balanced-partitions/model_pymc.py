# Full labeled connected partitions; hard population and connectivity constraints.
# Connectivity is discrete; use a discrete proposal preserving both districts.
import numpy as np
import pymc as pm
import pytensor.tensor as pt
from pytensor.compile.ops import wrap_py
from data_pymc import L, LAMBDA, MIN_POP, MAX_POP, EDGES, NEIGHBORS, INITIAL

@wrap_py(itypes=[pt.lvector], otypes=[pt.dscalar])
def partition_weight(label):
    for color in (0,1):
        members = np.flatnonzero(label == color)
        if not MIN_POP <= len(members) <= MAX_POP:
            return np.array(-np.inf)
        seen = {int(members[0])}
        stack = list(seen)
        while stack:
            for neighbor in NEIGHBORS[stack.pop()]:
                if label[neighbor] == color and neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        if len(seen) != len(members):
            return np.array(-np.inf)
    cut_edges = sum(label[a] != label[b] for a,b in EDGES)
    return np.array(cut_edges*np.log(LAMBDA))

with pm.Model() as model:
    label = pm.Bernoulli("label", 0.5, shape=L*L, initval=INITIAL)
    pm.Potential("partition_mass", partition_weight(label))
