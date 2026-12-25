/* Seis diagramas por grupo. Se preservan ambas distribuciones marginales.
 * La separación exacta se obtiene en puntos de quiebre de las tiendas. */
(function(root){
  "use strict";
  const T=typeof module!=="undefined"?require("./topologia.js"):root.TDA;
  function group(h,d){
    if(!Number.isInteger(h)||h<0||h>3||!Number.isFinite(d)||d<0||d>4)throw new Error("Revisa coexistencia y separación.");
    return Array.from({length:6},(_,i)=>{
      const A=i<3,B=i<h||(i>=3&&i<6-h);
      return [...(A?[{b:0,d:2}]:[]),...(B?[{b:d,d:d+2}]:[])];
    });
  }
  function mean(G,x,k){return G.reduce((v,bars)=>v+(T.landscape(bars,x)[k-1]??0),0)/G.length;}
  function knots(d){return [...new Set([0,1,2,d,d+1,d+2,1+d/2,6])].sort((a,b)=>a-b);}
  function stats(G){
    return [G.filter(b=>b.length).length,G.filter(b=>b.length===2).length,G.reduce((a,b)=>a+b.length,0)];
  }
  const api={group,mean,knots,stats};
  if(typeof module!=="undefined"){module.exports=api;return;}
  root.Promedios=api;
  const {$,put,num,fmt,blue,red,green,ink,pale,line,poly,text,select,btn,range,check,plot,frame,metrics,note,hook,run}=L;
  run(()=>{
    frame(
      select("use","Qué contar",[
        ["0","Sitios con barras"],
        ["1","Sitios con ambas"],
        ["2","Total de barras"]
      ])+
      range("joint","Unidades con ambas en B",0,3,1,3)+range("delay","Inicio de la segunda barra",0,4,.1,4)+
      range("layer","Capa del panorama",1,2,1,1)+
      check("blind","Mostrar solo los panoramas medios",false)+
      '<div class="cluster">'+btn("separate","Separadas")+btn("overlap","Superpuestas")+'</div>'+
      '<p class="small">Piensa en una unidad por sitio. En A, tres sitios tienen la primera barra y otros tres la segunda. En B se puede cambiar su reparto. Son escalas de filtración, no fechas.</p>',
      plot("units","Una fila por unidad de observación",370,324)+plot("means","Promedio de la capa seleccionada",370,324),
      '<div id="counts" class="tablebox"></div><p class="small">Una tienda por intervalo. Las ordenadas de las seis unidades se promedian capa por capa. Las capas superiores a dos son cero.</p>'
    );
    const draw=()=>{
      const h=num("joint"),d=num("delay"),k=num("layer"),target=num("use");
      const blind=$("blind").checked,G=[group(0,d),group(h,d)],S=G.map(stats),xs=knots(d);
      let chart="",bars="";
      const X=x=>42+48*x,Y=y=>267-340*y;
      for(const v of [0,.25,.5]){
        chart+=line(42,Y(v),333,Y(v),pale,1)+text(35,Y(v)+4,fmt(v),ink,"end",13);
      }
      for(let x=0;x<=6;x++)chart+=text(X(x),287,x,ink,"middle",14);
      chart+=text(330,311,"Escala",ink,"end",14)+text(40,27,"A  continua",blue,"start",15)+text(331,27,"B  discontinua",red,"end",15);
      const values=G.map(g=>xs.map(x=>mean(g,x,k))),delta=Math.max(...xs.map((_,i)=>Math.abs(values[0][i]-values[1][i])));
      for(let j=0;j<2;j++){
        const p=xs.map((x,i)=>[X(x),Y(values[j][i])]);
        if(!j)chart+=poly(p,blue,5);
        else chart+='<polyline points="'+p.map(v=>v.join(",")).join(" ")+'" fill="none" stroke="'+red+'" stroke-width="3" stroke-dasharray="8 6"/>';
      }
      chart+=text(187,61,"Capa "+k+"  ·  "+(delta<1e-10?"medias idénticas":"medias distintas"),ink,"middle",16);
      for(let col=0;col<2;col++){
        const u=x=>33+col*177+x*23;
        bars+=text(u(3),24,col===0?"Grupo A":"Grupo B",col?red:blue,"middle",16);
        for(let i=0;i<6;i++){
          const y=55+36*i;
          bars+=text(u(0)-10,y+5,i+1,ink,"end",14)+line(u(0),y,u(6),y,pale,1);
          if(!G[col][i].length)bars+=text(u(3),y+5,"vacío",ink,"middle",13);
          G[col][i].forEach((v,r)=>{
            const which=(i<3&&r===0);
            const yy=y+(G[col][i].length===2?(r?5:-5):0);
            bars+=line(u(v.b),yy,u(v.d),yy,which?green:ink,4);
          });
        }
        for(const x of [0,2,4,6])bars+=text(u(x),271,x,ink,"middle",14);
      }
      bars+=text(184,301,"[0, 2)   y   ["+fmt(d)+", "+fmt(d+2)+")",ink,"middle",15);
      put("means",chart);
      put("units",blind?text(185,150,"Reparto oculto",ink,"middle",18)+text(185,184,"¿Qué podría variar?",blue,"middle",17):bars);
      $("units").setAttribute("aria-label",blind?"Reparto oculto.":"Barras por unidad. "+S.map((x,i)=>(i?"B":"A")+" tiene "+x[0]+" unidades con barras y "+x[1]+" con dos.").join(" "));
      $("means").setAttribute("aria-label","Capa "+k+". Máxima diferencia absoluta de las medias "+fmt(delta,4)+".");
      const vals=S.map(s=>s[target]);
      metrics([["Capa",k],["Máx. diferencia",fmt(delta,4)],["Recuento A",blind?"?":vals[0]],["Recuento B",blind?"?":vals[1]]]);
      $("counts").hidden=blind;
      put("counts",blind?"":'<table><caption>La pregunta determina qué contar</caption><thead><tr><th>Grupo</th><th>Con alguna</th><th>Con ambas</th><th>Total de barras</th></tr></thead><tbody>'+S.map((row,i)=>'<tr><th scope="row">'+(i?"B":"A")+'</th>'+row.map(x=>'<td>'+x+'</td>').join("")+'</tr>').join("")+'</tbody></table>');
      note(blind?"¿Las curvas bastan para lo que tu colega quiere saber? Desmarca la casilla para ver los recuentos.":(vals[0]===vals[1]?"La pregunta elegida da la misma respuesta en ambos grupos.":"La pregunta elegida separa a los grupos.")+
        (d>=2?" Con soportes interiores disjuntos, el panorama medio no cambia al redistribuir las barras.":h>0?" Donde las dos tiendas son positivas, la coexistencia distribuye altura entre dos capas.":" Las barras se distribuyen igual en los dos grupos."));
    };
    const update=hook(draw);
    $("separate").onclick=()=>{$("delay").value=4;$("joint").value=3;update();};
    $("overlap").onclick=()=>{$("delay").value=1;$("joint").value=3;update();};
  });
})(globalThis);
