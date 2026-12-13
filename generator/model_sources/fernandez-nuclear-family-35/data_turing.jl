# Pedigree genotypes: complete finite target, not an observable calculation.
# Source: https://doi.org/10.1186/1297-9686-33-4-337
# Each configuration contains mother, father and untyped-child genotypes: 0=aa,1=Aa,2=AA. Weights include founder allele frequency 0.75 and 17 AA plus 17 Aa observed offspring.
function weighted_states()
    founder = big.([1,6,9])
    states,weights = Tuple{Int,Int,Int}[],BigInt[]
    for m in 0:2, f in 0:2
        transmission = big.([(2-m)*(2-f),m*(2-f)+(2-m)*f,m*f])
        for u in 0:2
            weight = founder[m+1]*founder[f+1]*transmission[2]^17*transmission[3]^17*transmission[u+1]
            if weight > 0
                push!(states,(m,f,u));push!(weights,weight)
            end
        end
    end
    @assert length(states) == 7
    return states,weights
end

states, weights = weighted_states()
probabilities = Float64.(weights ./ sum(weights))
