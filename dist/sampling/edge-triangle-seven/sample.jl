#!/usr/bin/env julia
# Seven-vertex edge–triangle exponential random graph
# Source: https://doi.org/10.1214/10-AAP740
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

const EDGES = [(a,b) for a in 0:6 for b in a+1:6]

function prepare_sampler()
    groups = Dict((0,0)=>UInt32[0])
    adjacency = zeros(UInt32,7)
    mask = UInt32(0)
    edge_count = triangle_count = 0
    for step in 1:(2^length(EDGES)-1)
        changed = trailing_zeros(step)
        a,b = EDGES[changed+1]
        delta = mask & (UInt32(1) << changed) == 0 ? 1 : -1
        triangle_count += delta*count_ones(adjacency[a+1] & adjacency[b+1])
        edge_count += delta
        adjacency[a+1] ⊻= UInt32(1) << b
        adjacency[b+1] ⊻= UInt32(1) << a
        mask ⊻= UInt32(1) << changed
        key = (edge_count,triangle_count)
        push!(get!(groups,key,UInt32[]),mask)
    end
    keys_ = sort!(collect(keys(groups)))
    masses = [length(groups[(e,t)])*exp((-40*e+24*t)/7) for (e,t) in keys_]
    @assert sum(length,values(groups)) == 2^21
    return keys_,groups,masses
end

function draw_state(rng,keys_,groups,masses)
    ticket=rand(rng)*sum(masses)
    key=last(keys_)
    for (candidate,mass) in zip(keys_,masses)
        ticket -= mass
        if ticket < 0
            key=candidate
            break
        end
    end
    mask=rand(rng,groups[key])
    return [Int((mask >> (i-1)) & 1) for i in eachindex(EDGES)]
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    keys_,groups,masses = prepare_sampler()
    open(output, "w") do io
        println(io, join(["edge_$(a)_$(b)" for (a,b) in EDGES], ","))
        for _ in 1:draws
            println(io, join(draw_state(rng,keys_,groups,masses), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
