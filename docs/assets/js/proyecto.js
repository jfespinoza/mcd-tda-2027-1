(function(){
  "use strict";
  const panel=document.getElementById("lista");
  const boxes=[...panel.querySelectorAll("input")];
  function update(){
    const n=boxes.filter(b=>b.checked).length;
    document.getElementById("avance").value=n;
    document.getElementById("balance").value=`${n} / ${boxes.length}`;
  }
  panel.addEventListener("change",update);
  document.getElementById("listreset").onclick=()=>{boxes.forEach(b=>b.checked=false);update();};
  document.getElementById("listdownload").onclick=()=>{
    const content="# Revisión de mi expediente · TDA 2027-1\n\n"+boxes.map(b=>`- [${b.checked?"x":" "}] ${b.parentNode.textContent.trim()}`).join("\n")+"\n";
    const url=URL.createObjectURL(new Blob([content],{type:"text/markdown;charset=utf-8"}));
    const a=document.createElement("a");a.href=url;a.download="revision-tda.md";a.click();
    setTimeout(()=>URL.revokeObjectURL(url),5000);
  };
  update();
})();
