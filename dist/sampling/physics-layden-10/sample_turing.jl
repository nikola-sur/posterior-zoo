#!/usr/bin/env julia
# Ten-spin Ising chain: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer. Tested with Julia 1.13.4 and Turing 0.49.0.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All catalogue inputs are embedded; no repository checkout or data download is needed.
# MCMC output is not certified reference sampling: inspect diagnostics and compare chains.
# Source: https://doi.org/10.1038/s41586-023-06095-4
# Fixed ten spins on an open line, ten fields and nine unequal bonds, T=0.1. Archived energy convention E=sᵀJs+sᵀh, J strictly upper triangular, bit 0 is +1.
# Numeric coefficients adapted from David Layden (2023), Zenodo v1,
# https://doi.org/10.5281/zenodo.7799889 , CC BY 4.0:
# https://creativecommons.org/licenses/by/4.0/ . Converted to an auxiliary Gaussian
# representation; this new sampler is not the original quantum-proposal code.
using Turing, Random, LinearAlgebra

const D = 10
const B = [4.7921821, 1.0207621, -4.780673, -3.9407213000000003, 1.5239486999999998, 4.4938277, 9.1715616, 7.3303354, 4.0145444, 5.591518300000001]
const L = [4.41484410583102 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; -2.2451767632991455 3.8013194788563185 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 2.2212310612051955 3.815361195421495 0.0 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 -2.1765670600113616 3.8410160520446146 0.0 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 2.4932471695613643 3.643427923023199 0.0 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 -2.821922655593188 3.3952320987880618 0.0 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 3.6807263940691457 2.437847757919604 0.0 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 3.349262673797068 2.8763323905106333 0.0 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 -3.203648448420146 3.0376775829119995 0.0; 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 3.6670915513427964 2.4583099952734155]

# Stable log-sum-exp and logistic-transform helpers, compatible with automatic differentiation.
function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    eta = B+L*x
    return -0.5*sum(abs2,x)+sum(lse([v,-v]) for v in eta)
end

physical_coordinates(z) = z
logtarget(z) = physical_logkernel(z)

output_names() = ["spin[$i]" for i in 1:D]
function output_state(z,rng)
    # Reconstruct physical +/-1 spins from their exact conditional distribution.
    eta = B+L*z
    return [rand(rng) < sigmoid(2*v) ? 1 : -1 for v in eta]
end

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
