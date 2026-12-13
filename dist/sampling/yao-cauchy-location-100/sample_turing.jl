#!/usr/bin/env julia
# Cauchy location: standalone Turing NUTS sampler.
# Requires Julia 1.10.8 or newer. Tested with Julia 1.13.4 and Turing 0.49.0.
# Setup once in a new folder:
#   julia --project=. -e 'using Pkg; Pkg.add(PackageSpec(name="Turing", version="0.49.0"))'
# Run:
#   julia --project=. sample_turing.jl --draws 1000 --warmup 1000 --chains 4 --seed 42 --output samples.csv
# All catalogue inputs are embedded; no repository checkout or data download is needed.
# MCMC output is not certified reference sampling: inspect diagnostics and compare chains.
# Source: https://doi.org/
# A scalar location on the real line, flat Lebesgue prior, known Cauchy scale 1. For the exact paper-code realization call R set.seed(100), draw 50 observations from Cauchy(−10,1) and 50 from Cauchy(10,1), in that order. The paper describes random mixture membership. The code fixes the group sizes.
using Turing, Random, LinearAlgebra

const D = 1
const DAT = [-8.550531141672646, -8.950591755164098, -16.028730736674824, -9.820990981740474, 0.08795404562366826, 9.596329217580724, -10.668621252943979, -7.682736999481884, -16.787933111771885, -9.40748991341214, -12.414289139421339, -10.388079393700789, -8.7884680688723, -6.9713468045543685, -10.924092926416016, -11.702830349717546, -9.25108231874542, -7.9170879379600585, -7.8839559597621065, -11.468570260489956, -18.85103522302733, -11.282491496212053, -18.260211574666656, -11.006478630060665, -6.100097410500373, -9.402563447445514, -10.879935989552378, -10.388845663743977, -16.431828439737007, -8.808657075489045, 17.20767129361182, -10.228462800475318, -8.057167572582973, -10.145021837329846, -11.420254448183492, -10.361962631682688, -9.363584577637939, -12.32305059368479, -10.03279698347397, -9.56618347885903, -8.301055963116971, -10.45106147601008, -10.840135206077916, -10.602890576484084, -12.971717104032969, 26.293671331260526, -10.825376602654856, -10.380646164154296, -9.235760215138132, -8.55713730259792, 11.697349638164999, 10.720221184918024, 10.913925123447187, 11.17000572208197, 6.610546702637315, 11.021534304904156, 10.408656552807086, 10.881093259011624, 6.840628881829732, 10.782791572387977, 18.73110695088194, 7.992399063648425, 9.875499362665442, 8.384123319334972, 15.74551540434408, 12.087093786344969, 17.144012667926212, 15.774069413001902, 10.969631614327259, 8.570956546231564, 13.534552889781157, 11.663664876207678, 5.6896917265805635, 9.89595150703475, 8.204846011390764, 7.579286916311693, 9.516528307198842, 9.144717247264063, 9.425552120855523, 10.295679156687328, 17.82202190215401, 6.902400365147479, 9.742312193346637, 9.94598781583677, 10.119321805724015, 5.997770181355486, 8.889253001497504, 10.992129338440874, 11.38310063240586, 8.890322844562434, 9.699068186138108, 10.774757931963302, 12.093236682676544, 16.10252597563818, 9.697258499808957, 12.76232989824981, -8.212780880154465, 10.415093823855765, 10.094989816239703, 9.128412152809116]

# Stable log-sum-exp and logistic-transform helpers, compatible with automatic differentiation.
function lse(values)
    m = maximum(values)
    return m + log(sum(exp.(values .- m)))
end
softplus(x) = x > 0 ? x + log1p(exp(-x)) : log1p(exp(x))
sigmoid(x) = exp(-softplus(-x))

function physical_logkernel(x)
    return -sum(log1p.((DAT .- x[1]).^2))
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
