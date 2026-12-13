# Hierarchical 40-unit tanh network; ordered output-weight Gaussian prior.
using Turing
include(joinpath(@__DIR__,"data_turing.jl"))

@model function digit_network(y)
    alpha_standard ~ filldist(Normal(),M,J)
    beta_first ~ Normal()
    beta_gap ~ filldist(Exponential(1),J-1)
    beta_standard := cumsum(vcat(beta_first,beta_gap))
    # Correct the gap reference density to the ordered Gaussian prior.
    Turing.@addlogprob! sum(logpdf.(Normal(),beta_standard[2:end])) + sum(beta_gap)
    sigma_alpha ~ truncated(Normal(0,3),0,Inf)
    sigma_beta ~ truncated(Normal(0,3),0,Inf)
    intercept ~ Normal(0,3)
    logits = intercept .+ tanh.(X*alpha_standard .* sigma_alpha)*(beta_standard.*sigma_beta)
    for i in 1:N
        y[i] ~ BernoulliLogit(logits[i])
    end
end
model = digit_network(Y)
