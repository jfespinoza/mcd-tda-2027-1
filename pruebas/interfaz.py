"""Simula trayectorias de uso reales con Chromium, sin depender de los servicios externos."""
import csv
from io import StringIO
import json
import sys

from navegador import ROOT, navegador, sitio


def download(page,selector):
    with page.expect_download() as info:
        page.locator(selector).click()
    assert info.value.failure() is None
    return info.value.path().read_text(encoding="utf-8-sig")


def input_at(page,selector,value):
    page.locator(selector).evaluate("""(x,v)=>{x.value=v;x.dispatchEvent(new Event('input',{bubbles:true}));}""",value)


def programa(p,root):
    p.goto(root+"programa/")
    assert p.locator('.meeting[data-due]:not([data-due=""])').count()==1
    assert p.locator('#s28').get_attribute('data-due').startswith("Única entrega")
    p.goto(root)
    p.set_viewport_size({"width":375,"height":768})
    p.locator(".toggle").click()
    assert p.locator("#menu").is_visible()
    p.keyboard.press("Escape")
    assert not p.locator("#menu").is_visible()
    p.locator("#play").click()
    p.locator("#reset").click()
    assert p.locator("#escala").input_value() == "0.61"
    input_at(p,"#escala",0)
    assert "0 aristas" in p.locator("#conteo").text_content()
    p.goto(root+"programa/index.html")
    p.locator("#day1").select_option("0")
    p.locator("#day2").select_option("0")
    assert "distintos" in p.locator("#planinfo").text_content()
    p.locator("#day1").select_option("1")
    p.locator("#day2").select_option("3")
    assert p.locator("#sesiones .meeting").count()==28
    assert p.locator("#reserva .meeting").count()==4
    plan = list(csv.reader(StringIO(download(p,"#download"))))
    assert [row[2] for row in plan[1:] if row[4]] == ["28"]
    assert plan[-5][4].startswith("Única entrega")
    assert [row[2] for row in plan[-4:]] == ["A1","A2","A3","A4"]
    for n in range(1,5):
        taller = p.locator(f"#a{n}")
        p.locator(f'#weekplan a[href="#a{n}"]').click()
        assert taller.evaluate("e=>e.open")
        assert taller.locator(".timeline dt").count()==5
        assert plan[-5+n][3] == taller.get_attribute("data-title")
    p.locator("#day1").select_option("0")
    p.locator("#day2").select_option("2")
    assert p.locator("#weekplan .week").count()==16
    assert p.locator("#weekplan input:disabled").count()==2
    for _ in range(4):
        p.locator("#weekplan input:not(:checked)").first.click()
    p.locator("#rescue").check()
    assert "26 encuentros" in p.locator("#planinfo").text_content()
    assert "abreviar=1" in p.url
    p.reload()
    assert p.locator("#rescue").is_checked()
    assert p.locator("#weekplan input:checked").count()==6
    data = list(csv.reader(StringIO(download(p,"#download"))))
    assert len(data)==33 and data[-1][2]=="28"
    assert [r[2] for r in data[1:] if r[4]]==["28"]
    assert [r[2] for r in data if "+" in r[2]]==["16 + 17","21 + 22"]
    assert all(len(row)==5 for row in data)
    p.locator("#clear").click()
    assert not p.locator("#savetools").is_visible()
    p.set_viewport_size({"width":1280,"height":820})
    p.goto(root+"programa/index.html#s20")
    assert p.locator("#s20").evaluate("e=>e.open")
    p.goto(root+"programa/index.html#s03")
    p.locator('#s03 a[href$="#escritura"]').click()
    assert p.url.endswith("proyecto/index.html#escritura")
    for anchor, needle in [("escritura", "gramaticales"), ("revista", "21100332424")]:
        box=p.locator(f"#{anchor} details")
        box.locator("summary").click()
        assert box.evaluate("n=>n.open") and needle in box.inner_text()
        box.locator("summary").click()
    p.goto(root+"proyecto/index.html")
    n=p.locator("#lista input").count()
    p.locator("#lista input").first.check()
    assert p.locator("#balance").evaluate("e=>e.value")==f"1 / {n}"
    assert download(p,"#listdownload").count("[x]")==1
    p.locator("#listreset").click()
    assert p.locator("#avance").evaluate("e=>e.value")==0
    print("Menú, portada, calendario, CSV, anclas y lista de revisión verificados.")


