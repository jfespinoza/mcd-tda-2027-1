/* Guion opcional en memoria. No hay cuentas, entregas ni registro de actividad. */
(function(){
  "use strict";
  const $=id=>document.getElementById(id);
  const steps=[
    ["Abrir la consulta","00–02 min","¿Qué decisión sí puedes cambiar?",
      "Explica el problema y una restricción sin adelantar el resultado. Quien escucha piensa qué necesitaría saber para tomar una decisión propia. Puede decir que no tiene un uso en mente. Comparte únicamente lo que quieras.",
      "Solo la pregunta que quieres compartir"],
    ["Preguntar","02–08 min","¿Qué preguntarías como usuario?",
      "Escuchen un proyecto a la vez. En pareja hay tres minutos por consulta y en trío dos. Antes de que el autor explique la figura, di qué querrías decidir con ella. Si no la usarías, puedes explicarlo. Busquen una comprobación que quepa en doce minutos, si tiene sentido.",
      "Pregunta o uso posible, sin datos ajenos"],
    ["Probar una idea","08–20 min","¿En qué vas a invertir estos doce minutos?",
      "Vuelve a tu propia pregunta. Elige la sugerencia que recibiste, modifícala o descártala. Trabaja en algo que de verdad usarías. Si ejecutar el cálculo lleva horas, prueba un caso límite, busca una fuente o inicia la corrida y comprueba una condición de entrada.",
      "Qué elegí y qué ocurrió en mi investigación"],
    ["Devolver la lectura","20–28 min","¿Reconoces lo que entendí de tu propuesta?",
      "Comparte con quien te ayudó el uso que hiciste de su idea. Dale oportunidad de corregir tu interpretación. Puedes sostener la decisión inicial y puedes discrepar. En trío, reserven dos minutos y cuarenta segundos por persona. En pareja, cuatro minutos.",
      "Qué mantengo, qué acoto y qué desacuerdo queda"],
    ["Regresar al texto","28–30 min","¿Qué frase puedes escribir ahora?",
      "Corrige tu texto, tu código o la próxima pregunta solo si tiene sentido. Conserva cualquier incertidumbre real. Otro día, ante una dificultad parecida, decide qué parte de la estrategia usarías de nuevo. Puedes dejar esta página en blanco.",
      "Una frase para mi trabajo o algo que quiero volver a pensar"]
  ];
  const samples={
    sensor:[
      "¿Debo eliminar el registro central antes de calcular H₁? Puedo usar las posiciones, pero desconozco el historial del equipo.",
      "Compara el corte por distancia al segundo vecino con la diagonal de grado dos. ¿Y si la anomalía se registra tres veces?",
      "En el laboratorio de densidad, con k = 2 y t = 0.85, el corte fijo aparta un punto central aislado. Al probar tres puntos juntos, los conserva.",
      "Mi colega proponía estudiar la sensibilidad al filtro. Interpreté su comentario como autorización para borrar datos. Son decisiones diferentes.",
      "La barra depende de la regla de inclusión. Las coordenadas disponibles no permiten determinar si el registro fue una falla."
    ],
    temps:[
      "Mi modelo acierta en ventanas de una estación. ¿Puedo prometer el mismo resultado en una estación nueva?",
      "Busca estaciones repetidas en entrenamiento y validación. Si hay coincidencias, contrasta una partición por estación.",
      "Unimos los identificadores permitidos de ambas particiones. La revisión del cruce es rápida aunque todavía falte entrenar de nuevo.",
      "Mi colega preguntaba por extrapolación espacial. Yo había respondido sobre el futuro de una serie conocida. Necesitamos definir quién usará el modelo.",
      "Si la partición mezcla estaciones, el resultado obtenido no estima por sí solo la capacidad de generalizar a otras estaciones."
    ],
    means:[
      "Hay seis barras por grupo. ¿Alcanza ese dato para planear una visita por sitio con actividad?",
      "Elige en el laboratorio las barras separadas y cambia cuántos sitios tienen las dos. Comprueba si necesitas las etiquetas de sitio.",
      "En el caso inicial conté seis sitios en A y tres en B. Las curvas medias coinciden a todas las escalas.",
      "Entendí que cada barra exigía una visita. Mi colega necesita visitar una sola vez cada sitio con al menos una barra.",
      "Para planear visitas conservaré la distribución por sitio. Una media por grupo ocultaría esa diferencia."
    ],
    graph:[
      "Necesito la menor escala a la que la red se conecta. ¿Debo construir todos los triángulos?",
      "En un grafo finito, conexo y ponderado, compara el mayor peso de un árbol de expansión mínima con la última fusión de componentes.",
      "En un rectángulo de lados 2 y 3 bastan dos aristas de longitud 2 y una de 3. Antes de 3 todavía quedan dos componentes.",
      "Confundimos conectividad con rutas alternativas. Para la segunda pregunta tendremos que definir qué perturbación debería soportar la red.",
      "Para este umbral basta el árbol. El ahorro es pertinente si la pregunta se restringe a conexión y el grafo de candidatos es conexo."
    ]
  };
  const memos=steps.map(()=>""),buttons=[];
  let pos=0,dirty=false;
  function go(step,move=true){
    pos=step;
    const [title,minute,question,body,label]=steps[pos],kind=$("scenario").value;
    $("count").textContent="0"+(pos+1)+" / "+title;
    $("time").textContent=minute;
    $("ask").textContent=question;
    $("bodyStep").textContent=body;
    $("memoLabel").textContent=label;
    $("memo").value=memos[pos];
    $("example").hidden=kind==="own";
    $("example").textContent=samples[kind]?.[pos]||"";
    $("slip").hidden=pos!==0;
    $("meta").textContent=pos===0?"La pregunta se descarga por separado. Comprueba su contenido antes de pasarla.":"Esta nota es privada. Comparte solo lo que decidas.";
    $("back").disabled=pos===0;
    $("forward").hidden=pos===steps.length-1;
    buttons.forEach((b,i)=>i===pos?b.setAttribute("aria-current","step"):b.removeAttribute("aria-current"));
    if(move)$("ask").focus();
  }
  steps.forEach(([title],i)=>{
    const b=document.createElement("button");
    b.type="button";
    const n=document.createElement("span");
    n.textContent="0"+(i+1);
    b.append(n,document.createTextNode(title));
    b.onclick=()=>go(i);
    $("tracks").append(b);
    buttons.push(b);
  });
  $("memo").oninput=e=>{memos[pos]=e.target.value;dirty=memos.some(x=>x.length>0);$("say").textContent="";};
  $("scenario").onchange=()=>go(pos,false);
  $("back").onclick=()=>go(Math.max(0,pos-1));
  $("forward").onclick=()=>go(Math.min(steps.length-1,pos+1));
  function file(name,s){
    const url=URL.createObjectURL(new Blob([s+"\n"],{type:"text/plain;charset=utf-8"}));
    const a=document.createElement("a");
    a.download=name+".txt";a.href=url;
    document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),5000);
  }
  $("slip").onclick=()=>{
    if(!memos[0].trim()){$("meta").textContent="Si quieres descargar una pregunta, escribe únicamente lo que compartirías.";$("memo").focus();return;}
    file("pregunta",memos[0].trim());
    $("meta").textContent="Se solicitó la descarga de la pregunta. Léela antes de compartirla.";
  };
  $("own").onclick=()=>{
    const all=memos.map((v,i)=>v.trim()?steps[i][4]+"\n"+v.trim():"").filter(Boolean);
    if(all.length){
      file("consulta-privada",all.join("\n\n"));dirty=false;
      $("say").textContent="Comprueba tu copia privada antes de cerrar.";
    } else $("say").textContent="La mesa está vacía. Puedes trabajar oralmente o anotar una idea.";
  };
  $("clear").onclick=()=>{
    if(memos.some(Boolean)&&!confirm("¿Vaciar las notas de esta pestaña? Guarda antes lo que quieras conservar."))return;
    memos.fill("");dirty=false;$("scenario").value="own";go(0);$("say").textContent="Mesa vacía.";
  };
  window.addEventListener("beforeunload",e=>{if(dirty){e.preventDefault();e.returnValue="";}});
  $("desk").hidden=false;go(0,false);
})();
