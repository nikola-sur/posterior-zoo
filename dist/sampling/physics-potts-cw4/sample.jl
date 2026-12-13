#!/usr/bin/env julia
# Four-color complete-graph Potts model with 576 sites
# Source: https://arxiv.org/abs/2110.10801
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

const N=576
const BETA=1.64
const COLORS=4
logsumexp(values) = (peak=maximum(values);peak+log(sum(exp(v-peak) for v in values)))

function prepare_sampler()
    logfactorial=cumsum(vcat(0.0,log.(Float64.(1:N))))
    logw=[BETA*k*(k-1)/(N-1)-logfactorial[k+1] for k in 0:N]
    z=fill(-Inf,COLORS+1,N+1)
    z[1,1]=0.0
    for colors in 1:COLORS, total in 0:N
        z[colors+1,total+1]=logsumexp([logw[k+1]+z[colors,total-k+1] for k in 0:total])
    end
    return logw,z
end

function draw_state(rng,logw,z)
    remaining=N
    counts=Int[]
    for colors in COLORS:-1:2
        logs=[logw[k+1]+z[colors,remaining-k+1] for k in 0:remaining]
        peak=maximum(logs)
        weights=exp.(logs .- peak)
        ticket=rand(rng)*sum(weights)
        chosen=remaining
        for (index,weight) in enumerate(weights)
            ticket -= weight
            if ticket < 0
                chosen=index-1
                break
            end
        end
        push!(counts,chosen)
        remaining -= chosen
    end
    push!(counts,remaining)
    sites=Int[]
    for (color,count) in enumerate(counts)
        append!(sites,fill(color-1,count))
    end
    shuffle!(rng,sites)
    return vcat(counts,sites)
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    logw,z = prepare_sampler()
    open(output, "w") do io
        println(io, join(vcat(["count_$i" for i in 0:COLORS-1],["site_$i" for i in 1:N]), ","))
        for _ in 1:draws
            println(io, join(draw_state(rng,logw,z), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
