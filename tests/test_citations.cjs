const assert=require('node:assert/strict');
const fs=require('node:fs');
const c=require('../dist/citations.js');
assert.match(c.text,/Surjanovic, N\. \(2026\)/);
assert.match(c.bibtex,/author = \{Surjanovic, Nikola\}/);
const rows=JSON.parse(fs.readFileSync('dist/catalog.json','utf8'));
for(const r of rows){const bib=c.sourceBibtex(r);assert.ok(bib.includes('title = {{'));if(r.doi)assert.ok(bib.includes(r.doi));assert.ok(!bib.includes('undefined'));}
assert.match(c.sourceBibtex({id:'test',paper:'A & B',year:2026,doi:'10.1/test',citation_authors:['One, Alice','Two, Bob','others']}),/One, Alice and Two, Bob and others/);
assert.ok(fs.readFileSync('CITATION.cff','utf8').includes('given-names: Nikola'));
console.log('Catalogue citation and 160 source BibTeX entries checked');
