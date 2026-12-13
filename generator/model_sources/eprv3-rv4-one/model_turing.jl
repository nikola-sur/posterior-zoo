# EPRV3 dataset4, primary broad priors, one planet.
# Source: Inputs commit88c9bbb18737f8a029cb900a190e8b7b7e3e7fb7/model/model.tex.
# Prior-CDF coordinates preserve each normalized truncated prior.
using Turing, LinearAlgebra
function rv_unit(phase,e,omega)
    m=2*pi*(phase-floor(phase+0.5))
    a=(1-e)/(4*e+0.5); b=0.5*abs(m)/(4*e+0.5)
    w=cbrt(b+sqrt(b*b+a*a*a)); s=w-a/w
    if m<0; s=-s; end
    s-=0.078*s^5/(1+e)
    E=m+e*(3*s-4*s^3)
    for _ in 1:3; E-=(E-e*sin(E)-m)/(1-e*cos(E)); end
    (cos(omega)*(1-e^2)*cos(E)-sin(omega)*sqrt(1-e^2)*sin(E))/(1-e*cos(E))
end
@model function target_model()
    u ~ product_distribution(fill(Uniform(0,1),7))
    period := 1.25*exp(log(8000)*u[1])
    amplitude := expm1(log(1000)*u[2])
    eccentricity := .2*sqrt(-2*log1p(-u[3]*(1-exp(-12.5))))
    omega := 2*pi*u[4]
    mean_phase := 2*pi*u[5] # epoch: first observation, uniform at any fixed epoch
    jitter := expm1(log(100)*u[6])
    offset := 2000*u[7]-1000
    residual=VELOCITY.-offset.-amplitude*rv_unit.(DT/period.+u[5],eccentricity,omega)
    variance=EIGENVALUE.+jitter^2
    @addlogprob! -.5*(length(DT)*log(2*pi)+sum(log,variance)+sum((QT*residual).^2 ./ variance))
end
