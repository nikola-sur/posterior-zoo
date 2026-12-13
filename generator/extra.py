exec(open('build.py').read().split('# BEGIN PRIMARY FIGURES')[0])
plots={int(k):v for k,v in read('plots.json').items()}
panel(32,0)
for j,(x,y,e,f) in enumerate([(1.9,14.9,.2,1.),(1.4,11.4,.2,1.1)]):
 ax.errorbar(x,y,xerr=e,yerr=f,fmt='o',color=colors[j],ms=9,capsize=5)
ax.margins(.25)
finish('Reported modes','Approximate conditional mass and radius summaries for the two hot-spot solutions in Table 5. Bars reproduce the reported spreads and omit covariance.','Mass (solar masses)','Radius (km)')
for i,ids,qty,desc in [(23,'harddisks','mean_spatial_sd','Spatial standard deviation of local packing fraction across windows.'),(27,'rbm','mean_lit_pixels','Mean number of lit pixels at the larger sampling budget.'),(60,'neymanscott','mean_nonempty_parents','Mean number of occupied parents at the larger sampling budget.')]:
 rr=[r for r in rows('extension/'+ids+'/per-seed.csv') if 'pigeons' in r['method'].lower() and r.get('protocol','long-results')=='long-results']
 panel(i,1);ax.scatter([r['seed'] for r in rr],[float(r[qty]) for r in rr],s=60,color=ink);ax.ticklabel_format(style='plain',axis='y',useOffset=False)
 finish('Diagnostic',desc+' Each point is one Pigeons run.','Seed','Run average')
panel(38,4);ax.plot([0,1],[0,0],lw=4,color=ink);ax.scatter([0,1],[0,0],s=60,color=ink);ax.scatter([.95],[1],s=90,color=colors[1]);ax.set_yticks([0,1],['RWMH','SMC']);ax.set_ylim(-.55,1.55);finish('Diagnostic','Full range across 20 random-walk runs and the approximate SMC estimate in the working paper.','Probability that ρₚ ≥ μₚ')
panel(9,1)
ax.bar(['β > δ','β < δ'],[.5,.5],color=[ink,ink+'90'],width=.6);ax.set_ylim(0,1)
finish('Region mass','With identical priors, exchanging the degradation rates leaves the fluorescence likelihood invariant. Each ordering has exactly half the mass.','','Probability')
panel(87,3);ax.bar(['Missed root','Found root'],[.755,.245],width=.55,color=[ink,ink+'95']);ax.set_ylim(0,1);finish('Diagnostic','Reported no-restart results after 40,000 steps on 200 simulated datasets.','','Fraction of datasets')
panel(124,0,False);t=np.arange(7)*2*np.pi/7
for a in t:ax.plot([0,np.cos(a)],[0,np.sin(a)],color=ink,alpha=.6)
ax.scatter(np.cos(t),np.sin(t),s=100,color=ink);ax.set_aspect('equal');ax.margins(.16);finish('Symmetry diagram','Seven equivalent in-plane rotations are separated by 360°/7. Dots indicate symmetry copies, with arbitrary angular origin and no estimated weights.')
panel(140,0);ax.scatter(np.tile(np.arange(4),2),np.repeat([0,1],4),color=ink,s=120);ax.set_yticks([0,1],['Close','Wide']);ax.set_xticks(np.arange(4),['− −','− +','+ −','+ +']);ax.set_ylim(-.5,1.5);ax.set_xlim(-.6,3.6);finish('Mode diagram','Each marker denotes a distinct fitted geometry. All markers have equal size because mode weights are unknown.','Ground / satellite signs')
v=np.loadtxt('extension/results/amaya-braided-aquifer-cm2/fast_facies_maps.json',dtype=str) if False else None
for i in [46,59]:
 key=cases[i]['id'];p=Path('extension/results')/key
 if i==59:
  obj=np.load(p/'fast_facies_maps.npz');print(obj.files,[(k,obj[k].shape) for k in obj.files][:3])
json.dump(plots,open('plots.json','w'))
