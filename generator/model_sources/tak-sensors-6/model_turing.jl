# Four unknown sensors and two fixed anchors; all 14 edges contribute.
# Tak et al., https://doi.org/10.6084/m9.figshare.5727080.v2 (CC BY 4.0).
# z stores (x,y) for each unknown sensor in sequence.
using Turing, LinearAlgebra

@model function target_model()
    z ~ MvNormal(zeros(8),PRIOR_SD^2*I)
    positions=vcat(permutedims(reshape(z,2,4)),ANCHORS)
    for j in eachindex(FIRST)
        r2=sum(abs2,positions[FIRST[j],:]-positions[SECOND[j],:])
        log_detect=-r2/(2*DETECTION_SCALE^2)
        if MEASURED[j]>0
            @addlogprob! log_detect+logpdf(Normal(sqrt(r2),DISTANCE_SD),MEASURED[j])
        else
            @addlogprob! log(-expm1(log_detect))
        end
    end
end
