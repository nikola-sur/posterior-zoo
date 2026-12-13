# Neal’s funnel — Turing model
# Source: https://doi.org/10.1214/aos/1056562461
using Turing, LinearAlgebra

@model function target_model()
    v ~ Normal(0, 3)
    # exp(v) is the conditional variance, not the standard deviation.
    x ~ MvNormal(zeros(N_LOCAL), exp(v) * I)
end
