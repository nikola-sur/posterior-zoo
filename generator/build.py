import json,csv,re,math,shutil,collections
from pathlib import Path
import numpy as np
from scipy.special import logsumexp,softmax,expit,ndtr
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
dest=Path(__import__('os').environ['ZOO_OUTPUT'])
for name in ['plots','stan','data']:(dest/name).mkdir(exist_ok=True)
def read(p):return json.loads(Path(p).read_text())
def rows(p):return list(csv.DictReader(open(p)))
cases=read('inputs/index.json')['instances']
base=Path('inputs/pigeons-stan')
root=Path('extension/cases')
def folder(i):return root/cases[i]['id']
def data(i):return read(folder(i)/'data.json')
def orig(m):return read(base/'data'/str(m)/'stan.json')
def dat(m):return np.array(orig(m)['dat'])
comparisons=rows('publication/pigeons-stan-comparisons.csv')
bench={r['id']:r for r in comparisons if r['configuration']!='noncentered'}
summary={r['id']:r for r in rows('extension/summary.csv')}
ledger={r['id']:r for r in rows('publication/pigeons-stan-160-models.csv')}
old={}
for j,row in enumerate(rows('publication/original-dimensions.csv'),1):
 old.setdefault(row['catalog_id'],j)
colors=['#4945bb','#007c79','#c34630','#285bb7','#a73878','#8a5619']
plots={}
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#a0abba','xtick.color':'#566277','ytick.color':'#566277','axes.labelcolor':'#364258','axes.linewidth':.8,'xtick.major.size':3,'ytick.major.size':3,'axes.unicode_minus':True})
def panel(i,col=None,axes=True):
 global fig,ax,ink,idx
 idx=i;ink=colors[i%6 if col is None else col]
 fig=plt.figure(figsize=(6.2,3.7),dpi=145)
 ax=fig.add_axes([.125,.18,.81,.75] if axes else [.025,.035,.95,.93])
 if not axes:ax.axis('off')
def finish(kind,caption,x='',y=''):
 if x:ax.set_xlabel(x,labelpad=3)
 if y:ax.set_ylabel(y,labelpad=4)
 f=dest/'plots'/(cases[idx]['id']+'.webp')
 fig.savefig(f.with_suffix('.png'),transparent=True,bbox_inches='tight',pad_inches=.13)
 im=Image.open(f.with_suffix('.png'));im.save(f,quality=92);f.with_suffix('.png').unlink()
 plots[idx]=[kind,caption]
 plt.close(fig)
def grid(x,y,n=440):return np.meshgrid(np.linspace(*x,n),np.linspace(*y,n))
def density(i,c,X,Y,Z,desc,kind='Density',x='x₁',y='x₂',lim=9):
 panel(i,c)
 Z=Z-np.nanmax(Z)
 cmap=LinearSegmentedColormap.from_list('tones',['#f7f9fc',ink])
 levels=np.linspace(-lim,0,15)
 ax.contourf(X,Y,Z,levels=levels,cmap=cmap,antialiased=True)
 ax.contour(X,Y,Z,levels=levels[:-1],colors=ink,linewidths=.65,alpha=.67,linestyles='solid')
 ax.locator_params(axis='both',nbins=5)
 finish(kind,desc+' Darker contours indicate higher log density.',x,y)
def curve(i,c,x,v,desc,xlabel,kind='Marginal',ylabel='Probability',bars=False):
 panel(i,c)
 if bars:ax.bar(x,v,color=ink,width=.74,alpha=.9)
 else:
  ax.fill_between(x,0,v,color=ink,alpha=.18)
  ax.plot(x,v,color=ink,lw=1.65)
 ax.set_ylim(bottom=0);ax.margins(x=.035);ax.locator_params(axis='both',nbins=5)
 finish(kind,desc,xlabel,ylabel)
