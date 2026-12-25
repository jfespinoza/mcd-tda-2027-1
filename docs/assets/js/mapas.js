/* Mapas inducidos por inclusiones en grados 0 y 1, con coeficientes en F₂.
 * Los tres laboratorios están acotados a nueve vértices. Los bits codifican
 * cadenas en el mismo universo para poder comparar subespacios sin etiquetas nuevas.
 */
(function(root) {
  "use strict";
  const T=typeof module!=="undefined"?require("./topologia.js"):root.TDA;
  const names="ABCDEFGHI",ids=Array.from(names);
  const cod=(i,j)=>names[Math.min(i,j)]+names[Math.max(i,j)];
  const pairs=ids.flatMap((a,i)=>ids.slice(i+1).map(b=>a+b));
  const bit=ij=>1n<<BigInt(pairs.indexOf(ij));
  const node=i=>1n<<BigInt(i);
  const unique=items=>[...new Set(items)];
  const plus=(A,B)=>unique([...A,...B]);
  function rank(rows) {
    const basis=new Map();
    for(let x of rows) {
      while(x) {
        const p=x&-x;
        if(!basis.has(p)){basis.set(p,x);break;}
        x^=basis.get(p);
      }
    }
    return basis.size;
  }
  function flag(V,E) {
    const F=[];
    for(const i of V)for(const j of V)if(i<j&&E.includes(cod(i,j)))
      for(const k of V)if(j<k&&E.includes(cod(i,k))&&E.includes(cod(j,k)))
        F.push(names[i]+names[j]+names[k]);
    return {V,E,F};
  }
  function join(X,Y,fill=false) {
    const V=plus(X.V,Y.V),E=plus(X.E,Y.E);
    return fill?flag(V,E):{V,E,F:plus(X.F,Y.F)};
  }
  function spaces(K,q) {
    const {V,E,F}=K;
    const B=[],Z=[];
    if(q===0) {
      V.forEach(i=>Z.push(node(i)));
      for(const [a,b] of E)B.push(node(names.indexOf(a))^node(names.indexOf(b)));
    }else{
      // Una dependencia entre columnas de la incidencia es un ciclo del grafo.
      const tree=new Map();
      for(const edge of E) {
        const [a,b]=edge;
        let x=node(names.indexOf(a))^node(names.indexOf(b)),z=bit(edge);
        while(x) {
          const p=x&-x;
          if(!tree.has(p)){tree.set(p,[x,z]);break;}
          const [v,w]=tree.get(p);
          x^=v;z^=w;
        }
        if(!x)Z.push(z);
      }
      for(const [a,b,c] of F)B.push(bit(a+b)^bit(b+c)^bit(a+c));
    }
    const r=rank(B);
    return {B,Z,r,dim:Z.length-r};
  }
  const image=(a,b)=>rank([...b.B,...a.Z])-b.r;
  function zigzag(X,Y,q,fill=false) {
    const U=join(X,Y,fill);
    const x=spaces(X,q),u=spaces(U,q),y=spaces(Y,q);
    const a=image(x,u),b=image(y,u);
    const span=rank([...u.B,...x.Z,...y.Z])-u.r;
    const c=a+b-span;
    const bars=[[0,0,x.dim-a],[1,1,u.dim-span],[2,2,y.dim-b],[0,1,a-c],[1,2,b-c],[0,2,c]];
    return {X,Y,U,dims:[x.dim,u.dim,y.dim],a,b,c,span,bars};
  }
  const presets=[
    ["AB BC CD AD EF FG","AB BC CD AD GH EH"],
    ["AB BC CD AD EF FG","EF FG GH EH AB BC"],
    ["AB BC","AC"],
    ["AB BC CD AD","AB BC CD AD AC"],
    ["AB BC CD AD AE BF CG DH","EF FG GH EH AF BG CH DE"],
  ];
  // Dos cuadrados de lado uno. Cada centro dista √(1/2) de sus esquinas.
  const thresholds=[0,Math.SQRT1_2,1,Math.SQRT2];
  function squares(swap) {
    return [[0,0],[1,0],[1,1],[0,1],[4,0],[5,0],[5,1],[4,1],[swap ? .5 : 4.5,.5]];
  }
  function grid(P,j,u) {
    const V=Array.from({length:u?9:4},(_,i)=>i),E=[];
    for(const i of V)for(const k of V)if(i<k&&T.dist(P[i],P[k])<=thresholds[j]+1e-10)E.push(cod(i,k));
    return flag(V,E);
  }
  function route(j) {
    const path=[];
    for(let k=0;k<=3;k++){
      path.push([k,Number(k>j)]);
      if(k===j)path.push([k,1]);
    }
    return path;
  }
  function restriction(P,j) {
    const path=route(j);
    const earliest=new Map();
    path.forEach(([k,u],t)=>{
      const K=grid(P,k,u);
      for(const s of [...K.V.map(i=>names[i]),...K.E,...K.F])
        if(!earliest.has(s))earliest.set(s,t);
    });
    const faces=[...earliest].map(([s,t])=>[[...s].map(x=>names.indexOf(x)),t]);
    return {path,bars:T.reduceComplex(faces).bars.filter(p=>p.dim===1)};
  }
  // Distancias en una red con dos tramos opcionales. No se incluyen pesos de población.
  const sites=[[0,0],[1,0],[2,0],[0,1],[1,1],[2,1]];
  function corridor(ad,be) {
    const E=["AB","BC","CF","EF","DE",...(ad?["AD"]:[]),...(be?["BE"]:[])];
    const D=sites.map((_,i)=>sites.map((_,j)=>i===j?0:E.includes(cod(i,j))?1:Infinity));
    const nxt=D.map(row=>row.map((_,j)=>j));
    for(let k=0;k<6;k++)for(let i=0;i<6;i++)for(let j=0;j<6;j++) {
      if(D[i][k]+D[k][j]<D[i][j]){
        D[i][j]=D[i][k]+D[k][j];nxt[i][j]=nxt[i][k];
      }
    }
    const path=(i,j)=>{
      const route=[i];
      while(i!==j){i=nxt[i][j];route.push(i);}
      return route;
    };
    const bars=T.rips(sites.map((_,i)=>i),{metric:(i,j)=>D[i][j]}).bars;
    return {E,D,path,bars};
  }
  const api={names,pairs,cod,rank,flag,join,spaces,image,zigzag,presets,thresholds,squares,grid,route,restriction,sites,corridor};
  if(typeof module!=="undefined"){module.exports=api;return;}
  root.Mapas=api;
})(globalThis);

