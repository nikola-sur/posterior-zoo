# Four-color Potts model — Turing model
# Source: https://doi.org/10.48550/arXiv.2110.10801
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

# Given z, the physical colors of all NSITES sites are conditionally independent
# categorical variables with these four probabilities (color labels 1 through 4).
function color_probabilities(z)
    field = sqrt(2*BETA/(NSITES-1)) * (Q*z)
    return exp.(field .- lse(field))
end

@model function target_model()
    z ~ MvNormal(zeros(D), I)
    field = sqrt(2*BETA/(NSITES-1)) * (Q*z)
    @addlogprob! NSITES * (lse(field)-log(4))
end
