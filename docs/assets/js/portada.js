(function () {
  "use strict";
  const {points,bars}=window.muestra;
  const $=id=>document.getElementById(id);
  const svg=$("filtracion"),range=$("escala"),play=$("play"),reset=$("reset");
  const playIcon=play.innerHTML;
  const pos=points.map(([x,y])=>[301+157*x,196+157*y].map(t=>+t.toFixed(2)));
  const faces=[],links=[];
  const D=points.map(p=>points.map(q=>TDA.dist(p,q)));
  for (let i=0; i<points.length; i++) for (let j=0; j<i; j++) {
    const d=D[i][j];
    if (d>+range.max) continue;
    links.push({d,p:'M'+pos[i]+'L'+pos[j]});
    for(let k=0;k<j;k++){
      const mx=Math.max(d,D[i][k],D[j][k]);
      if(mx<=+range.max) faces.push({d:mx,p:'M'+pos[i]+'L'+pos[j]+'L'+pos[k]+'Z',set:(i*3+j*7+k)%5});
    }
  }
  const ticks=Array.from({length:4},(_,i)=>{
    const x=i%2?578:22,y=i>1?365:28;
    return '<path d="M'+(x-5)+' '+y+'h10M'+x+' '+(y-5)+'v10"/>';
  }).join("");
  const dots=pos.map(([x,y])=>'<circle cx="'+x+'" cy="'+y+'" r="5.1"/>').join("");
  const color=["#2354de","#487ff2","#86acff","#244de2","#3763e5"];
  const bg='<defs><pattern id="regla" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r=".8" fill="#b1bccb"/></pattern></defs>'+
    '<rect width="600" height="395" fill="url(#regla)" opacity=".55"/><g stroke="#798ca9" stroke-width="1.3">'+ticks+'</g>';
  let frame, last;
  const label=(n,s,p)=>n+" "+(n===1?s:p);
  function draw(){
    const t=+range.value;
    const F=faces.filter(f=>f.d<=t),E=links.filter(e=>e.d<=t);
    const b0=TDA.betti(bars,t,0),b1=TDA.betti(bars,t,1);
    const density=Math.max(1,F.length/200);
    const fill=F.map(f=>'<path d="'+f.p+'" fill="'+color[f.set]+'"/>').join('');
    const path=E.map(e=>e.p).join("");
    const markup=bg+'<g fill-opacity="'+(0.23/density)+'">'+fill+'</g>'+
      '<path stroke="#2049d1" stroke-width="1.3" fill="none" stroke-opacity="'+Math.max(.22,.78/Math.sqrt(density))+'" d="'+path+'"/>'+
      '<g fill="#1435af" stroke="#fcfbf7" stroke-width="1.8">'+dots+'</g>';
    svg.innerHTML=markup;
    $("eps").value=t.toFixed(3).replace(/0$/,"");
    const stats=$("conteo").children;
    stats[0].textContent="β₀ = "+b0;
    stats[1].textContent="β₁ = "+b1;
    stats[2].textContent=label(E.length,"arista","aristas")+" · "+label(F.length,"triángulo","triángulos");
    range.style.setProperty("--progress",t/+range.max*100+"%");
    range.setAttribute("aria-valuetext","Escala "+t+", "+label(b0,"componente","componentes")+", "+label(b1,"ciclo independiente","ciclos independientes"));
  }
  function pause(){
    if(frame) cancelAnimationFrame(frame);
    frame=null;
    play.innerHTML=playIcon;
    play.setAttribute("aria-label","Reproducir filtración");
    play.title="Reproducir filtración";
  }
  function tick(now){
    if(now-last>89) {
      last=now;
      range.value=+range.value+(+range.value<.55?.01:.02);
      draw();
      if (+range.value>=+range.max) {pause();return;}
    }
    frame=requestAnimationFrame(tick);
  }
  play.addEventListener("click",()=>{
    if(frame) {pause();return;}
    if(+range.value>=+range.max || +range.value===.61) {range.value=0;draw();}
    play.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path stroke="currentColor" stroke-width="5" d="M8 5v14M16 5v14"/></svg>';
    play.setAttribute("aria-label","Pausar filtración");
    play.title="Pausar filtración";
    last=performance.now();frame=requestAnimationFrame(tick);
  });
  range.addEventListener("input",()=>{pause();draw();});
  reset.addEventListener("click",()=>{pause();range.value=.61;draw();});
  document.addEventListener("visibilitychange",()=>{if(document.hidden)pause();});
  draw();
})();
