exec(open('moreviews.py').read().split('backup(42)')[0])
from matplotlib.patches import Rectangle,Circle
panel(49,3);x=np.arange(8);ax.bar(x,np.exp(-1.5*x),color=ink);ax.set_yscale('log');finish('Input law','Each extra source multiplies prior weight by exp(−1.5). The axis measures the number of additional stars, before accounting for image evidence.','Additional stars','Relative prior weight')
panel(81,0);x=np.linspace(-2.5,2.5,500)
for j,f in enumerate([4,9]):ax.plot(x,np.sin(f*x),c=colors[j],lw=1.8,label='ω = '+str(f))
ax.legend(ncol=2,fontsize=9,loc='upper center');ax.set_ylim(-1.2,1.65);finish('Problem geometry','Two illustrative unit-amplitude oscillations in log wavenumber. Varying frequency changes the alignment with the data. The selected frequencies illustrate the parameterization, not Planck estimates.','Log wavenumber relative to pivot','Unit modulation')
panel(84,1);ax.scatter(np.arange(2,41,2),np.zeros(20),color=ink,s=24);ax.axvline(0,c='#263854')
for j,(lo,hi) in enumerate([(0,4),(4,10),(10,16),(16,21)]):
 ax.add_patch(Rectangle((0,lo),42,hi-lo,fc=ink,alpha=[.12,.33,.16,.45][j]))
ax.set_xlim(-4,42);ax.set_ylim(21,-1.5);finish('Problem geometry','The 20 surface observations are spaced 2 km apart to one side of the fault. Shading illustrates unknown density layers. The layer boundaries are schematic.','Distance (km)','Depth (km)')
panel(85,1,False)
for j in range(2):
 x=j*4
 for a,b in [(0,1),(1,2)]:
  start=(x+a,.28 if a==1 else .76);stop=(x+b,.28 if b==1 else .76)
  if j and a==1:start,stop=stop,start
  ax.annotate('',xy=stop,xytext=start,arrowprops=dict(arrowstyle='-|>',color=ink,lw=2,shrinkA=15,shrinkB=15))
 for k in range(3):
  h=.28 if k==1 else .76;ax.scatter(x+k,h,s=680,c=ink);ax.text(x+k,h,'ABC'[k],color='white',ha='center',va='center')
ax.set(xlim=(-.8,6.8),ylim=(0,1));finish('Problem geometry','Illustrative three-node graphs. Reversing one edge changes a chain into a collider and changes conditional independences. The ALARM study searches over 37 nodes.')
panel(105,4);x=np.arange(301);ax.fill_between(x,0,x,color=ink,alpha=.17);ax.plot(x,x,c=ink);ax.set(xlim=(0,300),ylim=(0,300));finish('Problem geometry','If crystal-like molecules are counted within a cluster, the crystalline subset cannot exceed the cluster size. The triangle is the count constraint, with no probabilities assigned.','Molecules in cluster','Crystal-like subset')
panel(110,1);ax.scatter([1,1,2],[0,1,2],c=[colors[2],ink,ink],s=0);ax.set_xlim(0,2.8);ax.set_ylim(-.6,2.6)
for j,(label,mark) in enumerate([('Multiple assimilation','Missed'),('DREAM','Resolved'),('ILUES','Resolved')]):
 ax.text(.1,j,label,va='center',fontsize=10);ax.text(2.6,j,mark,va='center',ha='right',color=ink if j else colors[2],fontweight='bold')
ax.axis('off');finish('Diagnostic','The article reports whether each method resolved two modes in the vertical source location. Their masses require a separate reference calculation.')
panel(111,3,False)
for x in np.arange(9):
 for y in np.arange(5):ax.plot([x,y*2],[0,1],lw=.8,c=ink,alpha=.26)
