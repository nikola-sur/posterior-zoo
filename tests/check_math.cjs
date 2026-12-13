// Render every public equation with the same pinned engine as the website.
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const katex=require(path.join(root,'dist/vendor/katex/katex.min.js'));
const specs=JSON.parse(fs.readFileSync(path.join(root,'dist/model-specifications.json')));
const vm=require('node:vm');
const frontend=fs.readFileSync(path.join(root,'dist/app.js'),'utf8');
const context={};vm.createContext(context);
vm.runInContext(frontend.slice(frontend.indexOf('const esc='),frontend.indexOf('const paths='))+frontend.slice(frontend.indexOf('function mathText('),frontend.indexOf('let reportModel=')),context);
const probe=context.mathText(String.raw`Variance \(\sigma^2\) and <script> stay safe.`);
if(!probe.includes('data-inline="true"')||!probe.includes('&lt;script&gt;'))throw Error('Inline delimiter parsing or HTML escaping failed');
const rows=JSON.parse(fs.readFileSync(path.join(root,'dist/catalog.json')));
if(Object.keys(specs).length!==rows.length)throw Error('Specification coverage mismatch');
let count=0,inlineCount=0;
for(const row of rows){
 const s=specs[row.id];
 if(!s||s.introduction.length<100||!s.notation||!s.data)throw Error('Incomplete explanation: '+row.id);
 for(const text of [s.notation,s.data,s.scope,s.implementation||'',s.introduction,s.figure_guide,s.instance]){
  for(const match of text.matchAll(/\\\(([\s\S]*?)\\\)/g)){katex.renderToString(match[1],{displayMode:false,throwOnError:true,trust:false,strict:'error'});inlineCount++}
 }
 for(const tex of [s.parameters,...s.model,...s.prior,...s.target]){
  try{katex.renderToString(tex,{displayMode:true,throwOnError:true,trust:false,strict:'error',output:'htmlAndMathml'});count++}
  catch(e){throw Error(row.id+': '+e.message)}
 }
}
console.log(`${rows.length} explanations; ${count} display equations and ${inlineCount} inline expressions rendered successfully`);
