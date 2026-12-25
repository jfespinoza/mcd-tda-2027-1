"""Edición en papel de los temas. Toma el HTML y los SVG ya calculados del sitio."""
import argparse
import base64
import re
from pathlib import Path
from types import SimpleNamespace as NS
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup
import segno

from catalogo import LABS, UNITS
from graficos import glyph
from imprimir import DOCS, SRC, SITE, M, chrome, sync_playwright, font_style, render
from lectura import sections, questions

SOURCE = SRC/"impresos"
TITLE = "Análisis Topológico de Datos · Apuntes y problemas"
PAIRS = {
    "informe": ("observacion","observed","Veinticuatro registros aceptados. ¿Qué falta para decidir?"),
    "registro": ("observacion","observed other","La ubicación de cada punto es compatible con dos mecanismos."),
    "distancia": ("pasillos","hall","Un camino continuo de cinco tramos de A a D."),
    "escalas": ("golfo","map curve","Catálogo de 158 eventos de ComCat y curva de componentes en el plano."),
    "entrada": ("cabeceras","sites shares","Sonora, 72 cabeceras. INEGI, datos de población de 2020."),
    "caras": ("agenda","planP planQ","Cuatro tramos de 90 segundos. El mismo tiempo por tarea y por par permite dos complejos de coincidencias."),
    "filtracion": ("rips","ripsCloud diagram","Cuadrado de lado uno a escala 1.1 y sus puntos de persistencia finita."),
    "nervio": ("cech","cech rips","Discos de diámetro 1.075 en un triángulo de lado 1. Čech a la izquierda y Rips a la derecha."),
    "alfa": ("discos","disks","Los tres pares se tocan. Un punto común exige aumentar el radio."),
    "eleccion": ("golfo","map curve","Una nube geográfica admite varias elecciones de distancia. Fuente de los eventos, USGS y redes contribuyentes."),
    "cobertura": ("discos","disks factors","El mínimo para la intersección triple supera al factor por pares. Los tres radios base valen uno."),
    "modulo": ("bifiltracion","lattice complex","Cada entrada es un número de Betti. Las flechas verticales contienen información adicional."),
    "barras": ("rips","ripsCloud diagram","Los tres puntos de grado cero con la misma muerte se representan con su multiplicidad."),
    "algoritmo": ("reduccion","matrix","La columna CD se reduce a cero al sumar sucesivamente las columnas AD, BC y AB."),
    "cavidad": ("hexagono","hex paths","El séptimo punto se mueve. El parámetro del eje de persistencia es el diámetro."),
    "emparejar": ("estabilidad","bd costs","Apareamiento de dos diagramas y sus costos individuales. Las diagonales admiten multiplicidad."),
    "estabilidad": ("estabilidad","bd","Un punto puede emparejarse con su proyección a la diagonal."),
    "presupuesto": ("costo","bars","Conteo antes de la reducción para una nube de mil puntos. Escala logarítmica."),
    "golfo": ("golfo","map curve","Eventos seleccionados desde magnitud 5.0, con la distancia plana. Fuente, USGS y redes contribuyentes."),
    "densidad": ("densidad","net rows","El mismo octágono y dos maneras de incluir su centro. La escala de Rips es el diámetro."),
    "morse": ("reeb","torus cut","Nivel x = 0.2. La sección tiene dos componentes."),
    "reeb": ("reeb","reeb","Cada rama corresponde a una familia de componentes de los niveles regulares."),
    "cubos": ("cubico","betti","Curvas de Betti de la cuadrícula inicial. Comprueba la convención para los píxeles en diagonal."),
    "mapper": ("mapper","data mapper","Seis intervalos sobre la coordenada horizontal y grupos calculados en cada preimagen."),
    "interpretacion": ("mapper","data mapper","Ahora se usa la coordenada vertical. Compara el grupo señalado con el de la página anterior."),
    "panorama": ("panoramas","bars lands","A la izquierda se conservan las identidades. A la derecha se ordenan las alturas en cada argumento."),
    "promedios": ("promedios","units means","Cada renglón representa una unidad. Los dos promedios de las funciones coinciden."),
    "imagen": ("panoramas","bars","Descartar amplitud, localización o multiplicidad tiene consecuencias distintas."),
    "redes": ("redes","tower shrikhande","Grafo de la torre y grafo de Shrikhande. Compara los vecinos de un vértice."),
    "validacion": ("temperatura","months","Una serie temporal requiere una separación compatible con el objetivo. Datos de NASA POWER."),
    "dictamen": ("cabeceras","sites shares","¿Qué cambia cuando se pondera por población? INEGI, Censo 2020."),
    "retardo": ("retardos","signal delays","Un retardo de un cuarto de periodo genera pares en una circunferencia."),
    "tiempo": ("temperatura","months curve","Temperatura media por mes y pares a tres meses, 2022–2025. Datos de NASA POWER."),
    "curvas": ("vineyards","vines squares","Un cruce admite dos continuaciones compatibles con los puntos sin etiquetas."),
    "mapas": ("zigzag","middle zigbars","La posición intermedia recibe dos flechas. Aquí hay una clase común y otra exclusiva de la unión."),
    "parametros": ("bifiltracion","lattice complex","Los dos parámetros crecen a lo largo de una ruta. El rango vertical se indica con r."),
    "frase": ("golfo","map","Proyección local de la selección inicial. Fuente, USGS y redes contribuyentes."),
    "evidencia": ("golfo","curve","Curva de componentes para los 158 eventos del primer recorte. Fuente, ComCat."),
    "replica": ("hexagono","hex","Una ficha adicional permite controlar el tamaño de la muestra."),
    "respuesta": ("cabeceras","sites shares","Separar dos denominadores puede cambiar un argumento. INEGI, datos de población de 2020."),
    "regreso": ("observacion","observed other","Vuelve al primer registro. ¿Qué pregunta harías hoy?"),
}


