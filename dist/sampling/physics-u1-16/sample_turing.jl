#!/usr/bin/env julia
# Compact U(1) gauge field: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer; tested with Julia 1.13.4.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0")); Pkg.add(PackageSpec(name="ReverseDiff", version="1.17.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All inputs are embedded. Independent mathematical implementation; no upstream source copied.
# MCMC output is not certified reference sampling; inspect diagnostics and compare chains.
# Source: https://doi.org/10.1103/PhysRevLett.125.121601
# 16×16 periodic Wilson lattice in two dimensions, 512 circle-valued links, β=7. Log weight β Σplaquettes cos(plaquette angle). The integer Q uses the sum of principal plaquette angles divided by 2π.
using Turing, Random, LinearAlgebra
using ReverseDiff

const D = 512
const SIDE = 16
const V = SIDE^2
# Row-major sites, one rightward and one upward bond from each site.
const RIGHT = [div(i-1,SIDE)*SIDE+mod(i,SIDE)+1 for i in 1:V]
const UP = [mod(i-1+SIDE,V)+1 for i in 1:V]
# The Gaussian CDF maps N(0,1) coordinates to Haar-uniform angles.
angles(z) = 2*pi .* cdf.(Normal(),z)
wrap_angle(t) = t > pi ? t-2*pi : t
function logtarget(z)
    theta = angles(z)
    h,v = theta[1:V],theta[V+1:2*V]
    plaquette = h+v[RIGHT]-h[UP]-v
    return -0.5*sum(abs2,z)+7*sum(cos.(plaquette))
end
output_names() = vcat(["horizontal[$i]" for i in 1:V],["vertical[$i]" for i in 1:V])
output_state(z,rng) = wrap_angle.(angles(z))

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
                transitions = sample(rng,target_model(),NUTS(warmup,0.9;adtype=AutoReverseDiff()),draws;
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
