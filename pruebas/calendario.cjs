"use strict";
const plan=require("../docs/assets/js/calendario.js");
const assert=require("node:assert/strict");
let trials=0;
for(let a=0;a<=4;a++) for(let b=a+1;b<=4;b++){
  const base=plan(a,b), days=base.filter(x=>!x.holiday).map(x=>x.id);
  assert.equal(base.length,32);
  assert.deepEqual(base,plan(b,a));
  assert.equal(days.length,a===0?30:32);
  assert.ok(base.every(x=>(x.id<"2027-03-22"||x.id>"2027-03-26")&&x.id>="2027-01-11"&&x.id<="2027-05-07"));
  assert.equal(new Set(base.map(x=>x.id)).size,32);
  const missed=new Set();
  function verify(start){
    const p=plan(a,b,missed);
    let effective=0;
    for(const d of p){
      if(missed.has(d.id)||d.holiday)assert.equal(d.n,null);
      else assert.equal(d.n,++effective);
    }
    assert.ok(effective>=28);
    trials++;
    if(effective===28)return;
    for(let i=start;i<days.length;i++){missed.add(days[i]);verify(i+1);missed.delete(days[i]);}
  }
  verify(0);
}
assert.equal(plan(1,1).length,0);
assert.equal(plan(1,6).length,0);
assert.equal(plan(1,4,new Set(plan(1,4).slice(0,5).map(d=>d.id))).at(-1).n,27);
console.log(trials+" calendarios verificados.");
for(let k=26;k<=32;k++)for(const compact of [false,true]){
  const grupos=plan.grupos(k,compact);
  assert.equal(grupos.length,compact?Math.min(28,k):28);
  assert.deepEqual(grupos.flat(),Array.from({length:28},(_,i)=>i+1));
  assert.deepEqual(grupos.at(-1),[28]);
  assert.ok([3,10,14,20,24,25,26,27,28].every(n=>grupos.some(g=>g.length===1&&g[0]===n)));
}
console.log("Rutas abreviadas de 26 y 27 encuentros verificadas.");
