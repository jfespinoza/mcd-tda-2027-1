(function(){
  "use strict";
  const {$,tag,num,put,txt,fmt,blue,red,green,ink,pale,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  if(tag==="cech")run(()=>{
    frame(range("side","Lado",.6,1.5,.01,1)+range("ratio","Diámetro / lado",.6,1.45,.001,1.075)+
      btn("pair","Primer contacto por pares")+btn("triple","Primera intersección triple")+
      check("balls","Mostrar discos",true)+`<p class="small">La escala s es el diámetro. El radio de los discos cerrados es s/2. Los dos botones fijan valores exactos antes del redondeo.</p>`,
      plot("cech","Čech · intersección común",360,350)+plot("rips","Rips · condición por pares",360,350));
    let k=null;
    function draw(){
      const side=num("side"),q=k??num("ratio"),s=q*side,d=85*side,r=42.5*s;
      $("ratioVal").value=fmt(q,5);
      const P=[[180,177-d/Math.sqrt(3)],[180-d/2,177+d/Math.sqrt(12)],[180+d/2,177+d/Math.sqrt(12)]];
      const edge=q>=1,cech=q>=2/Math.sqrt(3);
      for(const id of ["cech","rips"]){
        const full=id==="cech"?cech:edge;
        let svg=full?face(P,blue,.25):"";
        if($("balls").checked) P.forEach(p=>svg+=circle(...p,r,blue,'fill-opacity=".08" stroke="#204ad6" stroke-width="1.4"'));
        if(edge)svg+=poly([...P,P[0]],full?blue:red,2.8);
        P.forEach(p=>svg+=circle(...p,5.2,blue));
        if(id==="cech")svg+=circle(180,177,4.6,cech?green:"white",'stroke="'+green+'" stroke-width="1.6"');
        svg+=text(180,341,full?"Cara presente":edge?"Solo el borde":"Tres vértices",full?blue:ink);
        put(id,svg);
      }
      metrics([["Escala s",fmt(s,5)],["Radio",fmt(s/2,5)],["β₁ de Čech",edge&&!cech?1:0],["β₁ de Rips",0]]);
      note(!edge?"Los discos son disjuntos.":!cech?"Cada par de discos se corta, pero el centro verde todavía queda fuera de los tres discos. Solo Rips añade la cara.":"El centro pertenece a los tres discos. Ambos complejos contienen el triángulo.");
    }
    $("ratio").oninput=()=>{k=null;};
    const update=hook(draw);
    $("pair").onclick=()=>{k=1;$("ratio").value=k;update();};
    $("triple").onclick=()=>{k=2/Math.sqrt(3);$("ratio").value=k;update();};
  });
  if(tag==="reduccion")run(()=>{
    const render=()=>{
      const P=[[0,0],[1,0],[1,1],[0,1]];
      const full=TDA.rips(P,{trace:true});
      const reverse=P.map((_,i)=>i===1?2:i===2?1:i);
      const rebuild=()=>TDA.reduceComplex(full.ordered.map(s=>[s.v.map(i=>reverse[i]),s.t]),true);
      const alt=rebuild(), id=v=>v.map(i=>"ABCD"[i]).join("");
      frame(range("step","Columnas reducidas",0,14,1,8)+
        `<div class="cluster">${btn("back","Anterior")}${btn("forward","Siguiente",true)}</div>`+
        check("swap","Permutar etiquetas B y C")+
        check("show","Ver el original como fondo",true)+
        `<p class="small">Una celda azul vale 1. El borde naranja marca el pivote de la columna procesada. Una celda gris indica un 1 que aún falta reducir.</p>`,
        plot("matrix","Matriz de frontera · cuadrado unitario",557,455),'',true);
      const draw=()=>{
        const count=num("step"),j=count-1,{ordered,events,pairs}=$("swap").checked?alt:full;
        const X=i=>94+i*27.5,Y=i=>66+i*27.5;
        let svg="";
        for(let i=0;i<14;i++){
          const x=X(i),y=Y(i),s=ordered[i],step=events[i];
          svg+=text(69,y+5,id(s.v),ink,"end",14)+text(x,40,id(s.v),ink,"start",14).replace("<text ",`<text transform="rotate(-55 ${x} 40)" `);
          for(let a=0;a<14;a++){
            const value=(i<count?step.col:step.original).includes(a);
            let c=value?(i<count?blue:"#9daec7"):i===j?"#fff1e8":"#f0f4fc";
            svg+=`<rect x="${x-12}" y="${Y(a)-12}" width="24" height="24" rx="2" fill="${c}"/>`;
            if(value)svg+=text(x,Y(a)+5,"1","white");
            else if(i<count&&$("show").checked&&step.original.includes(a))svg+=circle(x,Y(a),3.5,"#99a9bd");
          }
          if(i<count&&step.pivot!==undefined)svg+=`<rect x="${x-12}" y="${Y(step.pivot)-12}" width="24" height="24" fill="none" stroke="${red}" stroke-width="3"/>`;
        }
        if(count>0)svg+=line(X(j)+13.75,48,X(j)+13.75,440,red,1.6);
        put("matrix",svg);
        $("back").disabled=!count;$("forward").disabled=count===14;
        if(!count){metrics([]);note("La matriz gris contiene todas las fronteras. Procesa las columnas de izquierda a derecha.");return;}
        const col=ordered[j],step=events[j],a=step.pivot;
        const v=step.adds.map(i=>id(ordered[i].v)).join(" + ");
        metrics([["Columna",id(col.v)],["Escala",col.t>1?"√2":col.t],["Sumas",step.adds.length],["Pivote",a==null?"∅":id(ordered[a].v)]]);
        const action=a==null?`Columna nula. Nace una clase en grado ${col.dim}.`:
          `Muere la clase que nació con ${id(ordered[a].v)} en grado ${ordered[a].dim}. ${col.t===ordered[a].t?"Es una pareja de duración cero.":""}`;
        note((v?"Suma módulo 2 las columnas ya reducidas de "+v+". ":"")+action+
          (count===14?" La última clase de grado dos se debe a truncar en triángulos. En Rips completo también entra el tetraedro en √2.":""));
      };
      const update=hook(draw);
      $("back").onclick=()=>{$("step").stepDown();update();};
      $("forward").onclick=()=>{$("step").stepUp();update();};
    };
    render();
  });
  if(tag==="costo")run(()=>{
    frame(range("n","Puntos",10,5000,10,1000)+
      select("dim","Grado máximo de homología",[[1,"H₁ · hasta triángulos"],[0,"H₀ · hasta aristas"],[2,"H₂ · hasta tetraedros"],[3,"H₃ · hasta dimensión 4"]])+
      range("bytes","Bytes por símplice",8,96,8,32)+
      range("subset","Tamaño de submuestra",5,100,5,25," %")+
      `<p class="small">Cota para el complejo completo hasta la dimensión elegida. El supuesto por símplice es editable. Se excluyen la reducción, las distancias y otros gastos.</p>`,
      plot("bars","Número de símplices · escala logarítmica decimal",560,310),
      `<div class="tablebox" id="tab"></div>`,true);
    function choose(n,k){
      if(n<k)return 0n;
      let result=1n;
      for(let i=1;i<=k;i++)result=result*BigInt(n-i+1)/BigInt(i);
      return result;
    }
    const size=b=>{
      let v=Number(b),i=0;
      while(v>=1024&&i<6){v/=1024;i++;}
      return fmt(v,2)+" "+["B","KiB","MiB","GiB","TiB","PiB","EiB"][i];
    };
    hook(()=>{
      const n=num("n"),m=Math.max(1,Math.round(n*num("subset")/100)),d=num("dim")+1;
      const counts=a=>seq(d+1,i=>choose(a,i+1));
      const A=counts(n),B=counts(m),sum=a=>a.reduce((x,y)=>x+y,0n);
      let svg="",rows="";
      const max=Math.ceil(Math.log10(Number(A.at(-1))))||1;
      const w=x=>x<1n?0:420*Math.log10(Number(x))/max;
      const H=232/(d+1);
      for(let i=0;i<=d;i++){
        const y=20+H*i;
        svg+=text(79,y+20,["Vértices","Aristas","Triángulos","Tetraedros","4-símplices"][i],ink,"end",14);
        [A[i],B[i]].forEach((x,k)=>svg+=`<rect x="93" y="${y+17*k}" width="${w(x)}" height="13" fill="${k?red:blue}"/>`);
        rows+=`<tr><th>${i}</th><td>${A[i].toLocaleString("es-MX")}</td><td>${B[i].toLocaleString("es-MX")}</td></tr>`;
      }
      for(let i=0;i<=max;i+=Math.max(1,Math.ceil(max/7))) {
        const x=93+420*i/max;
        svg+=line(x,6,x,256,pale,1,'opacity=".66"')+text(x,271,i,ink);
      }
      put("bars",svg+text(96,302,"Muestra completa",blue,"start",15)+text(360,302,"Submuestra",red,"start",15));
      put("tab",`<table><thead><tr><th>Dimensión</th><th>Con ${n} puntos</th><th>Con ${m} puntos</th></tr></thead><tbody>${rows}</tbody></table>`);
      metrics([["Reserva completa",size(sum(A)*BigInt(num("bytes")))],["Submuestra",size(sum(B)*BigInt(num("bytes")))],["Factor de reducción",fmt(Number(sum(A))/Number(sum(B)),1)+"×"]]);
      note("Estos recuentos son exactos para el esqueleto del símplice completo. Una implementación implícita puede evitar su almacenamiento. Submuestrear también puede borrar una clase.");
    });
  });
})();
