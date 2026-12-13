# Many-well distribution — Turing model
# Source: https://doi.org/10.48550/arxiv.2208.01893
using Turing, LinearAlgebra

function physical_logkernel(x)
    u = x[1:2:end]
    return sum(-u.^4 .+ 6 .*u.^2 .+ 0.5 .*u) - 0.5*sum(abs2,x[2:2:end])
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
