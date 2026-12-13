# Squared-difference inversion — Turing model
# Source: https://doi.org/10.1137/21M1397416
using Turing, LinearAlgebra

function physical_logkernel(x)
    return -0.5*(sum(abs2,x)+(4.2297-(x[1]-x[2])^2)^2)
end

physical_coordinates(z) = z
logtarget(z) = physical_logkernel(z)

@model function target_model()
    # A bookkeeping density declares unrestricted coordinates. It is canceled
    # exactly below; it does not add a normal prior to the specified target.
    base = MvNormal(zeros(D), I)
    z ~ base
    @addlogprob! logtarget(z) - logpdf(base, z)
end
