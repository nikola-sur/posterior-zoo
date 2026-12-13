# Full child partition including background 0, with nuisance parameters integrated out.
# Falling-factorial correction makes the target invariant to numerical parent labels.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

function partition_weight(assignment)
    occupied = unique(filter(>(0),assignment))
    result = BACKGROUND[count(==(0),assignment)+1]
    result += LOG_FACTORIAL[N-length(occupied)+1] - LOG_FACTORIAL[N+1]
    for label in occupied
        points = X[findall(==(label),assignment),:]
        m = size(points,1)
        centered = points .- sum(points,dims=1)./m
        a = 0.001 + sum(abs2,centered[:,1])
        c = 0.001 + sum(abs2,centered[:,2])
        b = sum(centered[:,1].*centered[:,2])
        result += H[m+1] - (5+m)/2*log(a*c-b*b)
    end
    return result
end

@model function neyman_scott()
    assignment ~ filldist(DiscreteUniform(0,N),N)
    Turing.@addlogprob! partition_weight(assignment)
end
model = neyman_scott()
