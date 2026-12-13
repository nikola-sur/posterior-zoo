# Forbidden-diagonal tables: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1080/00949650410001690079
# Each configuration is a nine-cell count table in row-major order. Both unit-margin, diagonal-zero tables have equal probability.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(states, probabilities)
    # Julia's state_index is 1-based; configuration contains the original state.
    state_index ~ Categorical(probabilities)
    configuration := states[state_index]
    return configuration
end

model = target_model(states, probabilities)
