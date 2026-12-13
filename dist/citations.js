/* Approved catalogue citation; source attribution remains separate. */
(function(root){
 const text='Surjanovic, N. (2026). Posterior Zoo: A visual catalogue of challenging distributions [Website and software]. https://nikola-sur.github.io/posterior-zoo/';
 const bibtex='@misc{surjanovic2026posteriorzoo,\n  author = {Surjanovic, Nikola},\n  title = {{Posterior Zoo}: A visual catalogue of challenging distributions},\n  year = {2026},\n  howpublished = {Website and software},\n  url = {https://nikola-sur.github.io/posterior-zoo/}\n}';
 function tex(s){return String(s||'').replace(/\\/g,'\\textbackslash{}').replace(/[%&#_$]/g,c=>'\\'+c).replace(/[{}]/g,c=>'\\'+c)}
 function sourceBibtex(r){
  // Structured source metadata keeps each author intact (including "Family, Given").
  const author=(r.citation_authors||[]).join(' and ');
  return '@misc{'+r.id.replace(/-/g,'')+',\n'+(author?'  author = {'+tex(author)+'},\n':'')+'  title = {{'+tex(r.paper)+'}},\n'+(r.year?'  year = {'+r.year+'},\n':'')+(r.doi?'  doi = {'+r.doi+'},\n':'')+'  url = {'+(r.doi?'https://doi.org/'+r.doi:r.sources[0].url)+'}\n}';
 }
 const api={text,bibtex,sourceBibtex};if(typeof module!=='undefined')module.exports=api;else root.ZooCitations=api;
})(typeof window!=='undefined'?window:globalThis);
