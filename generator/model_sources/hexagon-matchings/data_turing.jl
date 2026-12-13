# Hexagon matchings: complete finite target, not an observable calculation.
# Source: https://arxiv.org/abs/1404.4249
# Each configuration is a 0/1 indicator for each edge in graph(). All 463 perfect or near-perfect matchings have equal probability.
function graph()
    edges = [(6*i+j, 6*i+mod(j+1,6)) for i in 0:4 for j in 0:5]
    append!(edges, [(6*i+3,6*(i+1)) for i in 0:3])
    append!(edges, [(30,0),(27,31)])
    return edges
end

function enumerate_states()
    edges = graph()
    neighbors = [Tuple{Int,Int}[] for _ in 1:32]
    for (edge,(a,b)) in enumerate(edges)
        push!(neighbors[a+1], (b,edge))
        push!(neighbors[b+1], (a,edge))
    end
    states = Vector{Int}[]
    function visit(remaining, holes, chosen)
        if isempty(remaining)
            if holes in (0,2)
                push!(states, [Int(i in chosen) for i in eachindex(edges)])
            end
            return
        end
        a = minimum(remaining)
        rest = setdiff(remaining, Set([a]))
        holes < 2 && visit(rest, holes+1, chosen)
        for (b,edge) in neighbors[a+1]
            if b in rest
                visit(setdiff(rest,Set([b])), holes, union(chosen,Set([edge])))
            end
        end
    end
    visit(Set(0:31),0,Set{Int}())
    @assert length(states) == 463 && length(Set(Tuple.(states))) == 463
    return states
end

states = enumerate_states()
probabilities = fill(1.0/length(states), length(states))
