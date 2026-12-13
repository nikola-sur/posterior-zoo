const assert=require('node:assert/strict');
const {categories,issueURL}=require('../dist/reporting.js');
for(const category of categories){
 const u=new URL(issueURL({id:'neal-funnel-ten',title:'Neal’s funnel'},category,'A < B & C = D?\nSecond line','https://example.org/?a=1&b=2'));
 assert.equal(u.origin,'https://github.com');
 assert.equal(u.pathname,'/nikola-sur/posterior-zoo/issues/new');
 assert.equal(u.searchParams.get('template'),'model-error.md');
 assert.ok(u.searchParams.get('body').includes('A < B & C = D?\nSecond line'));
 assert.ok(u.searchParams.get('body').includes('https://nikola-sur.github.io/posterior-zoo/#/model/neal-funnel-ten'));
 assert.ok(u.searchParams.get('title').startsWith('['+category+']'));
}
assert.throws(()=>issueURL({id:'x',title:'x'},'unknown'));
console.log('All seven report categories and encoded model drafts pass');
