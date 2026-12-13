# Brewer unknown-count sine-wave posterior, paper section 3.
# Source: https://arxiv.org/abs/1411.3921.
# Product-space representation: count is discrete, and only the first count
# labelled atoms are active. Remaining atoms have normalized conditional priors.
# Recover the scientific state with count and the first count periods,
# amplitudes and phases; do not interpret all ten auxiliary atoms as active.
using Turing

@model function target_model(observations=OBSERVATIONS)
    log_sigma ~ Uniform(LOG_SCALE_LOW,LOG_SCALE_HIGH)
    log_scale ~ Uniform(LOG_SCALE_LOW,LOG_SCALE_HIGH)
    sigma := exp(log_sigma)
    scale := exp(log_scale)
    log_period ~ product_distribution(fill(Uniform(LOG_PERIOD_LOW,LOG_PERIOD_HIGH),MAX_COUNT))
    period := exp.(log_period)
    # Turing's Exponential argument is its mean (PyMC uses the rate).
    amplitude ~ product_distribution(fill(Exponential(scale),MAX_COUNT))
    phase ~ product_distribution(fill(Uniform(0,2*pi),MAX_COUNT))
    count ~ DiscreteUniform(0,MAX_COUNT)
    if !(0 <= count <= MAX_COUNT)
        @addlogprob! -Inf
        return nothing
    end
    mean_signal = zeros(eltype(amplitude),length(TIMES))
    for k in 1:count
        mean_signal = mean_signal + amplitude[k]*sin.(2*pi*TIMES/period[k].+phase[k])
    end
    for j in eachindex(observations)
        observations[j] ~ Normal(mean_signal[j],sigma)
    end
end
