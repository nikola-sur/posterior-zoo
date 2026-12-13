exec(open('build.py').read().split('# BEGIN PRIMARY FIGURES')[0])
plots={int(k):v for k,v in read('plots.json').items()}
alt={}
def alternate(i):
 p=dest/'plots'/(cases[i]['id']+'.webp')
 p.rename(p.with_name(cases[i]['id']+'-alt.webp'))
 alt[i]=plots[i]
def swap(i):
 p=dest/'plots'/(cases[i]['id']+'.webp');v=p.read_bytes();original=plots[i]
 def restore():
  alternate(i)
  p.write_bytes(v);plots[i]=original
 return restore
rng=np.random.default_rng(9415)
end=swap(14)
s=np.linspace(0,5,20000);probs=softmax(9*np.log(s[1:])-50*(s[1:]-2)**2);r=rng.choice(s[1:],40000,p=probs)
u=rng.normal(size=(len(r),10));u=u/np.linalg.norm(u,axis=1)[:,None]*r[:,None];u[:,0]+=rng.choice([-3.5,3.5],len(u))
u=u[(abs(u)<6).all(1)]
panel(14,1);ax.scatter(u[:,0],u[:,1],s=1.9,alpha=.14,color=ink,linewidth=0);ax.set(xlim=(-6,6),ylim=(-3,3));finish('Projected draws','Projection of 40,000 simulated ten-dimensional points, with the box constraint applied. Radii use a numerical grid weighted by r⁹, and directions are uniform on the sphere. Coordinates omitted from the display fill the centers.','x₁','x₂');end()
end=swap(8);x=rng.normal(0,3,24000);y=rng.normal(size=len(x));panel(8,3);ax.scatter(x,y,color=ink,alpha=.13,s=2,linewidth=0);ax.set(xlim=(-10,10),ylim=(-4,4));finish('Noncentered draws','Independent draws in noncentered coordinates. Dividing the local coordinate by exp(v/2) gives a standard normal independent of v.','Log variance v','Standardized x₁');end()
end=swap(1)
panel(1,1);ax.bar(['Split present','Split absent'],[.7901,.2099],color=[ink,ink+'90'],width=.56);ax.set_ylim(0,1);finish('Split frequency','The archived ten-run reference assigns 79.01% to the indicated three-taxon split. Many different trees share this split. This is not the probability of the starting tree.','','Estimated probability');end()
end=swap(10)
from scipy.special import gammaln
def conv(a,b):
 return np.array([logsumexp(a[:j+1]+b[j::-1]) for j in range(len(a))])
n=576;k=np.arange(n+1);w=1.64*k*(k-1)/(n-1)-gammaln(k+1)
p=softmax(w+conv(conv(w,w),w)[::-1]);curve(10,4,k,p,'One color’s occupancy after summing over the other three color counts, including the multinomial multiplicity. Four times its upper tail above 288 is the probability of a strict majority.','Sites of one color','Exact marginal');assert abs(4*p[289:].sum()-.29500424)<1e-6;end()
end=swap(65);x=np.linspace(0,16,500);curve(65,0,x,.25*x*np.exp(-x/2),'Integrating over direction introduces the radial factor r. The radial marginal peaks at r = 2.','Radius','Radial marginal','Density');end()
end=swap(56);x=np.linspace(-4,4,500);p=np.exp(-x*x/4-.5*(4.2297-x*x)**2);curve(56,1,x,p/np.trapezoid(p,x),'The signed difference after integrating away the sum. Even though the two orderings are distinct, they generate identical observations.','θ₁ − θ₂','Signed difference','Density');end()
alternate(5)
d=data(5);dt=np.array(d['dt']);gx=np.array(d['u']);gy=np.array(d['v']);obs=np.array(d['kp_obs']);err=np.array(d['kp_err2']);B=np.array(d['B'])
exec((folder(5)/'check_fit.py').read_text().split('mass,plx=')[1].split('z=np.r_')[0].join(['mass,plx=','']))
Y=365.2568983840419/365.25
variance=err+jitter[np.array(d['epoch_group'])-1,None,None]**2
def scan(period):
 period=period[:,None]
 M=2*np.pi*((dt[None,:]-tau*period)/(period*Y**2));E=M.copy()
 for _ in range(6):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 X=np.cos(E)-e;T=np.sqrt(1-e*e)*np.sin(E);xw=np.cos(omega)*X-np.sin(omega)*T;yw=np.sin(omega)*X+np.cos(omega)*T
 a=(mass*(period*Y/365.25)**2)**(1/3)*plx
 ra=a*(np.sin(node)*xw+np.cos(node)*np.cos(i)*yw);dec=a*(np.cos(node)*xw-np.sin(node)*np.cos(i)*yw)
 c=k*np.interp(k*np.hypot(ra,dec)/(1+k),np.arange(51)*2,d['fiber'])[:,:,None,None]
 phase=(-2*np.pi*np.pi/(180*3600*1000))*(gx*ra[:,:,None,None]+gy*dec[:,:,None,None])
 residual=obs-B@np.rad2deg(np.arctan2(c*np.sin(phase),1+c*np.cos(phase)))
 return -.5*np.sum(residual**2/variance+np.log(variance),axis=(1,2,3))
