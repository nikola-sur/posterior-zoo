# Unequal Gaussian mixture — Turing model
# Source: https://doi.org/10.48550/arxiv.2504.08916
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

function physical_logkernel(x)
    variance = range(0.01,0.20;length=16)
    return lse([log(2)-0.5*sum((x .+ 5.25).^2 ./ variance),
                -0.5*sum((x .- 5.25).^2 ./ reverse(variance))])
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
