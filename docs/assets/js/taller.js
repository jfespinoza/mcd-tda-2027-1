/* Elementos compartidos por los experimentos. La entrada libre se procesa localmente. */
const L=(()=>{
  "use strict";
  const $=id=>document.getElementById(id), mount=$("mount"),stage=$("experimento");
  const tag=mount.dataset.lab;
  const num=id=>+$(id).value, put=(id,s)=>{$(id).innerHTML=s;}, txt=(id,t)=>{$(id).textContent=t;};
  const fmt=(n,k=2)=>!Number.isFinite(n)?"∞":Math.abs(n)<1e-12?"0":Number(n.toFixed(k)).toString();
  const attr=s=>String(s).replaceAll("&","&amp;").replaceAll('"',"&quot;").replaceAll("<","&lt;").replaceAll(">","&gt;");
  const colors=["#204ad6","#c64312","#077361","#6736a8","#9a4a0e","#17617d"];
  const blue=colors[0],red=colors[1],green=colors[2],ink="#142847",pale="#cdd7ed";
  const circle=(x,y,r=4,c=blue,extra="")=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${extra}/>`;
  const line=(x,y,X,Y,c=blue,w=1.8,extra="")=>`<line x1="${x}" y1="${y}" x2="${X}" y2="${Y}" stroke="${c}" stroke-width="${w}" ${extra}/>`;
  const poly=(P,c=blue,w=2,extra="")=>`<polyline points="${P.map(p=>p.join(",")).join(" ")}" fill="none" stroke="${c}" stroke-linejoin="round" stroke-linecap="round" stroke-width="${w}" ${extra}/>`;
  const face=(P,c=blue,a=.2)=>`<polygon points="${P.map(p=>p.join(",")).join(" ")}" fill="${c}" fill-opacity="${a}"/>`;
  const text=(x,y,str,c=ink,anchor="middle",size=14)=>`<text x="${x}" y="${y}" text-anchor="${anchor}" fill="${c}" font-size="${size}">${attr(str)}</text>`;
  const seq=(n,fun)=>Array.from({length:n},(_,i)=>fun(i));
  const range=(id,name,a,b,step,value,unit="")=>`<div class="scale"><label for="${id}">${name}<output id="${id}Val" for="${id}">${value}${unit}</output></label><input type="range" id="${id}" min="${a}" max="${b}" step="${step}" value="${value}" data-unit="${unit}"></div>`;
  const check=(id,name,on=false)=>`<label class="check"><input id="${id}" type="checkbox" ${on?"checked":""}> ${name}</label>`;
  const select=(id,name,items)=>`<label class="select">${name}<select id="${id}">${items.map(([k,label])=>`<option value="${k}">${label}</option>`).join("")}</select></label>`;
  const btn=(id,name,primary=false)=>`<button id="${id}" type="button" class="mini ${primary?"chosen":""}">${name}</button>`;
  const plot=(id,title,w=420,h=300,desc="")=>`<figure class="graph"><figcaption>${title}</figcaption><svg id="${id}" viewBox="0 0 ${w} ${h}" role="img" aria-label="${attr(desc||title)}"></svg></figure>`;
  function frame(controls,figures,extras="",single=false) {
    mount.innerHTML=`<div class="bench"><div class="tools">${controls}</div><div class="data"><div class="plots ${single?"one":""}">${figures}</div><div class="metrics" id="metrics"></div><p class="caption" id="insight" aria-live="polite"></p>${extras}</div></div>`;
  }
  const metrics=arr=>put("metrics",arr.map(([label,value])=>`<div><span>${label}</span><strong>${attr(value)}</strong></div>`).join(""));
  const note=message=>txt("insight",message);
  function hook(draw) {
    const update=()=>{
      mount.querySelectorAll("input[type=range]").forEach(el=>{
        const target=$(el.id+"Val");
        if(target)target.value=el.value+(el.dataset.unit||"");
      });
      draw();
    };
    mount.querySelectorAll("input[type=range],select,input[type=checkbox],input[type=radio]").forEach(el=>el.addEventListener("input",update));
    update();
    return update;
  }
  function axes(w,h,xmax,ymax,xlabel="",ylabel="",nticks=4,minX=0,minY=0) {
    const X=t=>47+(w-68)*(t-minX)/(xmax-minX),Y=t=>h-44-(h-73)*(t-minY)/(ymax-minY);
    let svg="";
    for(let i=0;i<=nticks;i++){
      const x=minX+(xmax-minX)*i/nticks,y=minY+(ymax-minY)*i/nticks;
      svg+=line(47,Y(y),w-21,Y(y),pale,1)+text(39,Y(y)+4,fmt(y),ink,"end",12);
      svg+=line(X(x),29,X(x),h-44,pale,1)+text(X(x),h-25,fmt(x),ink,"middle",12);
    }
    svg+=text(47,16,ylabel,ink,"start",13)+text(w-18,h-4,xlabel,ink,"end",13);
    return {X,Y,svg};
  }
  function point(event,svg) {
    const p=new DOMPoint(event.clientX,event.clientY).matrixTransform(svg.getScreenCTM().inverse());
    return [p.x,p.y];
  }
  function drag(svg,start,move) {
    let item=null;
    svg.style.touchAction="none";
    svg.addEventListener("pointerdown",e=>{
      if(e.button!==0) return;
      item=start(point(e,svg));
      if(item===null || item===undefined)return;
      svg.setPointerCapture(e.pointerId);move(item,point(e,svg));
    });
    svg.addEventListener("pointermove",e=>{if(item!=null && svg.hasPointerCapture(e.pointerId))move(item,point(e,svg));});
    const reset=()=>{item=null;};
    svg.addEventListener("lostpointercapture",reset);
    svg.addEventListener("pointerup",reset);
    svg.addEventListener("pointercancel",reset);
  }
  function download(filename,body,type="text/plain"){
    const url=URL.createObjectURL(new Blob([body],{type:type+";charset=utf-8"}));
    const a=document.createElement("a");a.href=url;a.download=filename;a.click();
    setTimeout(()=>URL.revokeObjectURL(url),5000);
  }
  function zoom(toggle){
    stage.classList.toggle("big",toggle);
    document.body.classList.toggle("zoom-lab",toggle);
    $("expand").setAttribute("aria-pressed",String(toggle));
    $("expand").textContent=toggle?"Reducir":"Ampliar";
    if(!toggle) stage.scrollIntoView({block:"nearest"});
  }
  $("expand").onclick=()=>zoom(!stage.classList.contains("big"));
  document.addEventListener("keydown",e=>{if(e.key==="Escape"&&stage.classList.contains("big"))zoom(false);});
  function run(fn){
    fn();
    $("restart").onclick=()=>{fn();$("restart").focus();};
  }
  return {$,tag,mount,num,put,txt,fmt,attr,colors,blue,red,green,ink,pale,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,point,drag,download,run};
})();
