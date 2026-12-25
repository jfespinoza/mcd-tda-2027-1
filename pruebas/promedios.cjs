/* Contraste independiente con el mínimo de dos funciones triangulares. */
const assert = require("node:assert/strict");
const {group,mean,knots,stats} = require("../docs/assets/js/promedios.js");
const check=(x,y)=>assert(Math.abs(x-y)<1e-10, x+" != "+y);
const triangle=(x,c)=>Math.max(0,1-Math.abs(x-c));
let cases=0;
for(let k=0;k<=40;k++) for(let h=0;h<=3;h++){
  const d=k/10,B=group(h,d),A=group(0,d),xs=knots(d);
  assert.deepEqual(stats(B),[6-h,h,6]);
  assert(xs.every((x,i)=>i===0 || x>xs[i-1]));
  for(let r=0;r<=120;r++){
    const x=r/20,a=triangle(x,1),b=triangle(x,1+d);
    const offset=h/6*Math.min(a,b);
    check(mean(B,x,1), (a+b)/2-offset);
    check(mean(B,x,2), offset);
    check(mean(B,x,3), 0);
  }
  for(let level=1;level<=2;level++){
    const deltas=xs.map(x=>Math.abs(mean(B,x,level)-mean(A,x,level)));
    check(Math.max(...deltas),h/6*Math.max(0,1-d/2));
  }
  if(d===4){
    const f=x=>Math.max(0,...x.map(i=>triangle(1,i.b+1)));
    const g=x=>Math.max(0,...x.map(i=>triangle(5,i.b+1)));
    check(B.reduce((n,x)=>n+f(x)*g(x),0)/6,h/6);
    check(mean(B,1,1)*mean(B,5,1),1/4);
  }
  cases++;
}
for(const pair of [[-1,4],[4,1],[0,Infinity],[0,-1],[NaN,4],[.5,0],[0,4.1]])assert.throws(()=>group(...pair));
console.log(cases+" casos de panoramas medios, cotas exactas y coexistencia.");
