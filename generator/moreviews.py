exec(open('build.py').read().split('# BEGIN PRIMARY FIGURES')[0])
plots={int(k):v for k,v in read('plots.json').items()}
alt={int(k):v for k,v in read('alternate.json').items()}
def backup(i):
 p=dest/'plots'/(cases[i]['id']+'.webp')
 if p.exists():
  alt[i]=plots[i];p.rename(p.with_name(cases[i]['id']+'-alt.webp'))
backup(42)
spec=read('extension/discrete/cases/edge-triangle-seven/spec.json')
states=np.arange(2**21,dtype=np.uint32)
tri=np.zeros(len(states),np.int16)
for mask in spec['tri']:tri+=(states&mask)==mask
edges=np.bitwise_count(states);weights=softmax((-40.*edges+24.*tri)/7)
p=np.bincount(edges,weights=weights)
assert np.isclose(p[11:].sum(),.482766146868)
panel(42,0);ax.bar(np.arange(22),p,color=ink);ax.set_yscale('log');finish('Exact mass','All 2,097,152 labeled graphs grouped by edge count. The log axis exposes the low-mass states between sparse and dense graphs.','Edges','Probability (log scale)')
backup(6)
p=np.array([1.2,1.1,26]);panel(6,1);ax.bar(['128 d','190 d','376 d'],p/p.sum(),color=ink,width=.58);ax.set_ylim(0,1.07)
for j,q in enumerate(p/p.sum()):ax.text(j,q+.02,f'{q:.1%}',color=ink,ha='center')
finish('Empirical mass','Approximate orbital alias probabilities from the three rounded local evidences in Gregory’s Table 5, normalized over those solutions.','Approximate period','Probability')
for i,x,labels,xl,desc in [(90,[.0335,.6915],['Gas','Liquid'],'Reduced density','Published peak locations at coexistence. The two points carry no information about integrated phase probabilities.'),(158,[.27,.29],['Main peak','Other peak'],'Selectivity slope (per cm)','Approximate locations read from the black curve for model 14.1c in Figure 9.12. Only the x coordinates are quantitative.')]:
 panel(i,3);ax.scatter(x,[0,1],s=95,color=ink);ax.set_yticks([0,1],labels);ax.margins(x=.28);ax.set_ylim(-.5,1.5);ax.locator_params(axis='x',nbins=5);finish('Reported modes',desc,xl)
panel(139,0)
for y,a,b in [(0,250.35,260.35),(1,260.35,270.35)]:ax.plot([a,b],[y,y],color=colors[y],lw=6);ax.scatter([a,b],[y,y],s=75,c=colors[y])
ax.set_ylim(-.5,1.5);ax.set_yticks([0,1],['Inner','Outer']);ax.set_xticks([250.35,260.35,270.35]);finish('Problem geometry','Period intervals defining the two restricted fits in Section 7.3. Equal widths and equal draw counts give no information about relative posterior weights.','Kepler-51e period (days)')
panel(130,1);ax.bar(['Upright','Inverted','Remaining'],[.9842,.0152,.0006],color=ink,width=.58);ax.set_yscale('log');ax.set_ylim(1e-4,2);finish('Region mass','Integrated populations from the original study. The small remainder is inferred by subtraction from rounded values.','Glucose ring state','Probability (log scale)')
x=np.linspace(.4492,1,500);curve(100,3,x,2*x**-3/(.4492**-2-1),'Specified diameter law for the particle ensemble. This input distribution drives the range of particle sizes in the packing problem.','Diameter / maximum','Input law','Density')
panel(79,0);x=np.linspace(-16,16,250);ax.plot(x,x*x/20,c=ink,lw=2);ax.scatter([-10,10],[5,5],s=60,c=colors[2]);ax.axhline(5,ls='--',lw=1,c=colors[2]);finish('Problem geometry','The quadratic observation function maps −10 and +10 to the same expected reading of 5. These illustrative coordinates explain sign ambiguity. The filtering density also depends on the preceding observations.','Latent state','Expected observation')
from scipy.special import ndtr
panel(150,3);x=np.linspace(-.4,1.1,600)
for s,c in [(.2,0),(.3,1)]:ax.plot(x,2*ndtr(10*x/s)*np.exp(-.5*(x/s)**2)/(np.sqrt(2*np.pi)*s),label='σ = '+str(s),lw=2,c=colors[c])
ax.legend(frameon=False);finish('Component density','One-dimensional factors of the two skew-normal component types, each centered on its own location parameter. The 13 mixture weights and locations are not implied.','Offset from location','Density')
panel(151,2);ax.add_patch(plt.Rectangle((0,0),6,12,edgecolor='#345372',facecolor='#d4e1ec',lw=1.5));ax.scatter([4],[9],color=ink,s=90);ax.set_aspect('equal');ax.set_xlim(-.5,6.5);ax.set_ylim(-.5,12.5);finish('Problem geometry','The synthetic plate and the generating crack center at (4, 9). The paper’s Figure 4a shows the competing inferred locations.','x','y')
panel(62,0,False)
for j in range(2):
 b=fig.add_axes([.05+j*.49,.17,.41,.68]);x=np.linspace(0,1,200);y=np.cos(2*np.pi*x)
 for h,c in [(1,0),(-1,1)]:b.plot(x,h*(np.abs(y) if j else y),lw=2.5,color=colors[c])
 b.set_xlabel(['Keep identities','Exchange identities'][j]);b.set_xticks([]);b.set_yticks([])
finish('Problem geometry','Illustration of two ways to assign identities through two crossings. At every time the unordered pair of positions is the same. These are schematic paths, not measured tracks.')
panel(137,4);x=np.linspace(-4,4,500);a=.25*1.2/2;f=lambda t:np.exp(-.5*(t/1.2)**2)
ax.plot(x,2*f(x),lw=2.5,label='One source',color=ink);ax.plot(x,f(x-a)+f(x+a),ls='--',color=colors[1],label='Two sources',lw=2);ax.legend(frameon=False)
finish('Problem geometry','Illustrative cross-sections using a Gaussian point-spread width of 1.2 pixels and a separation of 0.25 widths. Total flux is held fixed. The near overlap explains the source-count ambiguity.','Offset (pixels)','Relative signal')
panel(96,1,False)
for j in range(2):
 b=fig.add_axes([.05+j*.48,.15,.42,.7]);v=np.array([[-1,0],[0,1],[1,0],[0,-1]]);b.plot(*np.vstack([v,v[0]]).T,color='#acbaca')
 for k,(x,y) in enumerate(v):
  sign=(1 if k<2 else -1)*(-1)**j;b.arrow(.65*x,.65*y,-sign*x*.46,-sign*y*.46,head_width=.17,head_length=.16,length_includes_head=True,color=[ink,colors[2]][sign==1],lw=2)
 b.axis('equal');b.axis('off')
finish('Problem geometry','Two illustrative two-in, two-out spin patterns on a projected tetrahedron. A single flip violates the local constraint. No probabilities are assigned.')
json.dump(plots,open('plots.json','w'));json.dump(alt,open('alternate.json','w'));print(len(plots),len(alt))
