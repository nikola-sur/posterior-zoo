# Topic indicators are marginalized; all document/topic simplexes remain explicit.
using Turing
include(joinpath(@__DIR__,"data_turing.jl"))

@model function latent_dirichlet_allocation()
    document_topic ~ filldist(Dirichlet(fill(0.1,K)),M)
    topic_word ~ filldist(Dirichlet(fill(0.1,V)),K)
    for i in 1:N
        terms = [log(document_topic[k,DOC[i]])+log(topic_word[WORD[i],k]) for k in 1:K]
        largest = maximum(terms)
        Turing.@addlogprob! largest+log(sum(exp.(terms.-largest)))
    end
end
model = latent_dirichlet_allocation()
