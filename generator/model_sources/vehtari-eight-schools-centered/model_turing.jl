# Eight schools — Turing model
# Source: https://doi.org/10.1214/20-BA1221
using Turing, LinearAlgebra

@model function target_model(y=Y, sigma=SIGMA)
    mu ~ Normal(0, 5)
    tau ~ truncated(Cauchy(0, 5), 0, Inf)
    theta ~ MvNormal(fill(mu, length(y)), tau^2 * I)
    y ~ MvNormal(theta, Diagonal(sigma.^2))
end
