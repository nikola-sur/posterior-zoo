# Carlin–Chib Radiata posterior; discrete model indicator marginalized.
# Source: doi:10.1111/j.2517-6161.1995.tb02042.x.
using Turing, LinearAlgebra
function logtarget(z)
    n,ybar,yy,xx1,xy1,xx2,xy2 = STATS
    alpha=3000+1000*z[1]; slope=185+100*z[2]
    ell=log(100000)+z[3]; inv_v=exp(-ell)
    rss0=yy+n*(ybar-alpha)^2
    l1=log(0.9995)-0.5*(rss0+slope^2*xx1-2*slope*xy1)*inv_v
    l2=log(0.0005)-0.5*(rss0+slope^2*xx2-2*slope*xy2)*inv_v
    m=max(l1,l2)
    # Independent Normal coefficient priors, IG(3,180000) variance prior,
    # and log-variance Jacobian. z[3]=log(variance/100000).
    return -0.5*sum(abs2,z[1:2])-(3+n/2)*ell-180000*inv_v+m+log(exp(l1-m)+exp(l2-m))
end
@model function target_model()
    base=MvNormal(zeros(3),I)
    z ~ base
    # Cancel the bookkeeping base: it is not an additional prior.
    @addlogprob! logtarget(z)-logpdf(base,z)
end
physical_parameters(z)=(alpha=3000+1000*z[1],slope=185+100*z[2],variance=100000*exp(z[3]))
