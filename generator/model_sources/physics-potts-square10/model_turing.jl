# Ten-color Potts model
# Source: https://arxiv.org/abs/cond-mat/0206333
# Full 20×20 periodic ten-color configuration. Coupling 1.42 equals the paper's 2β convention at β=0.71; no auxiliary field.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function target_model(side,n_sites,bonds,n_colors,coupling)
    # Julia color labels are 1..10, matching the paper.
    color ~ filldist(Categorical(fill(1/n_colors,n_colors)),n_sites)
    @addlogprob! coupling*sum(color[a]==color[b] for (a,b) in bonds)
    lattice := permutedims(reshape(color,side,side))
    return lattice
end
model=target_model(side,n_sites,bonds,n_colors,coupling)
