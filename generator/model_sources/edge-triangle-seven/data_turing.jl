# Edge–triangle networks
# Source: https://doi.org/10.1214/10-AAP740
# Each of the 21 indicators is an original graph edge. The target is exp((-40 E +24 T)/7).
n_vertices = 7
edges = [(a,b) for a in 0:6 for b in a+1:6]
lookup = Dict(edge=>i for (i,edge) in enumerate(edges))
triangles = [(lookup[(a,b)],lookup[(a,c)],lookup[(b,c)])
             for a in 0:6 for b in a+1:6 for c in b+1:6]
edge_coefficient, triangle_coefficient = -40/7, 24/7