def qr(url):
    q = segno.make(url,error="m",micro=False)
    w = q.symbol_size(border=4)[0]
    d = "".join(f"M{x+4} {y+4}h1v1h-1z"
                for y,row in enumerate(q.matrix) for x,t in enumerate(row) if t)
    return Markup(f'<svg viewBox="0 0 {w} {w}" aria-hidden="true" shape-rendering="crispEdges">'
                  f'<rect width="{w}" height="{w}" fill="white"/><path fill="#12213b" d="{d}"/></svg>')


def katex():
    folder = DOCS/"assets/katex"
    def inline(match):
        return "url(data:font/woff2;base64,"+base64.b64encode((folder/match[1]).read_bytes()).decode()+")"
    return re.sub(r"url\((fonts/[^)]+)\)",inline,(folder/"katex.min.css").read_text())


def matrix():
    # Columna de la arista CD y sus tres sumas, en el orden de vértices A, B, C, D.
    svg=['<svg role="img" aria-label="Reducción de la columna CD" viewBox="0 0 530 160">']
    for k,(label,ones) in enumerate([("CD","CD"),("+ AD","AC"),("+ BC","AB"),("+ AB","")]):
        x=96+k*117
        svg.append(f'<text x="{x}" y="18" text-anchor="middle" font-size="17" fill="#132445">{label}</text>')
        for j,v in enumerate("ABCD"):
            y=43+30*j
            color="#2149d7" if v in ones else "#e7edfa"
            ink="white" if v in ones else "#425777"
            if k==0:
                svg.append(f'<text x="21" y="{y+6}" font-size="17" fill="#132445">{v}</text>')
            svg.append(f'<rect x="{x-30}" y="{y-13}" width="60" height="26" rx="4" fill="{color}"/>')
            svg.append(f'<text x="{x}" y="{y+6}" text-anchor="middle" font-size="17" fill="{ink}">{int(v in ones)}</text>')
        if k<3:
            svg.append(f'<text x="{x+46}" y="92" font-size="22" fill="#a84318">→</text>')
    return Markup("".join(svg)+"</svg>")


