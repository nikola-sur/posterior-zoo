# Brewer section4 GalaxyField exact target; first count galaxies are active.
# No ordering constraint; inactive unit-cube atoms have normalized priors.
# atom_u packs eight coordinates of galaxy1, then galaxy2, etc.
using Turing
function galaxy_parameters(h,u)
    flux_lower=1e-3*exp(log(1e6)*h[1]);width_lower=.002*exp(log(1000)*h[3])
    b1=h[5];a1=b1*h[6];b2=h[7];a2=b2*h[8]
    (x=-1+2*u[1],y=-1+2*u[2],flux=flux_lower*(1-u[3])^(-h[2]),
     width=width_lower*(1-u[4])^(-h[4]),ratio=.2+.8*u[5],angle=pi*u[6],
     inner=a1+(b1-a1)*u[7],fraction=a2+(b2-a2)*u[8])
end
@model function target_model()
    hyper_u ~ product_distribution(fill(Uniform(0,1),8))
    atom_u ~ product_distribution(fill(Uniform(0,1),8*MAX_COUNT))
    count ~ DiscreteUniform(0,MAX_COUNT)
    log_sigma ~ Uniform(0,log(1e6))
    if !(0<=count<=MAX_COUNT)
        @addlogprob! -Inf
        return nothing
    end
    prediction=zeros(eltype(atom_u),size(IMAGE))
    for k in 1:count
        p=galaxy_parameters(hyper_u,atom_u[8*k-7:8*k])
        xx=(X.-p.x)*cos(p.angle)+(Y.-p.y)*sin(p.angle)
        yy=-(X.-p.x)*sin(p.angle)+(Y.-p.y)*cos(p.angle)
        r2=p.ratio*xx.^2+yy.^2/p.ratio
        w2=p.width^2;i2=(p.width*p.inner)^2
        outer=ifelse.(r2.<25*w2,(1-p.fraction)*p.flux/(2*pi*w2)*exp.(-.5*r2/w2),0)
        core=ifelse.(r2.<25*i2,p.fraction*p.flux/(2*pi*i2)*exp.(-.5*r2/i2),0)
        prediction=prediction+outer+core
    end
    variance=exp(2*log_sigma).+PIXEL_SD.^2
    @addlogprob! -.5*sum(log.(2*pi*variance)+(IMAGE-prediction).^2 ./ variance)
end
