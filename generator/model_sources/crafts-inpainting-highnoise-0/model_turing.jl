# Gaussian-mixture inpainting — Turing model
# Source: https://doi.org/10.1109/OJSP.2025.3597867
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

function logtarget(z)
    parts = [begin
        residual = z-MEANS[j,:]
        log(WEIGHTS[j])-0.5*LOGDET[j]-0.5*dot(residual,PRECISION[j]*residual)
    end for j in 1:3]
    return lse(parts)-0.5*sum(abs2,(Y-z[IDX])./5)
end

@model function target_model()
    # A bookkeeping density declares unrestricted coordinates. It is canceled
    # exactly below; it does not add a normal prior to the specified target.
    base = MvNormal(zeros(D), I)
    z ~ base
    @addlogprob! logtarget(z) - logpdf(base, z)
end
