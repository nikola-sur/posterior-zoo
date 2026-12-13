# Q0957 stationary OU time-delay posterior, latent source marginalized exactly.
# Tak et al.RAM supplementv2, doi:10.6084/m9.figshare.5727080.v2.
using Turing,LinearAlgebra
@model function target_model(observed=vcat(LCA,LCB))
    delay ~ Uniform(-WIDTH,WIDTH)
    mu ~ Uniform(-30,30)
    brightness_offset ~ Uniform(-60,60)
    diffusion_variance ~ InverseGamma(1,2e-7)
    tau ~ InverseGamma(1,1)
    times=vcat(TIME,TIME.-delay)
    mean=vcat(fill(mu,N),fill(mu+brightness_offset,N))
    covariance=tau*diffusion_variance/2*exp.(-abs.(times.-permutedims(times))/tau)+Diagonal(vcat(SEA.^2,SEB.^2))
    observed ~ MvNormal(mean,Symmetric(covariance))
end
