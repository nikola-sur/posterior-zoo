#!/usr/bin/env julia
# Uniform latent capture histories with balanced band-reading errors
# Source: https://arxiv.org/abs/1504.04566 (Section 5)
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

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    states = enumerate_states()
    open(output, "w") do io
        println(io, join(["count_"*join(h) for h in histories()], ","))
        for _ in 1:draws
            println(io, join(rand(rng,states), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
