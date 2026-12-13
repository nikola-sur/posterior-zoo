# Length-weighted lattice triangulations
# Source: https://doi.org/10.1214/14-AAP1033
# The 25 cross-edges (0,left_height[t])→(1,right_height[t]) plus fixed boundary edges specify the full triangulation.
import pymc as pm
import pytensor.tensor as pt
import numpy as np
from data_pymc import n, length_weight, completion_counts, state_count

with pm.Model() as model:
    # A bijective combinatorial index avoids invalid, unbalanced paths.
    path_rank = pm.DiscreteUniform("path_rank", lower=0, upper=state_count-1)
    rank = path_rank
    up_left = pt.as_tensor_variable(np.int64(n))
    table = pt.as_tensor_variable(completion_counts)
    up_steps = []
    for remaining in range(2*n,0,-1):
        first_branch = pt.switch(up_left>0, table[remaining-1,pt.maximum(up_left-1,0)], 0)
        up = pt.cast(rank < first_branch, "int64")
        up_steps.append(up)
        rank = pt.switch(up,rank,rank-first_branch)
        up_left = up_left-up
    left = pt.concatenate([pt.zeros(1,dtype="int64"),pt.cumsum(pt.stack(up_steps))])
    right = pt.arange(2*n+1)-left
    left_height = pm.Deterministic("left_height",left)
    right_height = pm.Deterministic("right_height",right)
    # Constant boundary-edge and cross-edge length terms cancel.
    pm.Potential("length_weight", np.log(length_weight)*pt.sum(pt.abs(left-right)))
