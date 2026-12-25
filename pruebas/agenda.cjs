const assert = require("node:assert/strict");
const {plans,counts,complex,clock} = require("../docs/assets/js/agenda.js");
const types=["","A","B","C","AB","AC","BC","ABC"];
const allowed=[];
for(let i=0;i<8;i++)for(let j=i;j<8;j++)for(let k=j;k<8;k++)for(let l=k;l<8;l++){
  const a=[types[i],types[j],types[k],types[l]];
  const c=counts(a);
  if(c.A===2&&c.B===2&&c.C===2&&c.AB===1&&c.AC===1&&c.BC===1)allowed.push(a);
}
assert.deepEqual(allowed.map(a=>[...a].sort()), [[...plans.P].sort(),[...plans.Q].sort()]);
for(const [id,p] of Object.entries(plans)){
  assert.equal(complex(p,1).length,id==="P"?6:7);
  assert.equal(complex(p,1,true).length,7);
  assert.deepEqual(complex(p,2),["A","B","C"]);
  assert.deepEqual(complex(p,3),[]);
}
for(let i=0;i<360;i++){
  const c=clock(i+.9);
  assert.equal(c.index,Math.floor(i/90));
  assert.equal(c.left,90-i%90);
  assert.equal(c.total,360-i);
}
assert.deepEqual(clock(366),{index:3,total:0,left:0});
console.log("330 multiconjuntos, dos agendas, coincidencias, cliques y reloj.");
