# Six-petal flower — Turing model
# Source: https://doi.org/10.48550/arxiv.2009.00471
using Turing, LinearAlgebra

function physical_logkernel(x)
    return -0.5*sqrt(sum(abs2,x)) + 3*cos(6*atan(x[2],x[1]))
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
