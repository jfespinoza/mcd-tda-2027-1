(function(){
  "use strict";
  if (new URLSearchParams(location.search).get("aula")==="1" && document.querySelector(".lab-main"))
    document.body.classList.add("embed-lab");
  document.querySelectorAll(".print-link").forEach(b=>b.onclick=()=>window.print());
  const nav=document.getElementById("menu"),button=document.querySelector(".toggle");
  function menu(open) {
    nav.classList.toggle("open",open);
    button.setAttribute("aria-expanded",String(open));
  }
  button.addEventListener("click",()=>menu(!nav.classList.contains("open")));
  document.addEventListener("keydown",e=>{
    if(e.key==="Escape" && nav.classList.contains("open")) {menu(false);button.focus();}
  });
  document.addEventListener("click",e=>{if(!e.target.closest(".topbar")) menu(false);});
  // Las respuestas se contrastan en el dispositivo. No se registran ni envían.
  document.querySelectorAll("form.quiz").forEach(form=>{
    const result=form.querySelector(".feedback");
    form.addEventListener("submit",e=>{
      e.preventDefault();
      const selected=form.querySelector("input:checked");
      if(!selected) return;
      result.textContent=(selected.value==="1"?"Correcto. ":"Revisa tu respuesta. ")+selected.dataset.why;
      result.classList.toggle("right",selected.value==="1");
    });
    form.addEventListener("change",()=>{result.textContent="";});
  });
  const jump=()=>{
    if(!location.hash) return;
    let target;
    try{target=document.getElementById(decodeURIComponent(location.hash.slice(1)));}catch{return;}
    if(target && target.matches("details")) target.open=true;
  };
  window.addEventListener("hashchange",jump);
  jump();
})();
