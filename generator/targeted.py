exec(open('moreviews.py').read().split('backup(42)')[0])
for i in [31,72,74,119]:backup(i)
X,Y=grid((-np.pi,np.pi),(-np.pi,np.pi))
density(31,1,X,Y,7*(np.cos(X-Y)+np.cos(X)+np.cos(Y)),'Two outgoing link angles at one site vary while all others equal zero. Exactly three plaquettes change. The plotted coordinates use Haar measure.','Density slice','Horizontal link (rad)','Vertical link (rad)',16)
density(72,0,X,Y,(np.cos(X-Y)+3*np.cos(X)+3*np.cos(Y))/.84265,'Two neighboring spin angles vary. All other spins point along angle zero. This plane shows local coupling and omits global winding transitions.','Density slice','Spin A (rad)','Spin B (rad)',10)
X,Y=grid((-2.6,2.6),(-2.6,2.6))
density(74,3,X,Y,-X*X-Y*Y+np.logaddexp(2*X+2*Y,-2*X-2*Y),'Uniform horizontal and vertical auxiliary bond values across the lattice. Log density is divided by the number of sites. The two peaks exchange under a global sign flip.','Density slice','Horizontal field','Vertical field',5)
X,Y=grid((-.7,3.5),(-.7,3.5))
density(119,4,X,Y,-X*X-Y*Y+np.log(8+np.exp(4*np.sqrt(1.42)*X)+np.exp(4*np.sqrt(1.42)*Y)),'Constant bond fields for two colors. All other auxiliary fields are zero. Per-site log density on this plane shows two competing ordered directions.','Density slice','Color 1 field','Color 2 field',3.5)
panel(44,3);ax.errorbar(-10.85247085,0,xerr=[[.18452915],[.29547085]],fmt='o',capsize=8,lw=2,c=ink);ax.set_yticks([]);ax.set_xlim(-11.16,-10.43);finish('Archive','Mean and range of five terminal CB8 binding free-energy reference values. These values do not measure the wet and dry state probabilities.','Binding free energy (kcal/mol)')
panel(80,0);ax.scatter([3.3,3.4],[0,1],c=ink,s=80);ax.set_yticks([0,1],['Integration','Metadynamics'],rotation=65,va='center',fontsize=8);ax.set_ylim(-.55,1.55);ax.set_xlim(3.15,3.55);finish('Archive','Reported approximate barriers along ion separation. The free-energy barrier is near 4.02 Å.','Barrier (kcal/mol)')
panel(101,1);ax.errorbar(216*.00101,0,xerr=216*.00004,fmt='o',capsize=7,lw=3,color=ink);ax.set_yticks([]);ax.set_xlim(.19,.25);finish('Archive','Total log-odds contrast for the two lattice ensembles, multiplying the per-sphere estimate and its reported uncertainty by 216.','216 × Δf')
panel(122,1);ax.bar(['Thinned intervals','Topology ESS'],[2000,104],color=[ink+'88',ink],width=.52);ax.set_ylim(0,2300)
for j,v in enumerate([2000,104]):ax.text(j,v+50,str(v),ha='center')
finish('Diagnostic','Twenty million generations at 10,000-generation spacing give 2,000 intervals. Estimated topology effective sample size was 104. Persistence alone does not establish separate modes.','','Count')
X,Y=grid((0,1),(0,1))
density(102,1,X,Y,np.log(np.maximum(1-X+X*(1-Y)**2,1e-40)),'Probability of observing no detections at one site over two visits with the same detection rate, conditional on occupancy and detection parameters. This likelihood contribution illustrates the trade-off and excludes all other sites.','Likelihood slice','Occupancy probability','Detection probability',3)
panel(108,3);ax.axvspan(195000,200000,color=ink,alpha=.25);ax.plot([0,200000],[0,0],c=ink);ax.scatter(195000,0,c=ink,s=100);ax.set_yticks([]);ax.set_xlim(-3000,205000);ax.text(189000,.013,'Higher density near 195,000',ha='right');finish('Diagnostic','DRAM reached a higher-density region near the end of the 200,000-iteration low-density-start run. The line marks elapsed iterations.','Iteration')
panel(83,1);x=np.arange(301);ax.plot(x,1-.99**x,lw=2,c=ink);ax.set_ylim(0,1);finish('Input law','Probability of at least one injected position loss assuming independent events, at the experiment’s 1% rate per metre. This is the perturbation protocol, separate from localization error.','Distance (m)','Probability')
panel(86,0,False)
for z in [0,2.48]:
 for row in [0,1,2]:
  for col in [0,1,2]:
   x=2.61*(col+row/2)+.5*z;y=row*2.61*np.sqrt(3)/2+.75*z
   if z==0:ax.plot([x,x+1.24],[y,y+1.86],c='#abbbcd',lw=1)
   ax.scatter(x,y,c=colors[int(z>0)],s=70,zorder=5)
