/* Node 18+ · independent enumeration on a small in-memory DOM */
'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'Which-Note-Fits.html'),'utf8');
assert.doesNotMatch(html,/<audio|<video|AudioContext|https?:|\bsrc=/i);
class Element{
 constructor(){this.attributes={};this.children=[];this.textContent='';this.events={};}
 setAttribute(k,v){this.attributes[k]=v;}
 addEventListener(k,f){this.events[k]=f;}
 append(...nodes){this.children.push(...nodes);}
 click(){this.events.click();}
}
const elements={};
for(const r of html.matchAll(/ id="([^"]+)"/g))elements[r[1]]=new Element();
const document={createElement:()=>new Element(),getElementById:k=>elements[k]};
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const sandbox={document};
vm.runInNewContext(script+'\nthis.ui={rows,presets,render,word:()=>state};',sandbox);
const {rows,presets,render,word}=sandbox.ui;
assert.equal(word(),'XXYY');
const A='XYZ',words=Array.from({length:81},(_,i)=>[27,9,3,1].map(k=>A[Math.floor(i/k)%3]).join(''));
const valid=words.filter(w=>Array.from(A).every(x=>w.includes(x)));
const omit=(s,i)=>s.slice(0,i)+s.slice(i+1);
const totals=[0,0,0];
let choices=0,completions=0;
for(const w of words){
 render(w);
 let good=0;
 for(let i=0;i<4;i++){
  const r=rows[i],other=omit(w,i), fits=valid.filter(v=>omit(v,i)===other).map(v=>v[i]).sort().join('');
  assert.equal(r.triple.textContent,other);
  assert.equal(r.none.hidden,!!fits);
  assert.equal(r.suggested.filter(b=>!b.hidden).map(b=>b.textContent).join(''),fits);
  assert.equal(r.choices.filter(b=>b.attributes['aria-pressed']==='true').map(b=>b.textContent).join(''),w[i]);
  if(fits)good++;
  for(const b of r.choices){
   b.click();choices++;
   assert.equal(word(),w.slice(0,i)+b.textContent+w.slice(i+1));
   render(w);
  }
  for(const b of r.suggested.filter(b=>!b.hidden)){
   b.click();completions++;
   assert.ok(valid.includes(word()));
   assert.equal(omit(word(),i),other);
   render(w);
  }
 }
 assert.equal(elements.count.textContent,good+' of 4 pass');
 assert.equal(elements.result.textContent,w+' · '+(valid.includes(w)?'Fits':'Fails'));
 assert.ok(elements.why.textContent.length>30&&!elements.why.textContent.includes('undefined'));
 totals[valid.includes(w)?0:good===4?1:2]++;
}
assert.deepEqual(totals,[36,18,27]);
for(const {b,code} of presets){b.click();assert.equal(word(),code);}
console.log('81 assignments, 36 valid, 18 extra trio passes, 27 failing at least one trio.');
console.log(choices+' note selections, '+completions+' legal completion clicks and '+presets.length+' presets passed.');
