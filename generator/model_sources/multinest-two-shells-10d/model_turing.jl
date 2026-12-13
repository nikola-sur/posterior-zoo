# Two Gaussian shells — Turing model
# Source: https://doi.org/10.1111/j.1365-2966.2009.14548.x
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    rest = sum(abs2,x[2:end])
    a = sqrt((x[1]+3.5)^2+rest)
    b = sqrt((x[1]-3.5)^2+rest)
    return lse([-50*(a-2)^2,-50*(b-2)^2])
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
