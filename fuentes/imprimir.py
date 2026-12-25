"""Edición en papel con las mismas tablas y títulos que el sitio."""
import argparse
import base64
import os
import shutil
import re
import math
from pathlib import Path
from io import BytesIO

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from catalogo import UNITS
from graficos import miniature, glyph
from sesiones import SESIONES, TALLERES
from criterios import RUBRICS, WEIGHTS
from construir import DOCS, SITE, SRC

M=DOCS/"materiales"
TITLES={"programa":"Programa del curso","rubricas":"Rúbricas de evaluación","hojas":"Hojas de trabajo",
        "talleres":"Talleres de ampliación"}
MARKS={
    "03":"Pregunta y respaldo","05":"Ejercicio 1","06":"Acceso y datos","08":"Ejercicio 2","10":"Lectura A y protocolo",
    "12":"Ejercicio 3","14":"Figura piloto","19":"Ejercicio 4","20":"Lectura B y objeción",
    "23":"Resultados","24":"Borrador","25":"Dictamen","26":"Artículo y respuesta","27":"Defensa","28":"Defensa"
}
PROMPTS=[
    "Separa el fenómeno, el registro y el mecanismo que produciría el mismo anillo.",
    "Compara la distancia en un plano con la longitud de una ruta permitida.",
    "Elige una pregunta que pueda perder el TDA y un conjunto de datos alternativo.",
    "Construye dos complejos con idéntico grafo y distintas interacciones.",
    "Ordena los símplices y calcula los extremos de una barra con empates.",
    "Contrasta Čech, alfa y Rips. Documenta las unidades y los permisos de datos.",
    "Calcula núcleos, imágenes y cocientes sobre el campo de dos elementos.",
    "Explica el octaedro de Rips del hexágono y predice el efecto de un punto oculto.",
    "Reduce columnas a mano y verifica un caso límite con una biblioteca.",
    "Lee rangos, barras y diagramas. Deja por escrito la primera versión de métodos.",
    "Calcula emparejamientos y distingue los costos máximo y acumulado.",
    "Deriva una cota, comprueba un ejemplo y explica qué queda sin identificar.",
    "Compara memoria y tiempo. Establece un límite de cálculo justificable.",
    "Decide si el contraste con un método sencillo sostiene el proyecto.",
    "Estudia los puntos críticos del toro y construye el cociente de Reeb.",
    "Modela intensidad, borde y conectividad en una filtración cúbica.",
    "Revisa lente, cubierta y grupos en las preimágenes de una misma muestra.",
    "Convierte barras en panoramas e imágenes. Examina la entropía y las unidades.",
    "Compara dos redes de igual espectro y diseña una alternativa de bajo costo.",
    "Detecta fuga entre grupos. Intercambia una figura y recibe una objeción de fondo.",
    "Estudia periodicidad, retardos, ventanas y controles con dependencia temporal.",
    "Discute la identidad de una clase al cruzarse trayectorias en un vineyard.",
    "Distingue CROCKER, zigzag y bifiltración. Justifica una variante de tu resultado.",
    "Intercambia el manuscrito, verifica antecedentes y elige la revista objetivo.",
    "Reproduce una figura ajena, revisa la objeción y documenta el primer fallo.",
    "Resuelve un caso nuevo y responde las objeciones con referencias al texto.",
    "Presenta o discute una afirmación bajo un cambio que el autor no anticipó.",
    "Cierra las defensas y vuelve a contrastar las decisiones de la primera sesión.",
]


def font_style():
    src=(DOCS/"assets/css/curso.css").read_text().split(":root{")[0]
    def uri(match):
        path=DOCS/"assets/fonts"/match[1]
        return "url(data:font/woff2;base64,"+base64.b64encode(path.read_bytes()).decode()+")"
    return re.sub(r"url\(\.\./fonts/([^)]+)\)",uri,src)


