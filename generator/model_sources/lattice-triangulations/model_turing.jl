# Length-weighted lattice triangulations
# Source: https://doi.org/10.1214/14-AAP1033
# The 25 cross-edges (0,left_height[t])→(1,right_height[t]) plus fixed boundary edges specify the full triangulation.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

function cross_edges(rank,n,completion_counts)
    left,right = [0],[0]
    up_left=n
    for remaining in 2*n:-1:1
        first_branch=up_left>0 ? completion_counts[remaining,up_left] : 0
        up=rank<first_branch
        rank=up ? rank : rank-first_branch
        up_left-=Int(up)
        push!(left,last(left)+Int(up));push!(right,last(right)+Int(!up))
    end
    return left,right
end

@model function target_model(n,length_weight,completion_counts,state_count)
    # Each integer corresponds to exactly one of the balanced paths.
    path_rank ~ DiscreteUniform(0,state_count-1)
    left,right=cross_edges(path_rank,n,completion_counts)
    left_height := left
    right_height := right
    @addlogprob! log(length_weight)*sum(abs.(left.-right))
    return (left_height=left,right_height=right)
end
model=target_model(n,length_weight,completion_counts,state_count)
