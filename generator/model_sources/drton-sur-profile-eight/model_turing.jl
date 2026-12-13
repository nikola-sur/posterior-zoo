# SUR profile-likelihood target, not a covariance-marginalized posterior.
# Sources: doi:10.1093/biomet/91.2.383; doi:10.5281/zenodo.23136961.
# Load data_turing.jl first. Density on beta is det(E' E)^(-4).
# The fixed Gram matrix exceeds 0.2 I, ensuring a finite normalizer.
using Turing, LinearAlgebra

@model function target_model()
    beta ~ MvNormal(zeros(2), I)
    c1 = [one(beta[1]), -beta[1], zero(beta[1]), zero(beta[1])]
    c2 = [zero(beta[2]), zero(beta[2]), one(beta[2]), -beta[2]]
    a = dot(c1, GRAM*c1)
    b = dot(c2, GRAM*c2)
    c = dot(c1, GRAM*c2)
    # Cancel the Gaussian reference, retaining flat coefficient measure.
    @addlogprob! -0.5*N*log(a*b-c*c) + dot(beta,beta)/2
end