ax.scatter(np.arange(9),np.zeros(9),s=120,c=ink);ax.scatter(np.arange(5)*2,np.ones(5),s=120,c=colors[1])
ax.text(4,-.22,'Visible pixels',ha='center');ax.text(4,1.16,'Hidden units',ha='center');ax.set_ylim(-.4,1.35);finish('Problem geometry','Restricted Boltzmann machine connectivity, drawn with a subset of units. Pixel patterns interact through the shared hidden layer. The trained model has 500 hidden units.')
panel(116,0);x=np.linspace(.5,3,100)
for d,c in [(1,0),(2,1),(3,2)]:ax.plot(x,d/x,color=colors[c],label=str(d)+' beat'+('s' if d>1 else ''))
ax.legend(frameon=False);ax.set_ylim(0,6);finish('Problem geometry','Duration in seconds equals the number of beats divided by tempo. Different beat counts and tempi can yield the same elapsed time. Curves illustrate this ambiguity at constant local tempo.','Tempo (beats/s)','Elapsed seconds')
panel(117,4,False);ax.add_patch(Circle((0,0),1,fc='#e8edf4',ec='#697b98'));t=np.linspace(.3,np.pi-.3,13);ax.scatter(np.cos(t),np.sin(t),s=24,c='#243e5b')
for x,y,s in [(-.45,.68,'Superficial'),(.1,.04,'Deep')]:ax.scatter(x,y,s=78,c=ink);ax.text(x+.09,y,s,va='center')
ax.set_xlim(-1.5,1.5);ax.set_ylim(-1.12,1.14);ax.set_aspect('equal');finish('Problem geometry','Schematic depth contrast for the superficial and deep source experiment. The cap positions illustrate reduced spatial coverage and are not the study’s electrode coordinates.')
panel(129,3);x=np.linspace(-1.99,1.99,500);ax.fill_between(x,-1,1-np.abs(x),color=ink,alpha=.23);ax.plot(x,1-abs(x),color=ink);ax.set_ylim(-1.13,1.1);finish('Problem geometry','Stationarity region of the transitory AR(2) process under the convention xₜ = φ₁xₜ₋₁ + φ₂xₜ₋₂ + εₜ. Only the constraint is shown.','φ₁','φ₂')
panel(132,0);x=np.arange(1,109);a=x/115;v=(1-a)/7;z=np.exp(-a*np.log(a)-7*v*np.log(v));ax.plot(x,z,c=ink,lw=2);ax.axhspan(7,8,color=ink,alpha=.1);ax.scatter(x[(115-x)%7==0],z[(115-x)%7==0],color=ink,s=16);finish('Problem geometry','Effective group count for eight groups of 115 teams with one varying group and the rest equally sized. Dots are integer partitions. Shading marks the reported missed interval.','Teams in one group','Effective group count')
panel(133,1);x=np.linspace(0,1,101);ax.fill_between(x,-x,x,color=ink,alpha=.18);ax.plot(x,x,c=ink);ax.plot(x,-x,c=ink);ax.axvline(.5,ls='--',c=colors[2]);finish('Problem geometry','Vacancies contribute zero to both moments, so absolute magnetization cannot exceed the occupied fraction. The dashed threshold separates the two regions used for scoring.','Occupied fraction','Magnetization')
panel(135,3);ax.barh(['75 cells'],[49950],color='#d3ddea');ax.barh(['75 cells'],[3336],color=ink);ax.text(5150,0,'3,336 positive bins',va='center');ax.set_ylim(-.9,.9);finish('Observations','The original HVC activity matrix contains 75 × 666 bins. Positive entries are shown in blue. No timing or cell ordering is implied.','Cell–time bins')
panel(138,2);x=np.linspace(-4,4,600)
for j,m in enumerate([-1.9,0,1.9]):ax.plot(x,np.exp(-.5*((x-m)/.45)**2),color=colors[j])
finish('Problem geometry','Illustrative line templates at three alternative energies. A narrow feature can coincide with different noise fluctuations. The actual instrument response and measured energies are not plotted.','Illustrative energy offset','Relative response')
panel(142,0,False);a,b=np.meshgrid(np.linspace(-1,1,13),np.linspace(-1,1,13));t=np.arctan2(b,a)+np.pi/2
for u,v,w in zip(a.flat,b.flat,t.flat):
 if u*u+v*v<.01:continue
 dx=.052*np.cos(w);dy=.052*np.sin(w);ax.plot([u-dx,u+dx],[v-dy,v+dy],color=ink,lw=1.5)
ax.set_aspect('equal');finish('Problem geometry','Tangential shear orientation around one spherical lens. The study scans a single-halo template across a field containing ten injected halos. Segments encode direction only.')
panel(147,0,False)
for j in range(2):
 for k in range(12):
  x=k%4;y=k//4;ax.scatter(j*6+x,y,c=colors[1 if j and x>=2 else 0],s=135)
 ax.text(6*j+1.5,-.95,['One component','Two components'][j],ha='center')
ax.set(xlim=(-1,10),ylim=(-1.5,2.8));finish('Problem geometry','The same central observations can be assigned to one or two components. Regularly spaced markers are schematic, with color indicating allocation. Original observations are not depicted.')
panel(149,4);x=np.linspace(.994,1.011,250);ax.axvspan(1,1.005,color=ink,alpha=.25);ax.axvline(1,c=ink);ax.axvline(1.005,c=ink);ax.set_xlim(.998,1.007);ax.set_yticks([]);ax.text(1.0025,.55,'889 settings',ha='center',color=ink,weight='bold');ax.set_xticks([1,1.0025,1.005]);finish('Diagnostic','Published near-optimal band. There were 889 sampled parameter settings within 0.5% of the best loss. The band does not identify 889 separate modes.','Loss / best loss')
panel(153,1);x=np.arange(1,31);ax.plot(x,1/x,c=ink);ax.scatter(x,1/x,c=ink,s=13);finish('Problem geometry','For unit sediment thickness, inferred accumulation rate is the reciprocal of elapsed years. Changing an annual-layer count creates discrete alternatives. This normalized calculation excludes radiometric information.','Years assigned to interval','Thickness per year')
panel(156,3);ax.axvspan(.196,.204,color=ink,alpha=.22);ax.axvline(.2,color=ink,ls='--');ax.set_xlim(.192,.208);ax.set_xticks([.196,.2,.204],['19.6%','20%','20.4%']);ax.set_yticks([]);ax.text(.2,.66,'Feasible population share',ha='center',bbox=dict(fc='white',ec='none',alpha=.83));finish('Problem geometry','The five districts each target 20% of the population with a tolerance of 2% relative to that target. This constraint is one part of the space of legal plans.','Population share of one district')
json.dump(plots,open('plots.json','w'));print(len(plots))
