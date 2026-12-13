# Bird band-reading errors: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1111/biom.12333
# Each configuration gives counts in histories() order. The 120 configurations have equal probability; observed histories all have count 1 and false negatives balance false positives.
function histories()
    return [(a,b,c) for a in 0:3 for b in 0:3 for c in 0:3
            if any(!=(0),(a,b,c)) && first(filter(!=(0),(a,b,c))) == 1]
end

function enumerate_states()
    latent=histories()
    observed=[(a,b,c) for a in 0:1 for b in 0:1 for c in 0:1 if any(!=(0),(a,b,c))]
    groups=[[i for (i,h) in enumerate(latent) if Tuple(Int(x in (1,3)) for x in h)==o] for o in observed]
    states=Vector{Int}[]
    for choice in Iterators.product(groups...)
        if all(sum(latent[i][t]==2 for i in choice)==sum(latent[i][t]==3 for i in choice) for t in (2,3))
            push!(states,[Int(i in choice) for i in eachindex(latent)])
        end
    end
    @assert length(states)==120 && length(Set(Tuple.(states)))==120
    return states
end

states = enumerate_states()
probabilities = fill(1.0/length(states), length(states))
