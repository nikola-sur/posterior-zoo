# SLCP observation 1, all scale-sign modes retained; 1e-6 covariance jitter.
# Source: sbibm f0bc44039e6b7e095c18d4e9e64819d75be76587.
using Turing, LinearAlgebra

@model function target_model(observations=OBSERVATIONS)
    theta ~ product_distribution(fill(Uniform(-3,3),5))
    scales=theta[3:4].^2
    off=scales[1]*scales[2]*tanh(theta[5])
    covariance=[scales[1]^2+JITTER off; off scales[2]^2+JITTER]
    for j in axes(observations,1)
        observations[j,:] ~ MvNormal(theta[1:2],covariance)
    end
end