# BEGIN PRIMARY FIGURES
X,Y=grid((-11.5,11.5),(-10,10));density(65,0,X,Y,-.5*np.hypot(X,Y)+3*np.cos(6*np.arctan2(Y,X)),'The six angular ridges arise from the cosine of six times the polar angle. The radial envelope decays exponentially.',lim=5.5)
X,Y=grid((-6,6),(-3,3));density(14,1,X,Y,np.logaddexp(-50*(np.hypot(X+3.5,Y)-2)**2,-50*(np.hypot(X-3.5,Y)-2)**2),'Central plane through both shell centers with the other eight coordinates fixed to zero. Integrating over those coordinates would fill the rings.','Density slice',lim=6)
rng=np.random.default_rng(912)
v=rng.normal(0,3,24000);a=rng.normal(size=len(v))*np.exp(v/2)
panel(8,3);ax.scatter(v,a,s=2,alpha=.19,color=ink,linewidths=0);ax.set(xlim=(-10,10),ylim=(-32,32));finish('Exact draws','24,000 independent draws from the centered funnel, projected onto the log variance and one local coordinate. The vertical axis clips extreme draws.','Log variance v','Local variable x₁')
X,Y=grid((-1,1),(-1,1));s,t=data(29)['observation'];u=s+abs(X+Y)/np.sqrt(2)-.25;v=t-(Y-X)/np.sqrt(2)
density(29,2,X,Y,np.where(u<0,-np.inf,-.5*((np.hypot(u,v)-.1)/.01)**2),'The absolute sum folds the same radial observation into two short arcs. White space includes the forbidden region in the transformed observation.','Density','θ₁','θ₂')
X,Y=grid((-1.55,1.15),(-.45,2.1));A,B,C,D,E,F=dat(19).reshape(6,4)
Z=sum(-.1*a*np.exp(d*(X-b)**2+e*(X-b)*(Y-c)+f*(Y-c)**2) for a,b,c,d,e,f in zip(A,B,C,D,E,F))
density(18,2,X,Y,Z,'Boltzmann density for the scaled Müller–Brown surface. Deep minima appear as dark basins.','Density','x','y',lim=15)
X,Y=grid((-3.3,3.3),(-3,3));density(56,1,X,Y,-.5*(X**2+Y**2+(4.2297-(X-Y)**2)**2),'Interchanging the two coordinates preserves the likelihood. Each ordering has half of the posterior mass.','Density','θ₁','θ₂',lim=7)
X,Y=grid((0,10),(0,10));Z=sum(np.exp(-50*((X-a)**2+(Y-b)**2)) for a,b in dat(12).reshape(-1,2))
density(35,3,X,Y,np.log(Z),'The twenty Gaussian means are fixed at the published coordinates. Each component has standard deviation 0.1.',lim=6)
X,Y=grid((-5.12,5.12),(-5.12,5.12));density(25,4,X,Y,-X**2-Y**2+10*(np.cos(2*np.pi*X)+np.cos(2*np.pi*Y)),'Periodic peaks of the Rastrigin target under a quadratic envelope.',lim=18)
X,Y=grid((0,10*np.pi),(0,10*np.pi));density(13,0,X,Y,(2+np.cos(X/2)*np.cos(Y/2))**5,'Log likelihood on the full square. The box cuts through peaks at the boundary, changing their integrated weights.',lim=95)
X,Y=grid((-3,3),(-3,3));density(36,4,X,Y,-X**4+6*X**2+.5*X-.5*Y**2,'Exact marginal of one independent pair from the 16-pair product. The tilt gives the two wells unequal mass.','Marginal','u₁','v₁')
X,Y=grid((-5,5),(-5,5));density(16,3,X,Y,np.where((abs(Y)>=3)|(abs(X)>=3+.2*Y**2),-.5*(X**2+Y**2),-np.inf),'Standard Gaussian conditioned on the four-branch failure event. Only points beyond the failure boundaries are allowed.','Density','Rotated u','Rotated v',lim=5)
X,Y=grid((-3.5,3.5),(-.1,3.4));density(22,0,X,Y,np.log(sum(np.exp(-12.5*((X-a)**2+(Y-b)**2)) for a,b in data(22)['centers'])),'Four positions yield the same color observation. The Gaussian components have equal weights.')
X,Y=grid((-40,200),(-40,55));density(70,1,X,Y,sum(-.5*((np.hypot(X-80,Y-y)-r)/2)**2 for y,r in zip([40,60,80],data(70)['range_y'])),'Landmark likelihood conditional on the three nominal robot poses. The range circles meet on either side of the path.','Density slice','Landmark east','Landmark north',lim=14)
X,Y=grid((-2,2),(-.2,3.2));density(24,1,X,Y,-(1-X)**2-100*(Y-X**2)**2-(1-Y)**2-100*(1-Y**2)**2,'Rosenbrock density with the last two coordinates held at one. This slice isolates the two solutions near x₂ = 1.','Density slice',lim=25)
X,Y=grid((-1.35,1.4),(-1.25,1.55));k=29.7e6;m1=16500;m2=16100
T=k/m1*(np.exp(X)+(1+m1/m2)*np.exp(Y));D=k*k/(m1*m2)*np.exp(X+Y);H=(T+np.sqrt(T*T-4*D))/2
a,b,c,d=dat(18);Z=-128*((D/H/(2*np.pi*3.13)**2-1)**2+(H/(2*np.pi*9.83)**2-1)**2)-.5*(((X-a)/b)**2+((Y-c)/d)**2)
density(20,3,X,Y,Z,'Both stiffness profiles can match the two measured structural frequencies.','Density','Log stiffness 1','Log stiffness 2')
X,Y=grid((-1.5,2.5),(-1.5,2.5));d=dat(21);a=d[0]-2*X*d[1]+X*X*d[2];b=d[3]-2*Y*d[4]+Y*Y*d[5];c=d[6]-X*d[7]-Y*d[8]+X*Y*d[9]
density(61,0,X,Y,-4*np.log(a*b-c*c),'The nuisance covariance is profiled out of the regression likelihood. Contours describe a profile objective.','Profile','Slope 1','Slope 2')
d=dat(2);x=np.linspace(min(d)-2,max(d)+2,3000);z=-np.log1p((x[:,None]-d)**2).sum(1)
curve(2,3,x,z-z.min(),'Log posterior shifted to zero at the plotted minimum. The logarithmic scale makes the smaller peak visible.','Location μ','Log density','Shifted log density')
for i in [33,78]:
 v=softmax(data(i)['log_mass']);x=np.arange(len(v))+(i==33);keep=np.where(v>v.max()*1.e-6)[0];sel=slice(max(0,keep.min()-12),keep.max()+13)
 curve(i,1,x[sel],v[sel],'Normalized annual probability from the benchmark calibration grid. The plot focuses on the supported dates.','Calendar year AD' if i==33 else 'Years before present')
