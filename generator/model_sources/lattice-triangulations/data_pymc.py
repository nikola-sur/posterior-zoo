# Length-weighted lattice triangulations
# Source: https://doi.org/10.1214/14-AAP1033
# The 25 cross-edges (0,left_height[t])→(1,right_height[t]) plus fixed boundary edges specify the full triangulation.
import numpy as np
from math import comb
n = 12
length_weight = 2.0
# Ways to finish a binary path with a specified number of up steps.
completion_counts = np.array([[comb(t,k) if k<=t else 0 for k in range(n+1)]
                             for t in range(2*n+1)], dtype="int64")
state_count = comb(2*n,n)
