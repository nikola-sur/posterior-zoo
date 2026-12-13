exec(open('build.py').read().split('# BEGIN PRIMARY FIGURES')[0])
alt=read('alternate.json')
plots={int(k):v for k,v in read('plots.json').items()}
classes={
'Phylogenetics':[1,43,75,107,122],
'Physics':[0,10,23,31,47,72,74,86,88,90,96,100,101,119,123,133,143,152],
'Astronomy':[5,6,7,32,41,49,50,51,53,77,81,82,99,113,118,126,131,138,139,140,142,159],
'Chemistry & molecules':[11,17,18,19,37,44,45,66,80,92,98,105,115,130,154],
'Constructed targets':[8,13,14,24,25,34,35,36,61,65,73,150],
'Statistics':[2,4,15,26,54,82,85,87,89,97,103,106,120,121,127,132,145,147],
'Inverse problems':[9,16,20,22,28,29,46,56,58,59,64,84,93,95,110,112,117,136,148,151],
'Ecology & biology':[9,12,46,55,57,71,102,114,125,135,149,155,158],
'Machine learning':[21,27,28,29,54,64,87,106,111,120,134],
'Time series & economics':[3,26,38,40,50,79,94,99,108,109,116,128,129,145,146],
'Combinatorics':[30,39,42,48,57,67,68,76,104,141,144,156,157],
'Robotics & tracking':[30,52,62,69,70,83],
'Imaging':[21,49,51,64,91,93,117,124,136,137,142,148,154],
'Archaeology & dating':[33,63,78,153],
'Spatial statistics':[60,68,71,104,144,155,156]}
features={
'Multimodal':[0,1,2,3,5,6,7,9,10,12,13,14,16,18,19,20,21,22,24,25,28,29,32,33,34,35,36,37,38,40,41,42,43,46,47,49,50,52,53,54,55,56,58,59,61,62,63,64,65,69,70,73,74,75,77,78,79,81,82,83,84,88,90,93,95,97,98,99,103,106,107,108,110,112,113,116,117,118,119,121,123,124,125,126,127,129,130,131,133,134,135,137,138,139,140,142,143,145,146,147,148,150,151,152,153,154,158,159],
'Thin shells':[14],
'Curved ridges':[18,20,24,29,56,61,65,70,93,148],
'Funnel geometry':[8,15],
'Symmetry':[9,13,14,21,22,28,29,39,40,47,48,52,55,56,58,62,65,67,69,70,74,76,97,103,119,124,126,143,146,152,154,157],
'Discrete structure':[0,1,4,10,11,12,21,26,27,30,33,39,42,43,48,49,51,54,55,57,60,62,63,67,68,71,74,75,76,78,82,85,87,89,91,96,103,104,107,111,116,119,120,121,122,123,127,132,133,135,136,137,141,144,147,152,155,156,157],
'Phase transitions':[10,23,31,34,42,47,51,72,74,86,88,90,96,100,101,105,115,119,133,143,152],
'Rare events':[2,8,11,16,17,19,21,31,37,45,55,76,90,141,157],
'Unequal weights':[2,3,4,6,13,21,32,33,34,36,37,41,45,53,63,73,78,82,107,131,150],
'Variable dimension':[26,49,50,51,60,82,87,89,91,99,121,132,135,136,137],
'Constrained support':[11,13,14,16,23,25,29,30,39,48,57,67,68,76,85,100,101,104,141,143,144,152,156,157]}
titles={0:'Ten-spin Ising chain',1:'Vertebrate tree islands',2:'Cauchy location',3:'Two economic regimes',4:'Radiata pine strength',5:'Gliese 229 Ba/Bb',6:'HD 73526 orbital aliases',7:'GW190521 mass ratio',8:'Neal’s funnel',9:'Single-cell mRNA rates',10:'Four-color Potts model',11:'Lattice protein folding',12:'Chicken ancestry',13:'Egg-box likelihood',14:'Two Gaussian shells',15:'Eight schools',16:'Four-branch failure',17:'Bistable solvent dimer',18:'Müller–Brown surface',19:'BPTI conformations',20:'Two-storey stiffness',21:'Cityscapes label flips',22:'Four positions, one color',23:'Hard-disk coexistence',24:'Rosenbrock valley',25:'Rastrigin landscape',26:'British coal disasters',27:'Handwritten-digit RBM',28:'Fourfold covariance ambiguity',29:'Two moons',30:'Multi-object tracking',31:'Compact U(1) gauge field',32:'Pulsar hot spots',33:'Turin linen dating',34:'Spike and slab',35:'Twenty Gaussian peaks',36:'Many-well distribution',37:'Alanine dipeptide',38:'Smets–Wouters model',39:'Order-three Latin squares',40:'Two-factor volatility',41:'APOGEE orbital periods',42:'Edge–triangle networks',43:'Fungal tree bottleneck',45:'RNA hairpin folding',46:'Forced Van der Pol oscillator',47:'Broken-symmetry φ⁴ field',48:'Forbidden-diagonal tables',51:'Crowded galaxy field',52:'Six-sensor localization',53:'Lensed quasar Q0957+561',54:'Pride and Prejudice topics',55:'Pedigree genotypes',56:'Squared-difference inversion',57:'Bird band-reading errors',59:'Braided aquifer',60:'Neyman–Scott clusters',61:'Bimodal SUR likelihood',63:'Āraiši tree-ring dating',64:'Gaussian-mixture inpainting',65:'Six-petal flower',66:'Chignolin folding',67:'Balanced grid partitions',68:'Three-file record linkage',69:'Plaza1 robot mapping',70:'Mirrored robot landmark',71:'Alberta camera traps',72:'XY spin windings',73:'Unequal Gaussian mixture',74:'Ising magnetization',75:'Romance language trees',76:'Hexagon matchings',77:'Microlensing parallax',78:'Stonehenge antler dating',82:'Galaxy velocity mixture',94:'S&P 500 volatility',97:'Senate voting map',98:'Lennard-Jones cluster',106:'Conflicting GP observations',107:'Five-taxon tree mixture',109:'Economic news shocks',119:'Ten-color Potts model',125:'Chaotic Ricker dynamics',128:'Well-log boundaries',134:'Digit classification network',144:'Auckland patient overlap',146:'Absolute Poisson path',155:'Frog call localization',159:'Binary lens OGLE-2017'}
intro={65:'How easily can a chain travel between six equally likely directions? Moving around the origin crosses angular barriers, even at the same radius.',8:'One latent variable controls the scale of nine others. A step size that works at the wide end can be much too large in the neck.',14:'Two narrow spherical shells sit far apart. Finding both is only half the problem. Samples also need to travel around each shell.',29:'Two different parameter pairs can produce the same observation. The resulting posterior concentrates on two short, curved arcs.',1:'Which vertebrates share a recent ancestor? A sequence alignment supports competing trees, and a chain can spend millions of iterations in one group of topologies.',43:'Several plausible placements of three fungal subtrees divide the tree space. A chain may agree on branch lengths while missing an entire group of trees.',18:'A particle can move freely within a basin yet rarely cross the saddle into another. The shape of this energy surface makes that difference visible.',35:'The 20 components have equal weights and very little overlap. Visiting every peak once can still leave the estimated weights far from uniform.',56:'Only the square of a difference is observed. Swapping the two unknowns leaves the data unchanged, so neither ordering is preferred.',53:'Gravity makes two images of the same quasar. Matching variations in brightness across the images gives competing estimates of the light-travel delay.',5:'Interferometric measurements constrain the orbit of two brown dwarfs. This benchmark uses kernel phases alone, so the joint fit with radial velocities answers a different question.',26:'How often did the rate of fatal coal-mining disasters change? Each extra changepoint changes the dimension of the original model.',10:'With four possible spin colors, ordered states compete with a disordered phase. The probability that a single color holds a majority measures this competition.',15:'Eight experiments estimate the effect of coaching. As the between-school variance shrinks, the individual effects have to move together.',70:'Range measurements tell the robot how far away a landmark is. When the robot follows a line, two reflected locations fit the same distances.',24:'The first two coordinates follow a bend. In four dimensions, the remaining coordinates help create a second local maximum.',13:'A periodic likelihood fills a square with regularly spaced peaks. The boundary truncates some of them, so peak height alone gives the wrong weights.'}
suite=(base/'src/suite.stan').read_text()
def code_for(m):
 block=re.search(r'^    if \(model_id == '+str(m)+r'\b.*?(?=^    if \(model_id|^    reject)',suite,re.M|re.S).group()
 body=block[block.index(')')+1:].strip()
 if body.startswith('{'):body=body[1:body.rfind('}')].strip()
 import textwrap
 body='\n'.join('    '+s for s in textwrap.dedent('      '+body if '\n' in body else body).splitlines())
 return 'functions {\n  real physical_kernel(vector x, int model_id, vector dat) {\n    int D = rows(x);\n'+body+'\n  }\n}\n'+suite[suite.index('data {'):].replace('int<lower=1,upper=22> model_id;',f'int<lower={m},upper={m}> model_id;')
