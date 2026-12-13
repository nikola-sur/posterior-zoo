# Conditional Mt law on integer histories; use constraint-aware block proposals.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function auckland()
    free_count ~ filldist(DiscreteUniform(0, TOTAL), 7)
    counts := BASE + H * free_count
    if any(counts .< 0)
        Turing.@addlogprob! -Inf
    else
        Turing.@addlogprob! -sum(LOG_FACTORIAL[counts .+ 1])
    end
end
model = auckland()
