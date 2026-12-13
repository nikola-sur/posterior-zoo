# Cauchy location — Turing model
# Source: https://doi.org/
using Turing, LinearAlgebra

function physical_logkernel(x)
    return -sum(log1p.((DAT .- x[1]).^2))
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
