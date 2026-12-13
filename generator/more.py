exec(open('build.py').read().split('# BEGIN PRIMARY FIGURES')[0])
plots={int(k):v for k,v in read('plots.json').items()}
panel(3,0);ax.bar(["Below 1/√2","Above 1/√2"],[.8471712128,.1528287872],color=ink);ax.set_ylim(0,1);finish("Region mass","Independent Gauss–Legendre integration over the two parameter regions.","First parameter","Probability")
x=np.linspace(0,23,650);d=dat(5);ss=x[:,None]**2+d[8:]**2
z=1/25+(1/ss).sum(1);b=(d[:8]/ss).sum(1)
lp=-np.log1p((x/5)**2)-.5*(np.log(ss).sum(1)+np.log(z)+(d[:8]**2/ss).sum(1)-b*b/z)
curve(15,0,x,np.exp(lp-lp.max()),'Marginal for the between-school standard deviation after integrating out the mean and all eight school effects. Peak scaled to one.','Between-school SD τ','Marginal','Relative density')
X,Y=grid((-3,3),(-3,3));a=X**4+1e-6;b=Y**4+1e-6;c=X**2*Y**2*np.tanh(2);det=a*b-c*c
Z=-2*np.log(det)-sum(.5*(b*u*u+a*v*v-2*c*u*v)/det for u,v in dat(17).reshape(-1,2))
density(28,3,X,Y,Z,'The mean is fixed at zero and θ₅ at 2. Squared scales give the four quadrants identical density.','Density slice','θ₃','θ₄',lim=18)
x=np.linspace(-.28,.28,1400);a,b=orig(10)['lower_box'][0],orig(10)['upper_box'][0]
def trunc(m,s):
 return (ndtr((b-m)/s)-ndtr((a-m)/s))**19*np.exp(-.5*((x-m)/s)**2)/s
v=trunc(0,.1)+100*trunc(.031,.01);curve(34,4,x,np.log10(v),'One coordinate after integrating the other 19 over the box. The log scale exposes the broad low-weight component.','x₁','Marginal','Log₁₀ relative density')
x=np.linspace(-6.8,6.8,1600);y=(2*np.exp(-.5*((x+5.25)/.1)**2)/.1+np.exp(-.5*(x-5.25)**2/.2)/np.sqrt(.2))/(3*np.sqrt(2*np.pi))
curve(73,0,x,y,'First coordinate of the Gaussian mixture. The component at −5.25 has twice the integrated weight and smaller variance.','x₁',ylabel='Density')
x=np.linspace(-8,8,1000);curve(47,1,x,128*(1.044*x*x-.022*x**4)+1000,'Slice along equal field values on all 128 lattice sites. The log density is shifted by 1,000 for display.','Uniform field value','Density slice','Shifted log density')
v=np.array([36098079,31656934,12473446,2943974,517984,77080,10364,1194,96,4]);curve(11,2,-np.arange(10),softmax(np.log(v)+2*np.arange(10)),'Enumeration counts reweighted by the Boltzmann factor at T = 0.5.','Energy','Exact mass',bars=True)
u=2**np.arange(5);p=np.arange(8,3,-1)/17
v=np.prod(np.where(np.arange(32)[:,None]&u,p,1-p),axis=1)
curve(21,4,np.arange(32),v,'Independent label flips across five present classes. The bit mask indexes the 32 possible outcomes.','Flip mask','Exact mass',bars=True)
curve(57,0,np.arange(6),np.array([1,13,46,46,13,1])/120,'Grouping the 120 equiprobable encounter histories by number of misidentification pairs.','Error pairs','Exact mass',bars=True)
curve(45,1,np.arange(1,5),[8.7354,7.4601,4.5176,3.4196],'Estimated probability of eRMSD below 0.72 from each archived histogram, expressed per million.','Histogram block','Archive','Parts per million',True)
curve(127,3,[1,2,3],[.3773,.3737,.3666],'Three weighted tempered Gibbs estimates for the first predictor, each from 30,000 samples of the new seeded realization.','Run','Diagnostic','Inclusion probability',True)
v=rows('extension/galaxyfield/paper-histogram.csv')
curve(51,2,[int(r['N']) for r in v],[float(r['plotted_count'])/300 for r in v],'Galaxy count distribution from the 300 archived posterior samples. The image contains 47 injected galaxies.','Galaxy count','Archive',bars=True)
r=rows('extension/results/richardson-green-galaxy82/full_k_comparison.csv')[0]
curve(82,0,np.arange(1,21),[float(r['p_K'+str(j)]) for j in range(1,21)],'Mixture size from four million retained reversible-jump sweeps. The display truncates at 20 components.','Mixture components','Empirical mass',bars=True)
x,y=np.loadtxt(folder(128)/'reference/histogram.csv',delimiter=',',skiprows=1).T;panel(128,3);ax.bar(x,y/y.sum(),width=.0055,align='edge',color=ink);finish('Archive','Digitized slope-reset variance histogram from Figure 7. Heights are normalized to sum to one.','Slope-reset variance','Bin probability')
panel(12,1)
for j,f in enumerate(sorted((folder(12)/'validation').glob('gibbs-*.csv'))):
 a=np.loadtxt(f,skiprows=1,delimiter=',');ax.plot(a[:,0],a[:,2],color=colors[j],lw=.9)
