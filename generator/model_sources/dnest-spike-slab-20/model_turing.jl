# Spike and slab — Turing model
# Source: https://doi.org/10.1007/s11222-010-9198-8
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    return lse([-20*log(0.1)-50*sum(abs2,x), log(100)-20*log(0.01)-5000*sum(abs2,x .- 0.031)])
end

physical_coordinates(z) = LOWER + (UPPER-LOWER) .* sigmoid.(z)
function logtarget(z)
    return physical_logkernel(physical_coordinates(z)) +
        sum(log.(UPPER-LOWER) .- softplus.(-z) .- softplus.(z))
end

@model function target_model()
    # A bookkeeping density declares unrestricted coordinates. It is canceled
    # exactly below; it does not add a normal prior to the specified target.
    base = MvNormal(zeros(D), I)
    z ~ base
    @addlogprob! logtarget(z) - logpdf(base, z)
end
