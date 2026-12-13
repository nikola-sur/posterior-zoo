# Integer calendar date; use a discrete sampler, not HMC/NUTS.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))
@model function calibrated_date(age)
    year ~ DiscreteUniform(LOW, HIGH)
    age ~ Normal(MEAN[year-LOW+1], SD[year-LOW+1])
end
model = calibrated_date(AGE)