order=[65,8,14,29,18,1,35,56,10,33,15,36,22,13,0,24,53,25,28,20,39,82,78,47,5,43,70,2,26,11,73,16,34,107,51,21,61]
order+=sorted([i for i in range(160) if i not in order],key=lambda i:(i not in plots,plots.get(i,[''])[0]=='Diagnostic',titles.get(i,cases[i]['name'])))
items=[]
for i in order:
 c=cases[i];k=c['id'];b=folder(i);r=ledger[k];cit=c.get('citation') or {};m=old.get(k);meta=read(b/'metadata.json') if (b/'metadata.json').exists() else {}
 groups=[g for g,ids in classes.items() if i in ids] or [c['research_area']]
 tags=[g for g,ids in features.items() if i in ids]
 if i in [44,45,66,80,92,105,115,130,17,19,37,98]:tags.append('Metastability')
 if i in [31,72,1,43,75,107,122]:tags.append('Topological barriers')
 code=None;inputpath=None;mode='';d=None
 if m:
  code=code_for(m);inputpath=base/'data'/str(m)/'stan.json';mode='Stan model';d=int(bench[k]['dimension'])
 elif (b/'model.stan').exists():
  code=(b/'model.stan').read_text();inputpath=b/'data.json';mode='Stan model';d=int(bench[k]['dimension']) if k in bench else {7:13,12:16482,38:36,46:9,59:45,109:35}.get(i)
  if (b/'user_header.hpp').exists() or (b/'native.cpp').exists():mode='Stan + external code'
 elif (Path('extension/discrete/cases')/k/'exact.json').exists():
  code=Path('extension/discrete/exact.stan').read_text();inputpath=Path('extension/discrete/cases')/k/'exact.json';mode='Stan exact sum'
 else:
  path={23:'harddisks/local',27:'rbm/local_gibbs',51:'galaxyfield/local_mh',60:'neymanscott/local_gibbs',66:'cln025/local',67:'discrete/lattice/grid',68:'discrete/lattice/entity',75:'discrete/romance/compare'}.get(i)
  if path and Path('extension/'+path+'.stan').exists():code=Path('extension/'+path+'.stan').read_text();mode='Stan local sampler'
 if code:(dest/'stan'/(k+'.stan')).write_text(code)
 hasdata=bool(inputpath and inputpath.exists() and inputpath.stat().st_size<250000 and mode not in ['Stan + external code'] and i not in [9,5,46,118,53,41,7,75,134,94])
 if hasdata:shutil.copyfile(inputpath,dest/'data'/(k+'.json'))
 if not d:d={23:2097152,27:1284,93:5,108:9,110:4,123:512,127:100,149:9,150:20}.get(i)
 pltinfo=plots.get(i)
 if i in [114,110,149,127,87,108,103,95,112,120,121,122,123,38]:ft='Diagnostics'
 elif pltinfo and pltinfo[0]=='Diagnostic':ft='Diagnostics'
 elif pltinfo and pltinfo[0] in ['Density','Density slice','Exact draws','Profile','Log density','Likelihood slice','Component density']:ft='Density & draws'
 elif pltinfo and pltinfo[0] in ['Starting tree','Observations','Symmetry diagram','Mode diagram','Exact support','Problem geometry','Input law']:ft='Structure & inputs'
 elif pltinfo and pltinfo[0] in ['Reported modes','Archive']:ft='Published summaries'
 elif pltinfo:ft='Mass & marginals'
 else:ft='Paper only'
 items.append(dict(id=k,title=titles.get(i,c['name']),name=c['name'],areas=groups,domain=c['domain'],tags=tags,kind=c['kind'],dim=d,size=r['sampled_dimension_or_native_size'],fig=pltinfo,alt=alt.get(str(i)),view=ft,overview=intro.get(i,''),instance=c['instance'],evidence=c['evidence'],estimand=meta.get('estimand') or c['estimand'],reference=c['reference'],caveat=meta.get('limitations') or c['gap'],model=meta.get('fidelity') or '',paper=c['paper_title'],doi=c['paper_doi'],year=cit.get('publication_year'),work=cit.get('work_id'),sources=c['sources'],rights=c['rights'],run=c['run'],status=c['status'],code=mode,data=hasdata))
(dest/'catalog.json').write_text(json.dumps(items,ensure_ascii=False,separators=(',',':')))
print(collections.Counter(r['code'] for r in items),collections.Counter(r['view'] for r in items));print([r['id'] for r in items if not r['areas']]);print([r['id'] for r in items if not r['fig'] and r['code']])
