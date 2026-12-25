(function(){
  "use strict";
  const {$,num,put,txt,fmt,blue,red,green,ink,pale,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  const square=[[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]];
  const hex=seq(6,i=>[Math.cos(i*Math.PI/3),Math.sin(i*Math.PI/3)]);
  const ring=seq(14,i=>[(1+.13*Math.sin(i*3.8))*Math.cos(i*Math.PI/7),(.97+.15*Math.cos(i*1.7))*Math.sin(i*Math.PI/7)]);
  const examples=[square,hex,[...hex,[0,0]],ring,[[-1,-.7],[-.2,-.5],[-1,.4],[-.15,.5],[.55,-.5],[1.15,-.55],[1,.7],[.42,.55]]];
  run(()=>{
    let P=structuredClone(examples[0]),state,active=0,pick=null;
    let zoom=193;
    const world=p=>[210+zoom*p[0],160-zoom*p[1]];
    const local=([x,y])=>[(x-210)/zoom,(160-y)/zoom];
    const metric=(a,b)=>{
      const mode=$("metric").value,ds=a.map((x,i)=>Math.abs(x-b[i]));
      const value=mode==="l2"?Math.hypot(...ds):mode==="l1"?ds[0]+ds[1]:Math.max(...ds);
      return +value.toFixed(10); // Reagrupa empates geométricos del hexágono sintético.
    };
    frame(
      select("ex","Muestra",[[0,"Cuadrado unitario"],[1,"Hexágono regular"],[2,"Hexágono con centro"],[3,"Anillo irregular"],[4,"Dos celdas"]])+
      select("metric","Distancia",[["l2","Euclidiana"],["l1","Manhattan"],["linf","Máximo"]])+
      range("scale","Diámetro máximo",0,1.5,.001,1.1)+
      `<div class="cluster">${btn("prev","← Evento") }${btn("next","Evento →")}</div>`+
      check("fill","Incluir triángulos de Rips",true)+
      check("cycle","Resaltar un ciclo vivo",true)+
      `<div><p class="small">Arrastra un punto o usa las coordenadas. Selecciona una región vacía para añadir un punto.</p></div>`+
      `<details id="edit"><summary>Editar puntos</summary><label class="field">Coordenadas x,y<textarea rows="6" spellcheck="false" id="coords"></textarea></label><p class="small">De 2 a 18 puntos. Una fila por punto, |x| ≤ 1.8 y |y| ≤ 1.35. Usa punto decimal.</p><div class="cluster">${btn("apply","Aplicar")}${btn("export","CSV")}</div><p role="alert" id="bad"></p></details>`,
      plot("ripsCloud","Complejo a la escala elegida",420,320)+plot("diagram","Diagrama · los números indican multiplicidad",350,320)+
      `<div class="wide-plot">${plot("barcode","Intervalos por clase · marca vertical en la escala actual",740,175)}</div>`,
      `<p class="small" id="limit" hidden>Se muestran las primeras 23 barras. La tabla contiene todos los intervalos.</p><div class="legend"><span><i></i>H₀ · componentes</span><span><i class="alt"></i>H₁ · ciclos módulo fronteras</span><span>∞ · sin muerte en la filtración completa</span></div><details><summary>Valores y representantes</summary><div class="tablebox" id="table"></div></details>`);
    function serialize(){
      $("coords").value=P.map(p=>p.map(v=>fmt(v,10)).join(",")).join("\n");
    }
    let stops=[],maximum;
    function compute(){
      state=TDA.rips(P,{triangles:$("fill").checked,metric});
      stops=[...new Set(state.ordered.map(s=>s.t))];
      maximum=Math.max(.05,Math.ceil(stops.at(-1)*10.5)/10);
      $("scale").max=maximum;
      $("scale").step="any";
      pick=null;serialize();
      $("table").innerHTML=`<table><thead><tr><th>Grado</th><th>Intervalo</th><th>Símplice de nacimiento</th><th>Representante al nacer</th></tr></thead><tbody>${state.bars.map((a,i)=>`<tr id="bar${i}"><td>${a.dim}</td><td>[${fmt(a.b,5)}, ${fmt(a.d,5)})</td><td>${state.ordered[a.i].v.join("–")}</td><td>${a.rep.map(k=>state.ordered[k].v.join("–")).join(" + ")}</td></tr>`).join("")}</tbody></table>`;
    }
    function draw(){
      const t=pick??num("scale"),V=P.map(world);
      $("scaleVal").value=fmt(t,5);
      const {ordered,bars}=state;
      const alive=a=>TDA.alive(a,t);
      const counts=[0,0,0];let svg="",edges="";
      const chosen=bars.find(a=>a.dim===1&&alive(a));
      for (const s of ordered) {
        if(s.t>t)break;
        counts[s.dim]++;
        if(s.dim===2)svg+=face(s.v.map(i=>V[i]),blue,Math.min(.2,10/P.length**2+.05));
        if(s.dim===1)edges+=line(...V[s.v[0]],...V[s.v[1]],blue,1.55,'opacity=".82"');
      }
      svg+=edges;
      if(chosen && $("cycle").checked) for(const k of chosen.rep){
        const [i,j]=ordered[k].v;
        svg+=line(...V[i],...V[j],red,3.5);
      }
      V.forEach(([x,y],i)=>{svg+=circle(x,y,7,blue,'stroke="white" stroke-width="2"')+text(Math.max(12,Math.min(408,x<210?x-10:x+10)),y<160?y-10:y+16,i,ink,"middle",14);});
      put("ripsCloud",svg);
      const {X,Y,svg:axesSvg}=axes(350,320,maximum,maximum,"Nacimiento","Muerte");
      const group=new Map();
      let diag=axesSvg+line(X(0),Y(0),X(maximum),Y(maximum),"#8294b2",1.6,'stroke-dasharray="5 4"');
      bars.forEach(a=>{
        if(!Number.isFinite(a.d))return;
        const key=[a.dim,a.b,a.d].join(",");
        if(!group.has(key))group.set(key,{a,n:0});
        group.get(key).n++;
      });
      for(const {a,n} of group.values()){
        const x=X(a.b),y=Y(a.d),color=a.dim?red:blue;
        diag+=circle(x,y,5,alive(a)?color:"#fff",`stroke="${color}" stroke-width="2"`);
        if(n>1)diag+=text(x+9,y-6,"×"+n,color,"start",13);
      }
      diag+=line(X(t),Y(0),X(t),Y(maximum),green,1.3,'stroke-dasharray="3 4"');
      diag+=line(X(0),Y(t),X(maximum),Y(t),green,1.3,'stroke-dasharray="3 4"');
      put("diagram",diag);
      const bx=x=>45+638*x/maximum, h=Math.max(100,17*Math.min(bars.length,23)+55);
      $("barcode").setAttribute("viewBox",`0 0 740 ${h}`);
      let code="";
      bars.forEach((a,i)=>{
        if(i>=23){$("bar"+i).classList.toggle("highlight",alive(a));return;}
        const y=16+i*17,x=bx(a.b),d=Number.isFinite(a.d)?bx(a.d):bx(maximum)+6,color=a.dim?red:blue;
        code+=text(30,y+5,a.dim?"H₁":"H₀",color,"end",14)+
          line(x,y,d,y,color,alive(a)?5:2,alive(a)?"":'opacity=".55"')+
          circle(x,y,3,color)+(Number.isFinite(a.d)?circle(d,y,3.2,"white",`stroke="${color}" stroke-width="1.8"`):text(d+13,y+5,"∞",color,"start",18));
        $("bar"+i).classList.toggle("highlight",alive(a));
      });
      for(let k=0;k<=5;k++)code+=text(bx(k*maximum/5),h-5,fmt(k*maximum/5));
      $("limit").hidden=bars.length<=23;
      put("barcode",code+line(bx(t),3,bx(t),h-24,green,1.7,'stroke-dasharray="5 3"'));
      const b0=TDA.betti(bars,t,0),b1=TDA.betti(bars,t,1);
      metrics([["Vértices",P.length],["Aristas",counts[1]],["Triángulos",counts[2]],["β₀",b0],["β₁",b1]]);
      note((!$("fill").checked?"Calculas la homología del grafo. Aquí ningún triángulo rellena un ciclo. ":"")+
        (chosen?`Una clase activa tiene intervalo [${fmt(chosen.b,5)}, ${fmt(chosen.d,5)}). ${$("cycle").checked?"El trazo naranja es un representante posible.":""}`:"No hay clases activas de dimensión uno.")+
        " El diagrama omite intervalos infinitos. Los puntos rellenos corresponden a clases vivas.");
      $("prev").disabled=!stops.some(x=>x<t-1e-11);
      $("next").disabled=!stops.some(x=>x>t+1e-11);
    }
    function seek(t){if(t===undefined)return;pick=t;$("scale").value=t;draw();}
    function rebuild(){compute();draw();}
    $("metric").oninput=$("fill").oninput=rebuild;
    $("scale").oninput=()=>{pick=null;draw();};
    $("cycle").oninput=draw;
    $("prev").onclick=()=>seek(stops.filter(x=>x<(pick??num("scale"))-1e-11).at(-1));
    $("next").onclick=()=>seek(stops.find(x=>x>(pick??num("scale"))+1e-11));
    $("ex").oninput=()=>{zoom=[193,123,123,117,125][num("ex")];P=structuredClone(examples[num("ex")]);compute();seek([1.1,1.14,1.14,.69,.91][num("ex")]);};
    $("apply").onclick=()=>{
      const rows=$("coords").value.trim().replace(/^x,y\s*\n/i,"").split(/\n/).map(a=>a.trim().split(/[,\s]+/));
      if(rows.length<2||rows.length>18||rows.some(r=>r.length!==2||r.some((x,i)=>!x||!Number.isFinite(+x)||Math.abs(+x)>[1.8,1.35][i]))){
        txt("bad","Revisa el número de filas y los límites de x e y.");return;
      }
      txt("bad","");zoom=102;P=rows.map(r=>r.map(Number));rebuild();
    };
    $("export").onclick=()=>download("puntos.csv","x,y\n"+P.map(p=>p.join(",")).join("\n")+"\n","text/csv");
    drag($("ripsCloud"),xy=>{
      const i=P.findIndex(p=>TDA.dist(world(p),xy)<15);
      if(i>=0)return i;
      return P.length<18?P.length:null;
    },(i,xy)=>{
      const [x,y]=local(xy);
      P[i]=[Math.max(-1.8,-190/zoom,Math.min(1.8,190/zoom,x)),Math.max(-1.35,-136/zoom,Math.min(1.35,136/zoom,y))];
      rebuild();
    });
    compute();seek(1.1);
  });
})();