def consulta(p,root):
    p.goto(root+"clinica/")
    assert p.locator("#desk").is_visible()
    assert p.locator("form, [required]").count()==0
    for value in ["sensor","means","temps","graph","own"]:
        p.locator("#scenario").select_option(value)
        for index in [1,3,4,0]:
            p.locator("#tracks button").nth(index).click()
            assert p.locator("#example").is_visible() == (value!="own")
            if value!="own": assert p.locator("#example").text_content()
    p.locator("#memo").fill("¿Regresará el sensor?")
    p.locator("#forward").click()
    p.locator("#memo").fill("Nota privada <literal>")
    assert not p.locator("#slip").is_visible()
    p.locator("#back").click()
    assert download(p,"#slip").strip()=="¿Regresará el sensor?"
    local=download(p,"#own")
    assert "Nota privada <literal>" in local and "¿Regresará el sensor?" in local
    assert not p.evaluate("localStorage.length || sessionStorage.length")
    p.once("dialog",lambda dialog:dialog.dismiss())
    p.locator("#clear").click()
    assert p.locator("#memo").input_value()=="¿Regresará el sensor?"
    p.once("dialog",lambda dialog:dialog.accept())
    p.locator("#clear").click()
    assert not p.locator("#memo").input_value()
    p.locator("#forward").click()
    assert not p.locator("#memo").input_value()
    print("Clínica opcional, casos, separación de nota y pregunta, borrado y privacidad.")


def decisiones(p,root):
    source=root+"bitacora/index.html"
    p.goto(source+"?caso=temperatura")
    assert p.locator("#topic").input_value()
    for txt in ("<dato> □ δ","No hay evidencia suficiente"):
        p.locator("#forecast").fill(txt)
        p.locator("#test").fill("Una muestra adicional")
        p.locator("#prior").select_option("60")
        p.locator("#predict button").click()
        assert txt in p.locator("#initial").text_content()
        p.locator("#evidence").fill("Se observan 9 componentes.")
        if txt.startswith("<"):
            p.locator("#verdict").fill("Revisar el marco de observación.")
            p.locator("#after [type=submit]").click()
            assert txt in download(p,"#excerpt")
            p.locator("#fresh").click()
            p.locator("#topic").fill("Segunda prueba")
        else:
            p.locator("#pend").click()
    p.locator("#compare").click()
    assert "<dato>" in p.locator("#one").text_content()
    assert p.locator("#one dato").count()==0
    original=download(p,"#json")
    assert len(json.loads(original)["entries"])==2
    p.goto(source)
    def upload(data):
        p.locator("#read").set_input_files({"name":"prueba.json","mimeType":"application/json","buffer":data.encode()})
    upload(original)
    p.wait_for_function("document.querySelector('#records').children.length===2")
    assert p.locator("#evidence").input_value()=="Se observan 9 componentes."
    upload('{"entries":[]}')
    p.wait_for_function("document.querySelector('#update').classList.contains('warn')")
    assert json.loads(original)==json.loads(download(p,"#json"))
    assert p.evaluate("[localStorage.length,sessionStorage.length]")==[0,0]
    p.locator("#fresh").click()
    p.locator("#topic").fill("Una estrategia para otro problema")
    assert p.locator("#journal [required]").count()==1
    p.locator("#predict button").click()
    p.locator("#verdict").fill("Preguntar primero a quien decide dónde medir.")
    p.locator("#after [type=submit]").click()
    optional=download(p,"#json")
    p.goto(source)
    upload(optional)
    p.wait_for_function("document.querySelector('#records').children.length===3")
    assert "Preguntar primero" in p.locator("#conclusion").text_content()
    print("Bitácora opcional, comparación, texto literal, exportación y recuperación tras una importación inválida.")


