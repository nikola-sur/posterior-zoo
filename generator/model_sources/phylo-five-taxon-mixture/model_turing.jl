# One-tree CFN posterior, uniform topology prior. Use mixed discrete/continuous inference.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

@model function five_taxon()
    topology ~ Categorical(fill(1/15, 15))
    branch ~ filldist(Exponential(1/RATE), 7)
    flip = -expm1.(-2 .* branch) ./ 2
    for pattern in 1:32
        if FREQUENCY[pattern] > 0
            terms = [sum(CHANGED[topology][pattern,s,e] ? log(flip[e]) : log1p(-flip[e])
                         for e in 1:7) for s in 1:8]
            # Stable sum over eight internal assignments; root probability is 1/2.
            largest = maximum(terms)
            log_probability = largest + log(sum(exp.(terms .- largest))) - log(2)
            Turing.@addlogprob! FREQUENCY[pattern] * log_probability
        end
    end
end
model = five_taxon()
