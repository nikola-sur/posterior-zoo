# Edge–triangle networks
# Source: https://doi.org/10.1214/10-AAP740
# Each of the 21 indicators is an original graph edge. The target is exp((-40 E +24 T)/7).
import pymc as pm
import pytensor.tensor as pt
from data_pymc import edges, triangles, edge_coefficient, triangle_coefficient

with pm.Model() as model:
    # Bernoulli(1/2) supplies a constant counting-measure weight on all graphs.
    edge = pm.Bernoulli("edge", p=0.5, shape=len(edges))
    edge_count = pt.sum(edge)
    triangle_count = pt.sum(pt.prod(edge[triangles], axis=1))
    pm.Potential("graph_weight", edge_coefficient*edge_count
                 + triangle_coefficient*triangle_count)
