#!/usr/bin/env julia
# Ten-spin Ising chain at temperature 0.1
# Source: https://doi.org/10.5281/zenodo.7799889 (David Layden, 2023, v1; coefficients CC BY 4.0)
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

# Coefficients transcribed to eight decimals; https://creativecommons.org/licenses/by/4.0/
# Independently written classical sampler; no quantum-proposal code is included.
const FIELDS = [-.47921821,-.10207621,.4780673,.39407213,-.15239487,-.44938277,-.91715616,-.73303354,-.40145444,-.55915183]
const BONDS = [.99121054,-.84436089,.83043895,-.95766024,1.02814718,-1.24969204,-.81649925,.92147578,-1.11394418]
energy(s) = sum(h*x for (h,x) in zip(FIELDS,s))+sum(j*a*b for (j,a,b) in zip(BONDS,s,s[2:end]))

function prepare_sampler()
    states = [[1-2*((mask >> (10-i)) & 1) for i in 1:10] for mask in 0:1023]
    logs = [-energy(s)/0.1 for s in states]
    weights = exp.(logs .- maximum(logs))
    return states,weights
end

function draw_state(rng,states,weights)
    ticket=rand(rng)*sum(weights)
    for (state,weight) in zip(states,weights)
        ticket -= weight
        ticket < 0 && return state
    end
    return last(states)
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    states,weights = prepare_sampler()
    open(output, "w") do io
        println(io, join(["spin_$i" for i in 1:10], ","))
        for _ in 1:draws
            println(io, join(draw_state(rng,states,weights), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
