/* Grafos de la torre y de Shrikhande. Se usa la distancia de camino mínimo, no el dibujo. */
(function(){
  "use strict";
  const {$,num,put,txt,fmt,blue,red,green,ink,pale,colors,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  function adjacency(i,j,rook){
    if(i===j)return false;
    const dx=(Math.floor(i/4)-Math.floor(j/4)+4)%4,dy=(i-j+16)%4;
    return rook?dx===0||dy===0:([1,3].includes(dx)&&[0,dx].includes(dy))||(dx===0&&[1,3].includes(dy));
  }
  function build(rook){
    const adj=(i,j)=>adjacency(i,j,rook);
    const V=seq(16,i=>i),edges=[],faces=[],cells=[];
    for(const i of V)for(let j=0;j<i;j++)if(adj(i,j)){
      edges.push([i,j]);
      for(let k=0;k<j;k++)if(adj(i,k)&&adj(j,k)){
        faces.push([i,j,k]);
        for(let l=0;l<k;l++)if(adj(i,l)&&adj(j,l)&&adj(k,l))cells.push([i,j,k,l]);
      }
    }
    const {pairs}=TDA.reduceComplex([...V.map(i=>[[i],0]),...[...edges,...faces,...cells].map(v=>[v,1])]);
    const b=seq(3,k=>TDA.betti(pairs,1,k));
    return {adj,V,edges,faces,cells,b};
  }
  run(()=>{
    const groups=[build(true),build(false)];
    frame(select("view","Información visible",[["base","Grados y distancias"],["h","Añadir homología"],["local","Examinar una vecindad"]])+
      range("vertex","Vértice observado",0,15,1,0)+
      range("scale","Escala de Rips",0,2,.25,1)+
      check("graph","Estudiar solo el grafo")+
      btn("relabel","Cambiar el dibujo")+
      `<p class="small">Los vértices se colocan sobre un círculo solo para dibujarlos. Las longitudes del dibujo no intervienen en el cálculo. Para examinar los vecinos usa escala 1.</p>`,
      plot("tower","Torre · tablero de 4 × 4",380,350)+plot("shrikhande","Shrikhande · coordenadas módulo 4",380,350),
      '<div id="compare" class="tablebox"></div>');
    let offset=0;
    function draw(){
      const s=num("scale"),graph=$("graph").checked,mode=$("view").value,v=num("vertex");
      const local=mode==="local";
      $("vertex").disabled=!local;
      const b=groups.map(g=>{
        if(s<1)return[16,0,0];
        if(graph)return s<2?[1,33,0]:[1,105,0];
        return s<2?g.b:[1,0,0];
      });
      const table=[
        ["Aristas",...groups.map(g=>s<1?0:s<2?g.edges.length:120)],
        ["Pares a distancia 1 en el grafo original",48,48],
        ["Pares a distancia 2 en el grafo original",72,72],
        ["Triángulos del grafo original",32,32],
      ];
      if(mode!=="base")for(let i=0;i<3;i++)table.push([["β₀","β₁","β₂"][i],b[0][i],b[1][i]]);
      if(local)table.push(["Camarillas de cuatro en el grafo original",...groups.map(g=>g.cells.length)],["Vecindad abierta original","2 triángulos","1 ciclo de 6"]);
      groups.forEach((g,index)=>{
        const pos=i=>{
          const a=2*Math.PI*((i*[1,5,7,3][offset]+offset)%16)/16-Math.PI/2;
          return [190+139*Math.cos(a),175+139*Math.sin(a)];
        };
        const neigh=i=>g.adj(v,i);
        let svg="";
        for(let j=0;j<16;j++)for(let i=0;i<j;i++){
          if(s<(g.adj(i,j)?1:2))continue;
          const selected=local&&s<2&&neigh(i)&&neigh(j);
          svg+=line(...pos(i),...pos(j),selected?red:local&&s<2&&(i===v||j===v)?blue:"#8299c9",selected?3.6:1.5,selected?"":'opacity=".72"');
        }
        for(const i of g.V){
          const [x,y]=pos(i);
          svg+=circle(x,y,local&&i===v?9:6,local&&neigh(i)?red:local&&i===v?green:blue,'stroke="white" stroke-width="1"');
          svg+=text(190+(x-190)*1.14,180+(y-175)*1.14,i);
        }
        put(index?"shrikhande":"tower",svg);
      });
      put("compare",`<table><thead><tr><th>Medida</th><th>Torre</th><th>Shrikhande</th></tr></thead><tbody>${table.map(row=>'<tr>'+row.map(x=>'<td>'+x+'</td>').join("")+'</tr>').join("")}</tbody></table>`);
      metrics([["Vértices por red",16],["Grado original",6],["Distancia máxima original",2],["Escala",s]]);
      note(mode==="base"?"Los resúmenes mostrados coinciden. Anticipa si la homología también coincidirá.":
        graph?"Al quitar todas las caras, la dimensión del espacio de ciclos de un grafo solo depende de sus números de vértices, aristas y componentes.":
        local?"En el grafo original, los vecinos naranjas forman dos triángulos en la torre y un ciclo de longitud seis en Shrikhande. Un control local basta para distinguirlos.":
        "Para 1 ≤ s < 2, el complejo de cliques conserva la diferencia. A escala 2 ambos complejos son símplices completos.");
    }
    const update=hook(draw);
    $("relabel").onclick=()=>{offset=(offset+1)%4;update();};
  });
})();
