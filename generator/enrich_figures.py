"""Reproducible physics and historical orbital probability views; no sampler runs."""
import argparse
import json
from pathlib import Path
import shutil
import numpy as np
from scipy.special import gammaln, logsumexp
if __package__:
    from .improve_figures import ROOT, TEAL, INK, ORANGE, plt
else:
    from improve_figures import ROOT, TEAL, INK, ORANGE, plt


def potts_marginal(n=576, beta=1.64, q=4):
    k=np.arange(n+1)
    logw=beta*k*(k-1)/(n-1)-gammaln(k+1)
    def coefficients(colors,cap=n):
        prev=np.full(n+1,-np.inf);prev[0]=0
        for _ in range(colors):
            cur=np.empty(n+1)
            for total in range(n+1):
                j=np.arange(min(total,cap)+1)
                cur[total]=logsumexp(logw[j]+prev[total-j])
            prev=cur
        return prev
    terms=logw+coefficients(q-1)[::-1]
    p=np.exp(terms-logsumexp(terms))
    majority=q*p[n//2+1:].sum()
    capped=1-np.exp(coefficients(q,n//2)[n]-logsumexp(terms))
    assert abs(majority-capped)<1e-11
    return p,float(majority)


def ising():
    # Numeric transcription credited in THIRD_PARTY_NOTICES.md (CC BY 4.0).
    h=np.array([-.47921821,-.10207621,.4780673,.39407213,-.15239487,-.44938277,-.91715616,-.73303354,-.40145444,-.55915183])
    j=np.array([.99121054,-.84436089,.83043895,-.95766024,1.02814718,-1.24969204,-.81649925,.92147578,-1.11394418])
    states=np.arange(1024);s=1-2*((states[:,None]>>np.arange(9,-1,-1))&1)
    energy=(s[:,:-1]*s[:,1:])@j+s@h
    p=np.exp(-(energy-energy.min())/.1);p/=p.sum()
    return s.mean(axis=1),p


def alias_mass():
    # Gregory (2005), Table 5, M1s only; common factor 1e-39 cancels.
    z=np.array([1.2,1.1,26.]);delta=np.array([.03,.01,3.])
    lo=z-delta;hi=z+delta
    lower=lo/(lo+hi.sum()-hi);upper=hi/(hi+lo.sum()-lo)
    return z/z.sum(),lower,upper


def publish(out,r,fig,label,caption,values,method,parameters,uncertainty,keep='lead'):
    if not r.get('enriched_figure') and keep=='lead':
        shutil.copyfile(out/'plots'/f"{r['id']}.webp",out/'plots'/f"{r['id']}-alt.webp")
        r['alt']=r['fig']
    fig.savefig(out/'plots'/f"{r['id']}.webp",dpi=160,transparent=True,bbox_inches='tight',pad_inches=.15)
    plt.close(fig)
    r.update(fig=[label,caption],view='Mass & marginals',figure_upgrade=True,enriched_figure=True,figure_data=True)
    r['figure_provenance']=dict(method=method,parameters=parameters,seed=None,
        command='python generator/enrich_figures.py --output dist',source_urls=[s['url'] for s in r['sources']],uncertainty=uncertainty)
    (out/'figure-data'/f"{r['id']}.json").write_text(json.dumps(dict(id=r['id'],values=values,**r['figure_provenance']),indent=2)+'\n')


def main(out):
    rows=json.loads((out/'catalog.json').read_text());rr={r['id']:r for r in rows}
    p,majority=potts_marginal()
    assert abs(majority-.295004241561385)<1e-10
    fig,axes=plt.subplots(1,2,figsize=(7.4,3.8),layout='constrained',gridspec_kw={'width_ratios':[1.6,1]})
    k=np.arange(577)
    axes[0].plot(k/576,p,color=TEAL)
    axes[0].fill_between(k/576,0,p,where=k>288,color=TEAL,alpha=.25)
    axes[0].axvline(.5,color=ORANGE,ls='--',lw=1)
    axes[0].set(xlabel='Fraction of sites in one named color',ylabel='Probability per count',title='Exact occupancy marginal')
    axes[1].bar(['No majority','Any majority'],[1-majority,majority],color=[INK,TEAL])
    axes[1].set(ylim=(0,1),ylabel='Probability',title='Label-invariant event')
    for i,v in enumerate([1-majority,majority]):axes[1].text(i,v+.03,f'{100*v:.3g}%',ha='center')
    publish(out,rr['physics-potts-cw4'],fig,'Exact order-parameter mass',
        'Complete-graph Potts model: N = 576, q = 4, β = 1.64. Left: one color’s count marginal, integrating over all other counts with multinomial multiplicity. Right: strict majority in any color has probability 0.29500424. The four majority events are disjoint, so their mass is four times the shaded tail. This is not the finite-dimensional auxiliary-field slice retained as an alternate.',
        {'counts':k.tolist(),'one_color_mass':p.tolist(),'any_strict_majority':majority},
        'Log-space convolution of color-count weights, cross-checked with an independent capped-count partition sum.',
        {'sites':576,'colors':4,'beta':1.64,'weight':'N! product exp(beta*k*(k-1)/(N-1))/k!'},
        'Exact finite sum evaluated in floating point; no sampling error. The parameter value is the specified finite benchmark, not an inferred critical point.')
    notice=' Public numeric transcription and auxiliary transformation: see THIRD_PARTY_NOTICES.md; source license rechecked 2026-12-13.'
    if notice not in rr['physics-layden-10']['rights']:rr['physics-layden-10']['rights']+=notice
    m,p=ising();order=np.argsort(p)[::-1][:6];values=np.r_[p[order],1-p[order].sum()]
    fig,ax=plt.subplots(figsize=(6.7,3.8),layout='constrained')
    ax.bar([str(i) for i in order]+['Other\n1018'],values,color=[TEAL,INK,ORANGE,TEAL,INK,ORANGE,'#8996aa'])
    ax.set(xlabel='Spin configuration ID (binary encoding)',ylabel='Exact probability',title='Ten-spin chain · competing microscopic states',ylim=(0,max(values)*1.2))
    for i,v in enumerate(values):ax.text(i,v+.007,f'{100*v:.3g}%',ha='center',fontsize=9)
    publish(out,rr['physics-layden-10'],fig,'Exact state mass',
        'Six most probable configurations and the combined mass of all other 1,018 states at T = 0.1. Full enumeration uses the transcribed ten fields and nine bonds; a zero bit denotes spin +1, most significant bit first. State 480 carries 0.42634420. The magnetization marginal remains available as an alternate: a one-dimensional observable can hide distinct microscopic states.',
        {'state_ids':list(range(1024)),'state_mass':p.tolist(),'magnetization':m.tolist()},
        'Enumerate all 1,024 binary configurations and normalize exp(-E/T). Numeric coefficient transcription credited to David Layden, Zenodo v1, CC BY 4.0.',
        {'temperature':.1,'energy':'sum bond_i*s_i*s_(i+1) + sum field_i*s_i','spin_count':10,'coefficient_source':'generator/enrich_figures.py; THIRD_PARTY_NOTICES.md'},
        'Exact for the eight-decimal transcribed coefficients; floating-point normalization. No Monte Carlo draws. This is not a reproduction of the quantum-proposal experiment.')
    p,lo,hi=alias_mass()
    fig,ax=plt.subplots(figsize=(6.4,3.8),layout='constrained')
    ax.bar(['128 days','190 days','376 days'],p,color=[INK,ORANGE,TEAL])
    ax.errorbar(range(3),p,yerr=[p-lo,hi-p],fmt='none',ecolor='#293954',capsize=6)
    for i,v in enumerate(p):ax.text(i,hi[i]+.025,f'{100*v:.3g}%',ha='center')
    ax.set(ylim=(0,1.08),ylabel='Conditional alias probability',title='HD 73526 · historical one-planet M1s model')
    publish(out,rr['hd73526-m1s'],fig,'Published alias mass',
        'Normalize the three M1s mode evidences in Gregory (2005), Table 5: 1.2, 1.1 and 26 in units of 10⁻³⁹. Whiskers show a sensitivity envelope formed by varying each evidence through its reported ± value and renormalizing; they are not confidence or credible intervals. Conditional on these three historical single-planet solutions; excludes M1 model averaging and any undiscovered aliases.',
        {'period_days':[128,190,376],'evidence_units_1e_minus39':[1.2,1.1,26],'reported_plus_minus':[.03,.01,3],'conditional_mass':p.tolist(),'sensitivity_lower':lo.tolist(),'sensitivity_upper':hi.tolist()},
        'Normalize published rounded evidence estimates; for each lower bound decrease that evidence and increase both others, and reverse for the upper bound.',
        {'paper_table':5,'model':'M1s','observations':'Tinney et al. (2003) only','sources_of_variation':'reported evidence ± values, not a joint uncertainty model'},
        'Published Monte Carlo evidence approximations; their covariance is unavailable. Sensitivity whiskers have no coverage interpretation and do not cover unreported modes.',keep='alternate')
    (out/'catalog.json').write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':')))
    print('Updated Potts, Ising and historical orbital views.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'dist')
    main(parser.parse_args().output.resolve())
