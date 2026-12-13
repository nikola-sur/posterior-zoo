# Hexagon matchings: complete finite target, not an observable calculation.
# Source: https://arxiv.org/abs/1404.4249
# Each configuration is a 0/1 indicator for each edge in graph(). All 463 perfect or near-perfect matchings have equal probability.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(states, probabilities)
    # Julia's state_index is 1-based; configuration contains the original state.
    state_index ~ Categorical(probabilities)
    configuration := states[state_index]
    return configuration
end

model = target_model(states, probabilities)
