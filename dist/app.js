const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)]
const main=$('#main')
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const paths={book:'M5 4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17l-7-4-7 4Z',down:'m6 9 6 6 6-6',search:'M18 10a8 8 0 1 1-16 0 8 8 0 1 1 16 0Zm-2 6 6 6',grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',list:'M3 5h18M3 12h18M3 19h18',filter:'M3 7h4m4 0h10M3 17h10m4 0h4M7 5h4v4H7zM13 15h4v4h-4z',zoom:'M3 9V3h6M15 3h6v6M3 15v6h6M15 21h6v-6'}
function icon(name,size=18,fill=false){return '<svg aria-hidden="true" width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="'+(fill?'currentColor':'none')+'" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8"><path d="'+paths[name]+'"/></svg>'}
let items=[],saved=new Set(),selected={},query='',sort='Featured',layout='grid',previous='',scroll=0,returnTo='#/'
try{saved=new Set(JSON.parse(localStorage.getItem('zoo-saved')||'[]'))}catch{}
const groups={'Research area':r=>r.areas,'Geometry & structure':r=>r.tags,'Dimension':r=>[r.dim==null?'Other or unspecified':r.dim<=2?'1–2 dimensions':r.dim<10?'3–9 dimensions':r.dim<100?'10–99 dimensions':'High dimensional (100+)'],'Distribution':r=>[({posterior:'Bayesian posterior',constructed:'Constructed',physical:'Physical system','constrained distribution':'Constrained',likelihood:'Likelihood study'})[r.kind]],'Figure type':r=>[r.view],'Implementation':r=>r.sampling?.length?['Runnable sampling code',...r.sampling.map(p=>p.framework)]:['Source links only'],'Reproducibility':r=>[r.figure_data?'Figure values included':'Source evidence only',...([])],'Evidence':r=>[r.status==='lead'?'Literature lead':'Documented case']}
function dim(r){return r.dim?r.dim.toLocaleString('en-US')+'D':r.tags.includes('Variable dimension')?'Variable dimension':r.tags.includes('Discrete structure')?'Discrete':'Unspecified'}
function bookmark(r){
 const on=saved.has(r.id)
 return '<button class="save '+(on?'on':'')+'" data-save="'+r.id+'" aria-pressed="'+on+'" aria-label="'+(on?'Unsave ':'Save ')+esc(r.title)+'" title="'+(on?'Unsave':'Save')+'">'+icon('book',19,on)+'</button>'
}
function updateSaved(){$('#savedcount').textContent=saved.size?' ('+saved.size+')':''}
function card(r,i){
 let figure=r.fig?'<div class="plot"><img decoding="async" '+(i>5?'loading="lazy"':'')+' src="plots/'+r.id+'.webp" alt="'+esc(r.fig[0]+' · '+r.fig[1])+'">'+(r.fig?'<span class="plotlabel">'+esc(r.fig[0])+'</span>':'')+'</div>':'<div class="paperonly"><small>Paper only'+(r.year?' · '+r.year:'')+'</small><p>'+esc(r.paper)+'</p></div>'
 let tags=r.tags.slice(0,2)
 if(!tags.length)tags=[r.kind==='posterior'?'Bayesian posterior':r.kind==='physical'?'Physical system':'Constructed']
 return '<article class="card">'+figure+'<div class="body"><div class="meta"><span>'+esc(r.areas[0])+'</span><span class="dim">'+dim(r)+'</span></div><span class="evidence-label '+(r.status==='lead'?'lead':'documented')+'">'+(r.status==='lead'?'Literature lead':'Documented case')+'</span><h2><a href="#/model/'+r.id+'">'+esc(r.title)+'</a></h2><div class="cardfoot"><div class="pills">'+tags.map(t=>'<span class="pill">'+esc(t)+'</span>').join('')+'</div>'+bookmark(r)+'</div></div></article>'
}
let facets={}
function matching(r,skip=''){
 if(location.hash==='#/saved'&&!saved.has(r.id))return false
 if(!query.toLowerCase().trim().split(/\s+/).every(q=>r.search.includes(q)))return false
 return Object.keys(selected).every(g=>g===skip||!selected[g].length||groups[g](r).some(x=>selected[g].includes(x)))
}
function refresh(){
 const filtered=items.filter(r=>matching(r))
 if(sort==='Name A–Z')filtered.sort((a,b)=>a.title.localeCompare(b.title))
 if(sort==='Dimension')filtered.sort((a,b)=>(b.dim||0)-(a.dim||0))
 if(sort==='Newest')filtered.sort((a,b)=>(b.year||0)-(a.year||0))
 $('.count').textContent=filtered.length+(filtered.length===1?' result':' results')
 $('.done').textContent='Show '+$('.count').textContent
 $('.chips').innerHTML=Object.entries(selected).flatMap(([g,arr])=>arr.map(t=>'<button class="chip" data-remove="'+esc(g)+'" data-tag="'+esc(t)+'">'+esc(t)+' ×</button>')).join('')
 const n=$('.chips').childElementCount
 $('.mobile').innerHTML=icon('filter',16)+' Filters'+(n?' ('+n+')':'')
 $('.reset').hidden=!n&&!query
 for(let g in facets){
  let available=items.filter(r=>matching(r,g))
  for(const node of facets[g]){
   node.checked=selected[g]?.includes(node.value)||false
   node.parentElement.lastElementChild.textContent=available.filter(r=>groups[g](r).includes(node.value)).length
  }
 }
 $('.grid').innerHTML=filtered.map(card).join('')||'<div class="empty"><h2>'+(location.hash==='#/saved'&&!saved.size?'No saved distributions yet':'No matching distributions')+'</h2><p>'+(location.hash==='#/saved'&&!saved.size?'Use the bookmark on a distribution to save it in this browser.':'Try a broader search or remove a filter.')+'</p><button class="plain resetAll">Explore all distributions</button></div>'
 const u=new URL(location.href);u.search=''
 if(query)u.searchParams.set('q',query)
 if(sort!=='Featured')u.searchParams.set('sort',sort)
 if(layout!=='grid')u.searchParams.set('layout',layout)
 for(const [k,arr] of Object.entries(selected))for(const v of arr)u.searchParams.append(k,v)
 history.replaceState(null,'',u)
}
function filterMarkup(){
 return Object.entries(groups).map(([g,get])=>{
 let values=[...new Set(items.flatMap(get))]
 if(g==='Research area')values=['Phylogenetics','Physics','Astronomy','Chemistry & molecules','Constructed targets','Statistics',...values.sort().filter(v=>!['Phylogenetics','Physics','Astronomy','Chemistry & molecules','Constructed targets','Statistics'].includes(v))]
 if(g==='Geometry & structure')values=['Multimodal','Thin shells','Curved ridges','Funnel geometry','Symmetry','Discrete structure','Phase transitions','Rare events','Unequal weights','Variable dimension','Constrained support','Metastability','Topological barriers']
 if(g==='Dimension')values=['1–2 dimensions','3–9 dimensions','10–99 dimensions','High dimensional (100+)','Other or unspecified']
 const limit=g==='Research area'?6:g==='Geometry & structure'?7:99
 const expand=values.slice(limit).some(v=>selected[g]?.includes(v))
 return '<details '+(['Research area','Geometry & structure','Dimension'].includes(g)||selected[g]?.length?'open':'')+'><summary>'+esc(g)+icon('down',16)+'</summary>'+values.map((t,i)=>'<label '+(i>=limit&&!expand?'style="display:none"':'')+'><input type="checkbox" data-group="'+esc(g)+'" value="'+esc(t)+'">'+esc(t)+'<small></small></label>').join('')+(values.length>limit&&!expand?'<button class="plain more">Show '+(values.length-limit)+' more</button>':'')+'</details>'
 }).join('')
}
function explore(isSaved){
 document.title=isSaved?'Saved distributions · Posterior Zoo':'Posterior Zoo'
 const params=new URLSearchParams(location.search)
 query=params.get('q')||'';sort=params.get('sort')||'Featured';layout=params.get('layout')==='list'?'list':'grid'
 selected=Object.fromEntries(Object.keys(groups).map(k=>[k,params.getAll(k)]))
 main.innerHTML='<section class="intro"><div class="catalogue-heading">'+(!isSaved?'<p class="kicker">Paper-backed research catalogue</p>':'')+'<h1>'+(isSaved?'Saved distributions':'Explore distributions')+'</h1><p>'+(isSaved?'Your bookmarks on this device.':'A visual catalogue of distributions that are challenging to sample.')+'</p></div><label class="search">'+icon('search',20)+'<input aria-label="Search distributions" type="search" placeholder="Search models, papers, or keywords" value="'+esc(query)+'"></label></section>'+(!isSaved?'<div class="collection-meta"><span><strong>'+items.length+'</strong> entries</span><span><strong>'+items.filter(r=>r.status!=="lead").length+'</strong> documented cases</span><span><strong>'+items.filter(r=>r.status==="lead").length+'</strong> literature leads</span><a href="#/about">About the evidence <span aria-hidden="true">↗</span></a><a href="https://github.com/nikola-sur/posterior-zoo/issues/new?template=distribution-suggestion.md" target="_blank" rel="noopener noreferrer" title="Opens a public GitHub issue draft; a GitHub account is required">Suggest a distribution <span aria-hidden="true">↗</span></a></div>':'')+'<div class="layout"><aside class="filters"><div class="filterhead"><strong>Filters</strong><button class="plain reset">Clear all</button><button class="close" aria-label="Close filters">×</button></div>'+filterMarkup()+'<button class="done"></button></aside><section><div class="tools"><div class="count" aria-live="polite"></div><button class="mobile"></button><label class="control"><span>Sort by</span><span class="select"><select aria-label="Sort by">'+['Featured','Name A–Z','Dimension','Newest'].map(k=>'<option '+(k===sort?'selected':'')+'>'+k+'</option>').join('')+'</select>'+icon('down',16)+'</span></label><div class="switch">'+['grid','list'].map(k=>'<button data-layout="'+k+'" aria-label="'+k+' view" aria-pressed="'+(layout===k)+'" class="'+(layout===k?'on':'')+'">'+icon(k)+'</button>').join('')+'</div></div><div class="chips"></div><div class="grid '+(layout==='list'?'list':'')+'"></div></section></div>'
 facets=Object.fromEntries(Object.keys(groups).map(g=>[g,all('[data-group="'+g+'"]')]))
 $('.search input').oninput=e=>{query=e.target.value;refresh()}
 $('select').onchange=e=>{sort=e.target.value;refresh()}
 $('.filters').onchange=e=>{let k=e.target.dataset.group;selected[k]=facets[k].filter(n=>n.checked).map(n=>n.value);refresh()}
 refresh()
}
function primarySource(r){return r.doi?'https://doi.org/'+r.doi:r.sources[0]?.url||r.work||''}
function link(url,name){return /^https?:\/\//i.test(url)?'<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">'+esc(name)+'</a>':esc(name)}
function fig(r){return '<img src="plots/'+r.id+(r.second?'-alt':'')+'.webp" alt="'+esc(r.fig[1])+'">'}
function caption(r){return '<figcaption><b>'+esc(r.fig[0])+'.</b> '+esc(r.fig[1])+'</figcaption>'}
function provenance(r){
 if(!r.figure_provenance)return ''
 const p=r.figure_provenance
 return '<div class="section prose"><h2>Figure provenance</h2><p>'+esc(p.method)+'</p><p>'+esc(p.uncertainty)+'</p>'+(r.reference_recipe?'<p><a href="https://github.com/nikola-sur/posterior-zoo/blob/main/'+r.reference_recipe+'">Independent reference verification recipe</a> (downloads upstream tree summaries on request; no sampler run required).</p>':'')+'<details><summary>Parameters and reproduction</summary><p>'+esc(JSON.stringify(p.parameters))+'</p><p>Plot seed: '+esc(p.seed==null?'not used (deterministic calculation)':p.seed)+'</p><pre><code>'+esc(p.command)+'</code></pre><p>Run from a checkout of the <a href="https://github.com/nikola-sur/posterior-zoo">public repository</a> with requirements.txt installed. <a href="https://github.com/nikola-sur/posterior-zoo/blob/main/'+(p.command.includes('enrich_figures')?'generator/enrich_figures.py':'generator/improve_figures.py')+'">Inspect the figure calculation</a>.</p></details>'+(r.figure_data?'<p><a download href="figure-data/'+r.id+'.json">Download figure values and provenance</a></p>':'')+'</div>'
}
function citationSection(r){
 const original=r.citation_text||r.paper+' ('+r.year+'). '+primarySource(r);
 return '<section class="section prose" aria-labelledby="cite-heading"><h2 id="cite-heading">How to cite this example</h2><p>When using this catalogue’s implementation, figures or explanation, cite both the source study and Posterior Zoo. Also acknowledge any additional model or data sources used from the links below. The catalogue citation does not replace the original researchers’ work.</p><h3>Distribution and source study</h3><p>'+esc(original)+'</p><button class="text-button" data-cite="'+r.id+'">Copy source citation</button><details><summary>Source BibTeX</summary><pre tabindex="0"><code>'+esc(ZooCitations.sourceBibtex(r))+'</code></pre><button class="text-button" data-copy-citation="source-bibtex" data-model="'+r.id+'">Copy source BibTeX</button></details><h3>Posterior Zoo</h3><p>'+esc(ZooCitations.text)+'</p><button class="text-button" data-copy-citation="catalogue">Copy catalogue citation</button><details><summary>Catalogue BibTeX</summary><pre tabindex="0"><code>'+esc(ZooCitations.bibtex)+'</code></pre><button class="text-button" data-copy-citation="catalogue-bibtex">Copy catalogue BibTeX</button></details></section>';
}
function section(r){
 const programs=r.sampling||[];
 if(!programs.length)return '<h2>Generate samples</h2><p>A standalone sampling implementation is not yet available for this entry. See the original paper and software links below.</p>';
 return '<h2>Generate samples</h2><p>Choose an implementation. Each download includes the model and its fixed inputs, and writes samples to a CSV file.</p><div class="sampling-options" role="group" aria-label="Sampling implementation">'+programs.map((p,i)=>'<button class="sampling-choice" data-sampler="'+i+'" aria-pressed="'+(i===0)+'">'+esc(p.framework)+'</button>').join('')+'</div><div id="sampling-program"></div>';
}
function setupSampling(r){
 const programs=r.sampling||[];if(!programs.length)return;
 const render=async(index)=>{
  const p=programs[index],host=$('#sampling-program');
  for(const b of all('[data-sampler]'))b.setAttribute('aria-pressed',String(Number(b.dataset.sampler)===index));
  host.innerHTML='<p><strong>'+esc(p.framework)+' · '+esc(p.method)+'</strong></p><p>'+esc(p.outputs)+'</p><p class="sampling-note">'+esc(p.note)+'</p><details class="sampling-setup"><summary>Install dependencies (once)</summary><pre tabindex="0"><code>'+esc(p.setup)+'</code></pre></details><p><a class="sampling-download" download href="'+esc(p.path)+'">Download '+esc(p.path.split('/').pop())+'</a></p><h3>Run</h3><pre tabindex="0"><code>'+esc(p.command)+'</code></pre><details class="sampling-source"><summary>View complete program</summary><button class="text-button" id="copy-sampling">Copy program</button><pre tabindex="0"><code id="sampling-source">Loading source…</code></pre></details>';
  const code=$('#sampling-source'),copy=$('#copy-sampling');
  try{
   const response=await fetch(p.path);if(!response.ok)throw Error('Download unavailable');const source=await response.text();
   if(!code.isConnected)return;code.textContent=source;
   copy.onclick=async()=>{try{await navigator.clipboard.writeText(source);copy.textContent='Copied'}catch{copy.textContent='Use the download link to save this program'} };
  }catch{if(code.isConnected){code.textContent='Unable to load the preview. Try the download link.';copy.hidden=true}}
 };
 for(const b of all('[data-sampler]'))b.onclick=()=>render(Number(b.dataset.sampler));
 render(0);
}
function setupFigure(r,second=false){
 const current=second?{...r,second:true,fig:r.alt}:r
 const buttons=r.alt?'<div class="views">'+[r.fig,r.alt].map((f,j)=>'<button aria-pressed="'+(Boolean(j)===second)+'" data-view="'+j+'">'+esc(f[0])+'</button>').join('')+'</div>':''
 $('.spread figure').innerHTML=buttons+'<button class="figurebox" aria-label="Enlarge figure">'+fig(current)+icon('zoom',20)+'</button>'+caption(current)
 for(const btn of all('[data-view]'))btn.onclick=()=>setupFigure(r,btn.dataset.view==='1')
 $('.figurebox').onclick=()=>{$('#zoom div').innerHTML='<figure>'+fig(current)+caption(current)+'</figure>';$('#zoom').showModal()}
}
function mathText(text){
 const source=String(text??'');let result='',last=0;
 for(const match of source.matchAll(/\\\(([\s\S]*?)\\\)/g)){
  result+=esc(source.slice(last,match.index))+'<span class="math-inline" data-tex="'+esc(match[1])+'" data-inline="true">'+esc(match[1])+'</span>';last=match.index+match[0].length;
 }
 return result+esc(source.slice(last));
}
let reportModel=null;
function updateReport(){if(reportModel)$('#report-continue').href=ZooReporting.issueURL(reportModel,$('#report-category').value,$('#report-details').value,$('#report-source').value)}
function openReport(r){
 reportModel=r;$('#report-model').textContent=r.title;$('#report-category').innerHTML=ZooReporting.categories.map(c=>'<option>'+esc(c)+'</option>').join('');$('#report-details').value='';$('#report-source').value='';updateReport();$('#report-dialog').showModal();$('#report-category').focus();
}
function mathBlock(tex){return '<div class="math-equation" tabindex="0" data-tex="'+esc(tex)+'">'+esc(tex)+'</div>'}
function mathematicalSpecification(r){
 const m=r.mathematics;if(!m)return ''
 const equations=xs=>xs.map(mathBlock).join('')
 return '<section class="section math-spec" aria-labelledby="math-heading"><div class="prose"><p class="kicker">Model specification</p><h2 id="math-heading">The mathematics</h2><p class="notation-note">Notation: '+mathText('\\(\\mathcal N(\\mu,\\sigma^2)\\) has mean \\(\\mu\\) and variance \\(\\sigma^2\\). The target is \\(\\pi\\); \\(Z\\) is its normalizing constant; \\(\\propto\\) means proportional to. An indicator \\(\\mathbf1_A\\) is one when condition \\(A\\) holds and zero otherwise. In log-density expressions, \\(C\\) denotes an additive constant independent of the unknowns.')+'</p><h3>Unknowns and notation</h3>'+mathBlock(m.parameters)+'<p>'+mathText(m.notation)+'</p><h3>Data and fixed inputs</h3><p>'+mathText(m.data)+'</p>'+(m.model.length?'<h3>Model</h3>'+equations(m.model):'')+(m.prior.length?'<h3>Prior and support</h3>'+equations(m.prior):'')+(m.target.length?'<h3>'+(r.kind==='likelihood'?'Likelihood':r.kind==='posterior'?'Posterior / target':'Target distribution')+'</h3>'+equations(m.target):'')+(m.scope?'<div class="specification-scope"><h3>How to interpret this specification</h3><p>'+mathText(m.scope)+'</p></div>':'')+'<details class="instance-details"><summary>Exact catalogue instance and source</summary><p>'+mathText(m.instance)+'</p><p>'+link(primarySource(r),r.paper)+'</p></details></div></section>'
}
function renderEquations(){
 for(const el of all('[data-tex]')){
  if(window.katex){try{katex.render(el.dataset.tex,el,{displayMode:el.dataset.inline!=='true',throwOnError:true,trust:false,strict:'error',output:'htmlAndMathml'});el.removeAttribute('tabindex');if(el.dataset.inline!=='true'&&el.scrollWidth>el.clientWidth)el.setAttribute('tabindex','0')}catch(error){el.classList.add('math-error');console.error('Equation rendering failed',error)}}
 }
}
async function detail(r){
 document.title=r.title+' · Posterior Zoo'
 let url=primarySource(r)
 const intro='<div class="prose"><h2>The problem</h2><p>'+mathText(r.mathematics?.introduction||r.overview||r.instance)+'</p><h3>Reading the figure</h3><p>'+mathText(r.mathematics?.figure_guide||r.fig[1])+'</p><h3>Exploration challenge</h3><p>'+esc(r.evidence)+'</p></div>'
 main.innerHTML='<a class="back" href="'+returnTo+'">‹ &nbsp; Back to '+(returnTo==='#/saved'?'saved':'collection')+'</a><article class="detail"><div class="meta">'+esc(r.domain)+(r.status==='lead'?' &nbsp; · &nbsp; Literature lead':'')+(dim(r)?' &nbsp; · &nbsp; '+dim(r):'')+'</div><div class="row"><h1>'+esc(r.title)+'</h1><div class="detail-controls"><button class="text-button" data-share="'+r.id+'">Copy link</button>'+bookmark(r)+'</div></div><div class="pills">'+r.tags.map(t=>'<button class="pill" data-filter="'+esc(t)+'">'+esc(t)+'</button>').join('')+'</div><p id="action-feedback" class="action-feedback" role="status"></p><div class="spread">'+(r.fig?'<figure><button class="figurebox" aria-label="Enlarge figure">'+fig(r)+icon('zoom',20)+'</button>'+caption(r)+'</figure>':'<div class="prose"><p class="kicker">Paper only</p><h2>'+esc(r.name)+'</h2><p>See the original study for the published figures and sampling evidence.</p><p>'+link(url,r.paper)+'</p></div>')+intro+'</div>'+mathematicalSpecification(r)+'<div class="section prose"><h2>What to measure</h2><p>'+esc(r.estimand)+'</p><h3>Reference and limitations</h3><p>'+esc(r.reference)+'</p><p>'+esc(r.caveat)+'</p>'+'</div>'+provenance(r)+'<div class="section prose" id="code">'+section(r)+'</div>'+citationSection(r)+'<div class="section prose"><div class="row"><h2>Paper and resources</h2><button class="text-button" data-cite="'+r.id+'">Copy citation</button></div><p class="paperlink">'+link(url,r.paper)+'</p><p>'+esc([r.year,r.doi].filter(Boolean).join(' · '))+'</p>'+(r.citation_note?'<p>'+esc(r.citation_note)+'</p>':'')+'<div class="links">'+r.sources.filter(s=>s.url!==url||/Fig|§|Table/.test(s.label)).map(s=>link(s.url,s.label)).join('')+'</div><details><summary>Data access and reuse</summary>'+esc(r.rights)+'</details><p class="report-row"><button class="report-trigger" data-report="'+r.id+'">Report an issue</button></p></div></article>'
 renderEquations()
 if(r.fig)setupFigure(r)
 setupSampling(r)
}
function about(){
 document.title='About · Posterior Zoo'
 main.innerHTML='<article class="about prose"><a class="back" href="#/">‹ &nbsp; Explore distributions</a><h1>About Posterior Zoo</h1><p>Can a sampler find both orbital solutions for a binary star? Can it recover the right probability of each tree, or move between phases of a magnet? This collection brings together 160 documented cases and literature leads for researchers, sampler authors and instructors. Each connects an exploration challenge with its target, scientific context and available evidence.</p><h2>Reading the figures</h2><p>Density plots evaluate the target on a grid. Slices hold coordinates fixed, while marginals integrate them out. A plot of independent draws represents just the displayed coordinates. Regional masses show how much probability belongs to a defined event.</p><p>Diagnostic plots show estimates from finite runs. A chain can miss a mode entirely. A starting tree describes an initialization. Diagrams labeled problem geometry illustrate a mechanism or constraint. The figure caption identifies measured values, illustrative examples and fixed parameters. Use the figure type filter to restrict the collection to density views or marginal probabilities.</p><h2>Choosing an example</h2><p>Multiple choices within a filter are alternatives. Choices across filters are combined. High dimensional means at least 100 coordinates in the recorded representation, including binary states where the native count is available. A discrete system may have a continuous auxiliary representation. Tag assignments are editorial and can overlap.</p><p>Some examples reconstruct a published simulation or use an alternative prior. Each page records what the implementation measures and what its reference can establish. Documented cases have a specific instance, evidence and identifiable source material or a reconstructible implementation. Literature leads have an open question about the target, reference, evidence or reuse. A code listing alone does not establish a replication.</p><h2>Using the code</h2><p>The Generate samples section offers standalone programs in the frameworks available for that target. Each includes its fixed inputs, dependency instructions and a command that saves full samples. Direct samplers and MCMC programs are labeled separately. A runnable MCMC example does not establish convergence: inspect diagnostics and compare independent runs. Entries without a complete implementation retain their original source links.</p><p>Sampler diagnostics use the archived four-seed comparison of Pigeons.jl 0.4.10 and CmdStan 2.37.0 where available. The pilot and calibrated runs have different budgets. A dashed reference may be empirical.</p><h2>Data and reuse</h2><p>Downloads include mathematical implementations and inputs where redistribution is permitted. Other cases link to original sources. <a href="rights.html">Publication and reuse information</a>.</p><h2>Suggest a distribution</h2><p>Know a challenging distribution that belongs here? <a href="https://github.com/nikola-sur/posterior-zoo/issues/new?template=distribution-suggestion.md" target="_blank" rel="noopener noreferrer" title="Opens a public GitHub issue draft; a GitHub account is required">Suggest a distribution <span aria-hidden="true">↗</span></a>. Include a paper or other primary source, the target or experimental instance, and what makes exploration difficult. Code, data and figure suggestions are welcome but optional.</p><p>Suggestions are stored as public GitHub Issues and require a GitHub account. You can edit the draft before submitting. Suggestions are considered for inclusion; submitting one does not automatically add an entry.</p><h2>Visitor statistics</h2><p>The public site uses <a href="https://www.cloudflare.com/web-analytics/" target="_blank" rel="noopener noreferrer">Cloudflare Web Analytics</a> to understand traffic, including visits, page views, countries, referrers and browser performance. Cloudflare does not use cookies or local storage for these analytics. Saved distributions remain in your browser on this device.</p><h2>Credits</h2><p>Figures were rendered for this collection from the stated formulas, observations and numerical results.</p></article>'
}
function panel(open){
 const filters=$('.filters');filters.setAttribute('aria-label','Catalogue filters');
 if(open){filters.setAttribute('role','dialog');filters.setAttribute('aria-modal','true')}else{filters.removeAttribute('role');filters.removeAttribute('aria-modal')}
 $('.filters').classList.toggle('show',open);document.body.style.overflow=open?'hidden':''
 if(open)$('.filters .close').focus();else $('.mobile').focus()
}
function route(){
 // Secondary pages are temporarily hidden; old links return to the catalogue.
 if(['#/guide','#/benchmarks'].includes(location.hash)){const u=new URL(location.href);u.search='';u.hash='#/';history.replaceState(null,'',u)}
 const path=location.hash||'#/',isModel=path.startsWith('#/model/'),isSaved=path==='#/saved',isAbout=path==='#/about'
 document.body.style.overflow='';document.title='Posterior Zoo'
 if($('#zoom').open)$('#zoom').close()
 for(const el of all('nav a')){const active=el.id===(isSaved?'saved':isAbout?'about':'explore');el.classList.toggle('active',active);if(active)el.setAttribute('aria-current','page');else el.removeAttribute('aria-current')}
 if(isModel){
  if(['#/','#/saved'].includes(previous)){scroll=window.scrollY;returnTo=previous}
  const item=items.find(x=>x.id===path.slice(8))
  if(item)detail(item);else main.innerHTML='<p class="back">Unknown distribution. &nbsp;<a href="#/">Browse the collection</a></p>'
 }else if(isAbout)about();else explore(isSaved)
 window.scrollTo(0,previous.startsWith('#/model/')&&path===returnTo?scroll:0);previous=path
}
main.addEventListener('click',e=>{
 let b=e.target.closest('button');if(!b)return
 const d=b.dataset
 if(d.copyCitation){
  const text=d.copyCitation==='catalogue'?ZooCitations.text:d.copyCitation==='catalogue-bibtex'?ZooCitations.bibtex:ZooCitations.sourceBibtex(items.find(r=>r.id===d.model));
  navigator.clipboard.writeText(text).then(()=>{b.textContent='Copied'}).catch(()=>{b.textContent='Select and copy the citation above'});
 }else if(d.report){openReport(items.find(r=>r.id===d.report))}
 else if(d.share||d.cite){
  const r=items.find(x=>x.id===(d.share||d.cite));const url=new URL(location.href);url.search='';
  const text=d.cite?(r.citation_text||r.paper+(r.year?' ('+r.year+'). ':'. ')+primarySource(r)):url.href;
  const feedback=$('#action-feedback');navigator.clipboard.writeText(text).then(()=>{feedback.textContent=d.cite?'Citation copied.':'Link copied.'}).catch(()=>{feedback.textContent='Copy from the address bar or the paper link below.'});
 }else if(d.save){
  saved.has(d.save)?saved.delete(d.save):saved.add(d.save)
  try{localStorage.setItem('zoo-saved',JSON.stringify([...saved]))}catch{}
  b.outerHTML=bookmark(items.find(r=>r.id===d.save));updateSaved()
  if(location.hash==='#/saved')refresh()
 }else if(d.layout){layout=d.layout;$('.grid').className='grid '+(layout==='list'?'list':'');all('[data-layout]').forEach(n=>{n.classList.toggle('on',n===b);n.setAttribute('aria-pressed',n===b)});refresh()}
 else if(d.remove){selected[d.remove]=selected[d.remove].filter(t=>t!==d.tag);refresh()}
 else if(d.filter){scroll=0;let u=new URL(location.href);u.search='';u.searchParams.set('Geometry & structure',d.filter);u.hash='#/';location.href=u}
 else if(b.matches('.reset,.resetAll')){query='';$('.search input').value='';for(let k in selected)selected[k]=[];refresh();if(b.matches('.resetAll'))location.hash='#/'}
 else if(b.matches('.more')){b.parentNode.querySelectorAll('label').forEach(n=>n.style.display='flex');b.remove()}
 else if(b.matches('.mobile'))panel(true)
 else if(b.matches('.done,.close'))panel(false)
})
$('.skip-link').onclick=e=>{e.preventDefault();main.focus()}
$('#zoom .close').onclick=()=>$('#zoom').close()
$('#report-close').onclick=()=>$('#report-dialog').close()
for(const id of ['report-category','report-details','report-source'])$('#'+id).addEventListener('input',updateReport)
document.addEventListener('keydown',e=>{
 const panelNode=$('.filters.show');if(!panelNode)return
 if(e.key==='Escape'){e.preventDefault();panel(false)}
 if(e.key==='Tab'){
  const focusable=[...panelNode.querySelectorAll('button,input,summary,a[href]')].filter(n=>n.getClientRects().length&&!n.disabled&&!n.hidden)
  const first=focusable[0],last=focusable[focusable.length-1]
  if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
  else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
 }
})
history.scrollRestoration='manual'
Promise.all([fetch('catalog.json?v=20261213-math-reports').then(r=>{if(!r.ok)throw Error('Catalogue unavailable');return r.json()}),fetch('model-specifications.json?v=20261213-math-reports').then(r=>{if(!r.ok)throw Error('Specifications unavailable');return r.json()}),fetch('sampling.json?v=20261213-runnable').then(r=>{if(!r.ok)throw Error('Sampling catalogue unavailable');return r.json()})]).then(([data,specs,samplers])=>{
 data.forEach(r=>{r.mathematics=specs[r.id];r.sampling=samplers[r.id]?.implementations||[]})
 items=data
 for(const r of items)r.search=[r.title,r.name,r.id,r.domain,r.areas.join(' '),r.tags.join(' '),r.paper,r.doi,r.year,r.kind,r.instance,r.sampling.map(p=>p.framework).join(' '),r.overview,r.evidence,r.dim>=100?'high dimensional high-dimensional':'',r.fig[0],r.view].join(' ').toLowerCase()
 updateSaved();window.addEventListener('hashchange',route);route()
}).catch(err=>{main.innerHTML='<section class="empty" role="alert"><h1>The collection could not load</h1><p>Please reload the page, try again shortly.</p></section>';console.error(err)})
