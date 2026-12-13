#!/usr/bin/env julia
# Uniform 3×3 tables with unit margins and forbidden diagonal
# Source: https://doi.org/10.1080/00949650410001690079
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

function enumerate_states()
    permutations_ = [(a,b,c) for a in 0:2 for b in 0:2 for c in 0:2
                     if length(Set((a,b,c))) == 3 && a != 0 && b != 1 && c != 2]
    states = [[Int(p[i+1] == j) for i in 0:2 for j in 0:2] for p in permutations_]
    @assert length(states) == 2
    return states
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    states = enumerate_states()
    open(output, "w") do io
        println(io, join(["n_$(i)_$(j)" for i in 0:2 for j in 0:2], ","))
        for _ in 1:draws
            println(io, join(rand(rng, states), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
