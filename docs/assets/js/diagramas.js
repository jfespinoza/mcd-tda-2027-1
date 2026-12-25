(function(){
  "use strict";
  const {$,tag,num,put,txt,fmt,blue,red,green,ink,pale,colors,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  if(tag==="estabilidad")run(()=>{
    const A=[{b:1,d:4},{b:2,d:5.2},{b:5,d:5.8}];
    frame(range("birth","Nacimiento de B₁",0,6,.05,1.25)+range("death","Muerte de B₁",.05,7,.05,4.25)+
      check("noise","Añadir una barra corta a B",true)+check("move","Retirar B₂")+
      btn("same","Hacer B₁ igual a A₁")+btn("away","Alejar B₁ de A₁")+
      `<p class="small">Arrastra el círculo naranja B₁ o usa los deslizadores. La diagonal admite tantas copias como se necesiten. Solo se comparan barras finitas del mismo grado.</p>`,
      plot("bd","Emparejamiento óptimo · cuadrados A y círculos B",390,355)+plot("costs","Costos de cada emparejamiento",390,355),
      `<div id="matching" class="tablebox"></div>`);
    const ax=axes(390,355,7,7,"Nacimiento","Muerte",7),{X,Y}=ax;
    const project=p=>({b:(p.b+p.d)/2,d:(p.b+p.d)/2});
    function redraw(){
      if(num("death")<=num("birth")){
        $("death").value=num("birth")+.05;
        $("deathVal").value=$("death").value;
      }
      const B=[{b:num("birth"),d:num("death")}];
      if(!$("move").checked)B.push({b:2.25,d:5.2});
      if($("noise").checked)B.push({b:3.25,d:3.65});
      const best=TDA.bottleneck(A,B);
      let svg=ax.svg+line(X(0),Y(0),X(7),Y(7),"#7688a8",1.6,'stroke-dasharray="4 4"');
      let costs="",rows="";
      const dmax=Math.max(1,Math.ceil(best.distance));
      const D=x=>104+225*x/dmax;
      best.pairs.sort((a,b)=>b.cost-a.cost);
      best.pairs.forEach(({a,b,cost},i)=>{
        const p=a==null?project(B[b]):A[a],q=b==null?project(A[a]):B[b];
        const l=a==null?"Δ":"A"+(a+1),r=b==null?"Δ":"B"+(b+1);
        const y=40+44*i,c=cost===best.distance?red:green;
        svg+=line(X(p.b),Y(p.d),X(q.b),Y(q.d),c,2.2, a==null||b==null?'stroke-dasharray="3 3"':"");
        costs+=text(94,y+5,l+" ↔ "+r,ink,"end",15)+line(104,y,329,y,pale,2)+line(104,y,D(cost),y,c,9)+text(D(cost)+8,y+5,fmt(cost,3),c,"start",14);
        rows+=`<tr><td>${l}</td><td>${r}</td><td>${fmt(cost,3)}</td></tr>`;
      });
      A.forEach((p,i)=>{
        const x=X(p.b),y=Y(p.d);
        svg+=`<rect x="${x-6}" y="${y-6}" width="12" height="12" fill="${blue}"/>`+text(x-9,y-10,"A"+(i+1),blue);
      });
      B.forEach((p,i)=>{
        const x=X(p.b),y=Y(p.d);
        svg+=circle(x,y,6,red,'stroke="#fff" stroke-width="1.5"')+text(x+8,y+21,"B"+(i+1),red);
      });
      put("bd",svg);
      put("costs",costs+text(104,325,"El costo mayor fija la distancia.",ink,"start",15));
      put("matching",`<table><thead><tr><th>En A</th><th>En B</th><th>Costo en norma máxima</th></tr></thead><tbody>${rows}</tbody></table>`);
      metrics([["Cuello de botella",fmt(best.distance,4)],["Costo de B₁ a Δ",fmt((B[0].d-B[0].b)/2,4)],["Envíos a Δ",best.pairs.filter(p=>p.a==null||p.b==null).length]]);
      note("Se muestra un emparejamiento que minimiza el mayor de los costos. Puede haber varios óptimos. La longitud de la línea dibujada en pantalla no mide la norma máxima.");
    }
    const update=hook(redraw);
    const set=(b,d)=>{$("birth").value=b;$("death").value=d;update();};
    $("same").onclick=()=>set(1,4);
    $("away").onclick=()=>set(5.5,6.7);
    drag($("bd"),()=>1,(_,[x,y])=>set((x-47)*7/322,(311-y)*7/282));
  });
  if(tag==="panoramas")run(()=>{
    frame(select("preset","Ejemplo",[["overlap","Tres barras superpuestas"],["one","Una barra larga"],["two","Dos barras adyacentes"]])+
      range("birth","Nacimiento de la segunda",0,6,.1,2)+range("length","Duración de la segunda",.1,6,.1,4)+
      range("time","Evaluar en t",0,8,.05,3.5)+range("depth","Nivel k",1,3,1,1)+
      check("tents","Mostrar funciones individuales",true)+
      `<p class="small">Los colores del primer panel identifican barras. En el segundo se ordenan alturas para cada t. Un mismo nivel puede cambiar de barra.</p>`,
      plot("bars","Barras finitas y funciones triangulares",435,310)+plot("lands","Panoramas ordenados por altura",435,310),
      `<div class="legend" id="values"></div>`);
    function draw(){
      const b=num("birth"),d=Math.min(8,b+num("length")),pr=$("preset").value;
      const A=pr==="one"?[{b:1,d:7}]:pr==="overlap"?[{b:.5,d:5},{b,d},{b:3,d:7.5}]:[{b:1,d:4},{b,d}];
      const t=num("time"),k=num("depth")-1,ls=TDA.landscape(A,t);
      $("birth").disabled=$("length").disabled=pr==="one";
      $("length").max=8-b;
      $("lengthVal").value=fmt(d-b);
      const {X,Y,svg}=axes(435,310,8,4,"Escala","Altura");
      const xs=seq(321,i=>i/40);
      let tent=svg,land=svg;
      A.forEach((a,i)=>{
        const y=Y(3.87-.26*i);
        tent+=line(X(a.b),y,X(a.d),y,colors[i],4)+circle(X(a.b),y,3,colors[i])+circle(X(a.d),y,3,"white",`stroke="${colors[i]}" stroke-width="1.5"`);
        if($("tents").checked)tent+=poly([[X(a.b),Y(0)],[X((a.b+a.d)/2),Y((a.d-a.b)/2)],[X(a.d),Y(0)]],colors[i],2.3);
        land+=poly(xs.map(x=>[X(x),Y(TDA.landscape(A,x)[i])]),i===k?blue:"#8497b7",i===k?3.3:1.7);
      });
      const cursor=line(X(t),Y(0),X(t),Y(4),ink,1.1,'stroke-dasharray="3 4"');
      put("bars",tent+cursor+A.map((a,i)=>circle(X(t),Y(TDA.tent(a,t)),4,colors[i])).join(""));
      put("lands",land+cursor+circle(X(t),Y(ls[k]||0),6,red));
      const total=A.reduce((s,a)=>s+a.d-a.b,0);
      const entropy=-A.reduce((s,a)=>{const p=(a.d-a.b)/total;return s+p*Math.log(p);},0);
      put("values",A.map((a,i)=>`<span><i style="background:${colors[i]}"></i>[${fmt(a.b)}, ${fmt(a.d)})</span>`).join(""));
      metrics([["λ"+(k+1)+"(t)",fmt(ls[k]||0,3)],["Betti en t",A.filter(a=>TDA.alive(a,t)).length],["Entropía (nats)",fmt(entropy,3)],["Suma de áreas",fmt(A.reduce((s,a)=>s+(a.d-a.b)**2/4,0),3)]]);
      note(`Alturas en orden descendente: ${ls.map(x=>fmt(x,3)).join(", ")}. Los niveles que faltan valen cero. En el nacimiento de una barra su altura es cero y la clase ya está viva.`);
    }
    $("preset").oninput=()=>{
      $("length").max=6;
      const pair=$("preset").value==="two";
      $("birth").value=pair?4:2;$("length").value=pair?3:4;
      $("time").value=pair?4:3.5;
    };
    hook(draw);
  });
  if(tag==="vineyards")run(()=>{
    frame(range("time","Tiempo u",0,1,.01,.23)+range("scale","Escala s",0,5,.05,3.25)+
      select("routes","Continuación de etiquetas",[["cross","Cruzar"],["bounce","Regresar"]])+
      check("labels","Mostrar etiquetas externas",true)+
      btn("tie","Ir a la colisión")+btn("swap","Reflejar el tiempo")+
      `<p class="small">Dos cuadrados disjuntos cierran su borde en s = 1 y se rellenan en escalas variables. El color identifica el cuadrado de origen.</p>`,
      plot("vines","Tiempo frente a muerte · dos familias posibles",415,322)+plot("squares","Complejos filtrados y diagrama a tiempo fijo",415,322));
    const update=hook(()=>{
      const t=num("time"),s=num("scale"),cross=$("routes").value==="cross",labels=$("labels").checked;
      const d=(u,i)=>3+(i?1:-1)*(cross?2*u-1:-Math.abs(2*u-1));
      const color=i=>labels?colors[i]:blue;
      const ax=axes(415,322,1,5,"Tiempo u","Muerte",5),{X,Y}=ax;
      let curve=ax.svg+line(X(t),Y(0),X(t),Y(5),ink,1.5,'stroke-dasharray="4 4"')+line(X(0),Y(s),X(1),Y(s),green,1.6,'stroke-dasharray="5 3"');
      let panel="";
      [0,1].forEach(i=>{
        curve+=poly([0,.5,1].map(u=>[X(u),Y(d(u,i))]),color(i),3)+circle(X(t),Y(d(t,i)),6,color(i));
        const x=i*115+116,Q=[[x,16],[x+68,16],[x+68,84],[x,84]];
        if(s>=d(t,i))panel+=face(Q,color(i),.25)+line(...Q[0],...Q[2],color(i),2);
        if(s>=1)panel+=poly([...Q,Q[0]],color(i),2.5);
        Q.forEach(p=>panel+=circle(...p,4.6,color(i)));
        if(labels)panel+=text(x+34,107,i?"B":"A",color(i),"middle",17);
      });
      const x=b=>105+b*36,y=a=>299-a*36;
      for(let i=0;i<6;i++)panel+=line(x(0),y(i),x(5),y(i),pale,1)+text(x(0)-14,y(i)+4,i);
      panel+=line(x(0),y(0),x(5),y(5),ink,1.2)+text(x(5)+8,317,"Nacimiento",ink,"end",13)+text(x(0)-8,115,"Muerte",ink,"end",13)+text(x(1),317,"1");
      [0,1].forEach(i=>panel+=circle(x(1),y(d(t,i)),t===.5&&i===0?9:5.5,color(i)));
      if(t===.5)panel+=text(x(1)+23,y(3)+4,"×2",ink);
      put("vines",curve);put("squares",panel);
      const D=[d(t,0),d(t,1)].sort((a,b)=>a-b);
      metrics([["Primera muerte",fmt(D[0])],["Segunda muerte",fmt(D[1])],["β₁ en s",D.filter(x=>s>=1&&s<x).length],["Multiplicidad máxima",t===.5?2:1]]);
      note("Los dos diagramas como multiconjuntos coinciden para cada tiempo en ambas opciones. La línea horizontal verde representa la escala. La procedencia de cada intervalo requiere información adicional.");
    });
    $("tie").onclick=()=>{$("time").value=.5;update();};
    $("swap").onclick=()=>{$("time").value=1-num("time");update();};
  });
})();
