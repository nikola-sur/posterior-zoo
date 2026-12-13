"""Two-survey latent-ID acoustic frog model with native binary memberships.
Animal identity and call-time offsets are integrated out. Every recorded capture
pattern and arrival-time difference is retained. Mixed discrete/continuous target.
"""
import pymc as pm
import pytensor.tensor as pt
from data_pymc import TRAPS, UPPER, CAPTURE, ARRIVAL, OCCASION, M, EXPOSURE, SOUND_SPEED

def build_model():
    with pm.Model() as model:
        centers=pm.Uniform("centers",0,UPPER,shape=(2,M,2))
        psi=pm.Uniform("psi",0,1)
        live=pm.Bernoulli("live",p=psi,shape=(2,M))
        rate=pm.Uniform("rate",0,10)
        sigma=pm.Uniform("sigma",0,10)
        timing_sd=pm.Uniform("timing_sd",0,1)
        g0=pm.Uniform("g0",0,20)
        for occasion in range(2):
            captured=CAPTURE[OCCASION==occasion];arrival=ARRIVAL[OCCASION==occasion]
            number=captured.sum(axis=1)
            d2=pt.sum((centers[occasion,:,None,:]-TRAPS[None,:,:])**2,axis=2)
            travel=pt.sqrt(d2)/SOUND_SPEED
            log_hazard=pt.log(g0)-d2/(2*sigma**2)
            log_no=-pt.exp(log_hazard)
            log_p=pt.switch(log_hazard < -35,log_hazard,pt.log(-pt.expm1(log_no)))
            detection=-pt.expm1(pt.sum(log_no,axis=1))
            pm.Potential(f"poisson_exposure_{occasion}",-EXPOSURE*rate*pt.sum(live[occasion]*detection))
            sums=arrival.sum(axis=1)[:,None]-pt.dot(captured,travel.T)
            squares=(arrival**2).sum(axis=1)[:,None]-2*pt.dot(arrival,travel.T)+pt.dot(captured,(travel**2).T)
            mark=pt.dot(captured,log_p.T)+pt.dot(1-captured,log_no.T)
            mark+=(1-number[:,None])*pt.log(timing_sd)-.5*(squares-sums**2/number[:,None])/timing_sd**2
            mark+=pt.switch(live[occasion][None,:]>0,0.,-float("inf"))
            pm.Potential(f"observed_calls_{occasion}",pt.sum(pt.log(rate)+pt.logsumexp(mark,axis=1)))
    return model
