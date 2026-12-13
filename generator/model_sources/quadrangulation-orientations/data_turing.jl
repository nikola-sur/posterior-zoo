# Hourglass orientations of a plane quadrangulation: complete finite target, not an observable calculation.
# Source: https://doi.org/10.46298/dmtcs.1376
# Each configuration gives 58 edge reversals in graph() order: 0 keeps a→b, 1 reverses it. All 243 valid degree-constrained orientations have equal probability.
function graph()
    edges = [("x0","s"),("x0","x1")]
    for i in 1:6, side in ("v","w")
        bar = "$(side)bar$i"
        push!(edges, ("x$i",bar))
        if i >= 2
            append!(edges, [("$side$i",bar),("$side$i","x0")])
        end
        append!(edges, i < 6 ? [(bar,"$side$(i+1)"),(bar,"x$(i+1)")] : [(bar,"s"),(bar,"t")])
    end
    return edges
end

function enumerate_states()
    edges = graph()
    vertices = sort!(unique(vcat(first.(edges),last.(edges))))
    incident = Dict(v => Set(i for (i,e) in enumerate(edges) if v in e) for v in vertices)
    states = Vector{Int}[]
    function visit(pending, needed, reversed_edges)
        if isempty(pending)
            if all(==(0), values(needed))
                push!(states, [Int(i in reversed_edges) for i in eachindex(edges)])
            end
            return
        end
        candidates = Tuple{Int,Int,String,Set{Int}}[]
        for v in vertices
            active = intersect(incident[v],pending)
            0 <= needed[v] <= length(active) || return
            isempty(active) || push!(candidates,(min(needed[v],length(active)-needed[v]),length(active),v,active))
        end
        sort!(candidates, by=x->x[1:3])
        _,_,v,active = first(candidates)
        indices = sort!(collect(active))
        # Graph degrees are small; enumerate all subsets of unresolved incident edges.
        for mask in 0:(2^length(indices)-1)
            count_ones(mask) == needed[v] || continue
            outgoing = Set(indices[j] for j in eachindex(indices) if (mask >> (j-1)) & 1 == 1)
            new_needed = copy(needed)
            new_needed[v] = 0
            changed = copy(reversed_edges)
            for i in active
                a,b = edges[i]
                other = v == a ? b : a
                i in outgoing || (new_needed[other] -= 1)
                if (v == a) != (i in outgoing)
                    push!(changed,i)
                end
            end
            visit(setdiff(pending,active),new_needed,changed)
        end
    end
    visit(Set(eachindex(edges)),Dict(v => v in ("s","t") ? 0 : 2 for v in vertices),Set{Int}())
    @assert length(states) == 243 && length(Set(Tuple.(states))) == 243
    return states
end

states = enumerate_states()
probabilities = fill(1.0/length(states), length(states))