ax.set_aspect('equal');ax.margins(.12);finish('Problem geometry','Oblique projection of two simple-hexagonal silicon layers using the reported a = 2.61 Å and c = 2.48 Å. Connecting segments follow the crystallographic c direction.')
panel(115,3,False)
from matplotlib.patches import Ellipse,Rectangle
for j in range(2):
 x=j*5
 ax.add_patch(Rectangle((x,0),4,2,color='#a6c6eb'))
 for y in [0,2]:ax.plot([x,x+4],[y,y],c='#2b3954',lw=5)
 ax.add_patch(Ellipse((x+2,1 if not j else .52),1.3,2 if not j else 1.04,fc='white'))
 ax.text(x+2,-.5,['Spanning tube','Surface cavity'][j],ha='center')
ax.set_xlim(-.3,9.3);ax.set_ylim(-1,2.5);ax.set_aspect('equal');finish('Problem geometry','Cross-section of the two reported cavity types for 4 nm plates separated by 2 nm. White regions indicate vapor. Shapes and widths are schematic.')
panel(126,3,False);ax.plot([-1.5,1.5],[0,0],c='#64778c',ls='--');ax.text(-1.5,.09,'Detector plane')
for sign in [-1,1]:
 ax.plot([-.4,.9],[0,sign*.85],c=ink,lw=2);ax.scatter(.9,sign*.85,c=ink,s=80)
ax.set_aspect('equal');ax.margins(.2);finish('Symmetry diagram','Cross-section illustrating reflection of a sky direction through the LISA plane. The directions are schematic, with no fitted angles or odds encoded.')
panel(136,1)
ax.scatter([0,1,1],[1,1,0],s=110,c=[ink,ink,colors[0]]);ax.set_xticks([0,1],['Left','Right']);ax.set_yticks([0,1],['Filter','Static']);ax.set(xlim=(-.5,1.5),ylim=(-.45,1.45));finish('Reported modes','Hemispheres with a reported source in each reconstruction. Static and temporally informed models condition on different information. Markers encode presence only.','Hemisphere')
panel(88,1,False)
for x,y,t in [(.26,.22,'Low-density liquid'),(.74,.22,'High-density liquid'),(.5,.78,'Crystal')]:
 ax.scatter(x,y,s=150,color=ink);ax.text(x,y-.12,t,ha='center')
ax.text(.5,.42,'Low crystalline order',ha='center',color='#536482');ax.set(xlim=(0,1),ylim=(0,1));finish('Mode diagram','The two liquid basins share low crystalline order and differ in density. The crystal is a third basin. Spacing is schematic and has no probability scale.')
panel(113,4);ax.scatter([-1,0,1],[0,0,0],c=ink,s=85);ax.set_yticks([]);ax.set_xticks([-1,0,1],['−1 year','Candidate lag','+1 year']);ax.set_xlim(-1.5,1.5);finish('Problem geometry','Schematic one-year alias spacing induced by seasonal observation gaps, relative to a candidate lag. Figure 5 shows the actual unweighted posterior.','Offset from lag')
panel(89,0,False)
for j,k in enumerate([4,5]):
 for t in range(k):
  ax.scatter(t-(k-1)/2,j,s=310,c=colors[t])
 ax.text(-2.5,j,str(k)+' groups',ha='right',va='center')
ax.set(xlim=(-4,2.6),ylim=(-.7,1.7));finish('Mode diagram','The competing partitions contain four or five major clusters. Markers count clusters and do not encode membership, size or posterior probability.')
panel(123,3);ax.scatter([1e3,1e4,1e6],[0,1,2],c=ink,s=85);ax.set_xscale('log');ax.set_yticks([0,1,2],['Trapped','Marginal','Reference'],fontsize=8);ax.set_ylim(-.5,2.5);ax.set_xlim(400,3e6);finish('Diagnostic','Population sizes for the J8 realization. The largest population supplied the empirical reference. The vertical axis records qualitative assessment.','Annealing population')
panel(91,0,False)
for y,seq in enumerate([[1,0,1,1,0,0],[0,1,0,0,1,0],[1,1,1,1,1,0]]):
 for j,v in enumerate(seq):ax.add_patch(Rectangle((j,y*1.5),.88,.85,color=ink if v else '#dee6f2'))
 ax.text(-.3,y*1.5+.4,['Emitter B','Emitter A','Total'][y],ha='right',va='center')
ax.set(xlim=(-1.9,6.2),ylim=(-.35,4.25));finish('Problem geometry','Illustrative binary emission histories. Two unresolved emitters can produce the same summed signal as a single emitter staying on. The colored cells indicate emission, not measured frames.')
json.dump(plots,open('plots.json','w'));json.dump(alt,open('alternate.json','w'));print(len(plots),len(alt),[i for i in range(160) if i not in plots])
