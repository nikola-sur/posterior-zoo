# Richardson–Green1997 variable-count Gaussian mixture, doi:10.1111/1467-9868.00095.
# Only the first count labelled components are active. The remaining atoms have
# normalized conditional priors. Normalize weight_raw[1:count] for actual weights.
using Turing
@model function target_model(y=Y)
    beta ~ Gamma(.2,SPAN^2/10) # Julia Gamma uses scale, not rate.
    mean ~ product_distribution(fill(Normal(MIDPOINT,SPAN),MAX_COUNT))
    precision ~ product_distribution(fill(Gamma(2,1/beta),MAX_COUNT))
    weight_raw ~ product_distribution(fill(Exponential(1),MAX_COUNT))
    count ~ DiscreteUniform(1,MAX_COUNT)
    if !(1<=count<=MAX_COUNT)
        @addlogprob! -Inf
        return nothing
    end
    total=sum(weight_raw[1:count])
    for value in y
        terms=[log(weight_raw[k]/total)+logpdf(Normal(mean[k],1/sqrt(precision[k])),value) for k in 1:count]
        m=maximum(terms)
        @addlogprob! m+log(sum(exp.(terms.-m)))
    end
end
