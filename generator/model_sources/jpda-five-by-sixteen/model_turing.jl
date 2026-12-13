# Multi-object tracking
# Source: https://people.eecs.berkeley.edu/~sastry/pubs/Pdfs%20of%202009/OhMarkov2009.pdf
# Complete joint assignment distribution. Row normalizers are constants; repeated positive assignments have zero probability.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(probabilities)
    assignment_index = Vector{Int}(undef,5)
    for i in 1:5
        assignment_index[i] ~ Categorical(probabilities[i,:])
    end
    # Convert Julia's 1-based categories to 0=missed, 1..16=observation.
    assignment := assignment_index .- 1
    positive = filter(>(0), assignment)
    @addlogprob! length(unique(positive)) == length(positive) ? 0.0 : -Inf
    return assignment
end
model = target_model(probabilities)
