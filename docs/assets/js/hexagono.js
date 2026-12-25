(function(){
  "use strict";
  const {$,num,put,txt,fmt,blue,red,green,ink,pale,circle,line,poly,face,text,seq,range,check,select,btn,plot,frame,metrics,note,hook,axes,drag,download,run}=L;
  const pi=Math.PI, h=Math.sqrt(3);
  const xy=(r,a)=>[r*Math.cos(a),r*Math.sin(a)];
  const V=seq(6,i=>xy(1,i*pi/3));
  const radius=(R,a)=>{
    const c=Math.max(...V.map(([x,y])=>-x*Math.cos(a)-y*Math.sin(a)));
    return Math.sqrt(c*c+R*R-1)-c;
  };
  const w=([x,y])=>[204+108*x,195-108*y];
  run(()=>{
    frame(
      range("angle","Dirección",0,360,1,0,"°")+range("rad","Radio de p",0,1.65,.001,.5)+
      `<div class="cluster">${btn("center","Centro")}${btn("far","Lejos")}</div>`+
      check("inverse","Conservar la muerte de H₁",true)+range("target","Muerte fijada",1.01,1.73,.01,1.5)+
      `<div class="cluster">${btn("p1","Posición A")}${btn("p2","Posición B")}</div>
      <p class="small">Al fijar la muerte, cambia la dirección. Sin esa restricción puedes arrastrar el punto. La curva punteada reúne las posiciones compatibles.</p>`+
      check("reveal","Mostrar las barras",true)+btn("csv","Descargar la nube"),
      plot("hex","Posiciones de p en el plano",408,390)+plot("paths","Intervalos y variación al mover p",420,390),
      `<details><summary>Ensayar una predicción sobre el radio</summary><p class="small">Fija la dirección en 0°. Pronostica la muerte de H₁ para los cinco radios indicados. En el centro usamos 1 por convenio, aunque no haya barra positiva. Al comparar, se traza tu predicción sobre la gráfica.</p><div class="cluster guesses">${[0,.25,.5,.75,1].map((v,i)=>`<label>${v}<input id="guess${i}" type="number" min="1" max="2" step=".001" placeholder="1–2"></label>`).join("")}${btn("compare","Comparar")}</div><p id="score" role="status"></p></details>`);
    let guesses=[];
    function draw(){
      const inv=$("inverse").checked,target=num("target"),theta=num("angle")*pi/180;
      $("rad").disabled=inv;
      $("target").disabled=!inv;
      const r=inv?radius(target,theta):num("rad");
      $("radVal").value=fmt(r,4);
      if(inv)$("rad").value=r;
      const p=xy(r,theta),ds=V.map(v=>TDA.dist(v,p)),R=Math.max(...ds),m=Math.min(...ds),j=ds.indexOf(R);
      const d1=Math.min(h,R),d2=Math.min(2,R);
      const interval=(b,d)=>d>b+1e-10?`[${fmt(b,4)}, ${fmt(d,4)})`:"∅";
      const show=$("reveal").checked;
      let svg=line(10,195,398,195,pale,1)+line(204,7,204,382,pale,1)+circle(204,195,108,"none",'stroke="#9aabc6" stroke-dasharray="3 3"')+poly([...V,V[0]].map(w),blue,1.6);
      if(inv){
        svg+=poly(seq(361,i=>w(xy(radius(target,i*pi/180),i*pi/180))),green,2.6,'stroke-dasharray="4 4"');
      }
      svg+=line(...w([0,0]),...w(p),green,2)+line(...w(p),...w(V[j]),red,1.8,'stroke-dasharray="6 4"');
      V.forEach((v,i)=>{
        const [x,y]=w(v);
        svg+=circle(x,y,5,blue)+text(...w(v.map(a=>a*1.16)),"v"+i,ink);
      });
      svg+=circle(...w(p),8,red,'stroke="white" stroke-width="2"')+text(w(p)[0]+11,w(p)[1]-11,"p",red,"start",18);
      put("hex",svg);
      if(!show){put("paths",text(210,180,"Predice antes de mostrar las barras.",ink));}
      else {
        const bx=x=>59+(x-1)*325;
        let paths="";
        [[1,d1,red,"H₁"],[h,d2,blue,"H₂"]].forEach(([b,d,c,label],i)=>{
          const y=32+i*35;
          paths+=line(59,y,384,y,pale,1.5)+text(29,y+5,label,c,"middle",16);
          if(d>b+1e-10)paths+=line(bx(b),y,bx(d),y,c,5)+circle(bx(b),y,4,c)+circle(bx(d),y,4,"white",`stroke="${c}" stroke-width="2"`);
          else paths+=text(225,y-6,"Sin barra positiva",ink);
        });
        [1,h,2].forEach((x,i)=>paths+=text(bx(x),95,["1","√3","2"][i]));
        const {X,Y,svg:base}=axes(420,268,1.65,2,"Radio de p","Muerte a dirección fija",4,0,1);
        let curves=base;
        const furthest=s=>Math.max(...V.map(v=>TDA.dist(v,xy(s,theta))));
        curves+=poly(seq(221,i=>[X(i*.0075),Y(Math.min(h,furthest(i*.0075)))]),red,2.8);
        const start=radius(h,theta);
        curves+=poly(seq(121,i=>{const s=start+(1.65-start)*i/120;return [X(s),Y(Math.min(2,furthest(s)))];}),blue,2.8);
        curves+=line(X(r),Y(1),X(r),Y(2),green,1.5,'stroke-dasharray="4 4"')+circle(X(r),Y(d1),4,red);
        if(d2>h+1e-10)curves+=circle(X(r),Y(d2),4,blue);
        if(guesses.length&&num("angle")%360===0)curves+=poly(guesses.map((y,i)=>[X(i/4),Y(y)]),green,2.2,'stroke-dasharray="3 4"');
        put("paths",paths+'<g transform="translate(0,115)">'+curves+'</g>');
      }
      metrics([["Radio",fmt(r,5)],["Distancia mínima",fmt(m,5)],["Distancia máxima R",fmt(R,5)],["H₁",show?interval(1,d1):"?"],["H₂",show?interval(h,d2):"?"]]);
      note(inv?"La dirección varía y R se conserva. Compara A y B. ¿Qué distancia permite distinguirlas?":
           "La línea naranja une p con uno de sus vértices más lejanos. La gráfica sigue los extremos de muerte al variar el radio, con la dirección actual.");
    }
    const update=hook(draw);
    function choose(t,r,inverse){$("angle").value=t;$("rad").value=r;$("inverse").checked=inverse;if(inverse)$("target").value=1.5;update();}
    $("center").onclick=()=>choose(0,0,false);
    $("far").onclick=()=>choose(0,1.6,false);
    $("p1").onclick=()=>choose(0,.5,true);
    $("p2").onclick=()=>choose(30,.5,true);
    $("compare").onclick=()=>{
      const g=seq(5,i=>num("guess"+i));
      if(g.some(x=>x<1||x>2)){txt("score","Completa los cinco valores entre 1 y 2.");return;}
      guesses=g;$("angle").value=0;$("reveal").checked=true;
      const diff=g.map((y,i)=>Math.abs(y-Math.min(1+i/4,h)));
      const max=Math.max(...diff);
      txt("score",`Error máximo en estos cinco radios: ${fmt(max,4)}. Compara la línea verde con la naranja. En r = 0, la extensión del extremo vale 1.`);
      update();
    };
    $("csv").onclick=()=>download("hexagono.csv","x,y\n"+[...V,xy($("inverse").checked?radius(num("target"),num("angle")*pi/180):num("rad"),num("angle")*pi/180)].map(p=>p.join(",")).join("\n")+"\n","text/csv");
    drag($("hex"),()=>1,(_,[x,y])=>{
      const a=Math.atan2(195-y,x-204);
      $("angle").value=(a*180/pi+360)%360;
      if(!$("inverse").checked)$("rad").value=Math.hypot(195-y,x-204)/108;
      update();
    });
  });
})();
