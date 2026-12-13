# Rastrigin landscape — Turing model
# Source: https://doi.org/10.1093/mnras/stv1911
using Turing, LinearAlgebra

softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    return -sum(abs2,x)+10*sum(cos.(2*pi.*x))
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
