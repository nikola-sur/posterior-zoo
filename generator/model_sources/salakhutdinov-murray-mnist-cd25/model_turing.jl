# Joint visible/hidden RBM: marginal visible draws have the published energy law.
using Turing, LinearAlgebra
include(joinpath(@__DIR__,"data_turing.jl"))

@model function frozen_rbm()
    visible ~ filldist(Bernoulli(0.5),784)
    hidden ~ filldist(Bernoulli(0.5),500)
    Turing.@addlogprob! dot(A,visible) + dot(B,hidden) + dot(visible,W*hidden)
end
model = frozen_rbm()
