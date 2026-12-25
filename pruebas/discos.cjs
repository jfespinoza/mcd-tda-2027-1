"use strict";
const assert = require("node:assert/strict");
const solve = require("../docs/assets/js/discos.js");
let seed = 27414, tested = 0, worst = 0;
function u() {
  seed = (1664525 * seed + 1013904223) >>> 0;
  return seed/2**32;
}
const dist = (p,q)=>Math.hypot(p[0]-q[0],p[1]-q[1]);
const close = (x,y,tol=1e-8)=>assert.ok(Math.abs(x-y)<tol,[x,y]);
function verify(C,r,target=null) {
  const {a,p,nu,mu} = solve(C,r);
  assert.ok(a.every(x=>x>=0));
  close(a.reduce((x,y)=>x+y),1);
  if(target!==null)close(mu,target);
  const upper = Math.max(...C.map((q,i)=>dist(q,p)/r[i]));
  // La varianza ponderada también es la semisuma de distancias al cuadrado.
  const den = a.reduce((v,w,i)=>v+w*r[i]**2,0);
  let variance = 0;
  for(let i=0;i<3;i++)for(let j=0;j<i;j++)variance+=a[i]*a[j]*dist(C[i],C[j])**2;
  const lower = Math.sqrt(variance/den);
  close(upper,lower);close(upper,mu);
  assert.ok(nu<=mu+1e-10);
  // Un centro es siempre un candidato factible si se amplían los radios lo suficiente.
  const feasible = Math.min(...C.map(x=>Math.max(...C.map((z,i)=>dist(x,z)/r[i]))));
  assert.ok(mu<=feasible+1e-10);
  worst=Math.max(worst,upper-lower);
  tested++;
}
assert.throws(()=>solve([[-1,0],[1,0],[0,1]],[1,0,1]));
verify([[-1,0],[1,0],[0,Math.sqrt(3)]],[1,1,1],2/Math.sqrt(3));
verify([[1,0],[1,0],[1,0]],[1,2,3],0);
verify([[-1,0],[1,0],[0,0]],[1,1,0.6],1);
for(let i=0;i<6000;i++) {
  const h=i%3?2.6*u():0;
  const C=[[-1,0],[1,0],[3.6*u()-1.8,h]];
  const r=[1,.5+1.5*u(),.5+1.5*u()];
  verify(C,r);
  if(!(i%5))verify(C.toReversed(),r.toReversed(),solve(C,r).mu);
}
console.log(tested,"ternas de discos. Mayor brecha numérica",worst);
