# Edge–triangle networks
# Source: https://doi.org/10.1214/10-AAP740
# Each of the 21 indicators is an original graph edge. The target is exp((-40 E +24 T)/7).
import numpy as np
from itertools import combinations
n_vertices = 7
edges = list(combinations(range(n_vertices),2))
lookup = {edge:i for i,edge in enumerate(edges)}
triangles = np.array([(lookup[a,b],lookup[a,c],lookup[b,c])
                     for a,b,c in combinations(range(n_vertices),3)], dtype="int64")
edge_coefficient, triangle_coefficient = -40/7, 24/7
