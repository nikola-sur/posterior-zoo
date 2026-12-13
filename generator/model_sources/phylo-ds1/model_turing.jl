# JC69 posterior: uniform unrooted topology and independent exponential branches.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

function decode_tree(code)
    edges = [(1,N+1),(N+1,2),(N+1,3)]
    for leaf in 4:N
        e, node = code[leaf-3], N+leaf-2
        parent, child = edges[e]
        edges[e] = (parent,node)
        append!(edges,[(node,child),(node,leaf)])
    end
    return edges
end

function alignment_loglikelihood(edges, branch)
    children = [Tuple{Int,Int}[] for _ in 1:2*N-2]
    incoming = zeros(Int,2*N-2)
    for (e,(parent,child)) in enumerate(edges)
        push!(children[parent],(child,e)); incoming[child]=e
    end
    order = [1]
    for node in order
        append!(order,[child for (child,_) in children[node]])
    end
    T = typeof(exp(-branch[1]))
    message = Dict{Int,Matrix{T}}()
    scale = Dict{Int,Vector{T}}()
    for node in reverse(order[2:end])
        if node <= N
            cond = [Float64(BASE[node,p] == 0 || BASE[node,p] == state) for state in 1:4, p in eachindex(FREQUENCY)]
            offset = zeros(T,length(FREQUENCY))
        else
            a,b = first.(children[node])
            cond = message[a] .* message[b]
            offset = scale[a] + scale[b]
        end
        length_edge = branch[incoming[node]]
        decay = exp(-4*length_edge/3)
        mixed = -expm1(-4*length_edge/3)/4
        msg = decay .* cond .+ mixed .* sum(cond,dims=1)
        normalizer = vec(sum(msg,dims=1))
        message[node] = msg ./ permutedims(normalizer)
        scale[node] = offset + log.(normalizer)
    end
    child = children[1][1][1]
    root = [BASE[1,p] == 0 || BASE[1,p] == state for state in 1:4,p in eachindex(FREQUENCY)]
    log_site = log.(vec(sum(root .* message[child],dims=1))./4) + scale[child]
    return sum(FREQUENCY .* log_site)
end

@model function phylogeny()
    insertion = Vector{Int}(undef,N-3)
    for leaf in 4:N
        insertion[leaf-3] ~ DiscreteUniform(1,2*leaf-5)
    end
    branch ~ filldist(Exponential(1/RATE),2*N-3)
    edges := decode_tree(insertion)  # tips 1,...,N
    Turing.@addlogprob! alignment_loglikelihood(edges,branch)
end
model = phylogeny()
