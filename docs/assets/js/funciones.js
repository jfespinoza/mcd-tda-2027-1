(function(){
  "use strict";
  const {$,tag,num,put,txt,fmt,blue,red,green,ink,pale,colors,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  const pi=Math.PI,cos=Math.cos,sin=Math.sin;
  if(tag==="reeb")run(()=>{
    frame(range("level","Nivel x", -3,3,.01,.2)+range("view","Giro de la vista", -60,60,1,25,"°")+
      `<div class="cluster">${[-3,-1,0,1,3].map((v,i)=>btn("key"+i,""+v)).join("")}</div>`+
      check("wire","Mostrar la superficie",true)+
      `<p class="small">El giro solo cambia el punto de vista. El nivel x se mantiene en el sistema de coordenadas del toro. Los cambios de conectividad ocurren en los niveles críticos.</p>`,
      plot("torus","Toro de revolución · plano de corte en naranja",420,304)+plot("cut","Sección en el plano yz",420,304)+
      `<div class="wide-plot">${plot("reeb","Gráfica de Reeb de la altura x",610,154)}</div>`);
    const update=hook(()=>{
      const c=num("level"),a=num("view")*pi/180;
      const proj=([x,y,z])=>[210+57*(x*cos(a)+y*sin(a)),150+57*(.48*(-x*sin(a)+y*cos(a))-.85*z)];
      const point=(u,v)=>[(2+cos(u))*cos(v),(2+cos(u))*sin(v),sin(u)];
      let tor="",section="";
      if($("wire").checked){
        for(let i=0;i<22;i++){
          tor+=poly(seq(85,j=>proj(point(i*2*pi/22,j*2*pi/84))),"#819bd5",.95,'opacity=".62"');
          tor+=poly(seq(55,j=>proj(point(j*2*pi/54,i*2*pi/22))),"#456aba",1.1,'opacity=".7"');
        }
      }
      const limit=Math.acos(Math.max(-1,Math.min(1,Math.abs(c)-2)));
      const yz=([x,y,z])=>[210+59*y,151-59*z];
      section+=line(14,151,406,151,pale,1.3)+line(210,31,210,271,pale,1.3)+text(406,170,"y")+text(224,31,"z");
      const size=Math.sqrt(9-c*c)+.1;
      const corners=[[c,-size,-1.12],[c,size,-1.12],[c,size,1.12],[c,-size,1.12]].map(proj);
      tor+=face(corners,red,.07)+poly([...corners,corners[0]],red,1.15,'stroke-dasharray="5 4"');
      for(const sign of [1,-1]){
        const P=seq(181,i=>{
          const u=-limit+2*limit*i/180,y=sign*Math.sqrt(Math.max(0,(2+cos(u))**2-c*c));
          return [c,y,sin(u)];
        });
        const col=Math.abs(c)<1&&sign===-1?blue:red;
        tor+=poly(P.map(proj),col,3.7);
        section+=poly(P.map(yz),col,3.3);
        if(Math.abs(c)===3){tor+=circle(...proj(P[0]),5,red);section+=circle(...yz(P[0]),5,red);}
      }
      put("torus",tor);put("cut",section);
      const X=v=>305+86*v;
      let reeb=line(X(-3),68,X(-1),68,ink,2)+line(X(1),68,X(3),68,ink,2);
      for(const sign of [1,-1]){
        reeb+=poly(seq(81,i=>{const v=-1+i/40;return [X(v),68+sign*42*Math.sin((v+1)*pi/2)];}),ink,2);
      }
      [-3,-1,1,3].forEach(v=>{reeb+=circle(X(v),68,4,ink)+text(X(v),138,v);});
      reeb+=line(X(c),9,X(c),121,green,1,'stroke-dasharray="4 4"');
      if(Math.abs(c)<1)for(const sign of [1,-1])reeb+=circle(X(c),68+sign*42*sin((c+1)*pi/2),6,sign===1?red:blue);
      else reeb+=circle(X(c),68,6,red);
      put("reeb",reeb);
      const aC=Math.abs(c),kind=aC===3?"Extremo":aC===1?"Silla":"Regular";
      metrics([["Nivel",fmt(c)],["Tipo de nivel",kind],["Componentes del nivel",aC<1?2:1]]);
      note(aC===3?"El plano es tangente al toro en un único punto.":aC===1?"Los dos lazos se tocan en el punto de silla. Su unión es conexa.":aC<1?"Cada circunferencia topológica de la sección se identifica con un punto distinto en la gráfica.":"La sección tiene una sola componente. La gráfica conserva una rama a esta altura.");
    });
    [-3,-1,0,1,3].forEach((v,i)=>$("key"+i).onclick=()=>{$("level").value=v;update();});
  });
  if(tag==="cubico")run(()=>{
    const initial=()=>seq(7,y=>seq(7,x=>Math.max(Math.abs(x-3),Math.abs(y-3))===2?1:(x===3&&y===3?4:3)));
    let G=initial();
    frame(range("level","Subnivel",0,4,1,1)+range("brush","Valor del pincel",0,4,1,4)+
      `<div class="cluster">${btn("open","Abrir el borde")}${btn("touch","Contacto diagonal")}${btn("blank","Lienzo vacío")}</div>`+
      `<p class="small">Selecciona un píxel para asignarle el valor del pincel. Un píxel entra junto con sus cuatro lados y vértices si su valor es menor o igual que el subnivel.</p>`+
      btn("export","Exportar matriz"),`<figure class="graph"><figcaption>Píxeles incluidos en azul · cuadrícula 7 × 7</figcaption><div class="grid-pixels" id="grid"></div></figure>`+
      plot("betti","Curvas de Betti por subnivel",390,310),
      `<div class="legend"><span><i></i>β₀</span><span><i class="alt"></i>β₁</span></div>`);
    function draw(){
      const s=num("level"),a=TDA.cubical(G,s);
      const selected=document.activeElement?.id;
      put("grid",G.map((row,y)=>row.map((v,x)=>`<button id="pixel${y}${x}" aria-label="Fila ${y+1}, columna ${x+1}, valor ${v}, ${v<=s?"incluido":"fuera"}" style="color:${v<=s?"white":ink};background:${v<=s?["#142c85","#183cad","#224bc9","#3753a1","#4a5d87"][v]:"#e8edf6"}">${v}</button>`).join("")).join(""));
      if(selected?.startsWith("pixel"))$(selected)?.focus({preventScroll:true});
      const A=seq(5,i=>TDA.cubical(G,i));
      const max=Math.max(4,...A.flatMap(g=>[g.b0,g.b1]));
      const {X,Y,svg}=axes(390,310,4,Math.ceil(max/4)*4,"Subnivel","Número de clases");
      let curves=svg;
      ["b0","b1"].forEach((name,j)=>{
        const p=A.flatMap((g,i)=>[[X(i),Y(g[name])],[X(Math.min(4,i+1)),Y(g[name])]]);
        curves+=poly(p,colors[j],j?2.7:4,j?'stroke-dasharray="6 3"':"")+circle(X(s),Y(a[name]),j?4:6,colors[j]);
      });
      put("betti",curves);
      metrics([["Vértices",a.V],["Aristas",a.E],["Cuadrados",a.F],["χ",a.chi],["β₀",a.b0],["β₁",a.b1]]);
      note("Los cuadrados son cerrados. En esta unión plana finita, β₁ = β₀ − χ. Los contactos por un vértice sí unen componentes.");
    }
    $("grid").addEventListener("click",e=>{
      if(e.target.tagName!=="BUTTON")return;
      const [y,x]=e.target.id.slice(-2).split("").map(Number);G[y][x]=num("brush");draw();
    });
    const update=hook(draw);
    $("open").onclick=()=>{G=initial();G[1][3]=4;$("level").value=1;update();};
    $("touch").onclick=()=>{G=seq(7,y=>seq(7,x=>x===y?1:4));$("level").value=1;update();};
    $("blank").onclick=()=>{G=seq(7,y=>seq(7,x=>4));$("level").value=1;$("brush").value=1;update();};
    $("export").onclick=()=>download("pixeles.csv",G.map(r=>r.join(",")).join("\n"),"text/csv");
  });
  if(tag==="mapper")run(()=>{
    const P=seq(60,i=>[1.1*cos(i*pi/30),.9*sin(i*pi/30)]).concat(seq(10,i=>[1.1+.09*(i+1),.05*sin(i)]));
    frame(select("lens","Lente",[["x","Coordenada x"],["y","Coordenada y"],["r","Distancia al origen"]])+
      range("count","Intervalos",3,10,1,6)+range("overlap","Traslape",5,65,5,35," %")+
      range("tol","Umbral de enlace",.08,.6,.01,.18)+range("level","Intervalo destacado",1,6,1,3)+
      `<p class="small">Dentro de cada preimagen se conectan los puntos a distancia menor o igual que el umbral. Los grupos son las componentes resultantes.</p>`,
      plot("data","Nube y grupos del intervalo elegido",420,325)+plot("mapper","1-esqueleto de Mapper · una columna por intervalo",420,325));
    hook(()=>{
      const lens=$("lens").value,f=p=>lens==="x"?p[0]:lens==="y"?p[1]:Math.hypot(...p);
      const k=num("count"),tol=num("tol"),over=num("overlap")/100;
      $("level").max=k;$("levelVal").value=num("level");
      const chosen=num("level")-1;
      const {nodes,edges,cover}=TDA.mapper(P,f,k,over,tol);
      const W=([x,y])=>[169+x*111,151-y*111];
      let base=P.map(p=>circle(...W(p),4.1,"#a4b1c5")).join("");
      const selected=nodes.filter(g=>g.k===chosen);
      selected.forEach((g,j)=>{
        const c=colors[j%colors.length];
        for(const i of g.members)for(const k of g.members)if(i<k&&TDA.dist(P[i],P[k])<=tol)base+=line(...W(P[i]),...W(P[k]),c,1.7);
        base+=g.members.map(i=>circle(...W(P[i]),5,c)).join("");
      });
      base+=text(213,309,"Preimagen de ["+cover[chosen].map(t=>fmt(t,3)).join(", ")+"]",ink);
      put("data",base);
      const target=nodes.map((g,j)=>{
        const same=nodes.filter(n=>n.k===g.k);
        return [19+382*g.k/(k-1),12+288*(same.indexOf(g)+1)/(same.length+1)];
      });
      let graph=edges.map(([i,j])=>line(...target[i],...target[j],"#7e91b5",1.65)).join("");
      target.forEach(([x,y],i)=>{
        const g=nodes[i],c=g.k===chosen?colors[selected.indexOf(g)%colors.length]:"#4a607c";
        graph+=circle(x,y,Math.min(12,3+1.8*Math.sqrt(g.members.length),118/nodes.filter(a=>a.k===g.k).length),c,'stroke="white" stroke-width="1.2"');
      });
      put("mapper",graph+seq(k,i=>text(19+382*i/(k-1),314,i+1,i===chosen?red:ink)).join(""));
      metrics([["Nodos",nodes.length],["Aristas",edges.length],["Grupos destacados",selected.length],["Puntos destacados",selected.reduce((s,g)=>s+g.members.length,0)]]);
      note("Una arista significa que los dos grupos comparten un dato. El tamaño del nodo depende del número de miembros y se limita para evitar solapamientos. Las alturas de los nodos solo ayudan a separarlos. Con intersecciones triples, el grafo puede ocultar caras.");
    });
  });
})();
