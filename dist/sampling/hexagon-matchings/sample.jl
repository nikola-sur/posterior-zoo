#!/usr/bin/env julia
# Uniform perfect and near-perfect matchings on five joined hexagons
# Source: https://arxiv.org/abs/1404.4249
# Independent catalogue implementation; Julia 1.10+, standard libraries only.
# julia sample.jl --draws 1000 --seed 123 --output samples.csv
# Outputs independent full-state samples, not only a chosen observable.
using Random

function options(args)
    settings = Dict("--draws" => "1000", "--seed" => "123", "--output" => "samples.csv")
    iseven(length(args)) || error("Options require values: --draws N --seed N --output PATH")
    for i in 1:2:length(args)
        haskey(settings, args[i]) || error("Unknown option: " * args[i])
        settings[args[i]] = args[i+1]
    end
    draws = parse(Int, settings["--draws"])
    draws > 0 || error("--draws must be positive")
    return draws, parse(Int, settings["--seed"]), settings["--output"]
end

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

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    states = enumerate_states()
    open(output, "w") do io
        println(io, join(["edge_$(a)_$(b)" for (a,b) in graph()], ","))
        for _ in 1:draws
            println(io, join(rand(rng, states), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
