#!/usr/bin/env julia
# Twenty Gaussian peaks: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer. Tested with Julia 1.13.4 and Turing 0.49.0.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All catalogue inputs are embedded; no repository checkout or data download is needed.
# MCMC output is not certified reference sampling: inspect diagnostics and compare chains.
# Source: https://doi.org/10.1214/009053606000000515
# Kou, Zhou & Wong (2006) Eq. 6: 20 equally weighted spherical normals in R² of standard deviation 0.1, each mean given in the 2×20 array. Most nearest competitors are more than 15 standard deviations away.
using Turing, Random, LinearAlgebra

const D = 2
const DAT = [2.18, 5.76, 8.67, 9.59, 4.24, 8.48, 8.41, 1.68, 3.93, 8.82, 3.25, 3.47, 1.7, 0.5, 4.59, 5.6, 6.91, 5.81, 6.87, 5.4, 5.41, 2.65, 2.7, 7.88, 4.98, 3.7, 1.14, 2.39, 8.33, 9.5, 4.93, 1.5, 1.83, 0.09, 2.26, 0.31, 5.54, 6.86, 1.69, 8.11]

# Stable log-sum-exp and logistic-transform helpers, compatible with automatic differentiation.
function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    return lse([-50*((x[1]-DAT[2*j-1])^2+(x[2]-DAT[2*j])^2) for j in 1:20])
end

physical_coordinates(z) = z
logtarget(z) = physical_logkernel(z)

output_names() = ["x[$i]" for i in 1:D]
output_state(z,rng) = physical_coordinates(z)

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