def unidades(p,root):
    slides=interactives=questions=0
    overflows=[]
    for i in range(1,9):
        address=f"{root}unidades/{i:02d}/"
        p.goto(address)
        options=p.evaluate("""()=>{
          const a=[...document.querySelectorAll('.conversation details')];
          for(let f of a){
            const exp=f.querySelector("p");
            if(f.open)throw Error("Explicación abierta al iniciar");
            f.querySelector("summary").click();
            if(!f.open || !exp.offsetHeight || !exp.textContent.trim())throw Error("No se puede abrir la explicación");
            f.querySelector("summary").click();
            if(f.open)throw Error("No se puede cerrar la explicación");
          }
          return a.length;
        }""")
        assert options==12
        questions+=options//3
        p.set_viewport_size({"width":1280,"height":720})
        p.goto(address+"aula/index.html")
        p.evaluate("document.fonts.ready")
        length=p.locator(".slide").count()
        for k in range(length):
            slides+=1
            slide=p.locator(".slide.active")
            assert slide.get_attribute("id")==f"p{k+1}"
            if slide.locator("iframe").count():
                interactives+=1
                embedded=slide.frame_locator("iframe")
                embedded.locator(".embed-lab #mount .bench").wait_for()
                assert embedded.locator("#insight").text_content()
            for width,height in [(1280,720),(1024,768),(390,844)]:
                p.set_viewport_size({"width":width,"height":height})
                ex,ey=slide.evaluate("e=>[e.scrollWidth-e.clientWidth,e.scrollHeight-e.clientHeight]")
                if ex>1 or (width>1200 and ey>3):
                    overflows.append((i,k+1,width,ex,ey))
            p.set_viewport_size({"width":1280,"height":720})
            p.keyboard.press("ArrowRight")
        assert p.locator("#next").is_disabled()
        p.keyboard.press("Home")
        assert p.locator("#prev").is_disabled()
    print(questions,"preguntas,",slides,"láminas y",interactives,"simuladores incrustados.")
    assert not overflows,overflows


