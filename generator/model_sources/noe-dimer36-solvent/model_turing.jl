# Dimer + 36 solvent particles; archived NumPy/MC energy, wall coefficient 200.
# No permutation-label energy. Coordinates alternate x,y by particle.
# Independent formula transcription; https://zenodo.org/records/3242635 (CC BY 4.0).
# Supply distinct initial positions; coincidences have zero density.
using Turing, LinearAlgebra

function logtarget(z)
    p=permutedims(reshape(z,2,38))
    repulsion=zero(eltype(z))
    for row in PAIRS
        r2=sum(abs2,p[row[1],:]-p[row[2],:])
        r2==0 && return -Inf
        repulsion+=(SIGMA^2/r2)^6
    end
    distance=norm(p[1,:]-p[2,:]); q=2*(distance-DIMER_DISTANCE)
    dimer=-0.5*q-25*q^2+10*q^4
    confinement=20*((p[1,1]+p[2,1])^2+p[1,2]^2+p[2,2]^2)
    wall=200*sum(max.(abs.(p).-BOX_HALF_WIDTH,0).^2)
    -(repulsion+dimer+confinement+wall)
end
@model function target_model()
    base=MvNormal(zeros(76),I)
    z ~ base
    # Cancel bookkeeping Gaussian, preserving Cartesian volume measure.
    @addlogprob! logtarget(z)-logpdf(base,z)
end
