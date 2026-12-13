# Pedigree genotypes: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1186/1297-9686-33-4-337
# Each configuration contains mother, father and untyped-child genotypes: 0=aa,1=Aa,2=AA. Weights include founder allele frequency 0.75 and 17 AA plus 17 Aa observed offspring.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(states, probabilities)
    # Julia's state_index is 1-based; configuration contains the original state.
    state_index ~ Categorical(probabilities)
    configuration := states[state_index]
    return configuration
end

model = target_model(states, probabilities)
