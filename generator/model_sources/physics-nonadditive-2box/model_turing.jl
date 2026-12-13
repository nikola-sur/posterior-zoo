# Native discrete box memberships and continuous periodic positions.
# Hard boundaries require local/cluster moves, not HMC/NUTS.
using Turing
include(joinpath(@__DIR__, "data_turing.jl"))

function valid_configuration(box, position)
    for i in 1:N-1, j in i+1:N
        box[i] == box[j] || continue
        dx,dy = abs(position[i,1]-position[j,1]),abs(position[i,2]-position[j,2])
        dx,dy = min(dx,SIDE-dx),min(dy,SIDE-dy)
        diameter = SPECIES[i]==SPECIES[j] ? 1.0 : 3.0
        dx*dx+dy*dy >= diameter*diameter || return false
    end
    true
end

@model function two_box()
    box ~ filldist(Bernoulli(0.5), N)
    position ~ filldist(Uniform(0,SIDE), N,2)
    Turing.@addlogprob! valid_configuration(box,position) ? 0.0 : -Inf
end
model = two_box()
