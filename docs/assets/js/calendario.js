/* Calendario lectivo 2027-1 en días civiles sin conversiones al huso horario local. */
(function(root){
  "use strict";
  const weeks=[0,1,2,3,4,5,6,7,8,9,11,12,13,14,15,16];
  const isHoliday=day=>day==="2027-02-01"||day==="2027-03-15";
  function plan(d1,d2,missed=new Set()){
    if(![d1,d2].every(d=>Number.isInteger(d)&&d>=0&&d<=4)||d1===d2)return [];
    let next=0;
    return weeks.flatMap((w,i)=>[Math.min(d1,d2),Math.max(d1,d2)].map((d,j)=>{
      const date=new Date(Date.UTC(2027,0,11+w*7+d));
      const id=date.toISOString().slice(0,10),holiday=isHoliday(id),absent=holiday||missed.has(id);
      return {id,week:i+1,holiday,absent,n:absent?null:++next};
    }));
  }
  // El ordinal de clase permanece independiente de las fichas que se concentran.
  plan.grupos=(total,compacto)=>{
    const lista=[];
    for(let n=1;n<=28;n++){
      if(compacto && ((total===27&&n===16)||(total===26&&(n===16||n===21)))){
        lista.push([n,n+1]);n++;
      } else lista.push([n]);
    }
    return lista;
  };
  if(typeof module!=="undefined"&&module.exports){module.exports=plan;return;}
  const $=id=>document.getElementById(id);
  const titles=[...document.querySelectorAll("#sesiones .meeting")].map(s=>s.dataset);
  const workshops=[...document.querySelectorAll("#reserva .extra")].map(s=>s.dataset.title);
  const dateFmt=new Intl.DateTimeFormat("es-MX",{weekday:"short",day:"numeric",month:"short",timeZone:"UTC"});
  const missed=new Set();
  let records=[],groups=[];
  const pad=n=>String(n).padStart(2,'0');
  function ficha(n){
    const g=groups[n-1];
    if(!g){
      const k=n-groups.length;
      if(k<1||k>workshops.length)return null;
      return {id:"A"+k,url:"#a"+k,title:workshops[k-1],due:""};
    }
    const title=g.length===1?titles[g[0]-1].title:g[0]===16?'Subniveles y Mapper':'Retardos y vineyards';
    return {id:g.map(pad).join(' + '),url:g.length===1?'#s'+pad(g[0]):'#contingencia',title,due:g.map(i=>titles[i-1].due).filter(Boolean).join(' · ')};
  }
  const initial=new URLSearchParams(location.search);
  function resetHash(){
    const args=new URLSearchParams();
    if(records.length){
      args.set("dias",[$("day1").value,$("day2").value].sort().join(""));
      if($("rescue").checked)args.set("abreviar","1");
      if(missed.size)args.set("sin",[...missed].sort().join(","));
    }
    const addr=location.pathname+(args.size?"?"+args.toString():"")+location.hash;
    try{history.replaceState(null,"",addr);}catch{}
  }
  function show(){
    $("weekplan").replaceChildren();$("copymsg").textContent="";
    const a=$("day1").value,b=$("day2").value;
    records=a!==""&&b!==""?plan(+a,+b,missed):[];
    $("savetools").hidden=!records.length;
    $("compactopt").hidden=true;
    $("planinfo").classList.remove("warning");
    if(!records.length){
      $("rescue").checked=false;
      $("planinfo").textContent=a===b&&a!==""?"Elige días distintos.":"Selecciona dos días para ver las fechas. La secuencia completa está disponible más abajo.";
      resetHash();return;
    }
    const total=records.filter(r=>!r.absent).length,h=records.filter(r=>r.holiday).length;
    const allow=total===26||total===27;
    $("compactopt").hidden=!allow;
    if(!allow)$("rescue").checked=false;
    const compact=$("rescue").checked;
    groups=plan.grupos(total,compact);
    const summary=`${total} encuentros · ${32-total} suspensiones (${h} por calendario) · ${Math.max(total-28,0)} de ampliación.`;
    $("planinfo").textContent=summary+(compact?" Ruta abreviada. Consulta las combinaciones bajo el calendario.":total<28?` Faltan ${28-total} encuentros para cubrir el programa esencial. Acordemos cómo reservar tiempo para terminar el artículo.`:" La única entrega corresponde al proyecto final.");
    $("planinfo").classList.toggle("warning",total<28&&!compact);
    const body=document.createDocumentFragment();
    let row;
    records.forEach((r,i)=>{
      if(!(i%2)){
        row=document.createElement("div");
        row.className="week";
        row.innerHTML=`<span class="mono">Sem. ${String(r.week).padStart(2,"0")}</span>`;
        body.append(row);
      }
      const cell=document.createElement("div"),s=ficha(r.n);
      const label=dateFmt.format(new Date(r.id+"T12:00:00Z"));
      const info=r.absent?(r.holiday?"Día no laborable":"Suspensión"):s?s.id+" · "+s.title:"Ampliación";
      const lk=document.createElement("a");
      lk.textContent=info;
      if(!r.absent)lk.href=s?s.url:"#reserva";
      cell.className=r.absent?"day missed":"day";
      cell.innerHTML=`<span>${label}</span><label><input type="checkbox" data-day="${r.id}" aria-label="Sin clase el ${label}" ${r.absent?"checked":""} ${r.holiday?"disabled":""}> Sin clase</label>`;
      cell.append(lk);
      if(s&&s.due){const el=document.createElement("small");el.textContent=s.due;cell.append(el);}
      row.append(cell);
    });
    $("weekplan").append(body);resetHash();
  }
  $("weekplan").addEventListener("change",e=>{
    const d=e.target.dataset.day;
    if(!d)return;
    if(e.target.checked)missed.add(d);else missed.delete(d);
    show();document.querySelector('input[data-day="'+d+'"]').focus({preventScroll:true});
  });
  for(const el of [$("day1"),$("day2")])el.addEventListener("change",()=>{missed.clear();show();});
  $("rescue").onchange=show;
  $("clear").onclick=()=>{$("day1").value=$("day2").value="";missed.clear();show();};
  $("download").onclick=()=>{
    const quote=s=>'"'+String(s).replaceAll('"','""')+'"';
    const body=[["Semana","Fecha","Sesión","Tema","Entrega"],...records.map(r=>{
      const s=ficha(r.n);
      return [r.week,r.id,s?s.id:r.n??"",r.absent?r.holiday?"Día no laborable":"Suspensión":s?s.title:"Ampliación",s?s.due:""];
    })].map(row=>row.map(quote).join(",")).join("\r\n");
    const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["\uFEFF",body],{type:"text/csv;charset=utf-8"}));
    a.download="programa-tda-2027-1.csv";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000);
  };
  $("copyplan").onclick=async()=>{
    const url=new URL(location.href);url.hash="calendario";
    try{await navigator.clipboard.writeText(url.href);$("copymsg").textContent="Enlace copiado.";}
    catch{$("copymsg").textContent=url.href;}
  };
  const pre=initial.get("dias")||"";
  if(/^[0-4]{2}$/.test(pre)){
    $("day1").value=pre[0];$("day2").value=pre[1];
    $("rescue").checked=initial.get("abreviar")==="1";
    const absent=(initial.get("sin")||"").split(",");
    plan(+pre[0],+pre[1]).filter(r=>!r.holiday&&absent.includes(r.id)).forEach(r=>missed.add(r.id));
    show();
  }
})(globalThis);
