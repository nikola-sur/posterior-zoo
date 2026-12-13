#!/usr/bin/env julia
# Gaussian-mixture inpainting: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer; tested with Julia 1.13.4.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All inputs are embedded. Independent mathematical implementation; no upstream source copied.
# MCMC output is not certified reference sampling; inspect diagnostics and compare chains.
# Source: https://doi.org/10.1109/OJSP.2025.3597867
# 10D three-component prior with means −5,0,+5 in every coordinate, weights .4,.3,.3; I, diagonal variance 1…2 and rotated covariance. Observe zero-based indices [0,1,2,4,5,6,7,9], independent noise SD 5. Archived trial 0 of 100 (fixed y).
using Turing, Random, LinearAlgebra

const D = 10
# Frozen numerical instance from Crafts & Villa, Harvard Dataverse v2.1 (CC0),
# https://doi.org/10.7910/DVN/0L5KGB . Covariances are not regenerated.
const Y = [1.6394025087356567, -4.562442779541016, 3.2823410034179688, -12.587349891662598, 4.277684211730957, -2.8516409397125244, 2.931307315826416, 0.7254118323326111]
const IDX = [1, 2, 3, 5, 6, 7, 8, 10]
const WEIGHTS = [0.4, 0.3, 0.3]
const LOGDET = [0.0, 3.818596552823923, 3.8185960542387227]
const MEANS = [-5.0 -5.0 -5.0 -5.0 -5.0 -5.0 -5.0 -5.0 -5.0 -5.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 5.0 5.0 5.0 5.0 5.0 5.0 5.0 5.0 5.0 5.0]
const PRECISION = [[1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 1.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 1.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 1.0],
[1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.8999999570846579 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.818181827048625 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.7499999776482589 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.69230770500454 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.6428571319093511 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.6000000143051151 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.5624999958090484 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.5294117795554828 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.5],
[0.7226501991119447 -0.0050835737741200294 0.03925320149923125 0.0522112918170475 0.07385422468097792 0.018194478566598452 -0.008640202640854291 -0.09647019651248494 0.06425280618329453 -0.030885126483870172; -0.005083573774120027 0.7590313434996477 -0.08918278289510316 -0.0026252067178126003 -0.017422384048011524 -0.033297354043423634 -0.024227871277981188 0.058860849861634666 0.007609737337268381 0.0589561042108577; 0.03925320149923124 -0.08918278289510316 0.6346681460916138 0.04016589073724587 0.05744267427435567 -0.003256036267552804 0.0026912195319823006 -0.08133580282411682 0.012620081156911458 -0.044096336213454386; 0.05221129181704749 -0.0026252067178126 0.040165890737245864 0.757124722378612 -0.04823820135012563 -0.06434999943008125 -0.06763991841159915 -0.03395508677173925 0.06683187513308297 -0.0129982166429701; 0.07385422468097791 -0.017422384048011524 0.057442674274355635 -0.04823820135012563 0.6538867879004466 0.02173643143657455 0.08171003559471265 -0.10159053835692071 0.059610815422008225 0.004383086139739296; 0.01819447856659845 -0.033297354043423634 -0.0032560362675528045 -0.06434999943008124 0.02173643143657455 0.6642687597102326 -0.003481910498743471 0.009513781095322481 0.05826093250291942 0.035762650198784995; -0.008640202640854291 -0.024227871277981185 0.0026912195319822984 -0.06763991841159915 0.08171003559471264 -0.00348191049874347 0.6893159240184549 -0.04537114894973317 0.008069293040476003 0.06963115968308901; -0.09647019651248495 0.05886084986163466 -0.08133580282411682 -0.03395508677173926 -0.10159053835692072 0.009513781095322481 -0.04537114894973317 0.7255802817507633 -0.04097433634784559 -0.0641626056254215; 0.06425280618329453 0.007609737337268381 0.012620081156911456 0.06683187513308297 0.05961081542200823 0.05826093250291942 0.008069293040476004 -0.0409743363478456 0.634092604119594 -0.042622917576531964; -0.030885126483870172 0.058956104210857695 -0.04409633621345438 -0.012998216642970104 0.004383086139739295 0.03576265019878499 0.06963115968308901 -0.0641626056254215 -0.04262291757653197 0.7546400482888521]]

# Stable log-sum-exp and logistic-transform helpers, compatible with automatic differentiation.
function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function logtarget(z)
    parts = [begin
        residual = z-MEANS[j,:]
        log(WEIGHTS[j])-0.5*LOGDET[j]-0.5*dot(residual,PRECISION[j]*residual)
    end for j in 1:3]
    return lse(parts)-0.5*sum(abs2,(Y-z[IDX])./5)
end
output_names() = ["x[$i]" for i in 1:D]
output_state(z,rng) = z

@model function target_model()
    # This normal distribution only declares unconstrained coordinates to Turing.
    # Subtracting its log density cancels it exactly: it is NOT an extra prior.
    base = MvNormal(zeros(D), I)
    z ~ base
    @addlogprob! logtarget(z) - logpdf(base,z)
end

function arguments(args)
    config = Dict("--draws"=>"1000", "--warmup"=>"1000", "--chains"=>"4",
                  "--seed"=>"42", "--output"=>"samples.csv")
    if "--help" in args
        println("Run: julia --project=. sample_turing.jl [--draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv]")
        return nothing
    end
    iseven(length(args)) || error("Each option requires a value; use --help")
    for i in 1:2:length(args)
        haskey(config,args[i]) || error("Unknown option: " * args[i])
        config[args[i]] = args[i+1]
    end
    for key in ("--draws","--warmup","--chains","--seed")
        parse(Int,config[key]) > 0 || error(key * " must be positive")
    end
    return config
end

function main(args=ARGS)
    cfg = arguments(args)
    isnothing(cfg) && return
    draws,warmup,nchains,seed = [parse(Int,cfg[k]) for k in ("--draws","--warmup","--chains","--seed")]
    output = cfg["--output"]
    mkpath(dirname(abspath(output)))
    diagnostics = output * ".diagnostics.txt"
    # Use an independent RNG for conditional discrete reconstruction so it cannot
    # alter the next chain's HMC random numbers.
    reconstruction_rng = MersenneTwister(seed + 1)
    open(output,"w") do io
        println(io,join(vcat(["chain","draw"],output_names()),","))
        open(diagnostics,"w") do diag
            println(diag,"Turing 0.49.0 NUTS; these are finite MCMC runs, not convergence certificates.")
            for c in 1:nchains
                rng = MersenneTwister(seed + c - 1)
                transitions = sample(rng,target_model(),NUTS(warmup,0.9),draws;
                    initial_params=InitFromParams((z=randn(rng,D),)),
                    chain_type=Any,progress=false)
                length(transitions) == draws || error("Unexpected retained draw count")
                for (i,t) in enumerate(transitions)
                    z = collect(t.params[@varname(z)])
                    values = output_state(z,reconstruction_rng)
                    all(isfinite,values) || error("Nonfinite output")
                    println(io,join(vcat([c,i],values),","))
                    println(diag,"chain=",c," draw=",i," ",t.stats)
                end
            end
        end
    end
    println("Saved samples to ",output," and sampling diagnostics to ",diagnostics)
    println("Inspect divergence/acceptance diagnostics and mixing across chains before using these samples.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
