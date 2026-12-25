// Comprueba ciclos y vidas por eliminación sobre máscaras de bits, sin TDA.xor.
// Se contrasta H_0 ordinaria y H_1 de complejos con y sin triángulos.
"use strict";
const assert = require("node:assert/strict");
const T = require("../docs/assets/js/topologia.js");
let seed = 42701;
function u() {
  seed = (1664525 * seed + 1013904223) >>> 0;
  return seed/2**32;
}
const mask = a => a.reduce((v,i) => v ^ (1n << BigInt(i)),0n);
let intervals = 0;
function verify({ordered, bars}) {
  const ids = new Map(ordered.map((s,i)=>[s.v.join(),i]));
  const bd = ordered.map(({v})=>v.length===1?0n:
    mask(v.map((x,i)=>ids.get(v.filter((_,j)=>i!==j).join()))));
  function isBoundary(k,cut,after,chain) {
    const pivots = new Map();
    const reduce = z => {
      while (z) {
        const i = z & -z;
        if(!pivots.has(i)) break;
        z ^= pivots.get(i);
      }
      return z;
    };
    ordered.forEach(({dim,t},i)=>{
      if(dim!==k+1 || (after?t>cut:t>=cut))return;
      const col = reduce(bd[i]);
      if(col)pivots.set(col & -col,col);
    });
    return reduce(chain)===0n;
  }
  for(const {b,d,dim,rep} of bars) {
    intervals++;
    assert.ok(rep.length);
    assert.ok(rep.every(i=>ordered[i].t<=b && ordered[i].dim===dim));
    assert.equal(rep.reduce((z,i)=>z^bd[i],0n),0n);
    assert.ok(!isBoundary(dim,d,false,mask(rep)));
    if(Number.isFinite(d))assert.ok(isBoundary(dim,d,true,mask(rep)));
  }
}
for(let n=3;n<=13;n++)for(let trial=0;trial<6;trial++){
  const points=Array.from({length:n},()=>[u(),u()].map(x=>trial%2?Math.round(4*x):x));
  for(const triangles of [true,false])verify(T.rips(points,{triangles}));
}
console.log(intervals,"representantes contrastados antes y después de la muerte.");
