#!/usr/bin/env julia
# Independent Gaussian draws conditioned on four-branch failure
# Source: https://doi.org/10.1016/j.strusafe.2011.01.002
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

failure(u,v) = abs(v) >= 3 || abs(u) >= 3+0.2*v*v

function draw_state(rng)
    while true
        u,v = randn(rng),randn(rng)
        if failure(u,v)
            return [(u+v)/sqrt(2),(u-v)/sqrt(2),u,v]
        end
    end
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    # No external data or warmup required.
    open(output, "w") do io
        println(io, join(["x1","x2","u","v"], ","))
        for _ in 1:draws
            println(io, join(draw_state(rng), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
