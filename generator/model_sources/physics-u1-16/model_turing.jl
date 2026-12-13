# Compact U(1) gauge field — Turing model
# Source: https://doi.org/10.1103/PhysRevLett.125.121601
using Turing, LinearAlgebra

# Gaussian CDF coordinates push the normal density to angular Haar measure.
angles(z) = 2*pi .* cdf.(Normal(), z)
physical_angles(z) = [t > pi ? t-2*pi : t for t in angles(z)]

@model function target_model()
    z ~ MvNormal(zeros(D), I)
    theta = angles(z)
    # Horizontal links first, then vertical links; each group is row-major.
    h, v = theta[1:V], theta[V+1:2*V]
    plaquette = h + v[RIGHT] - h[UP] - v
    @addlogprob! BETA * sum(cos.(plaquette))
end
