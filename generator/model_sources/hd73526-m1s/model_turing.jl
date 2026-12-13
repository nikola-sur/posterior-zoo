# Gregory2005 Table2 M1s; full seven-parameter state, doi:10.1086/432594.
using Turing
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
@model function target_model(y=Y)
    u ~ product_distribution(fill(Uniform(0,1),6))
    velocity_offset ~ Normal(0,100)
    # Cancel bookkeeping normal to retain original flat systemic-velocity prior.
    @addlogprob! -logpdf(Normal(0,100),velocity_offset)
    period := .5*exp(log(3732/.5)*u[1])
    amplitude := expm1(log(401)*u[2])
    eccentricity := u[3]
    phase := 2*pi*u[4]
    omega := 2*pi*u[5]
    jitter := expm1(log(101)*u[6])
    for j in eachindex(DT)
        mean=velocity_offset+amplitude*rv_unit(DT[j]/period+u[4],eccentricity,omega)
        y[j] ~ Normal(mean,sqrt(ERROR[j]^2+jitter^2))
    end
end
