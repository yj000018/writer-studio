'use strict';
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'../writer/index.html'),'utf8');
const js=html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
class Element{constructor(){this.textContent='';}set innerHTML(_){throw Error('unsafe HTML sink');}}
const hostile='<img src=x onerror=alert(1)><script>alert(2)</script>';
async function run(status=200){
 const nodes={meta:new Element(),art:new Element()};
 const document={getElementById:id=>nodes[id]};
 const fetch=async url=>({ok:status===200,json:async()=>({stage:'timeout',theme:hostile,chapter_count:0,words:0}),text:async()=>hostile});
 const context=vm.createContext({document,fetch});vm.runInContext(js,context,{timeout:1000});
 for(let i=0;i<8;i++)await new Promise(setImmediate);
 return nodes;
}
test('manuscript and metadata are rendered as inert text, including zero counts',async()=>{const n=await run();assert.equal(n.art.textContent,hostile);assert.match(n.meta.textContent,/<img/);assert.match(n.meta.textContent,/0 chapitre\(s\).*0 mots/);assert.doesNotMatch(js,/innerHTML|marked\.parse/);});
test('HTTP errors produce unavailable notices, not rendered error bodies',async()=>{const n=await run(500);assert.equal(n.art.textContent,'Manuscrit indisponible pour le moment.');assert.equal(n.meta.textContent,'État Writer indisponible.');});