def laboratorio(p,root):
    count=0
    visited=0
    problems=[]
    for path in sorted((ROOT/"laboratorio").glob("*/index.html")):
        name=path.parent.name
        p.set_viewport_size({"width":1280,"height":900})
        p.goto(root+path.relative_to(ROOT).as_posix())
        assert p.locator("#mount .bench").count()==1, name
        p.locator("#expand").click()
        assert p.locator("#experimento").evaluate("e=>e.classList.contains('big')")
        p.keyboard.press("Escape")
        p.evaluate("document.fonts.ready")
        data=p.evaluate(r"""()=>{
          let moves=0,problems=new Set();
          function check(id){
            moves++;
            const section=document.getElementById('mount');
            if(/NaN|Infinity|undefined/.test(section.innerHTML))problems.add(id+' sin número');
            if(!document.getElementById('insight').textContent)problems.add(id+' sin interpretación');
            if(document.documentElement.scrollWidth>innerWidth+2)problems.add(id+' ancho');
            for(const t of section.querySelectorAll('svg text')){
              const b=t.getBBox(),v=t.ownerSVGElement.viewBox.baseVal;
              if(t.hasAttribute('transform')||(!b.width&&!b.height))continue;
              if(b.x<-2||b.y<-2||b.x+b.width>v.width+2||b.y+b.height>v.height+2){
                problems.add([t.ownerSVGElement.id,t.textContent.slice(0,20),Math.round(b.x),Math.round(b.y)].join('/'));
              }
            }
          }
          function set(e,value){e.value=value;e.dispatchEvent(new Event('input',{bubbles:true}));check(e.id);}
          const mount=document.getElementById('mount');
          check('entrada');
          for(const control of mount.querySelectorAll('input[type=range],select,input[type=checkbox]')){
            if(control.disabled)continue;
            const before=control.value;
            if(control.type==='checkbox'){control.click();check(control.id);control.click();}
            else if(control.tagName==='SELECT'){
              const opts=Array.from(control.options,x=>x.value);
              for(const v of opts.length<=12?opts:[opts[0],opts.at(-1)])set(control,v);
              set(control,before);
            }else{
              for(const v of [control.min,(+control.max + +control.min)/2,control.max,before])set(control,v);
            }
          }
          document.getElementById('restart').click();
          for(const button of mount.querySelectorAll('button[id]')){
            if(!button.disabled&&!['csv','export','save'].includes(button.id)){
              button.click();check(button.id);
            }
          }
          return [moves,[...problems].slice(0,10)];
        }""")
        if name=="agenda":
            p.locator("#restart").click()
            assert "Contorno" in p.locator("#planP").text_content()
            assert "Cara observada" in p.locator("#planQ").text_content()
            p.locator("#cliques").check()
            assert "Cara añadida" in p.locator("#planP").text_content()
            p.locator("#plan").select_option("Q")
            p.locator("#go").click()
            assert p.locator("#plan").is_disabled() and p.locator("#openTasks").text_content()=="Mapa"
            p.locator("#go").click()
            assert "Pausa" in p.locator("#moment").text_content()
            p.locator("#halt").click()
            assert p.locator("#plan").is_enabled() and p.locator("#openTasks").text_content()=="Tiempo libre"
        if name=="promedios":
            p.locator("#restart").click()
            assert "medias idénticas" in p.locator("#means").text_content()
            assert p.locator("#counts tbody tr").nth(1).locator("td").all_inner_texts()==["3","3","6"]
            p.locator("#overlap").click()
            assert "medias distintas" in p.locator("#means").text_content()
            input_at(p,"#layer",2)
            assert "medias distintas" in p.locator("#means").text_content()
            p.locator("#blind").check()
            assert p.locator("#counts").is_hidden()
        count+=1
        visited+=data[0]
        if data[1]:
            problems.append((name,data[1]))
        p.locator("#restart").click()
        p.set_viewport_size({"width":375,"height":768})
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),name
        def results():
            return p.locator("#metrics strong").all_text_contents()
        if name=="rips":
            assert results()==["4","4","0","1","1"]
            p.locator("#next").click()
            assert results()[-1]=="0"
            p.locator("#fill").uncheck()
            assert results()[-1]=="3"
            p.locator("#edit summary").click()
            p.locator("#coords").fill("x,y\n1,1\n9,0")
            p.locator("#apply").click()
            assert p.locator("#bad").text_content()
            p.locator("#coords").fill("x,y\n0,0\n1,0\n0,0")
            p.locator("#apply").click()
            assert not p.locator("#bad").text_content()
            assert results()[0]=="3"
            assert len(download(p,"#export").splitlines())==4
        if name=="cabeceras":
            assert results()==["22","11 / 72","15.28 %","47.14 %"]
            p.locator("#impute").check()
            assert results()[-1]=="42.77 %"
        if name=="temperatura":
            assert results()[2]=="7.302 °C",results()
            p.locator("#center").check()
            assert results()[2]=="0.513 °C"
        if name=="pasillos":
            for d,answer in [("1","1"),("2","3")]:
                p.locator("#doors").select_option(d)
                assert results()[1:]==[answer,"1","1"]
                p.locator("#lock").click()
                p.locator("#query").select_option("b1")
                p.locator("#buy").click()
                assert "dos decisiones" in p.locator("#insight").text_content()
                p.locator("#reveal").click()
                assert results()[1]==answer
        if name=="zigzag":
            assert results()==["1 · 2 · 1","1","1","1"]
            p.locator("#scenario").select_option("1")
            assert results()==["1 · 2 · 1","1","1","0"]
            p.locator("#scenario").select_option("4")
            assert results()==["1 · 9 · 1","1","1","0"]
            p.locator("#complete").check()
            assert results()==["1 · 1 · 1","1","1","1"]
        if name=="bifiltracion":
            assert results()[-1]=="1" and "[2, 4)" in p.locator("#insight").text_content()
            p.locator("#model").select_option("1")
            assert results()[-1]=="0" and "[2, 3) y [3, 4)" in p.locator("#insight").text_content()
        if name=="discos":
            assert abs(float(results()[2])-2/3**.5)<1e-5
            p.locator("#flat").click()
            assert float(results()[3])==1
        if name=="observacion":
            samples=[]
            for world in "ab":
                p.locator("#restart").click()
                p.locator("#case").select_option(world)
                p.locator("#start").click()
                assert not p.locator("#case").is_visible()
                samples.append(download(p,"#save"))
                p.locator("#test").select_option("cal")
                p.locator("#ask").click()
                assert ("aceptada" if world=="a" else "rechazada") in p.locator("#other").text_content()
                assert p.locator("#ask").is_disabled()
            assert samples[0]==samples[1]
    print(count,"laboratorios,",visited,"estados de los controles.")
    assert not problems,problems


if __name__=="__main__":
    checks=(programa,consulta,decisiones,unidades,laboratorio)
    with sitio() as (browser, origin):
        for fn in checks:
            if len(sys.argv)>1 and fn.__name__ not in sys.argv[1:]:
                continue
            messages=[]
            page=navegador(browser,origin,messages)
            try:
                fn(page,origin)
            finally:
                page.close()
                assert not messages,messages[:6]
