#!/usr/bin/env julia
# Two-storey stiffness: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer; tested with Julia 1.13.4.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All inputs are embedded. Independent mathematical implementation; no upstream source copied.
# MCMC output is not certified reference sampling; inspect diagnostics and compare chains.
# Source: https://doi.org/10.1061/(ASCE)0733-9399(2002)128:4(380)
# Two measured frequencies 3.13 and 9.83 Hz, masses 16,500 and 16,100 kg, nominal storey stiffness 29.7 MN/m. Independent lognormal multipliers x₁,x₂ with physical-space modes 1.3 and 0.8, both SD 1. ERA example fixes level i=9 (relative squared-frequency-error variance 1/256).
using Turing, Random, LinearAlgebra

const D = 2
const DAT = [0.5102367348338778, 0.4978679246209648, 0.16957768617312424, 0.6266747461700798]

# Stable log-sum-exp and logistic-transform helpers, compatible with automatic differentiation.
function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

# Coordinates z are log stiffness multipliers. The normal priors are already
# densities in these log coordinates; do not add another lognormal Jacobian.
function logtarget(z)
    k,m1,m2 = 29.7e6,16500.0,16100.0
    tr = k/m1*(exp(z[1])+(1+m1/m2)*exp(z[2]))
    det = k^2/(m1*m2)*exp(sum(z))
    high = (tr+sqrt(tr^2-4*det))/2
    low = det/high
    return -128*((low/(2*pi*3.13)^2-1)^2+(high/(2*pi*9.83)^2-1)^2) -
        0.5*((z[1]-DAT[1])^2/DAT[2]^2+(z[2]-DAT[3])^2/DAT[4]^2)
end
output_names() = ["x[1]","x[2]"]
output_state(z,rng) = exp.(z)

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
