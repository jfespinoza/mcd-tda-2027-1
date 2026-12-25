/* Bitácora sin servidor ni almacenamiento persistente. No hay telemetría.
 * Solo se leen los campos previstos y el texto importado nunca se trata como HTML. */
(function(){
  "use strict";
  const $=id=>document.getElementById(id), all=selectors=>[...document.querySelectorAll(selectors)];
  const fields={topic:"Actividad",forecast:"Predicción",test:"Dato y prueba de contraste",prior:"Confianza inicial",
    evidence:"Resultado y prueba",peer:"Aporte de otra persona",model:"Sugerencia de IA y verificación",
    control:"Comparación con la alternativa",verdict:"Decisión y transferencia",later:"Confianza posterior"};
  const before=["forecast","test","prior"],after=["evidence","peer","model","control","verdict","later"];
  const context=()=>{
    const q=new URLSearchParams(location.search);
    return all("#contexts option").find(o=>q.get(o.dataset.name)===o.value)?.textContent||"";
  };
  let rows=[],current=-1,pending=false,dirty=false;
  const stamp=()=>new Date().toISOString();
  function announce(msg,warning=false){
    $("update").textContent=msg;$("update").classList.toggle("warn",warning);
  }
  function setDirty(on=true){
    dirty=on;
    $("reminder").textContent=on?"Cambios en memoria. Guarda el JSON antes de cerrar la pestaña.":"Copia solicitada. Comprueba la descarga antes de cerrar.";
    $("reminder").classList.toggle("dirty",on);
  }
  const make=(tag,txt)=>{const node=document.createElement(tag);node.textContent=txt;return node;};
  const value=(row,k)=>["prior","later"].includes(k)?(row[k]!==""?row[k]+" %":"Sin estimar"):row[k];
  const niceDate=s=>new Date(s).toLocaleString("es-MX",{dateStyle:"medium",timeStyle:"short"});
  function dataBox(dom,row,part,clear=true){
    if(clear)dom.replaceChildren();
    const dl=make("dl","");
    const put=(a,b)=>dl.append(make("dt",a),make("dd",b));
    put(part===before?"Fijada":"Revisión",part===before?niceDate(row.created):row.done?niceDate(row.done):"Pendiente");
    for(const k of part)if(value(row,k))put(fields[k],value(row,k));
    dom.append(dl);
  }
  function saveDraft(){
    if(current<0||rows[current].done)return;
    for(const k of after)rows[current][k]=$(k).value;
  }
  function index(){
    $("records").replaceChildren();
    if(!rows.length)$("records").append(make("p","Aún no hay entradas."));
    rows.forEach((row,i)=>{
      const b=make("button",`${i+1}. ${row.topic}`);
      if(i===current)b.setAttribute("aria-current","true");
      b.append(make("small",row.done?"Revisada":"Por contrastar"));
      b.onclick=()=>{if(!mayLeave())return;openReview(i);};
      $("records").append(b);
    });
    $("backups").hidden=rows.length===0;
    $("compare").hidden=rows.length<2;
  }
  function mayLeave(){
    if(pending&&!window.confirm("La predicción aún no se ha fijado. ¿Descartar ese borrador y continuar?"))return false;
    pending=false;saveDraft();return true;
  }
  function mode(id,jump=true){
    for(const target of ["predict","review","comparison"])$(target).hidden=target!==id;
    index();
    if(jump)$(id).querySelector("h2").focus();
  }
  function blank(first=false){
    current=-1;pending=false;
    $("predict").reset();
    $("topic").value=first?context():"";
    mode("predict",!first);
  }
  function openReview(i){
    current=i;pending=false;
    const row=rows[i];
    $("subject").textContent=row.topic;
    dataBox($("initial"),row,before);
    $("after").hidden=!!row.done;$("result").hidden=!row.done;
    if(row.done)dataBox($("conclusion"),row,after);
    else for(const k of after)$(k).value=row[k];
    mode("review");
  }
  function validation(event,ids){
    event.preventDefault();
    for(const id of ids){
      const field=$(id);
      field.setCustomValidity(field.value.trim()?"":"Escribe una respuesta antes de continuar.");
      if(!field.reportValidity())return false;
    }
    return true;
  }
  for(const el of all("#journal form input,#journal form textarea"))el.oninput=()=>el.setCustomValidity("");
  $("predict").oninput=()=>{pending=true;};
  $("after").oninput=()=>{setDirty();saveDraft();};
  $("predict").onsubmit=e=>{
    if(!validation(e,["topic","forecast","test"]))return;
    if(rows.length>=120){announce("Se alcanzaron 120 registros. Conserva una copia y continúa en otra pestaña.",true);return;}
    const row={created:stamp(),done:""};
    for(const k of Object.keys(fields))row[k]=after.includes(k)?"":$(k).value.trim();
    rows.push(row);
    setDirty();openReview(rows.length-1);
    announce("Predicción fijada. Puedes revisarla ahora o conservarla en tu archivo JSON.");
    if(!$("after").hidden)$("after").querySelector("h2").scrollIntoView({block:"nearest"});
  };
  $("after").onsubmit=e=>{
    if(!validation(e,["evidence","verdict"]))return;
    saveDraft();rows[current].done=stamp();setDirty();
    openReview(current);announce("Revisión cerrada. Descarga el JSON para conservar las dos partes.");
  };
  $("pend").onclick=()=>{
    saveDraft();setDirty();blank();
    announce("Revisión pendiente en memoria. Puedes volver desde Mis registros.");
  };
  $("fresh").onclick=()=>{if(mayLeave()){blank();announce("");}};
  $("compare").onclick=()=>{
    if(!mayLeave())return;
    const prev=current;current=-1;
    for(const key of ["left","right"]){
      const sel=$(key);sel.replaceChildren();
      rows.forEach((row,i)=>{
        const option=make("option",`${i+1}. ${row.topic}`);
        option.value=i;sel.append(option);
      });
      sel.value=key==="left"?0:prev>0?prev:rows.length-1;
    }
    mode("comparison");compare();
  };
  function compare(){
    for(const [key,dest] of [["left","one"],["right","two"]]){
      const node=$(dest),row=rows[+$(key).value];
      node.replaceChildren(make("h3",row.topic));
      dataBox(node,row,before,false);dataBox(node,row,after,false);
    }
    announce($("left").value===$("right").value?"Seleccionaste el mismo registro en ambos lados.":"");
  }
  $("left").onchange=$("right").onchange=compare;
  function download(filename,data,type){
    const uri=URL.createObjectURL(new Blob([data],{type:type+";charset=utf-8"}));
    const a=document.createElement("a");a.href=uri;a.download=filename;a.click();
    setTimeout(()=>URL.revokeObjectURL(uri),5000);
  }
  $("json").onclick=()=>{
    saveDraft();
    download("bitacora-tda.json",JSON.stringify({format:"tda-2027-1-v1",entries:rows},null,2),"application/json");
    setDirty(false);
    announce(pending?"La copia solo incluye predicciones ya fijadas. Fija el nuevo borrador para incluirlo.":"Se solicitó la descarga del archivo de trabajo. Verifica que lo tienes en tu equipo.",pending);
  };
  $("excerpt").onclick=()=>{
    saveDraft();
    const row=rows[current];
    const contents=[row.topic,"Predicción fijada el "+niceDate(row.created),row.done?"Revisada el "+niceDate(row.done):"Por contrastar"];
    for(const k of [...before,...after])if(value(row,k))contents.push(fields[k]+"\n"+value(row,k));
    download("decision-"+String(current+1).padStart(2,"0")+".txt",contents.join("\n\n")+"\n","text/plain");
    announce("Revisa el texto antes de compartirlo. El archivo JSON permite recuperar la bitácora completa.");
  };
  function clean(payload) {
    if(payload?.format!=="tda-2027-1-v1"||!Array.isArray(payload.entries)||!payload.entries.length||payload.entries.length>120)throw Error("Formato");
    const validTime=x=>typeof x==="string"&&x.length===24&&new Date(x).toISOString()===x;
    return payload.entries.map(input=>{
      if(!validTime(input.created)||!(input.done===""||validTime(input.done)))throw Error("Tiempo");
      const row={created:input.created,done:input.done};
      for(const id of Object.keys(fields)){
        const v=input[id];
        if(typeof v!=="string"||v.length>(id==="topic"?150:2500))throw Error("Campo");
        if((id==="prior"||id==="later")&&v!==""&&!/^(0|[1-9]0|100)$/.test(v))throw Error("Confianza");
        row[id]=v;
      }
      if(!row.topic.trim()||!row.test.trim()||!row.forecast.trim()||row.done&&(!row.verdict.trim()||!row.evidence.trim()))throw Error("Vacío");
      return row;
    });
  }
  $("openFile").onclick=()=>$("read").click();
  $("read").onchange=async e=>{
    const file=e.target.files[0];
    e.target.value="";
    if(!file)return;
    try{
      if(file.size>16*1024*1024)throw Error("Tamaño");
      const input=clean(JSON.parse(await file.text()));
      if((rows.length||pending)&&!window.confirm("¿Sustituir los registros de esta pestaña por los del archivo? Guarda antes los cambios que quieras conservar."))return;
      rows=input;pending=false;setDirty(false);openReview(rows.length-1);
      $("reminder").textContent="Copia abierta. Vuelve a guardar después de editar.";
      announce("Se abrieron "+rows.length+" registros desde tu dispositivo.");
    } catch{announce("El archivo no es una bitácora del curso válida. Conservamos los registros en memoria.",true);}
  };
  window.addEventListener("beforeunload",event=>{if(dirty||pending){event.preventDefault();event.returnValue=true;}});
  $("journal").hidden=false;blank(true);
})();
