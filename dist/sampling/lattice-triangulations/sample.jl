#!/usr/bin/env julia
# Length-weighted triangulations of the 1×12 lattice strip
# Source: https://arxiv.org/abs/1211.1784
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

const N = 12

function suffix_weights()
    z = zeros(BigInt,N+1,N+1)
    z[N+1,N+1] = 1
    for i in N:-1:0, j in N:-1:0
        i < N && (z[i+1,j+1] += big(2)^abs(i+1-j)*z[i+2,j+1])
        j < N && (z[i+1,j+1] += big(2)^abs(i-j-1)*z[i+1,j+2])
    end
    return z
end

# Uniform integer in 0:(bound-1), with no floating-point probability truncation.
function randbelow(rng,bound::BigInt)
    bound > 0 || error("Positive bound required")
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

function draw_state(rng,z)
    i=j=0
    edges=[0,0]
    while i < N || j < N
        left = i < N ? big(2)^abs(i+1-j)*z[i+2,j+1] : big(0)
        right = j < N ? big(2)^abs(i-j-1)*z[i+1,j+2] : big(0)
        if randbelow(rng,left+right) < left
            i += 1
        else
            j += 1
        end
        append!(edges,(i,j))
    end
    return edges
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    z = suffix_weights()
    open(output, "w") do io
        println(io, join(["$(side)_height_$(t)" for t in 0:2*N for side in ("left","right")], ","))
        for _ in 1:draws
            println(io, join(draw_state(rng,z), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