def hexagon():
    c=(89,77)
    points=[(c[0]+80*math.cos(i*math.pi/3),c[1]-80*math.sin(i*math.pi/3)) for i in range(6)]
    out=['<svg viewBox="0 0 178 155" role="img" aria-label="Hexágono de radio 80 milímetros con vértices de A a F">']
    pts=" ".join(f"{x:.7f},{y:.7f}" for x,y in points)
    out.append(f'<polygon points="{pts}" stroke="#294ebd" fill="none" stroke-width=".5"/>')
    out.append('<path d="M89 77H169" stroke="#8ea0c8" stroke-dasharray="1 1" stroke-width=".4"/>')
    for i,(x,y) in enumerate(points):
        out.append(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#153da9"/>')
        tx=x+(x-89)*.062
        ty=y+(y-77)*.068+1.5
        out.append(f'<text x="{tx}" y="{ty}" font-size="4.5" text-anchor="middle" fill="#12213b">{"ABCDEF"[i]}</text>')
    out.append('<path d="M87 77H91 M89 75V79" stroke="#12213b" stroke-width=".45"/></svg>')
    return Markup("".join(out))


def chrome(pw):
    exe=os.getenv("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    return pw.chromium.launch(executable_path=exe,headless=True)


def publish(blob,target,title,count):
    reader=PdfReader(BytesIO(blob))
    if count is not None:
        assert len(reader.pages)==count,(target,len(reader.pages))
    writer=PdfWriter(clone_from=reader)
    writer.add_metadata({"/Title":title+" · TDA 2027-1","/Author":"Análisis Topológico de Datos · MCD · Universidad de Sonora",
                          "/CreationDate":"D:20261225000000Z","/ModDate":"D:20261225000000Z"})
    p=BytesIO()
    writer.write(p)
    if not target.is_file() or p.getvalue()!=target.read_bytes():
        target.write_bytes(p.getvalue())
    print(target.name,len(reader.pages),"páginas")


def render(browser,html,out,title,*,expected=None,debug=False):
    page=browser.new_page(viewport={"width":816,"height":1056},locale="es-MX")
    page.emulate_media(media="print")
    page.set_content(html,wait_until="load")
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.fonts.check('500 30px News') && document.fonts.check('500 13px DM')")
    page.evaluate("if(window.ajustar)window.ajustar()")
    rem=page.eval_on_selector_all(".paper-main","""nodes => nodes.map(e=>{
        const y=e.getBoundingClientRect().bottom;
        const last=Math.max(...[...e.children,...e.querySelectorAll(".prompt,.key")].map(el=>el.getBoundingClientRect().bottom));
        return [Math.floor(y-last),e.scrollWidth-e.clientWidth];
    })""")
    print(out.name,rem)
    overflow=[(i+1,h,w) for i,(h,w) in enumerate(rem) if h<0 or w>2]
    if overflow and not debug:
        raise RuntimeError(f"Desborde, {out.name}: {overflow}")
    raw=page.pdf(prefer_css_page_size=True,print_background=True,display_header_footer=False,tagged=True,outline=True)
    publish(raw,out,title,expected)
    page.close()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--prueba",type=Path,help="Ruta alternativa para inspeccionar pruebas.")
    args=parser.parse_args()
    dest=args.prueba or M
    dest.mkdir(exist_ok=True,parents=True)
    env=Environment(loader=FileSystemLoader(SRC/"impresos"),trim_blocks=True,lstrip_blocks=True,
                    undefined=StrictUndefined,autoescape=select_autoescape(["html"]))
    env.globals.update(site=SITE,units=UNITS,glyph=glyph,miniature=miniature,sessions=SESIONES,talleres=TALLERES,
                       rubrics=RUBRICS,weights=WEIGHTS,hexagon=hexagon(),marks=MARKS,prompts=PROMPTS,
                       fonts=font_style(),logo=Markup((DOCS/"assets/simbolo.svg").read_text()))
    with sync_playwright() as pw:
        browser=chrome(pw)
        for key,title in TITLES.items():
            html=env.get_template(key+".html").render(title=title)
            render(browser,html,dest/(key+".pdf"),title,expected=4,debug=bool(args.prueba))
        browser.close()


if __name__=="__main__":
    main()
