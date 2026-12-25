/* Dos restricciones de una bifiltración por diámetro y distancia al vecino k.
 * La distancia se calcula una sola vez sobre la nube completa. */
(function(root) {
  "use strict";
  const T=typeof module!=="undefined"?require("./topologia.js"):root.TDA;
  const round=x=>Math.round(x*1e10)/1e10;
  function sample(kind){
    const circle=(n,r)=>Array.from({length:n},(_,i)=>[r*Math.cos(2*i*Math.PI/n),r*Math.sin(2*i*Math.PI/n)]);
    return [...circle(8,1),...(kind==="single"?[[0,0]]:kind==="burst"?circle(3,.04):[])];
  }
  function calculate(kind,k,q,mode) {
    const P=sample(kind),n=P.length;
    if(!(Number.isInteger(k)&&k>=1&&k<n&&Number.isFinite(q)&&q>=0))throw new Error("Revisa k y el umbral");
    const D=P.map(a=>P.map(b=>round(T.dist(a,b))));
    const score=D.map((row,i)=>row.filter((_,j)=>i!==j).sort((a,b)=>a-b)[k-1]);
    const ids=P.map((_,i)=>i).filter(i=>mode!=="cut"||score[i]<=q);
    const births=score.map(d=>mode==="degree"?d:0);
    const edges=(i,j)=>Math.max(births[i],births[j],D[i][j]);
    const faces=ids.map(i=>[[i],births[i]]);
    for(const i of ids)for(const j of ids)if(i<j) {
      const t=edges(i,j);
      faces.push([[i,j],t]);
      for(const h of ids)if(j<h)faces.push([[i,j,h],Math.max(t,edges(j,h),edges(i,h))]);
    }
    const K=T.reduceComplex(faces);
    return {P,D,score,ids,ordered:K.ordered,bars:K.bars.filter(b=>b.dim===1)};
  }
  const api={sample,calculate};
  if(typeof module!=="undefined"){module.exports=api;return;}
  root.Densidad=api;
  const {$,put,num,txt,fmt,blue,red,green,ink,pale,circle,line,face,text,select,btn,range,plot,frame,metrics,note,hook,download,run}=L;
  const labels=["Sin filtro","Corte fijo","Por grado"],modes=["all","cut","degree"];
  const bar=b=>"["+fmt(b.b,4)+", "+fmt(b.d,4)+")";
  const scene=[["single","Un registro central"],["burst","Tres en el centro"],["empty","Sin centro"]];
  run(()=>{
    frame(
      select("scene","Muestra",scene)+select("method","Construcción",modes.map((v,i)=>[v,labels[i]]))+
      range("diam","Diámetro s",0,2,.01,1.15)+range("kn","Vecino k",1,5,1,2)+range("tau","Corte fijo t",0,2,.01,.85)+
      '<div class="cluster">'+btn("bridge","Caso inicial")+btn("more","Probar tres")+'</div>'+
      '<p class="small">El corte fijo admite puntos cuya distancia al vecino k es a lo sumo t. Por grado se usa t = s. Calcula las distancias en la muestra original.</p>'+
      btn("csv","Descargar intervalos"),
      plot("net","Complejo a la escala elegida",360,325)+plot("rows","Barras de grado uno",360,325),
      '<div class="tablebox"><table id="compare"><caption>La misma muestra, tres decisiones</caption><thead><tr><th>Regla</th><th>Vértices</th><th>β₁</th><th>Intervalos de H₁</th></tr></thead><tbody id="details"></tbody></table></div>'+
      '<details><summary>¿Qué región de la bifiltración estoy viendo?</summary>'+plot("map2","Número de ciclos independientes por corte y diámetro",620,315)+'<p id="description" class="small"></p><p id="scores" class="small"></p></details>'
    );
    let saved=[];
    const draw=()=>{
      const kind=$("scene").value,k=num("kn"),t=num("tau"),s=num("diam"),mode=$("method").value,j=modes.indexOf(mode);
      const calc=(mode,q=t)=>calculate(kind,k,q,mode);
      const models=modes.map(m=>calc(m)),M=models[j],P=M.P,coords=P.map(([x,y])=>[180+127*x,152-127*y]);
      const at=A=>A.ordered.filter(h=>h.t<=s),K=at(M),V=K.filter(h=>h.dim===0).map(h=>h.v[0]);
      const B=A=>T.betti(A.bars,s,1);
      let pic="";
      for(const a of [2,1]) for(const f of K.filter(f=>f.dim===a)) {
        const c=f.v.map(i=>coords[i]);
        if(a===2)pic+=face(c,blue,.055);
        else pic+=line(...c[0],...c[1],blue,1.75);
      }
      coords.forEach(([x,y],i)=>{
        if(V.includes(i))pic+=circle(x,y,i<8?5.5:4.2,i<8?blue:red,'stroke="white" stroke-width="1"');
        else pic+=line(x-4,y-4,x+4,y+4,ink,2)+line(x+4,y-4,x-4,y+4,ink,2);
      });
      pic+=text(180,313,"× fuera de la selección",ink,"middle",14);
      put("net",pic);
      $("net").setAttribute("aria-label",labels[j]+". "+V.length+" vértices activos. Puntos centrales activos "+V.filter(i=>i>=8).length+".");
      const X=x=>26+x*152;
      let diagram="";
      models.forEach((A,i)=>{
        const y=33+i*87,col=[blue,green,red][i];
        diagram+=text(25,y,(i===j?"› ":"")+labels[i],col,"start",16);
        diagram+=line(X(0),y+30,X(2),y+30,pale,1);
        if(!A.bars.length)diagram+=text(178,y+24,"Sin barras positivas",ink,"middle",13);
        A.bars.forEach((b,r)=>{
          const yb=y+30+12*r;
          diagram+=line(X(b.b),yb,X(b.d),yb,col,4)+circle(X(b.b),yb,4.5,col)+circle(X(b.d),yb,4.5,"white",'stroke="'+col+'" stroke-width="2"');
        });
      });
      for(const x of [0,.5,1,1.5,2])diagram+=text(X(x),287,fmt(x),ink,"middle",14);
      diagram+=text(180,312,"Diámetro",ink,"middle",13)+line(X(s),40,X(s),270,ink,1.5,'stroke-dasharray="4 4"');
      put("rows",diagram);
      const descriptions=models.map((A,i)=>[labels[i],at(A).filter(x=>!x.dim).length,B(A),A.bars.map(bar).join(" · ")||"Ninguno"]);
      $("rows").setAttribute("aria-label",descriptions.map(row=>row[0]+". "+row[3]).join(". "));
      put("details",descriptions.map(row=>'<tr><th scope="row">'+row[0]+'</th>'+row.slice(1).map(v=>'<td>'+v+'</td>').join("")+'</tr>').join(""));
      metrics([["Vértices",V.length],["Aristas",K.filter(h=>h.dim===1).length],["Triángulos",K.filter(h=>h.dim===2).length],["β₁",B(M)]]);
      const count=V.filter(i=>i>=8).length;
      note(labels[j]+" a s = "+fmt(s)+". "+(kind==="empty"?"La muestra no tiene puntos centrales.":kind==="single"?(count?"Se incluye el registro central.":"Se excluye el registro central."):"Se incluyen "+count+" de los tres registros centrales.")+
        (mode==="degree"?" Se recalcula el grado a cada escala.":mode==="cut"?" Al mover s se conserva la selección.":" Todos los registros entran a escala cero.")+
        (B(M)!==B(models[0])?" El filtro cambia β₁. ¿Qué dato justificaría esa selección?":" ¿Coinciden también los extremos de las barras?"));
      const U=x=>58+258*x,W=v=>258-112*v,breaks=[...new Set([0,...M.score,2])].sort((a,b)=>a-b);
      let grid='<rect x="58" y="34" width="516" height="224" fill="#eef2fc"/>';
      for(let i=0;i<breaks.length-1;i++){
        const u=breaks[i],A=calc("cut",u);
        for(const b of A.bars)grid+='<rect x="'+U(b.b)+'" y="'+W(breaks[i+1])+'" width="'+(U(b.d)-U(b.b))+'" height="'+(W(u)-W(breaks[i+1]))+'" fill="'+blue+'" opacity=".72"/>';
      }
      for(const l of [0,.5,1,1.5,2])grid+=text(U(l),282,fmt(l),ink,"middle",17)+text(44,W(l)+5,fmt(l),ink,"end",17);
      grid+=text(58,21,"Corte t",ink,"start",16)+text(572,305,"Diámetro s",ink,"end",16);
      grid+=line(U(0),W(0),U(2),W(2),red,3,'stroke-dasharray="7 4"')+line(U(0),W(t),U(2),W(t),ink,2.8);
      grid+=circle(U(s),W(mode==="degree"?s:mode==="cut"?t:2),6,ink,'stroke="white" stroke-width="2"');
      put("map2",grid);
      txt("description","En azul hay al menos una clase en grado uno. Las zonas se calculan entre valores críticos de t. La horizontal es el corte fijo, la diagonal discontinua corresponde a la regla por grado. Sin filtro se recorre el borde superior. El punto marca la consulta actual. La tabla distingue los extremos.");
      txt("scores","Distancias al vecino "+k+" en la nube completa, primero los ocho vértices del octágono. "+M.score.map(x=>fmt(x,4)).join(" · ")+".");
      saved=[["muestra","k","corte_fijo","diametro","regla","beta1","nacimiento","muerte"]];
      models.forEach((A,i)=>(A.bars.length?A.bars:[null]).forEach(b=>saved.push([kind,k,t,s,modes[i],B(A),b?b.b:"",b?b.d:""])));
    };
    const update=hook(draw);
    function preset(kind) {
      $("scene").value=kind;$("method").value="cut";$("kn").value=2;$("tau").value=.85;$("diam").value=1.15;update();
    }
    $("bridge").onclick=()=>preset("single");
    $("more").onclick=()=>preset("burst");
    $("csv").onclick=()=>download("cortes.csv",saved.map(row=>row.join(",")).join("\r\n")+"\r\n","text/csv");
    preset("single");
  });
})(globalThis);