finish('Diagnostic','Four independent Gibbs runs on the benchmark reconstruction. Brown-line coancestry with Gödöllő remains sensitive to initialization.','Gibbs sweep','Coancestry')
for i,q,caption,labels in [(53,.12522342296332126,'Numerical integration of the delay posterior split at 700 days. This is integrated mass in each interval.',['< 700 days','≥ 700 days']),(7,.514835,'Historical reweighted XPHM samples under the source-frame mass prior. Both bins come from the same archived analysis.',['q ≥ 4','q < 4']),(4,.7086473203,'Model weights after integrating the regression parameters with the benchmark prior odds.',['Resin-adjusted','Raw density']),(26,.2901886245,'Probability of exactly three changepoints, integrating over ordered locations and Poisson rates.',['K = 3','Other K']),(58,.5,'A volume-preserving negative reflection exchanges the two regions. Each has exact mass one half.',['Truth side','Mirror side']),(66,expit(1.66/(.001987204*340)),'Two-state probability implied by the published folding free energy at 340 K. Uses the point estimate and ignores its uncertainty.',['Folded','Unfolded']),(154,.5,'Reflection symmetry implies equal handedness weights under a reflection-invariant proper prior.',['Hand A','Hand B'])]:
 panel(i,i%5);ax.bar(labels,[q,1-q],color=[ink,ink+'90'],width=.55);ax.set_ylim(0,1.05)
 for j,val in enumerate([q,1-q]):ax.text(j,val+.035,f'{val:.1%}',ha='center',color=ink)
 finish('Region mass',caption,'','Probability')
panel(39,0,False)
import itertools
squares=[m for m in itertools.permutations(list(itertools.permutations(range(3))),3) if all(len(set(c))==3 for c in zip(*m))]
for j,m in enumerate(squares):
 for y,row in enumerate(m):
  for x,v in enumerate(row):ax.add_patch(plt.Rectangle(((j%4)*4+x,-(j//4)*4-y),.91,.91,color=colors[v]))
ax.set_xlim(-.2,15.2);ax.set_ylim(-10.2,1.2);ax.set_aspect('equal')
finish('Exact support','All 12 order-three Latin squares, each with mass 1/12. The three colors encode symbols. Every row and column uses each color once.')
for i,c in enumerate(cases):
 key=c['id']
 if i in plots:continue
 if key in summary:
  r=summary[key];p=np.array(json.loads(r['pt_run_estimates']));n=np.array(json.loads(r['matched_run_estimates']))
  ref=json.loads(r['reference']) if r['reference'] else None
  panel(i,0)
  for v,name,col,offset in [(p,'Pigeons',colors[0],-.09),(n,'NUTS',colors[2],.09)]:
   ax.scatter(np.arange(1,5)+offset,v[:,0],s=58,color=col,label=name)
  if ref is not None:ax.axhline(ref[0],color='#253248',ls='--',lw=1.2)
  ax.set_xticks(range(1,5),[131,257,389,521]);ax.set_xlim(.5,4.5);ax.margins(y=.27);ax.legend(loc='upper center',bbox_to_anchor=(.5,1.15),frameon=False,ncol=2)
  finish('Diagnostic','Per-run estimates for '+r['estimand'].rstrip('.')+'.'+(' Only the first component is plotted.' if p.shape[1]>1 else '')+(' The dashed line is the benchmark reference.' if ref else '')+' These points measure sampler behavior, not posterior shape.','Seed','Estimate')
  continue
 rr=[r for r in rows('extension/discrete/per-run.csv') if r['catalog_id']==key and 'Pigeons' in r['method'] and r['estimate']]
 if rr:
  v=[r for r in rr if float(r['rounds'])==max(float(t['rounds']) for t in rr)]
  panel(i,1);ax.scatter([str(r['seed']) for r in v],[float(r['estimate']) for r in v],s=65,color=ink)
  if v[0]['reference']:ax.axhline(float(v[0]['reference']),color=ink,ls='--')
  finish('Diagnostic','Four Pigeons runs at the largest tested budget. '+v[0]['estimand']+('. Dashed line shows the reference.' if v[0]['reference'] else ''),'Seed','Estimate')
json.dump(plots,open('plots.json','w'))
print(len(plots),[i for i in range(160) if i not in plots])
