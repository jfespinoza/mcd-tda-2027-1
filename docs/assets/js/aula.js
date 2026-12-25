(function(){
  "use strict";
  const $=id=>document.getElementById(id);
  const pages=[...document.querySelectorAll(".slide")];
  const dots=[...document.querySelectorAll(".slide-dots a")];
  let current=0;
  document.body.classList.add("present");
  function show(){
    const n=Number(location.hash.match(/^#p(\d+)$/)?.[1]||1);
    current=Math.min(pages.length-1,Math.max(0,n-1));
    pages.forEach((page,i)=>{
      page.classList.toggle("active",i===current);
      if(i===current){
        const iframe=page.querySelector("iframe");
        if(iframe&&!iframe.hasAttribute("src"))iframe.src=iframe.dataset.src;
        dots[i].setAttribute("aria-current","step");
        page.scrollTop=0;
      }else dots[i].removeAttribute("aria-current");
    });
    $("prev").disabled=current===0;
    $("next").disabled=current===pages.length-1;
    $("counter").textContent=(current+1)+" / "+pages.length;
    window.scrollTo(0,0);
  }
  function go(k){
    const n=Math.max(0,Math.min(pages.length-1,k));
    history.replaceState(null,"","#p"+(n+1));show();
  }
  $("prev").onclick=()=>go(current-1);
  $("next").onclick=()=>go(current+1);
  window.addEventListener("hashchange",show);
  document.addEventListener("keydown",e=>{
    if(e.altKey||e.ctrlKey||e.metaKey)return;
    if(["ArrowRight","PageDown"].includes(e.key)){e.preventDefault();go(current+1);}
    if(["ArrowLeft","PageUp"].includes(e.key)){e.preventDefault();go(current-1);}
    if(e.key==="Home")go(0);
    if(e.key==="End")go(pages.length-1);
  });
  $("full").onclick=async()=>{
    try{
      if(document.fullscreenElement)await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    }catch{
      document.body.classList.toggle("focusdeck");
      $("full").textContent=document.body.classList.contains("focusdeck")?"Reducir":"Ampliar";
    }
  };
  document.addEventListener("fullscreenchange",()=>{
    $("full").textContent=document.fullscreenElement?"Reducir":"Ampliar";
    $("full").setAttribute("aria-pressed",String(!!document.fullscreenElement));
  });
  show();
})();
