# Ballnus et al.2017, doi:10.1186/s12918-017-0433-1.
# Original150 measurements: https://ndownloader.figshare.com/files/8752465
# BenchmarkProblems/M1a_data.mat, CC0; archive SHA256:
# 4360a76a1c612d89cf6d2998649c1fad7a340c36a6a68d19b09ac99b5784ab2b.
using Turing

function fluorescence(t,onset,amplitude,beta,delta)
    elapsed=max(t-onset,0)
    h=(beta-delta)*elapsed/2
    if abs(h)<1e-4
        # Symmetric continuous equal-rate limit, including its derivatives.
        amplitude*elapsed*exp(-(beta+delta)*elapsed/2)*(1+h^2/6+h^4/120)
    else
        gap=abs(beta-delta)
        amplitude*exp(-min(beta,delta)*elapsed)*(-expm1(-gap*elapsed))/gap
    end
end
@model function target_model(observations=OBSERVATIONS)
    # Onset, amplitude, protein degradation, mRNA degradation, noise SD.
    # Priors are uniform in log10, with no ordering of the two rates.
    log10_parameters ~ product_distribution([Uniform(LOWER[j],UPPER[j]) for j in 1:5])
    theta := 10 .^ log10_parameters
    for j in eachindex(TIMES)
        mean=fluorescence(TIMES[j],theta[1],theta[2],theta[3],theta[4])
        observations[j] ~ Normal(mean,theta[5])
    end
end
