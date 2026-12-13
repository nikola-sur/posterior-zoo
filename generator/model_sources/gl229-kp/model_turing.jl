# Gl229 kernel-phase-only deposited target, doi:10.5281/zenodo.13851639.
# Physical conversion preserves the source's period and uncertainty conventions.
using Turing,LinearAlgebra
function physical_parameters(z)
    u=1 ./ (1 .+exp.(-z[1:7]))
    (eccentricity=.999*u[1],period=5+15*u[2],cosi=2*u[3]-1,omega=2*pi*u[4],
     node=2*pi*u[5],ratio=u[6],tau=u[7],mass=.0009543*(71.4+.5*z[8]),
     parallax=173.574+.017*z[9],jitter=180 ./ (1 .+exp.(-z[10:14])))
end
function eccentric_anomaly(phase,e)
    m=2*pi*(phase-floor(phase+.5));a=(1-e)/(4*e+.5);b=.5*abs(m)/(4*e+.5)
    w=cbrt(b+sqrt(b*b+a*a*a));s=w-a/w
    if m<0;s=-s;end
    s-=.078*s^5/(1+e);E=m+e*(3*s-4*s^3)
    for _ in 1:3;E-=(E-e*sin(E)-m)/(1-e*cos(E));end
    E
end
function logtarget(z)
    p=physical_parameters(z)
    (p.mass<=.001 || p.parallax<=.0001) && return -Inf
    # Logistic Jacobians and standardized normal residuals encode source priors.
    softplus(x)=max(x,0)+log1p(exp(-abs(x)))
    lp=sum(-softplus(x)-softplus(-x) for x in vcat(z[1:7],z[10:14]))+sum(logpdf.(Normal(),z[8:9]))
    year=365.2568983840419/365.25
    a=cbrt(p.mass*(p.period*year/365.25)^2)*p.parallax
    for h in 1:H
        E=eccentric_anomaly((DT[h]-p.tau*p.period)/(p.period*year^2),p.eccentricity)
        X=cos(E)-p.eccentricity;Y=sqrt(1-p.eccentricity^2)*sin(E)
        xw=cos(p.omega)*X-sin(p.omega)*Y;yw=sin(p.omega)*X+cos(p.omega)*Y
        ra=a*(sin(p.node)*xw+cos(p.node)*p.cosi*yw)
        dec=a*(cos(p.node)*xw-sin(p.node)*p.cosi*yw)
        sep=p.ratio*hypot(ra,dec)/(1+p.ratio)
        left=floor(Int,clamp(sep/2,0,49))+1
        coupling=sep<=100 ? FIBER[left]+(sep/2-left+1)*(FIBER[left+1]-FIBER[left]) : zero(sep)
        c=p.ratio*coupling
        phase=-2*pi^2/(180*3600*1000)*(U[h]*ra+V[h]*dec)
        visphase=180/pi*atan.(c*sin.(phase),1 .+ c*cos.(phase))
        variance=KP_ERR2[h].+p.jitter[EPOCH_GROUP[h]]^2
        residual=KP_OBS[h]-B*visphase
        lp-=.5*sum(log.(variance)+residual.^2 ./ variance)
    end
    lp
end
@model function target_model()
    base=MvNormal(zeros(14),I)
    z ~ base
    # Cancel bookkeeping Gaussian; physical priors are already in logtarget.
    @addlogprob! logtarget(z)-logpdf(base,z)
end
