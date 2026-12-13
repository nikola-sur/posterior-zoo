# Range-only SLAM: 22 SE(2) poses and four planar landmarks.
# Source: doi:10.1109/LRA.2022.3189786, NSFG Plaza1 prefix X0–X21.
using Turing, LinearAlgebra
function compose(p,q)
    c=cos(p[3]); s=sin(p[3])
    [p[1]+c*q[1]-s*q[2],p[2]+s*q[1]+c*q[2],p[3]+q[3]]
end
function pose_exp(h)
    w=h[3]
    a=abs(w)<1e-6 ? 1-w^2/6 : sin(w)/w
    b=abs(w)<1e-6 ? w*(0.5-w^2/24) : 2*sin(w/2)^2/w
    [a*h[1]-b*h[2],b*h[1]+a*h[2],w]
end
function physical_state(z)
    previous=zeros(eltype(z),3)
    poses=map(1:N_POSE) do j
        h=CHOL[j]*z[3j-2:3j]
        previous=compose(compose(previous,MOTION[j]),pose_exp(h))
    end
    (poses=poses, landmarks=[CENTER+SCALE_LMK*z[3*N_POSE+2*k-1:3*N_POSE+2*k] for k in 1:N_LMK])
end
function logtarget(z)
    # The landmark prior is flat on the entire plane, not Gaussian.
    any(abs((CHOL[j]*z[3j-2:3j])[3])>=pi for j in 1:N_POSE) && return -Inf
    state=physical_state(z)
    lp=sum(logpdf.(Normal(),z[1:3*N_POSE]))
    for j in 1:N_RANGE
        predicted=norm(state.poses[POSE_IDX[j]][1:2]-state.landmarks[LMK_IDX[j]])
        lp+=logpdf(Normal(predicted,RANGE_SD[j]),RANGE_Y[j])
    end
    lp
end
@model function target_model()
    base=MvNormal(zeros(D),I)
    z ~ base
    # Cancel this bookkeeping base, preserving the flat landmark prior.
    @addlogprob! logtarget(z)-logpdf(base,z)
end
