exec(open('build.py').read().split('# BEGIN PRIMARY FIGURES')[0])
plots={int(k):v for k,v in read('plots.json').items()}
panel(59,1,False)
a=np.load('extension/results/amaya-braided-aquifer-cm2/fast_facies_maps.npz')
for j,k in enumerate(a.files):
 b=fig.add_axes([.06+.23*j,.13,.2,.8]);b.imshow(a[k],vmin=0,vmax=1,cmap='viridis',aspect='auto');b.axis('off');b.text(.5,-.09,k[-3:],transform=b.transAxes,ha='center')
finish('Diagnostic','Fast-facies occupancy on the 125 × 60 grid for four pilot runs of 25 draws each. Yellow indicates high occupancy and purple low. Labels are random seeds. Maps show initialization sensitivity.')
panel(109,1);ax.errorbar(.20173,0,xerr=.14967,color=ink,fmt='o',capsize=7,lw=3);ax.set_yticks([]);ax.set_xlim(0,.5);finish('Archive','Digitized first bin in the modified-prior panel of Figure 6. The bar spans two across-run standard deviations on each side, over 20 SMC runs.','Probability that γ ≤ 0.05')
from scipy.integrate import solve_ivp
d=data(46);t=np.r_[0,d['t']];y=np.array(d['y'])
panel(46,0);ax.plot(t,y[:,0],lw=1.1,c=ink);ax.scatter(t,y[:,0],s=9,color=ink);finish('Observations','First of the three observed state components at all 101 times. This is the input to the oscillator inference problem.','Time','Observed state')
json.dump(plots,open('plots.json','w'))
print(len(plots),[i for i in range(160) if i not in plots])
