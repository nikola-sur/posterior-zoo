# Lattice protein folding
# Source: https://doi.org/10.1214/009053606000000515
# Uniform direction encodings plus self-avoidance and exp(contacts/T). Reflections are distinct. Discrete inference is required; local changes can mix poorly.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(steps,temperature,hydrophobic_pairs)
    direction ~ filldist(Categorical(fill(0.25,4)),18)
    points=[(0,0),(1,0)]
    for d in direction
        x,y=last(points);dx,dy=steps[d]
        push!(points,(x+dx,y+dy))
    end
    positions := reduce(hcat,[[x,y] for (x,y) in points])'
    contacts=sum(abs(points[i][1]-points[j][1])+abs(points[i][2]-points[j][2])==1
                 for (i,j) in hydrophobic_pairs)
    @addlogprob! length(unique(points))==20 ? contacts/temperature : -Inf
    return positions
end
model=target_model(steps,temperature,hydrophobic_pairs)
