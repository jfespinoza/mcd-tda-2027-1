/* Dos análisis regionales. Los datos y los supuestos se documentan junto a los CSV. */
(function() {
  "use strict";
  const {$,tag,num,put,txt,fmt,blue,red,green,ink,attr,circle,line,poly,text,seq,
         range,check,select,btn,plot,frame,metrics,note,hook,axes,download,run}=L;
  const sum=xs=>xs.reduce((a,b)=>a+b,0);
  const mean=xs=>sum(xs)/xs.length;
  if(tag==="cabeceras")run(()=>{
    const rad=Math.PI/180;
    const P=window.cabeceras.map(([id,name,lon,lat,p,m])=>({id,name,lon,lat,p,m,
        x:(lon+111.6)*111.195*Math.cos(29.5*rad),y:(lat-29.5)*111.195}));
    function geo(a,b) {
      const hav=Math.sin((a.lat-b.lat)*rad/2)**2+
         Math.cos(a.lat*rad)*Math.cos(b.lat*rad)*Math.sin((a.lon-b.lon)*rad/2)**2;
      return 12742*Math.asin(Math.min(1,Math.sqrt(hav)));
    }
    const tree=TDA.mst(P,geo);
    P.forEach((a,i)=>{
      const first=P.map((b,j)=>[i===j?Infinity:geo(a,b),j]).sort((a,b)=>a[0]-b[0])[0];
      a.dist=first[0];a.near=first[1];
    });
    const options=P.map((a,i)=>[i,attr(a.name)]).sort((a,b)=>a[1].localeCompare(b[1],"es"));
    frame(
      range("scale","Distancia máxima",0,200,1,40," km")+select("site","Cabecera en foco",options)+
      check("impute","Imputar el municipio completo")+
      `<div class="cluster">${btn("local","40 km")}${btn("wide","100 km")}</div>
       <p class="small">INEGI · 72 cabeceras de Sonora. Coordenadas de referencia y población del Censo 2020. La distancia es de gran círculo. Las aristas del árbol conservan la conectividad.</p>
       <a class="mini" href="../../datos/cabeceras.csv" download>Descargar CSV</a>`,
      plot("sites","Cabeceras · posición relativa en km",370,375)+plot("shares","Porcentajes en vértices aislados",400,375),
      `<div class="legend"><span><i></i>Con vecina</span><span><i class="alt"></i>Sin vecina</span></div>
      <p id="focusinfo" class="small"></p><details><summary>Detalle de las localidades sin vecina</summary><div class="tablebox" id="detail"></div></details>
      <div class="cluster">${btn("csv","Descargar los indicadores")}</div>`);
    $("site").value=P.findIndex(a=>a.name==="Hermosillo");
    const Xs=[...new Set(P.map(a=>a.dist))].sort((a,b)=>a-b);
    let rows=[];
    function draw(){
      const s=num("scale"),i=num("site"),imp=$("impute").checked;
      const weight=a=>imp?a.m:a.p,total=sum(P.map(weight));
      const A=axes(370,375,360,360,"Este (km)","Norte (km)",4,-360,-360);
      const pos=j=>[A.X(P[j].x),A.Y(P[j].y)];
      let points=A.svg;
      for (const e of tree) if(e.w<=s)points+=line(...pos(e.i),...pos(e.j),blue,1.3);
      const focus=P[i];
      points+=line(...pos(i),...pos(focus.near),green,2,'stroke-dasharray="4 4"');
      points+=circle(...pos(i),10,"none",`stroke="${green}" stroke-width="2.5"`);
      P.forEach((a,j)=>{points+=circle(...pos(j),a.dist>s?4.1:3.3,a.dist>s?red:blue,'stroke="white" stroke-width=".65"');});
      put("sites",points);
      const solo=P.filter(a=>a.dist>s).sort((a,b)=>b.dist-a.dist);
      txt("focusinfo",`El círculo verde señala ${focus.name}. Su vecina más cercana es ${P[focus.near].name}, a ${fmt(focus.dist)} km. ${imp?"Cada punto recibe toda la población municipal, incluso quienes viven fuera de la cabecera.":"Los pesos cuentan únicamente a quienes residen en las 72 cabeceras."}`);
      const B=axes(400,375,200,100,"Distancia máxima (km)","Porcentaje",4);
      let graph=B.svg;
      const stats=t=>{
        const Z=P.filter(a=>a.dist>t);
        return [t,P.length-tree.filter(e=>e.w<=t).length,Z.length,100*Z.length/P.length,100*sum(Z.map(weight))/total];
      };
      rows=seq(201,j=>stats(j));
      const [,b0,n,pct,pop]=stats(s);
      for(const [k,c] of [[3,blue],[4,red]]){
        let last=100;
        const steps=[[B.X(0),B.Y(last)]];
        for (const x of Xs){
          steps.push([B.X(x),B.Y(last)]);
          last=stats(x)[k];
          steps.push([B.X(x),B.Y(last)]);
        }
        steps.push([B.X(200),B.Y(0)]);
        graph+=poly(steps,c,2.4)+circle(B.X(s),B.Y(stats(s)[k]),4,c);
      }
      graph+=line(B.X(s),B.Y(0),B.X(s),B.Y(100),green,1.6,'stroke-dasharray="4 4"');
      graph+=text(376,49,"Cabeceras",blue,"end",15)+text(376,70,"Habitantes",red,"end",15);
      put("shares",graph);
      metrics([["Componentes",b0],["Sin vecina",n+" / 72"],["Cabeceras",fmt(pct)+" %"],["Habitantes",fmt(pop)+" %"]]);
      note(`${sum(solo.map(weight)).toLocaleString("es-MX")} de ${total.toLocaleString("es-MX")} habitantes según el peso elegido. La falta de una vecina a esta escala no significa falta de servicios.`);
      put("detail",solo.length?`<table><thead><tr><th>Cabecera</th><th>Vecina más cercana</th><th>km</th><th>Peso</th></tr></thead><tbody>${solo.map(a=>`<tr><td>${attr(a.name)}</td><td>${attr(P[a.near].name)}</td><td>${fmt(a.dist)}</td><td>${weight(a)}</td></tr>`).join("")}</tbody></table>`:"<p>Todos los puntos tienen al menos una vecina.</p>");
    }
    const update=hook(draw);
    $("local").onclick=()=>{$("scale").value=40;update();};
    $("wide").onclick=()=>{$("scale").value=100;update();};
    $("csv").onclick=()=>download("cabeceras-escala.csv","km,componentes,aisladas,porcentaje_puntos,porcentaje_"+($("impute").checked?"poblacion_municipal":"poblacion_cabeceras")+"\n"+rows.map(row=>row.join(",")).join("\n")+"\n","text/csv");
  });
  if(tag==="temperatura")run(()=>{
    const periodos=[2010,2014,2018,2022].map(n=>[n,n+"–"+(n+3)]);
    frame(
      select("start","Periodo de cuatro años",periodos)+
      select("value","Resumen mensual",[[1,"Media de temperaturas"],[2,"Media de máximas diarias"],[3,"Media de mínimas diarias"]])+
      range("delay","Retardo τ",1,12,1,3," meses")+
      check("center","Restar la media de cada mes")+
      check("count","Comparar siempre 36 pares")+
      `<div class="cluster">${btn("q","3 meses")}${btn("h","6 meses")}</div>
      <p class="small">NASA POWER · 29.10° N, 110.96° O. Se promedian los días de cada mes. La referencia estacional se obtiene del mismo bloque. Es un análisis descriptivo.</p>
      <a class="mini" href="../../datos/temperatura.csv" download>Descargar CSV diario</a>`,
      plot("months","48 meses consecutivos · °C",400,354)+plot("curve","Nube de retardos · °C",361,366),
      `<div class="legend"><span><i></i>Pares de meses</span><span><i class="alt"></i>Ejemplo en los dos paneles</span></div>
       <div class="cluster">${btn("export","Descargar pares")}</div>`);
    $("start").value="2022";
    let rows=[];
    function draw(){
      const start=num("start"),variable=num("value"),delay=num("delay");
      const block=window.temperatura.filter(a=>+a[0].slice(0,4)>=start&&+a[0].slice(0,4)<start+4);
      const raw=block.map(a=>a[variable]);
      const pattern=seq(12,i=>mean(seq(4,j=>raw[j*12+i])));
      const series=raw.map((x,i)=>x-($("center").checked?pattern[i%12]:0));
      const count=$("count").checked?36:48-delay;
      const P=seq(count,i=>[series[i],series[i+delay]]);
      const {bars}=TDA.rips(P);
      const B=bars.filter(a=>a.dim===1);
      const max=B.length?B[0].d-B[0].b:0;
      const minY=4*Math.floor(Math.min(...series)/4),maxY=4*Math.ceil(Math.max(...series)/4);
      const a=axes(400,354,48,maxY,"Mes desde el inicio","°C",4,0,minY);
      const j=6;
      let chart=a.svg+poly(series.map((x,i)=>[a.X(i),a.Y(x)]),blue,2.2);
      for(const k of [j,j+delay])chart+=circle(a.X(k),a.Y(series[k]),5.3,red,'stroke="white"');
      put("months",chart);
      const d=axes(361,366,maxY,maxY,"Mes t (°C)","Mes t + τ (°C)",4,minY,minY);
      const pos=i=>[d.X(P[i][0]),d.Y(P[i][1])];
      let dots=d.svg;
      P.forEach((p,i)=>dots+=circle(...pos(i),4.2,blue,'opacity=".78" stroke="white" stroke-width=".8"'));
      dots+=circle(...pos(j),5.5,red,'stroke="white" stroke-width="1.2"');
      put("curve",dots);
      metrics([["Pares",count],["Barras de H₁",B.length],["Mayor vida",fmt(max,3)+" °C"],["Retardo",delay+" meses"]]);
      note(`En naranja, ${block[j][0]} y ${block[j+delay][0]}. ${B.length?("La barra más larga de Rips por diámetro es ["+fmt(B[0].b,3)+", "+fmt(B[0].d,3)+") °C."):"No hay barras positivas de grado uno."} Los ejes se ajustan a cada serie. Compara valores en °C.`);
      rows=P.map(([x,y],i)=>[block[i][0],block[i+delay][0],x,y,variable,Number($("center").checked)]);
    }
    const update=hook(draw);
    $("q").onclick=()=>{$("delay").value=3;update();};
    $("h").onclick=()=>{$("delay").value=6;update();};
    $("export").onclick=()=>download("retardos.csv","fecha_t,fecha_t_tau,x,y,variable_1media_2max_3min,centrado\n"+rows.map(row=>row.join(",")).join("\n")+"\n","text/csv");
  });
})();
