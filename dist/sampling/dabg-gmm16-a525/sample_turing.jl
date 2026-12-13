#!/usr/bin/env julia
# Unequal Gaussian mixture: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer. Tested with Julia 1.13.4 and Turing 0.49.0.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All catalogue inputs are embedded; no repository checkout or data download is needed.
# MCMC output is not certified reference sampling: inspect diagnostics and compare chains.
# Source: https://doi.org/10.48550/arxiv.2504.08916
# Grenioux, Noble and Gabrié (ICLR 2025), §3.1 and Fig. 2, d=16, a=5.25. On R^16 the two component means are the ±a all-ones vectors. Negative component weight 2/3, positive 1/3. Diagonal variances equally spaced from 0.01 to 0.20 and reversed for the other component.
using Turing, Random, LinearAlgebra

const D = 16
const DAT = Float64[]

# Stable log-sum-exp and logistic-transform helpers, compatible with automatic differentiation.
function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    variance = range(0.01,0.20;length=16)
    return lse([log(2)-0.5*sum((x .+ 5.25).^2 ./ variance),
                -0.5*sum((x .- 5.25).^2 ./ reverse(variance))])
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