d=data(0);spins=2*((np.arange(1024)[:,None]>>np.arange(10))&1)-1;p=softmax(spins@d['b']+.5*((spins@d['L'])**2).sum(1))
curve(0,3,np.arange(-10,11,2),[sum(p[spins.sum(1)==m]) for m in range(-10,11,2)],'Magnetization summed over all 1,024 spin configurations using the benchmark couplings.','Total magnetization','Exact mass',bars=True)
d=data(10);X,Y=grid((-23,23),(-20,20));Z=-.5*(X**2+Y**2)+d['N']*(logsumexp(np.array([np.sqrt(2*d['beta']/(d['N']-1))*(a*X+b*Y) for a,b,c in d['Q']]),axis=0)-np.log(4))
density(10,4,X,Y,Z,'The auxiliary Gaussian field with its third coordinate fixed at zero. Spin configurations have been summed out.','Density slice','Field z₁','Field z₂',12)
for i in [1,43]:
 import sys
 sys.path.insert(0,str(folder(i)));import tree
 info=read(folder(i)/'phylo-info.json');n=len(info['taxa']);g=tree.graph(tree.decode(info['keys'],n));panel(i,1,False)
 def leaves(k,p):return sum(leaves(v,k) for v in g[k]-{p}) or 1
 def radial(k,p,x,y,a,b):
  start=a
  for v in sorted(g[k]-{p}):
   end=start+(b-a)*leaves(v,k)/leaves(k,p);ang=(start+end)/2
   u=x+np.cos(ang);w=y+np.sin(ang)
   ax.plot([x,u],[y,w],color=ink,lw=1.6)
   if v<n:ax.scatter(u,w,color=ink,s=18)
   radial(v,k,u,w,start,end);start=end
 radial(n,-1,0,0,0,2*np.pi)
 finish('Starting tree',f'The {n}-tip starting topology decoded from the alignment’s neighbor-joining initialization. Tips are taxa. Edge lengths are schematic, and this tree carries no estimate of posterior support.')
v=np.array(read(folder(107)/'reference.json')['mass']);curve(107,1,np.arange(1,16),-np.log10(v),'Negative log₁₀ posterior mass for all 15 unrooted trees under the seeded simulation. Lower bars denote more probable trees.','Topology index','Numerical marginal','−log₁₀ mass',True)
json.dump(plots,open('plots.json','w'))
