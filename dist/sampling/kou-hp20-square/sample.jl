#!/usr/bin/env julia
# Pivot Metropolis samples of the square-lattice HP20 polymer, T=0.5.
# Source: Kou, Zhou & Wong (2006), https://doi.org/10.1214/009053606000000515
# Independent implementation; Julia 1.10+, standard libraries only.
# julia sample.jl --draws 1000 --seed 123 --output samples.csv
# Samples are correlated MCMC states; defaults do not establish convergence.
using Random
const SEQUENCE = collect("HPHPPHHPHPPHPHHPPHPH")
const SYMMETRIES = ((1,0,0,1),(-1,0,0,1),(1,0,0,-1),(-1,0,0,-1),
                    (0,1,1,0),(0,-1,1,0),(0,1,-1,0),(0,-1,-1,0))

function contacts(state)
    return sum(SEQUENCE[i] == SEQUENCE[j] == 'H' &&
               abs(state[i][1]-state[j][1])+abs(state[i][2]-state[j][2]) == 1
               for i in 1:20 for j in i+2:20)
end

function propose(state,pivot,symmetry)
    a,b,c,d=symmetry
    x,y=state[pivot]
    proposal=vcat(state[1:pivot],[(x+a*(u-x)+b*(v-y),y+c*(u-x)+d*(v-y)) for (u,v) in state[pivot+1:end]])
    return length(Set(proposal)) == 20 ? proposal : state
end

function step(rng,state)
    # Pivot 2..19 keeps r_1=(0,0), r_2=(1,0); reflections remain distinct.
    candidate=propose(state,rand(rng,2:19),rand(rng,SYMMETRIES))
    delta=contacts(candidate)-contacts(state)
    return delta >= 0 || rand(rng) < exp(2*delta) ? candidate : state
end

function main(args=ARGS)
    opts=Dict("--draws"=>"1000","--seed"=>"123","--output"=>"samples.csv","--warmup"=>"10000","--thin"=>"100")
    iseven(length(args)) || error("Each option requires a value")
    for i in 1:2:length(args)
        haskey(opts,args[i]) || error("Unknown option: "*args[i])
        opts[args[i]]=args[i+1]
    end
    draws=parse(Int,opts["--draws"]);seed=parse(Int,opts["--seed"])
    warmup=parse(Int,opts["--warmup"]);thin=parse(Int,opts["--thin"])
    draws>0 && warmup>=0 && thin>0 || error("Require draws>0, warmup>=0, thin>0")
    rng=Xoshiro(seed)
    state=[(i,0) for i in 0:19]
    for _ in 1:warmup
        state=step(rng,state)
    end
    output=opts["--output"]
    open(output,"w") do io
        println(io,join(["$(axis)_$(i)" for i in 1:20 for axis in ("x","y")],","))
        for _ in 1:draws
            for _ in 1:thin
                state=step(rng,state)
            end
            println(io,join([value for point in state for value in point],","))
        end
    end
    println("Wrote $draws correlated MCMC configurations to $output (seed=$seed).")
    println("Check multiple chains and mixing; the run length is not a convergence guarantee.")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
