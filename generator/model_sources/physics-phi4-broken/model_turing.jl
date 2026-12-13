# Broken-symmetry φ⁴ field — Turing model
# Source: https://doi.org/10.1103/PhysRevD.108.114501
using Turing, LinearAlgebra

function physical_logkernel(x)
    return dot(x,x[RIGHT])+dot(x,x[UP])-0.956*sum(abs2,x)-0.022*sum(x.^4)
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
