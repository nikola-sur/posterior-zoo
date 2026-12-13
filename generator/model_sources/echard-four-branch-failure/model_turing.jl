# Gaussian inputs conditioned on four-branch failure, in original x coordinates.
# Source: Echard et al. (2011), doi:10.1016/j.strusafe.2011.01.002.
# Load data_turing.jl first. Hard support: start inside failure, e.g. x=[3,3].
# Local samplers may fail to explore all failure branches.
using Turing, LinearAlgebra

@model function target_model(offset=OFFSET, curvature=CURVATURE)
    x ~ MvNormal(zeros(2), I)
    u := (x[1] + x[2]) / sqrt(2.0)
    v := (x[1] - x[2]) / sqrt(2.0)
    if !(abs(v) >= offset || abs(u) >= offset + curvature*v^2)
        @addlogprob! -Inf
    end
end
