# Full canonical no-duplicates linkage partition. Comparison probabilities and
# overlap proportions marginalized under the published Dirichlet(1) priors.
using Turing
include(joinpath(@__DIR__,"data_turing.jl"))

function linkage_weight(assignment)
    groups = unique(assignment)
    overlap = zeros(Int,7)
    matched = zeros(Int,3,7,4)
    for label in groups
        members = findall(==(label),assignment)
        first(members) == label || return -Inf
        length(unique(FILES[members])) == length(members) || return -Inf
        overlap[sum(2^(3-FILES[i]) for i in members)] += 1
        for a in eachindex(members), b in a+1:length(members)
            i,j = members[a],members[b]
            group = FILES[i]+FILES[j]-2
            code = CODE[i,j]
            for field in 1:7
                level,code = code%5,code÷5
                level > 0 && (matched[group,field,level] += 1)
            end
        end
    end
    k = length(groups)
    result = sum(LOG_FACTORIAL[overlap .+ 1])+LOG_FACTORIAL[k+1]-LOG_FACTORIAL[k+7]
    for counts in [matched,TOTAL-matched], group in 1:3, field in 1:7
        levels = LEVELS[field]
        cell = counts[group,field,1:levels]
        result += sum(LOG_FACTORIAL[cell .+ 1])-LOG_FACTORIAL[sum(cell)+levels]+LOG_FACTORIAL[levels]
    end
    return result
end

@model function linkage()
    assignment ~ filldist(DiscreteUniform(1,N),N)
    Turing.@addlogprob! linkage_weight(assignment)
end
model = linkage()
