(function(){
  "use strict";
  const {$,num,put,txt,fmt,blue,red,green,ink,pale,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  const generator=(seed)=>()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296;};
  run(()=>{
    const cases=[["secret","Al azar"],["a","A · corona, registro completo"],["b","B · disco, registro parcial"]];
    const tests=[["more","Tomar 40 puntos registrados"],["trials","Consultar el total de intentos"],["cal","Inyectar una señal en el centro"]];
    frame(
      `<p class="small">Una persona administra el sensor. Otra solo ve lo que este registra. Intercambien papeles al reiniciar.</p>`+
      range("seed","Semilla",1,999,1,27)+range("n","Registros",8,36,1,24)+
      select("case","Para quien administra el sensor",cases)+btn("start","Cerrar el registro",true)+
      select("test","Una consulta adicional",tests)+btn("ask","Gastar la consulta")+btn("unmask","Revelar el mecanismo"),
      plot("observed","Datos entregados al equipo",360,345)+plot("other","Fuente y proceso de registro",360,345),
      `<p class="small" id="extras"></p><div class="cluster">${btn("save","CSV observado")}</div>`);
    let locked=false,reveal=false,purchase="",world="a",accepted=[],skipped=[],records=[];
    function sample(){
      const seed=num("seed"),rng=generator(seed),reject=generator(seed+112489);
      accepted=[];skipped=[];records=[];
      function p(r,u){return [r*Math.cos(u),r*Math.sin(u)];}
      for(let i=0;i<num("n")+40;i++){
        const dot=p(Math.sqrt(.25+.75*rng()),2*Math.PI*rng());
        accepted.push(dot);
        if(i<num("n")){
          if(world==="b")while(reject()<.25)skipped.push(p(.5*Math.sqrt(reject()),2*Math.PI*reject()));
          records.push(dot);
        }
      }
    }
    function draw(){
      sample();
      const pts=purchase==="more"?accepted:records;
      const map=([x,y])=>[180+144*x,171-144*y];
      const outline=circle(180,171,144,"#f7f9ff",'stroke="#9babc9" stroke-width="1.4"')+
        line(25,171,335,171,pale,1)+line(180,16,180,326,pale,1);
      const dots=pts.map((p,i)=>circle(...map(p),4.8,i<records.length?blue:green,'stroke="white" stroke-width="1.2"')).join("");
      put("observed",outline+dots);
      let hidden=circle(180,171,144,"#f4f6fc",'stroke="#9babc9" stroke-width="1.4" stroke-dasharray="5 5"')+
         text(180,144,"¿Qué falta aquí?",ink,"middle",20)+
         text(180,176,"A · El fenómeno tiene un hueco.",blue)+text(180,201,"B · El sensor omite el centro.",red);
      if(reveal){
        hidden=circle(180,171,144,"#e0eaff",'stroke="#9babc9"')+
          circle(180,171,72,world==="a"?"white":"#ffe2d6",'stroke="#c64312" stroke-dasharray="5 4"')+dots+
          skipped.map(p=>circle(...map(p),4,red)).join("");
        hidden+=text(180,340,world==="a"?"A · Soporte en corona":"B · Soporte en disco",ink);
      }else if(purchase==="cal"){
        hidden=outline+circle(180,171,7,world==="a"?green:red)+text(180,210,world==="a"?"Señal aceptada":"Señal rechazada",ink);
      }
      put("other",hidden);
      metrics([["Registros visibles",pts.length],["Radio mínimo",fmt(Math.min(...pts.map(p=>Math.hypot(...p))),3)],
        ["Intentos iniciales",purchase==="trials"||reveal?num("n")+skipped.length:"?"],["Consultas restantes",purchase?0:1]]);
      let msg=locked?"La otra persona elige una sola consulta y anticipa los resultados en A y B.":"Elige un mundo o deja que se sortee. Al cerrar, oculta la selección y entrega el control a otra persona.";
      if(purchase==="more")msg="Los puntos verdes también pasaron el filtro. Con los registros aceptados, los dos mecanismos tienen la misma ley.";
      if(purchase==="trials")msg=skipped.length?"Hubo descartes. Bajo estas dos reglas ideales, eso descarta el mundo A.":`No hubo descartes. En B la probabilidad de registrar los ${num("n")} primeros intentos es ${(100*.75**num("n")).toPrecision(3)} %. Es pequeña, pero positiva.`;
      if(purchase==="cal")msg="La consulta inyecta una señal de prueba en la entrada del sensor, aunque el fenómeno no la produzca. A la acepta y B la bloquea.";
      if(reveal)msg+=world==="a"?" En A se observa la corona completa en el sentido de que todos los intentos quedan registrados.":" En B los puntos naranjas son intentos descartados de la muestra inicial.";
      note(msg);
      txt("extras",reveal?"Con la misma semilla, alterna entre A y B al reiniciar. Se acoplan los registros aceptados para que coincidan punto a punto. Esta igualdad es una construcción del ejemplo.":"");
      for (const key of ["case","n","seed","start"])$(key).disabled=locked;
      $("ask").disabled=!locked||!!purchase;
      $("test").disabled=!locked||!!purchase;
      $("unmask").disabled=!purchase||reveal;
    }
    $("start").onclick=()=>{
      world=$("case").value==="secret"?(Math.random()<.5?"a":"b"):$("case").value;
      $("case").value="secret";$("case").parentElement.hidden=true;
      locked=true;draw();$("test").focus();
    };
    $("ask").onclick=()=>{purchase=$("test").value;draw();};
    $("unmask").onclick=()=>{reveal=true;draw();};
    $("save").onclick=()=>download("registro.csv","x,y\n"+(purchase==="more"?accepted:records).map(p=>p.join(",")).join("\n")+"\n","text/csv");
    hook(draw);
  });
})();
