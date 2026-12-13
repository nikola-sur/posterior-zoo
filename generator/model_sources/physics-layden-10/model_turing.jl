# Ten-spin Ising chain — Turing model
# Source: https://doi.org/10.1038/s41586-023-06095-4
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

# Physical spins are conditionally independent given z. This returns P(spin=+1).
spin_probabilities(z) = sigmoid.(2 .* (B+L*z))

@model function target_model()
    z ~ MvNormal(zeros(D), I)
    eta = B+L*z
    @addlogprob! sum(lse([v, -v]) for v in eta)
end
