# Edge–triangle networks
# Source: https://doi.org/10.1214/10-AAP740
# Each of the 21 indicators is an original graph edge. The target is exp((-40 E +24 T)/7).
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(edges, triangles, edge_coefficient, triangle_coefficient)
    # Bernoulli(1/2) is uniform over all labeled graph encodings.
    edge ~ filldist(Bernoulli(0.5), length(edges))
    edge_count = sum(edge)
    triangle_count = sum(edge[a]*edge[b]*edge[c] for (a,b,c) in triangles)
    @addlogprob! edge_coefficient*edge_count + triangle_coefficient*triangle_count
    return edge
end
model = target_model(edges, triangles, edge_coefficient, triangle_coefficient)
