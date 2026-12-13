#!/usr/bin/env julia
# Nuclear-family genotype posterior with 35 offspring
# Source: https://doi.org/10.1186/1297-9686-33-4-337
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

function randbelow(rng,bound::BigInt)
    bits = ndigits(bound-1,base=2)
    mask = (big(1) << bits)-1
    while true
        value = big(0)
        for _ in 1:cld(bits,64)
            value = (value << 64) + BigInt(rand(rng,UInt64))
        end
        value &= mask
        value < bound && return value
    end
end

function draw_state(rng,states,weights)
    ticket = randbelow(rng,sum(weights))
    for (state,weight) in zip(states,weights)
        ticket < weight && return state
        ticket -= weight
    end
    error("Integer draw outside support")
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    states,weights = weighted_states()
    open(output, "w") do io
        println(io, join(["mother_A_count","father_A_count","untyped_child_A_count"], ","))
        for _ in 1:draws
            println(io, join(draw_state(rng,states,weights), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
