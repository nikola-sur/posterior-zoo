# XY spin windings — Turing model
# Source: https://doi.org/10.1088/1367-2630/add7fd
using Turing, LinearAlgebra

# Gaussian CDF coordinates push the normal density to angular Haar measure.
angles(z) = 2*pi .* cdf.(Normal(), z)
physical_angles(z) = [t > pi ? t-2*pi : t for t in angles(z)]

@model function target_model()
    z ~ MvNormal(zeros(D), I)
    theta = angles(z)
    @addlogprob! (sum(cos.(theta-theta[RIGHT])) +
                  sum(cos.(theta-theta[UP]))) / TEMPERATURE
end
