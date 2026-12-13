# Full labeled partitions with hard population and connectivity constraints.
# Use discrete proposals preserving both districts; no smooth gradient exists.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

function partition_weight(label)
    for color in 0:1
        members = findall(==(color), label)
        MIN_POP <= length(members) <= MAX_POP || return -Inf
        seen = Set([first(members)])
        stack = collect(seen)
        while !isempty(stack)
            for neighbor in NEIGHBORS[pop!(stack)]
                if label[neighbor] == color && !(neighbor in seen)
                    push!(seen,neighbor); push!(stack,neighbor)
                end
            end
        end
        length(seen) == length(members) || return -Inf
    end
    return count(label[a] != label[b] for (a,b) in EDGES)*log(LAMBDA)
end

@model function grid_partitions()
    label ~ filldist(Bernoulli(0.5), L*L)
    Turing.@addlogprob! partition_weight(label)
end
model = grid_partitions()
