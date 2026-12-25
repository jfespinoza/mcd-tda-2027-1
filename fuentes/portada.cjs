// Precálculo del ejemplo de portada para que se pueda usar en teléfonos modestos.
const T=require("../docs/assets/js/topologia.js");
const fs=require("node:fs");
const points=Array.from({length:42},(_,i)=>{
  const a=2*Math.PI*i/42 + 0.037*Math.sin(i*132);
  const r=1+0.18*Math.sin(1.39*i)+.05*Math.sin(3.889*i)+.095*Math.cos(3*a+.32);
  return [1.26*r*Math.cos(a)+r*.36*Math.sin(a),.81*r*Math.sin(a)-.28*r*Math.cos(a)];
});
const result=T.rips(points);
const bars=result.bars.map(({dim,b,d})=>({dim,b,d:Number.isFinite(d)?d:1e10}));
const data={points,bars};
fs.writeFileSync(require("node:path").join(__dirname,"../docs/assets/js/muestra.js"),
  "/* Generado por fuentes/portada.cjs. El extremo 1e10 representa infinito en esta vista. */\nwindow.muestra="+JSON.stringify(data)+";\n");
