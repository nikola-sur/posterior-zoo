# Twenty Gaussian peaks — Turing model
# Source: https://doi.org/10.1214/009053606000000515
using Turing, LinearAlgebra

function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end

function physical_logkernel(x)
    return lse([-50*((x[1]-DAT[2*j-1])^2+(x[2]-DAT[2*j])^2) for j in 1:20])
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
