# Full physical arrows. Use ice-rule-preserving loop/block proposals;
# single-arrow updates do not connect this support.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function six_vertex()
    horizontal ~ filldist(Bernoulli(0.5), L, L+1)
    vertical ~ filldist(Bernoulli(0.5), L+1, L)
    n_c = 0
    valid = true
    for i in 1:L, j in 1:L
        left, right = horizontal[i,j], 1-horizontal[i,j+1]
        bottom, top = vertical[i,j], 1-vertical[i+1,j]
        valid &= left + right + bottom + top == 2
        n_c += (left == right && bottom == top)
    end
    Turing.@addlogprob! valid ? n_c*log(C_WEIGHT) : -Inf
end
model = six_vertex()