(function(){
  "use strict";
  if(typeof module!=="undefined")return;
  const {$,tag,num,put,txt,fmt,blue,red,green,ink,pale,circle,line,poly,face,text,seq,
         range,check,select,btn,plot,frame,metrics,note,hook,download,run}=L;
  const {names,pairs,cod,flag,spaces,image,zigzag,presets,squares,grid,restriction,sites,corridor}=Mapas;
  function graph(K,P,highlight=[],labels=true,r=6) {
    let s="";
    const point=a=>P[names.indexOf(a)];
    for(const ab of K.F)s+=face([...ab].map(point),blue,.15);
    for(const [a,b] of K.E) {
      const hot=highlight.includes(a+b);
      s+=line(...point(a),...point(b),hot?red:blue,hot?4.8:2.6);
    }
    for(const i of K.V) {
      const [x,y]=P[i];
      s+=circle(x,y,r,blue,'stroke="white" stroke-width="1.8"');
      if(labels)s+=text(x,y<100?y-12:y+23,names[i],ink,"middle",15);
    }
    return s;
  }
  const rect=(x,y,w,h,color)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="${color}"/>`;
  const cardinal=bars=>bars.length?bars.map(({b,d})=>`[${fmt(b,3)}, ${fmt(d,3)})`).join(" y "):"ninguna barra";
  if(tag==="zigzag")run(()=>{
    const options=[[0,"Se conserva"],[1,"Se reemplaza"],[2,"Triángulo por partes"],[3,"Se rellena"],[4,"Anillo triangulado"]];
    const V=seq(8,i=>i),pairs8=pairs.filter(ab=>!ab.includes("I"));
    const flat=[[37,45],[133,45],[133,141],[37,141],[205,45],[301,45],[301,141],[205,141]];
    frame(select("scenario","Punto de partida",options)+
      select("degree","Grado de homología",[[1,"H₁ · ciclos"],[0,"H₀ · componentes"]])+
      check("complete","Completar las cliques después de unir")+
      check("conceal","Ocultar los mapas y las barras")+
      `<details><summary>Editar los dos grafos</summary>${select("edge","Arista",pairs8.map(ab=>[ab,ab]))}
        ${check("leftEdge","Presente en X")}${check("rightEdge","Presente en Y")}
        <p class="small">Cada modificación recalcula las caras y los mapas. Elegir otra escena restaura sus dos grafos.</p></details>`+
      `<p class="small">Las etiquetas identifican los mismos ocho vértices en los dos instantes. El sombreado marca triángulos rellenos.</p>`,
      plot("first","0 · Primer instante X",338,184)+plot("second","2 · Segundo instante Y",338,184)+
      plot("middle","1 · Complejo intermedio U",338,205)+
      plot("zigbars","Intervalos · posiciones 0, 1 y 2",360,205),
      '<details id="raw"><summary>Rangos y multiplicidades</summary><p id="ranktxt" class="small"></p><div class="tablebox" id="tab"></div></details>');
    let edges;
    function seed(){
      edges=presets[num("scenario")].map(s=>s.split(" "));
      $("edge").value="AB";read();
    }
    function read(){
      [$("leftEdge"),$("rightEdge")].forEach((x,i)=>x.checked=edges[i].includes($("edge").value));
    }
    function edit(){
      const edge=$("edge").value;
      [$("leftEdge"),$("rightEdge")].forEach((x,i)=>{
        edges[i]=edges[i].filter(e=>e!==edge);
        if(x.checked)edges[i].push(edge);
      });
    }
    function draw(){
      const fill=$("complete").checked,q=num("degree");
      const P=num("scenario")===4?[[92,27],[246,27],[246,155],[92,155],[132,59],[206,59],[206,123],[132,123]]:flat;
      const [X,Y]=edges.map(E=>flag(V,E)),z=zigzag(X,Y,q,fill);
      const {U,a,b,c,span,dims,bars}=z,hide=$("conceal").checked;
      const orange=$("edge").closest("details").open?[$("edge").value]:[];
      put("first",graph(X,P,orange));
      put("second",graph(Y,P,orange));
      put("middle",graph(U,P,orange)+text(169,195,fill?"Unión y cierre por cliques":"Unión de complejos",fill?red:ink,"middle",15));
      const x=i=>43+126*i;
      let part=[0,1,2].map(i=>text(x(i),21,["0 · X","1 · U","2 · Y"][i],ink,"middle",15)+line(x(i),32,x(i),197,pale,1.2)).join("");
      part+=text(104,24,"→",ink,"middle",23)+text(230,24,"←",ink,"middle",23);
      const active=bars.filter(([i,j,m])=>m);
      if(hide)part+=text(170,114,"¿Hay una clase común?",ink,"middle",18);
      else if(!active.length)part+=text(170,114,"Sin intervalos en este grado",ink,"middle",17);
      else active.forEach(([i,j,m],k)=>{
        const y=33+163*(k+.5)/active.length,color=i===0&&j===2?red:blue;
        part+=line(x(i),y,x(j),y,color,4)+circle(x(i),y,5.5,color)+circle(x(j),y,5.5,color)+text(337,y+5,"×"+m,ink,"middle",14);
      });
      put("zigbars",part);
      const stats=[["Dimensiones",dims.join(" · ")]];
      if(!hide)stats.push(["Rango desde X",a],["Rango desde Y",b],["En común",c]);
      metrics(stats);
      $("raw").hidden=hide;
      note((fill?"Se han completado las cliques en U. ":"")+(hide?"Predice la dimensión de la intersección de imágenes. ¿Basta la terna de dimensiones?":
        (c===0?"Las dos imágenes solo comparten el cero.":"La intersección de las imágenes tiene dimensión "+c+".")+" Cada fila del gráfico agrupa los intervalos con los mismos extremos. Los dos extremos cuentan."));
      txt("ranktxt",`En H${q?"₁":"₀"}(U), las imágenes generan juntas un espacio de dimensión ${span}. Su intersección tiene dimensión ${a} + ${b} − ${span} = ${c}. El complejo intermedio tiene ${U.E.length} aristas y ${U.F.length} triángulos.${orange.length?" La arista seleccionada se marca en naranja si existe.":""}`);
      put("tab",`<table><thead><tr><th>Posiciones</th><th>Multiplicidad</th></tr></thead><tbody>${bars.map(([i,j,m])=>`<tr><th>[${i}, ${j}]</th><td>${m}</td></tr>`).join("")}</tbody></table>`);
    }
    seed();
    $("scenario").oninput=seed;$("edge").oninput=read;
    $("edge").closest("details").ontoggle=draw;
    $("leftEdge").oninput=$("rightEdge").oninput=edit;
    hook(draw);
  });
  if(tag==="bifiltracion")run(()=>{
    const labels=["0","1/√2","1","√2"];
    frame(
      select("model","Centro que se admite",[[0,"Cuadrado derecho"],[1,"Cuadrado izquierdo"]])+
      select("rise","Subir a u = 1 en",[[2,"s = 1"],[0,"s = 0"],[1,"s = 1/√2"],[3,"s = √2"]])+
      range("step","Paso de la ruta",0,4,1,2)+
      `<div class="cluster">${btn("before","← Paso")}${btn("after","Paso →")}</div>`+
      check("showrank","Mostrar el rango vertical",true)+
      `<p class="small">Las cuatro esquinas izquierdas entran en u = 0. Las derechas y el centro elegido se admiten en u = 1. La escala s es un diámetro.</p>`,
      plot("lattice","Número de ciclos independientes · β₁(s, u)",400,270)+plot("complex","Complejo en el paso seleccionado",375,270)+
      `<div class="wide-plot">${plot("slice","Persistencia en grado uno a lo largo de la ruta",705,120)}</div>`);
    function draw(){
      const P=squares(num("model")),j=num("rise"),k=num("step"),show=$("showrank").checked;
      const {path,bars}=restriction(P,j),[s,u]=path[k];
      const coord=([i,a])=>[64+i*95,176-116*a];
      const vertical=i=>image(spaces(grid(P,i,0),1),spaces(grid(P,i,1),1));
      let pic=poly(path.map(coord),red,3);
      for(let i=0;i<4;i++){
        const [x]=coord([i,0]);
        pic+=text(x,230,labels[i],ink,"middle",16);
        if(show)pic+=text(x+8,122,"r="+vertical(i),green,"start",13);
        for(let a=0;a<2;a++){
          const [X,Y]=coord([i,a]),b=spaces(grid(P,i,a),1).dim;
          const chosen=s===i&&u===a;
          if(!i)pic+=text(13,Y+5,a,ink,"middle",16);
          pic+=rect(X-24,Y-21,48,42,chosen?blue:b?"#dce7ff":"#eff2f9")+text(X,Y+6,b,chosen?"white":ink,"middle",18);
        }
      }
      pic+=text(14,20,"u",ink,"middle",16)+text(206,260,"Escala s",ink,"middle",16);
      put("lattice",pic);
      const pos=P.map(([x,y])=>[30+x*63,158-y*63]);
      let view=pos.map(p=>circle(...p,4,"white",'stroke="#a0aec8" stroke-width="1.3"')).join("");
      view+=graph(grid(P,s,u),pos,[],false,6.3);
      view+=text(188,42,`s = ${labels[s]}     ·     u = ${u}`,ink,"middle",18);
      view+=text(188,215,"Los puntos huecos siguen fuera",ink,"middle",16);
      put("complex",view);
      const X=i=>50+i*151;
      let strip=seq(5,i=>line(X(i),15,X(i),83,pale,1)+text(X(i),106,"Paso "+i,i===k?blue:ink,"middle",16)).join("");
      strip+=line(X(k),10,X(k),84,green,2,'stroke-dasharray="4 4"');
      bars.forEach(({b,d},i)=>{
        const y=bars.length>1?28+36*i:46,c=i?red:blue;
        strip+=line(X(b),y,X(d),y,c,5)+circle(X(b),y,6,c)+circle(X(d),y,6,"white",`stroke="${c}" stroke-width="2"`);
      });
      put("slice",strip);
      const stats=[["Paso",k],["Escala",labels[s]],["Umbral u",u],["β₁",spaces(grid(P,s,u),1).dim]];
      if(show)stats.push(["Rango en s = 1",vertical(2)]);
      metrics(stats);
      note(`En la ruta elegida se obtiene ${cardinal(bars)}. Los extremos son números de paso. ${show?"El rango r mide cuántas clases independientes de la fila inferior sobreviven en la superior.":"Anticipa qué ciclo de la fila inferior conserva su clase al subir en s = 1."}`);
      $("before").disabled=k===0;$("after").disabled=k===4;
    }
    const update=hook(draw);
    $("before").onclick=()=>{$("step").stepDown();update();};
    $("after").onclick=()=>{$("step").stepUp();update();};
  });
  if(tag==="pasillos")run(()=>{
    const choices=[[0,"Solo el recorrido exterior"],[1,"Abre A–D"],[2,"Abre B–E"],[3,"Abren ambos"]];
    const queries=[["b0","Contar componentes"],["b1","Pedir las barras de H₁"],["ad","Medir de A a D"],["be","Medir de B a E"],["cf","Medir de C a F"]];
    const V=seq(6,i=>i),P=sites.map(([x,y])=>[62+x*129,76+131*y]);
    const candidate=code=>corridor(code&1,code&2);
    frame(
      select("doors","Conexión que observa una persona",choices)+
      btn("lock","Ocultar las puertas",true)+
      select("query","Una consulta al observador",queries)+btn("buy","Hacer la consulta")+
      btn("reveal","Mostrar la red")+
      select("pair","Ruta de interés",pairs.filter(e=>e[1]<="F").map(ab=>[ab,ab[0]+"–"+ab[1]]))+
      range("radius","Escala de Rips",0,5,.01,1)+
      `<p class="small">Los tramos AB, BC, CF, FE y ED miden una unidad. Las puertas A–D y B–E pueden agregar un tramo unitario cada una. Fija una configuración, ocúltala y pasa el control.</p>`,
      plot("hall","Red de paso · ruta mínima en naranja",382,280)+plot("hallrips","Rips para la distancia por pasillos",382,280),
      `<details id="lengths"><summary>Distancias mínimas y plano</summary><div class="tablebox" id="matrix"></div><p class="small">El plano solo mide en línea recta. La ruta resaltada es una de las más cortas. Las puertas indican qué tramos se pueden usar en esta situación.</p></details>`);
    $("pair").value="AD";
    let locked=false,code=0,purchase=null;
    function answer(c,key) {
      const m=candidate(c);
      if(key==="b0")return "β₀(1) = "+TDA.betti(m.bars,1,0);
      if(key==="b1")return "H₁ · "+cardinal(m.bars.filter(a=>a.dim===1));
      const [a,b]=[...key.toUpperCase()].map(a=>names.indexOf(a));
      return `Distancia ${key.toUpperCase()} = ${m.D[a][b]}`;
    }
    function draw() {
      if(!locked)code=num("doors");
      const {E,D,bars,path}=candidate(code);
      const t=num("radius"),[a,b]=[...$("pair").value].map(x=>names.indexOf(x));
      const route=path(a,b);
      const marked=route.slice(1).map((i,j)=>cod(i,route[j]));
      let s="";
      for(const [v,w] of [[0,3],[1,4]]) {
        s+=line(...P[v],...P[w],"#8593b1",2.8,'stroke-dasharray="5 5"');
        if(locked)s+=circle(P[v][0],141,14,"#e8efff")+text(P[v][0],147,"?",blue,"middle",17);
      }
      s+=graph({V,E:locked?E.slice(0,5):E,F:[]},P,locked?[]:marked);
      s+=text(191,266,locked?"Puertas sin revelar":"Recorrido "+route.map(i=>names[i]).join(" → "),ink,"middle",16);
      put("hall",s);
      const present=pairs.filter(([i,j])=>j<="F" && D[names.indexOf(i)][names.indexOf(j)]<=t);
      put("hallrips",locked?rect(5,37,372,189,"#f1f5fe")+text(191,114,purchase?answer(code,purchase):"Elige una medición",blue,"middle",17)+
        text(191,159,purchase?"¿Ya puedes decidir?":"¿Basta β₀ para determinar AD?",ink,"middle",16):
        graph(flag(V,present),P)+text(191,266,"Escala "+fmt(t),ink,"middle",16));
      $("doors").parentElement.hidden=locked;
      $("lock").disabled=locked;
      $("query").disabled=$("buy").disabled=!locked||!!purchase;
      $("reveal").disabled=!locked||!purchase;
      $("radius").disabled=$("pair").disabled=locked;
      $("lengths").hidden=locked;
      if(locked) {
        metrics([["Consultas restantes",purchase?0:1],["Objetivo","AD ≤ 2"]]);
        if(!purchase)note("Antes de pedir un dato, predice si es posible ir de A a D en dos unidades o menos. Explica qué observación podría cambiar tu opinión.");
        else{
          const consistent=seq(4,i=>i).filter(c=>answer(c,purchase)===answer(code,purchase));
          const outcomes=new Set(consistent.map(c=>candidate(c).D[0][3]<=2));
          note(`${answer(code,purchase)}. Quedan ${consistent.length} configuraciones posibles. ${outcomes.size===2?"Aún pueden llevar a dos decisiones distintas.":"Todas implican la misma decisión sobre AD."} Dibuja las alternativas antes de revelar la red.`);
        }
        put("matrix","");return;
      }
      metrics([["Distancia en el plano",fmt(TDA.dist(sites[a],sites[b]))],["Por pasillos",D[a][b]],["β₀",TDA.betti(bars,t,0)],["β₁",TDA.betti(bars,t,1)]]);
      note(`Barras de grado uno · ${cardinal(bars.filter(p=>p.dim===1))}. La distancia de A a D vale ${D[0][3]}. ${D[0][3]<=2?"Sí se cumple":"No se cumple"} la condición AD ≤ 2. ¿Qué dato habría bastado para comprobarla?`);
      put("matrix",`<table><thead><tr><th>Desde</th>${V.map(i=>`<th>${names[i]}</th>`).join("")}</tr></thead><tbody>${D.map((row,i)=>`<tr><th>${names[i]}</th>${row.map(v=>`<td>${v}</td>`).join("")}</tr>`).join("")}</tbody></table>`);
    }
    $("lock").onclick=()=>{code=num("doors");locked=true;purchase=null;$("doors").value="0";draw();$("query").focus();};
    $("buy").onclick=()=>{purchase=$("query").value;draw();$("reveal").focus();};
    $("reveal").onclick=()=>{locked=false;$("doors").value=code;draw();$("doors").focus();};
    hook(draw);
  });
})();
