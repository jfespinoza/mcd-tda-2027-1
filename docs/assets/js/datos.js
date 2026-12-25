(function(){
  "use strict";
  const {$,tag,num,put,txt,fmt,blue,red,green,ink,pale,colors,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  if(tag==="retardos")run(()=>{
    const n=24;
    frame(range("tau","Retardo τ",0,23,1,6)+range("harm","Segundo armónico",0,.8,.05,0)+
      range("noise","Amplitud de ruido",0,.6,.02,0)+range("scale","Escala de Rips",0,3,.01,.55)+
      check("shuffle","Permutar el orden de la serie")+
      `<div class="cluster">${btn("quarter","Cuarto de periodo")}${btn("half","Medio periodo")}</div>
      <p class="small">Tomamos 24 valores de un periodo, repetidos de forma circular. Ruido y permutación usan una semilla fija para comparar retardos.</p>`,
      plot("signal","Señal periódica · dos recorridos",420,320)+plot("delays","Pares de retardos y aristas activas",410,320));
    let old="",res,P;
    function draw(){
      const tau=num("tau"),s=num("scale"),harm=num("harm"),noise=num("noise");
      let seed=2027;
      const rand=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296;};
      const series=seq(n,i=>{
        const a=i*Math.PI/12;
        return Math.cos(a)+harm*Math.sin(2*a)+noise*(2*rand()-1);
      });
      if($("shuffle").checked)for(let i=n-1;i>0;i--){const j=Math.floor(rand()*(i+1));[series[i],series[j]]=[series[j],series[i]];}
      const key=[tau,harm,noise,$("shuffle").checked].join();
      if(old!==key){
        P=series.map((x,i)=>[x,series[(i+tau)%n]]);
        res=TDA.rips(P,{metric:(a,b)=>+TDA.dist(a,b).toFixed(10)});
        old=key;
      }
      const max=Math.ceil(Math.max(...series.map(Math.abs))*10)/10+.2;
      const ax=axes(420,320,48,max,"Tiempo discreto","Valor",4,0,-max);
      const coords=i=>[ax.X(i),ax.Y(series[i%n])];
      put("signal",ax.svg+poly(seq(49,coords),blue,2)+circle(...coords(4),6,red)+circle(...coords(4+tau),5,green));
      const xy=([x,y])=>[202+128*x/max,151-128*y/max];
      let svg=line(52,151,353,151,pale,1.5)+line(202,7,202,295,pale,1.5);
      svg+=text(354,173,"x(t)",red)+text(219,15,"x(t + τ)",green,"start");
      for(const {v,t,dim} of res.ordered){
        if(t>s)break;
        if(dim===1)svg+=line(...xy(P[v[0]]),...xy(P[v[1]]),blue,1.1,'opacity=".56"');
      }
      P.forEach((p,i)=>svg+=circle(...xy(p),i===4?6:4.5,i===4?red:blue,'stroke="white" stroke-width="1"'));
      put("delays",svg);
      const B=res.bars.filter(a=>a.dim===1);
      const a=B[0];
      metrics([["Retardo",tau],["β₀",TDA.betti(res.bars,s,0)],["β₁",TDA.betti(res.bars,s,1)],["Persistencia máxima en H₁",a?fmt(a.d-a.b,4):0]]);
      note((a?`El intervalo más largo es [${fmt(a.b,4)}, ${fmt(a.d,4)}). `:"No hay barras positivas de H₁. ")+
        "Se dibujan las aristas. El cálculo incluye todos los triángulos. El punto naranja corresponde al par de muestras marcadas en la señal.");
    }
    const update=hook(draw);
    $("quarter").onclick=()=>{$("tau").value=6;update();};
    $("half").onclick=()=>{$("tau").value=12;update();};
  });
  if(tag==="golfo")run(()=>{
    const rad=Math.PI/180,R=6371;
    const all=window.golfo.map(([id,lon,lat,z,m])=>({id,lon,lat,z,m,
      xy:[(lon+112)*R*Math.cos(28.5*rad)*rad,(lat-28.5)*R*rad]}));
    function distance(a,b){
      const mode=$("mode").value;
      if(mode==="plana")return TDA.dist(a.xy,b.xy);
      const h=Math.sin((a.lat-b.lat)*rad/2)**2+Math.cos(a.lat*rad)*Math.cos(b.lat*rad)*Math.sin((a.lon-b.lon)*rad/2)**2;
      const s=2*R*Math.asin(Math.min(1,Math.sqrt(h)));
      return mode==="prof"?Math.hypot(s,a.z-b.z):s;
    }
    frame(range("mag","Magnitud mínima",4.5,5.7,.1,4.5)+range("scale","Conexión",0,280,.5,60," km")+
      select("mode","Distancia",[["plana","Plana local"],["geo","Gran círculo"],["prof","Superficie y profundidad"]])+
      check("tree","Mostrar el árbol completo",true)+
      `<div class="cluster">${btn("m1","4.5")}${btn("m2","5.0")}${btn("m3","5.2")}</div>
      <p class="small">Catálogo del USGS de 2000 a 2024. Las distancias usan una Tierra esférica de radio 6,371 km. La posición dibujada siempre usa la proyección plana local.</p>
      <a class="mini" href="../../datos/golfo.csv" download>Descargar CSV de origen</a>`,
      plot("map","Epicentros · ejes en kilómetros",390,350)+plot("curve","Componentes por escala",390,350),
      `<div class="legend"><span><i></i>Enlaces activos del árbol</span><span><i class="alt"></i>Última fusión</span></div><div class="cluster">${btn("last","Escala de conexión")}${btn("export","Descargar aristas")}</div>`);
    let P=[],edges=[],key="",exact=null;
    function draw(){
      const min=num("mag"),s=exact??num("scale"),mode=$("mode").value;
      $("scaleVal").value=fmt(s,3)+" km";
      if(key!==min+mode){
        P=all.filter(a=>a.m>=min);
        edges=TDA.mst(P,distance);
        key=min+mode;
      }
      const last=edges.at(-1);
      const ax=axes(390,350,300,300,"Este (km)","Norte (km)",4,-300,-300);
      const pos=i=>[ax.X(P[i].xy[0]),ax.Y(P[i].xy[1])];
      let chart=ax.svg;
      for (const e of edges){
        if(e.w<=s||$("tree").checked)chart+=line(...pos(e.i),...pos(e.j),e===last?red:e.w<=s?blue:"#9aaac0",e===last?2.6:1.55,e.w<=s?"":'stroke-dasharray="3 4"');
      }
      P.forEach((a,i)=>chart+=circle(...pos(i),2.6+.9*(a.m-4.5),i===last.i||i===last.j?red:ink,'stroke="white" stroke-width=".55"'));
      put("map",chart);
      const {svg,X,Y}=axes(390,350,280,Math.ceil(P.length/4)*4,"Escala (km)","β₀",4);
      const path=[[X(0),Y(P.length)]];
      edges.forEach(({w},i)=>path.push([X(w),Y(P.length-i)],[X(w),Y(P.length-i-1)]));
      path.push([X(280),Y(1)]);
      const n=P.length-edges.filter(e=>e.w<=s).length;
      put("curve",svg+poly(path,blue,2.5)+line(X(s),Y(0),X(s),29,green,1.5,'stroke-dasharray="4 4"')+circle(X(s),Y(n),5,green)+circle(X(last.w),Y(1),4,red));
      metrics([["Registros",P.length],["Componentes",n],["Última fusión",fmt(last.w,2)+" km"],["Aristas del árbol",edges.length]]);
      note(`La última arista conecta ${P[last.j].id} con ${P[last.i].id}. Las aristas discontinuas aún no están activas. El árbol recupera la conectividad a todas las escalas y omite los ciclos.`);
    }
    ["scale","mag","mode"].forEach(k=>$(k).oninput=()=>{exact=null;});
    const update=hook(draw);
    [4.5,5,5.2].forEach((m,i)=>$("m"+(i+1)).onclick=()=>{exact=null;$("mag").value=m;update();});
    $("last").onclick=()=>{exact=edges.at(-1).w;$("scale").value=exact;draw();};
    $("export").onclick=()=>download("arbol.csv","origen,destino,km,umbral_magnitud,distancia\n"+edges.map(e=>[P[e.i].id,P[e.j].id,e.w,num("mag"),$("mode").value].join(",")).join("\n")+"\n","text/csv");
  });
})();
