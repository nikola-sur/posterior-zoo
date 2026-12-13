# Two-storey stiffness — Turing model
# Source: https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)
using Turing, LinearAlgebra

function logtarget(z)
    k,m1,m2 = 29.7e6,16500.0,16100.0
    tr = k/m1*(exp(z[1])+(1+m1/m2)*exp(z[2]))
    det = k^2/(m1*m2)*exp(sum(z))
    high = (tr+sqrt(tr^2-4*det))/2
    low = det/high
    return -128*((low/(2*pi*3.13)^2-1)^2+(high/(2*pi*9.83)^2-1)^2) -
        0.5*((z[1]-DAT[1])^2/DAT[2]^2+(z[2]-DAT[3])^2/DAT[4]^2)
end

# z contains log stiffness multipliers; physical multipliers are exp.(z).
physical_coordinates(z) = exp.(z)

@model function target_model()
    # A bookkeeping density declares unrestricted coordinates. It is canceled
    # exactly below; it does not add a normal prior to the specified target.
    base = MvNormal(zeros(D), I)
    z ~ base
    @addlogprob! logtarget(z) - logpdf(base, z)
end
