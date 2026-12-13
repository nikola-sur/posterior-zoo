# Four positions, one color — Turing model
# Source: https://doi.org/10.48550/arXiv.1808.04730
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

function physical_logkernel(x)
    return lse([-0.5*sum(abs2,x .- CENTERS[j,:])/0.2^2 for j in 1:4])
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
