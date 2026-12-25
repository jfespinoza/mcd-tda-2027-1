/* Tres discos de radios positivos en el plano. Certificado por una combinación
 * convexa de centros activos. El cálculo numérico no sustituye la demostración. */
(function(root){
  "use strict";
  const norm2=p=>p[0]*p[0]+p[1]*p[1],dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
  const delta=(p,q)=>[p[0]-q[0],p[1]-q[1]],mix=(p,q,t)=>[p[0]+t*q[0],p[1]+t*q[1]];
  const det=(p,q)=>p[0]*q[1]-p[1]*q[0];
  function solve(C,r) {
    if (C.length!==3||r.length!==3||r.some(x=>!(x>0)||!Number.isFinite(x)))throw new Error("Tres radios estrictamente positivos.");
    const edge=[[0,1],[0,2],[1,2]].map(([i,j])=>Math.sqrt(norm2(delta(C[i],C[j])))/(r[i]+r[j]));
    const nu=Math.max(...edge);
    let best;
    function candidate(weights) {
      if(weights.some(w=>w < -1e-8||!Number.isFinite(w))) return;
      const pos=weights.map(w=>Math.max(0,w)),sum=pos[0]+pos[1]+pos[2];
      const a=pos.map(w=>w/sum),p=[0,1].map(k=>C.reduce((v,x,i)=>v+x[k]*a[i],0));
      const raw=C.map(c=>norm2(delta(c,p))),at=raw.map((v,i)=>Math.sqrt(v)/r[i]);
      const lower=Math.sqrt(a.reduce((v,x,i)=>v+x*raw[i],0)/a.reduce((v,x,i)=>v+x*r[i]*r[i],0));
      const mu=Math.max(...at);
      if(!best || mu-lower<best.gap) best={nu,mu,lower,p,a,at,edge,gap:mu-lower};
    }
    // En un óptimo fijado por un par, las dos fronteras son tangentes.
    for (const [i,j] of [[0,1],[0,2],[1,2]]) {
      const a=[0,0,0];a[i]=r[j]/(r[i]+r[j]);a[j]=1-a[i];candidate(a);
    }
    // Si hay tres sitios activos, restar las ecuaciones cuadráticas deja p=u+zv,
    // relativo a C[0], con z=mu². Se conserva la raíz con pesos no negativos.
    const b=delta(C[1],C[0]),c=delta(C[2],C[0]),D=det(b,c);
    if(Math.abs(D)>1e-12){
      const inv=(x,y)=>[(c[1]*x-b[1]*y)/(2*D),(b[0]*y-c[0]*x)/(2*D)];
      const u=inv(norm2(b),norm2(c)),v=inv(r[0]**2-r[1]**2,r[0]**2-r[2]**2);
      const A=norm2(v),B=2*dot(u,v)-r[0]**2,F=norm2(u);
      const disc=B*B-4*A*F;
      if(disc>=-1e-12){
        const q=-.5*(B+(B>=0?1:-1)*Math.sqrt(Math.max(0,disc)));
        const roots=A===0?[-F/B]:[q/A,F/q];
        for(const z of roots)if(z>=0&&Number.isFinite(z)){
          const p=mix(u,v,z),j=det(p,c)/D,k=det(b,p)/D;
          candidate([1-j-k,j,k]);
        }
      }
    }
    if(!best||Math.abs(best.gap)>1e-7) throw new Error("No se obtuvo un certificado numérico fiable.");
    return best;
  }
  if(typeof module!=="undefined" && module.exports){module.exports=solve;return;}
  root.resolverDiscos=solve;
  const {$,num,put,txt,fmt,blue,red,green,ink,pale,circle,line,face,text,range,btn,plot,frame,metrics,note,hook,run}=L;
  run(()=>{
    frame(
      range("cx","Posición horizontal de C",-1.8,1.8,.01,0)+range("cy","Altura de C",0,2.6,.000001,1.732051)+
      range("rb","Radio de B",.5,2,.05,1)+range("rc","Radio de C",.5,2,.05,1)+
      range("rel","Factor λ / ν",.6,1.3,.001,1)+
      `<div class="cluster">${btn("pairs","Pares · ν")}${btn("all","Común · μ")}</div>
       <div class="cluster">${btn("equal","Equilátero")}${btn("diff","Radios distintos")}${btn("flat","Colineal")}${btn("third","C en (0.6, 0.8)")}</div>
       <p class="small">A y B distan 2. El radio de A vale 1. El factor λ multiplica los tres radios. El símbolo × señala el centro óptimo. La vista ajusta la escala al cambiar la geometría.</p>`,
      plot("disks","Discos cerrados a escala λ",420,360)+plot("factors","Factor requerido en el punto óptimo",370,320),
      `<details><summary>Verificar el certificado</summary><p class="small" id="proof"></p><div id="weights" class="tablebox"></div></details>`);
    const cols=[blue,green,red];
    let snap=true,mode="pairs";
    const draw=()=>{
      const h=snap?Math.sqrt(3):num("cy");
      if(snap)$("cyVal").value="√3";
      const C=[[-1,0],[1,0],[num("cx"),h]],r=[1,num("rb"),num("rc")];
      const {nu,mu,lower,p,a,at,edge}=solve(C,r);
      const ratio=mode==="all"?mu/nu:mode==="pairs"?1:num("rel");
      const lambda=nu*ratio;
      if(mode)$("rel").value=ratio;
      $("relVal").value=fmt(ratio,6);
      const bound=[0,1].map(k=>[Math.min(...C.map((q,i)=>q[k]-1.3*nu*r[i])),Math.max(...C.map((q,i)=>q[k]+1.3*nu*r[i]))]);
      const sc=Math.min(390/(bound[0][1]-bound[0][0]),330/(bound[1][1]-bound[1][0]));
      const map=q=>[210+(q[0]-(bound[0][0]+bound[0][1])/2)*sc,180-(q[1]-(bound[1][0]+bound[1][1])/2)*sc];
      const pts=C.map(map),[x,y]=map(p);
      let picture=face(pts,ink,.045);
      [[0,1],[0,2],[1,2]].forEach(([i,j],k)=>{
        picture+=line(...pts[i],...pts[j],edge[k]<=lambda+1e-10?ink:"#94a1bc",1.5,edge[k]<=lambda+1e-10?"":'stroke-dasharray="3 5"');
      });
      pts.forEach(([X,Y],i)=>{picture+=circle(X,Y,r[i]*lambda*sc,cols[i],`fill-opacity=".11" stroke="${cols[i]}" stroke-width="2"`);});
      pts.forEach(([X,Y],i)=>{
        picture+=circle(X,Y,4.3,cols[i])+text(X+[-11,13,0][i],Y+[15,15,-10][i],"ABC"[i],ink,"middle",16);
      });
      picture+=line(x-6,y-6,x+6,y+6,ink,3)+line(x+6,y-6,x-6,y+6,ink,3);
      put("disks",picture);
      const X=t=>34+t/(nu*1.35)*294;
      let lines="";
      for(let i=0;i<3;i++){
        const y=70+i*68;
        lines+=text(14,y+5,"ABC"[i],ink,"middle",16)+line(34,y,328,y,pale,1.2)+
          line(34,y,X(at[i]),y,cols[i],8)+circle(X(at[i]),y,6,cols[i])+
          text(X(at[i]),y-13,fmt(at[i],4),cols[i],"middle",15);
      }
      lines+=line(X(lambda),30,X(lambda),238,ink,1.6,'stroke-dasharray="4 3"')+text(X(lambda),20,"λ",ink,"middle",16);
      lines+=line(34,244,328,244,pale,1.5)+text(34,264,"0")+text(X(nu),264,"ν",blue,"middle",16);
      lines+=text(184,302,lambda+1e-9>=mu?"La cruz está en los tres discos":"La cruz queda fuera de algún disco",ink,"middle",15);
      put("factors",lines);
      metrics([["Factor λ",fmt(lambda,5)],["Pares ν",fmt(nu,5)],["Común μ",fmt(mu,5)],["Razón μ / ν",fmt(mu/nu,6)]]);
      const count=edge.filter(v=>v<=lambda+1e-10).length;
      note(`${count} de 3 pares se intersectan. ${lambda+1e-9>=mu?"Hay un punto común.":count===3?"Hay un ciclo sin rellenar en el nervio.":"Todavía no hay tres aristas."} ${mu>nu+1e-9?"En Čech, H₁ vive en ["+fmt(nu,6)+", "+fmt(mu,6)+").":"La cara entra con la última arista."}`);
      txt("proof",`El punto óptimo es (${fmt(p[0],7)}, ${fmt(p[1],7)}). Las cotas calculadas son ${fmt(lower,9)} ≤ μ ≤ ${fmt(mu,9)}. La aritmética es de punto flotante y se redondea al mostrarla.`);
      put("weights",`<table><thead><tr><th>Disco</th><th>Radio base</th><th>Peso α</th><th>Distancia / radio</th></tr></thead><tbody>${a.map((v,i)=>`<tr><td>${"ABC"[i]}</td><td>${r[i]}</td><td>${fmt(v,7)}</td><td>${fmt(at[i],7)}</td></tr>`).join("")}</tbody></table>`);
    };
    $("cy").oninput=()=>{snap=false;};
    $("rel").oninput=()=>{mode="";};
    const update=hook(draw);
    $("pairs").onclick=()=>{mode="pairs";update();};
    $("all").onclick=()=>{mode="all";update();};
    function set(x,y,b,c){
      snap=y==="exact";mode="pairs";$("cx").value=x;$("cy").value=snap?Math.sqrt(3):y;$("rb").value=b;$("rc").value=c;update();
    }
    $("equal").onclick=()=>set(0,"exact",1,1);
    $("diff").onclick=()=>set(.2,1.85,1.2,.9);
    $("flat").onclick=()=>set(0,0,1,1);
    $("third").onclick=()=>set(.6,.8,1,1);
  });
})(globalThis);
