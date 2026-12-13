/* Prepare a public issue draft. This module never submits a report. */
(function(root){
 const categories=['Model or equations','Statement or explanation','Figure or caption','Source or citation','Licensing or attribution','Website behavior','Other'];
 function issueURL(model,category,details='',source=''){
  if(!categories.includes(category))throw Error('Unknown report category');
  const url=new URL('https://github.com/nikola-sur/posterior-zoo/issues/new');
  url.searchParams.set('template','model-error.md');
  url.searchParams.set('title','['+category+'] '+model.title);
  url.searchParams.set('body',[
   '## Model',model.title+' (`'+model.id+'`)','https://nikola-sur.github.io/posterior-zoo/#/model/'+encodeURIComponent(model.id),
   '\n## Category',category,'\n## What appears incorrect?',details.trim()||'Please describe the claim or behavior and the proposed correction.',
   '\n## Supporting source',source.trim()||'Add a source, equation/page number, or reproduction steps if available.',
   '\n---','Submitted from the model page. This is a reader report, not an established finding.'
  ].join('\n'));
  return url.href;
 }
 const api={categories,issueURL};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.ZooReporting=api;
})(typeof window==='undefined'?{}:window);
