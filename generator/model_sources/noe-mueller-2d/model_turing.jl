# Mueller potential, unbounded plane at temperature 1.
# Independent formula transcription; Noe et al., https://zenodo.org/records/3242635.
using Turing, LinearAlgebra

function logtarget(x)
    dx=x[1].-CENTERS[:,1]; dy=x[2].-CENTERS[:,2]
    -SCALE*sum(AMPLITUDES.*exp.(A.*dx.^2+B.*dx.*dy+C.*dy.^2))
end
@model function target_model()
    base=MvNormal(zeros(2),I)
    x ~ base
    # Cancel bookkeeping Gaussian, preserving flat planar volume measure.
    @addlogprob! logtarget(x)-logpdf(base,x)
end
