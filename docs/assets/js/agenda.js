/* El dato es una lista de intervalos de disponibilidad, nunca de preferencias. */
(function(){
  "use strict";
  const plans={P:["AB","AC","BC",""],Q:["A","B","C","ABC"]};
  const names={A:"Mapa",B:"Cálculo",C:"Decisión"};
  const keys=["A","B","C","AB","AC","BC","ABC"];
  function counts(slots){
    return Object.fromEntries(keys.map(face=>[face,slots.filter(slot=>[...face].every(x=>slot.includes(x))).length]));
  }
  function complex(slots,q,clique=false){
    const c=counts(slots),shown=keys.filter(k=>c[k]>=q);
    if(clique&&!shown.includes("ABC")&&["AB","AC","BC"].every(k=>shown.includes(k)))shown.push("ABC");
    return shown;
  }
  function clock(t){
    const sec=Math.min(360,Math.max(0,Math.floor(t)));
    return {index:Math.min(3,Math.floor(sec/90)),total:360-sec,left:sec===360?0:90-sec%90};
  }
  if(typeof module!=="undefined"){module.exports={plans,counts,complex,clock};return;}
  const {$,put,txt,num,blue,red,green,ink,pale,face,line,circle,text,select,btn,range,check,plot,frame,metrics,note,hook,run}=L;
  const fmt=t=>Math.floor(t/60)+":"+String(t%60).padStart(2,"0");
  let job;
  function view(id,q,clique,active){
    const plan=plans[id],H=complex(plan,q,clique),actual=counts(plan),color=id==="P"?blue:green;
    const pt={A:[181,185],B:[91,303],C:[271,303]};
    let out="";
    for(let j=0;j<4;j++){
      const x=54+77*j;
      out+=text(x+33,16,fmt(90*j),ink,"middle",13);
      if(j===active)out+='<rect x="'+(x-2)+'" y="21" width="72" height="119" rx="9" fill="none" stroke="'+red+'" stroke-width="2.5"/>';
      Object.keys(pt).forEach((k,i)=>{
        const on=plan[j].includes(k),y=27+37*i;
        if(j===0)out+=text(25,y+22,k,ink,"middle",16);
        out+='<rect x="'+(x+4)+'" y="'+y+'" width="60" height="31" rx="5" fill="'+(on?color:"#eef2fa")+'"/>';
        if(on)out+=text(x+34,y+22,k,"white","middle",17);
      });
    }
    if(H.includes("ABC"))out+=face(Object.values(pt),color,.19);
    for(const k of ["AB","AC","BC"])out+=line(...pt[k[0]],...pt[k[1]],H.includes(k)?color:pale,H.includes(k)?3.5:1.2,H.includes(k)?"":'stroke-dasharray="3 5"');
    for(const [k,[x,y]] of Object.entries(pt)){
      const on=H.includes(k);
      out+=circle(x,y,18,on?color:"#e8edfa")+text(x,y+6,k,on?"white":ink,"middle",17);
    }
    const msg=H.includes("ABC")?(actual.ABC>=q?"Cara observada":"Cara añadida"):H.includes("AB")?"Contorno":H.length?"Tres vértices":"Sin vértices";
    out+=text(181,268,H.includes("ABC")?"ABC":"",color,"middle",17);
    out+=text(181,353,msg,clique&&!actual.ABC&&H.includes("ABC")?red:ink,"middle",17);
    put("plan"+id,out);
    $("plan"+id).setAttribute("aria-label","Agenda "+id+", tramos "+plan.map(x=>x||"pausa").join(", ")+". "+msg+".");
  }
  run(()=>{
    clearInterval(job);job=null;
    frame(
      range("support","Mínimo de tramos comunes",1,4,1,1)+
      check("cliques","Completar las cliques del grafo",false)+
      '<p class="small">Cada columna dura 90 segundos. Las marcas grises indican ausencias. A · Mapa, B · Cálculo, C · Decisión.</p>'+
      select("plan","Mesa de seis minutos",[["P","P · Pares y pausa"],["Q","Q · A, B, C y ABC"]])+
      '<div class="slot-clock"><div id="moment" role="status"></div><div id="countdown" role="timer"></div><p id="openTasks"></p></div>'+
      '<div class="cluster">'+btn("go","Iniciar",true)+btn("halt","Terminar")+ '</div>'+
      '<p class="small">El reloj es opcional. Puedes pausarlo o dejar el tiempo libre. No se recopilan opiniones.</p>',
      plot("planP","P · AB, AC, BC, pausa",362,370)+plot("planQ","Q · A, B, C, ABC",362,370),
      '<p class="small">El complejo muestra las coincidencias de la agenda completa. El marco naranja indica el tramo en curso. Una tarea abierta se puede consultar, sin obligación de usarla.</p>'
    );
    let elapsed=0,since=0,phase="ready",previous="";
    const stop=()=>{clearInterval(job);job=null;};
    const draw=()=>{
      const q=num("support"),clique=$("cliques").checked,which=$("plan").value;
      const now=clock(elapsed+(phase==="play"?(performance.now()-since)/1000:0));
      if(!now.total&&phase==="play"){phase="done";stop();}
      const running=phase==="play"||phase==="paused",current=running?now.index:-1;
      const label=phase==="ready"?"Antes de empezar":phase==="done"?"Mesa cerrada":(phase==="paused"?"Pausa":"Agenda "+which)+" · "+(now.index+1)+" / 4";
      if($("moment").textContent!==label)txt("moment",label);
      txt("countdown",phase==="done"?"Fin":running?fmt(now.left):"6:00");
      const slot=plans[which][now.index];
      txt("openTasks",phase==="done"?"Tiempo libre":(running?"":"Primero · ")+([...slot].map(x=>names[x]).join(" + ")||"Descanso"));
      txt("go",phase==="play"?"Pausar":phase==="paused"?"Continuar":phase==="done"?"Otra vez":"Iniciar");
      $("plan").disabled=running;$("halt").disabled=!running;
      const key=[which,current,q,clique].join("/");
      if(key===previous)return;
      previous=key;
      for(const id of ["P","Q"])view(id,q,clique,id===which?current:-1);
      metrics([["Cada tarea","3 min"],["Cada par","90 s"],["ABC en P","0 s"],["ABC en Q","90 s"]]);
      note(q>2?"Ninguna tarea abarca tantos tramos.":q===2?"Cada tarea aparece dos veces. Ningún par coincide durante tres minutos.":clique?"Ambos grafos admiten el triángulo. Solo en Q existe un momento con las tres tareas abiertas.":"Los mismos pares forman un contorno en P y delimitan una cara llena en Q. ¿Qué trabajo necesita de verdad el encuentro de tres?");
    };
    $("go").onclick=()=>{
      if(phase==="play"){elapsed+=(performance.now()-since)/1000;phase="paused";stop();}
      else{if(phase!=="paused")elapsed=0;since=performance.now();phase="play";job=setInterval(draw,250);}
      draw();
    };
    $("halt").onclick=()=>{stop();phase="done";draw();};
    hook(draw);
  });
})();