x=np.linspace(10.7,12.5,2300);y=np.concatenate([scan(s) for s in np.array_split(x,92)])
panel(5,3);ax.plot(x,y-y.max(),color=ink,lw=1.15);ax.axvline(11.032,color=colors[2],ls='--',lw=1);ax.axvline(12.137,color=colors[2],ls='--',lw=1)
finish('Likelihood slice','Kernel-phase log likelihood from 22 GRAVITY exposures, shifted to its maximum on the displayed grid. Other parameters are fixed at the archived joint-fit initialization. Dashed lines mark 11.032 and 12.137 days. The slice does not estimate the relative mass of the orbital solutions.','Orbital period (days)','Relative log likelihood')
for j,labels,values,desc,yl,kind in [
 (92,['Apo','Bound'],[6,7],'Binding-pocket conformations resolved in the published kinetic analysis. These are counts of identified states.','Conformations','Reported modes'),
 (95,['Single chain','Tempering'],[10,90],'Changes in layer count during the specific window shown in Figure 10.','Dimension changes','Diagnostic'),
 (103,['Equi-energy','Tempering'],[.55,.89],'Published one-mode frequencies for the eight-chain mixture-regression experiment.','One-mode frequency','Diagnostic'),
 (112,['Ordinary','Interacting'],[5,116],'Dimension changes over 400 steps in the article. Replica costs differ.','Dimension changes','Diagnostic'),
 (120,['Nominal','Observed'],[.9,.53],'Nominal and empirical predictive interval coverage for low-noise Friedman regression in the study.','Coverage','Diagnostic'),
 (131,['Planet c','Planet d'],[11,7],'Number of alternative orbital periods in Figure 1 before follow-up observations. The bar heights count aliases.','Period aliases','Reported modes'),
 (114,['Poisson','Negative binomial'],[576.27,540.34],'The smaller negative log likelihood is approached as abundance increases. This boundary effect concerns the likelihood.','Negative log likelihood','Profile'),
 (99,['0.2000','0.2156','0.2313'],[20,6.3246,20],'Generating frequencies and energies in the 64-sample simulation. The weak middle sinusoid is the object of the search.','Energy','Observations')]:
 panel(j,j%5);ax.bar(labels,values,width=.58,color=ink);ax.set_ylim(0,max(values)*1.18)
 for h,v in enumerate(values):ax.text(h,v+max(values)*.03,str(v),ha='center')
 finish(kind,desc,'Frequency (cycles/sample)' if j==99 else '',yl)
panel(93,1);x=np.arange(5)
for y,l,c in [([.38,.50,2.10,.74,.98],'Generating',ink),([.78,2.67,.32,.85,.68],'Alternative',colors[2])]:ax.plot(x,y,'o-',c=c,label=l)
ax.set_xticks(x,['f','Da','De ∥','De ⊥','c₂']);ax.legend(frameon=False);finish('Reported modes','Two near-indistinguishable solutions to the diffusion MRI inverse problem. Compare each coordinate vertically. The five parameters use their own physical units.','','Parameter value')
panel(121,1)
for y,a,b in [(0,3,5),(1,8,11)]:ax.plot([a,b],[y,y],color=ink,lw=4);ax.scatter([a,b],[y,y],s=75,c=ink)
ax.set_ylim(-.5,1.5);ax.set_yticks([0,1],['Chain A','Chain B']);ax.set_xlim(1,13);finish('Diagnostic','The two single-temperature reversible-jump chains remained in distinct component-count ranges over 250,000 sweeps.','Components')
panel(148,0);t=np.linspace(0,2*np.pi,301);ax.plot(np.pi+np.cos(t),np.pi+np.sin(t),color=ink,lw=2);ax.plot(np.pi+np.array([-1,1,1,-1,-1]),np.pi+np.array([-1,-1,1,1,-1]),color=colors[1],lw=2);ax.set_aspect('equal');ax.margins(.12);finish('Problem geometry','The registration maps a circle onto a square. Matching the corners with smooth deformations leads to competing fits. Coordinates show the centered shape comparison.','x','y')
panel(104,0,False)
for j in [0,1]:
 b=fig.add_axes([.06+j*.48,.16,.4,.74]);a=np.zeros((100,100));a[:40,:]=1;b.imshow(a,cmap=LinearSegmentedColormap.from_list('votes',['#dedfea',ink]),interpolation='nearest');b.axis('off')
 for k in range(1,10):
  (b.axhline if j==0 else b.axvline)(k*10-.5,color='white',lw=1.4)
 b.text(.5,-.12,'4 seats' if not j else '0 seats',transform=b.transAxes,ha='center')
finish('Problem geometry','Two valid partitions of the 100 × 100 electorate. Purple voters occupy the top 40 rows. Horizontal and vertical strips yield four versus zero majority districts. These examples illustrate the starting-state dependence.')
alternate(125)
x=np.linspace(-30,15,18000);r=3.8+x/1e6;lp=np.zeros_like(x);b=0.
for count in data(125)['y']:
 b+=r-np.exp(b);lp+=count*b-10*np.exp(b)
panel(125,2);ax.plot(x,np.maximum(-60,lp-lp.max()),lw=1,color=ink);finish('Log density','Fine-scale view around the generating log growth rate. A grid of 18,000 points is shown relative to its highest value, clipping log differences below −60. Narrow spikes can fall between grid points.','(log r − 3.8) × 10⁶','Relative log density')
json.dump(plots,open('plots.json','w'));json.dump(alt,open('alternate.json','w'));print(len(plots))
