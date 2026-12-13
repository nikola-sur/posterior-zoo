#!/usr/bin/env julia
# Five-target, sixteen-observation data-association posterior
# Source: https://doi.org/10.1109/TAC.2009.2012975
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

const CENTERS = [(0.,0.),(0.,1.),(0.,-1.),(1.,0.),(-1.,0.)]
const OBSERVED = [(0.33,0.07),(-1.50,0.58),(-0.02,-0.77),(-0.01,-0.66),(-0.44,-1.19),(1.45,-1.30),(-0.87,-0.11),(1.49,-1.05),(-0.69,0.89),(-1.16,0.81),(-0.43,0.63),(-0.97,-0.30),(0.13,-0.26),(-1.43,0.95),(0.45,-0.40),(1.37,0.74)]

function prepare_sampler()
    candidates = Vector{Tuple{Int,Float64}}[]
    for (x,y) in CENTERS
        choices = [(0,1.0)]
        for (j,(u,v)) in enumerate(OBSERVED)
            d2=(u-x)^2+(v-y)^2
            d2 <= 4 && push!(choices,(j,8*exp(-d2/2)/(2*pi)))
        end
        push!(candidates,choices)
    end
    memo=Dict{Tuple{Int,Int},Float64}()
    function z(i,used)
        i > length(CENTERS) && return 1.0
        key=(i,used)
        haskey(memo,key) && return memo[key]
        total=0.0
        for (j,weight) in candidates[i]
            if j == 0 || used & (1 << (j-1)) == 0
                new_used=j == 0 ? used : used | (1 << (j-1))
                total += weight*z(i+1,new_used)
            end
        end
        memo[key]=total
        return total
    end
    z(1,0)
    return candidates,z
end

function draw_state(rng,candidates,z)
    used=0
    result=Int[]
    for i in eachindex(CENTERS)
        options=Tuple{Int,Int,Float64}[]
        for (j,weight) in candidates[i]
            if j == 0 || used & (1 << (j-1)) == 0
                new_used=j == 0 ? used : used | (1 << (j-1))
                push!(options,(j,new_used,weight*z(i+1,new_used)))
            end
        end
        ticket=rand(rng)*sum(item[3] for item in options)
        chosen=last(options)
        for option in options
            ticket -= option[3]
            if ticket < 0
                chosen=option
                break
            end
        end
        j,used,_=chosen
        push!(result,j)
    end
    return result
end

function main(args=ARGS)
    draws, seed, output = options(args)
    rng = Xoshiro(seed)
    candidates,z = prepare_sampler()
    open(output, "w") do io
        println(io, join(["assignment_$i" for i in 1:5], ","))
        for _ in 1:draws
            println(io, join(draw_state(rng,candidates,z), ","))
        end
    end
    println("Wrote $draws independent samples to $output (seed=$seed).")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
