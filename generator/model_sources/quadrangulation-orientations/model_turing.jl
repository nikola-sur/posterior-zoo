# Hourglass orientations of a plane quadrangulation: complete finite target, not an observable calculation.
# Source: https://doi.org/10.46298/dmtcs.1376
# Each configuration gives 58 edge reversals in graph() order: 0 keeps a→b, 1 reverses it. All 243 valid degree-constrained orientations have equal probability.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(states, probabilities)
    # Julia's state_index is 1-based; configuration contains the original state.
    state_index ~ Categorical(probabilities)
    configuration := states[state_index]
    return configuration
end

model = target_model(states, probabilities)