def art(browser):
    page = browser.new_page()
    page.goto((DOCS/"index.html").as_uri())
    result = {"portada":Markup(page.locator("#filtracion").evaluate("s=>s.outerHTML"))}
    for slug in sorted({v[0] for v in PAIRS.values()}):
        page.goto((DOCS/"laboratorio"/slug/"index.html").as_uri())
        for name,(lab,plots,caption) in PAIRS.items():
            if slug!=lab:
                continue
            if name=="algoritmo":
                result[name]=NS(panels=[matrix()],caption=caption)
                continue
            if name=="interpretacion":
                page.locator("#lens").select_option("y")
            if name=="golfo":
                page.locator("#mag").evaluate("el=>{el.value=5;el.dispatchEvent(new Event('input'))}")
            if name in ("evidencia", "frase", "escalas"):
                page.locator("#restart").click()
            svg = []
            for key in plots.split():
                raw = page.locator("svg#"+key).evaluate("""e=>{
                    let s=e.cloneNode(true);
                    s.removeAttribute("id");s.removeAttribute("style");return s.outerHTML;
                }""")
                svg.append(Markup(raw))
            result[name] = NS(panels=svg,caption=caption)
    page.close()
    return result


def inside(tag):
    return Markup(tag.decode_contents(formatter="minimal"))


def chapters(plots):
    prompts=dict(line.split(" | ",1) for line in (SOURCE/"preguntas-libro.txt").read_text().splitlines())
    quizzes=questions()
    units=[]
    folio=3
    for u in UNITS:
        url=SITE+f"unidades/{u.id}/"
        soup=BeautifulSoup((DOCS/f"unidades/{u.id}/index.html").read_text(),"html.parser")
        for tag in soup.select("a[href]"):
            tag["href"]=urljoin(url,tag["href"])
            if tag["href"].startswith(SITE):
                tag["href"]=tag["href"].replace("index.html","")
        articles=[]
        for number,part in enumerate(sections(u.id),start=1):
            section=soup.select_one("section#"+part.id)
            section.find("h2").decompose()
            for a in section.select(".demo"):
                a.decompose()
            for summary in section.select("details summary"):
                summary.name="h3"
            for detail in section.select("details"):
                detail.unwrap()
            destination=SITE+f"laboratorio/{part.lab}/" if part.lab else url+"#"+part.id
            label=LABS[part.lab].title if part.lab else "Apuntes de la unidad "+u.id
            articles.append(NS(title=part.name,anchor=f"u{u.id}-{part.id}",n=number,body=inside(section),
                               plot=plots.get(part.id),prompt=prompts.pop(part.id),
                               url=destination,label=label,lab=part.lab))
        quiz,transfer=quizzes[u.id]
        tasks=[]
        for index,(form,q) in enumerate(zip(soup.select(".conversation"),quiz,strict=True),start=1):
            legend=form.find("h3")
            legend.find("span",class_="mono").decompose()
            options=[inside(t) for t in form.select("summary > span")]
            k=next(i for i,op in enumerate(q.options) if op.correct)
            tasks.append(NS(question=inside(legend),options=options,key="ABC"[k],answer=options[k],
                            reason=q.options[k].reason,n=index))
        units.append(NS(unit=u,start=folio,end=folio+len(articles),articles=articles,url=url,
                        tests=tasks,challenge=inside(soup.select_one("#verifica > p:last-child"))))
        folio+=len(articles)+1
    assert not prompts
    assert folio==55
    return units


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--prueba",type=Path)
    args=p.parse_args()
    dest=args.prueba or M
    dest.mkdir(exist_ok=True,parents=True)
    env=Environment(loader=FileSystemLoader(SOURCE),trim_blocks=True,lstrip_blocks=True,
                    undefined=StrictUndefined,autoescape=select_autoescape(["html"]))
    env.globals.update(site=SITE,glyph=glyph,qr=qr,katex=Markup(katex()),fonts=font_style(),
                       logo=Markup((DOCS/"assets/simbolo.svg").read_text()))
    with sync_playwright() as pw:
        browser=chrome(pw)
        plots=art(browser)
        units=chapters(plots)
        html=env.get_template("apuntes.html").render(title=TITLE,units=units,cover=plots["portada"])
        render(browser,html,dest/"apuntes.pdf",TITLE,expected=58,debug=bool(args.prueba))
        browser.close()


if __name__=="__main__":
    main()
