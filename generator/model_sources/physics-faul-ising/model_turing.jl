# Ising magnetization
# Source: https://doi.org/10.1088/1367-2630/add7fd
# Full 64×64 periodic Ising configuration, J=1, h=0, β=1. The uniform binary encoding contributes only a constant.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(side,n_sites,bonds,beta)
    bit ~ filldist(Bernoulli(0.5),n_sites)
    spin := 2 .* bit .- 1
    @addlogprob! beta*sum(spin[a]*spin[b] for (a,b) in bonds)
    lattice := permutedims(reshape(spin,side,side))
    return lattice
end
model=target_model(side,n_sites,bonds,beta)
