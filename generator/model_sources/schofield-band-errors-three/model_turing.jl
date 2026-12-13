# Bird band-reading errors: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1111/biom.12333
# Each configuration gives counts in histories() order. The 120 configurations have equal probability; observed histories all have count 1 and false negatives balance false positives.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(states, probabilities)
    # Julia's state_index is 1-based; configuration contains the original state.
    state_index ~ Categorical(probabilities)
    configuration := states[state_index]
    return configuration
end

model = target_model(states, probabilities)
