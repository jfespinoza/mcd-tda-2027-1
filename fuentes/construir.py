"""Genera páginas estáticas con enlaces relativos. Ejecutar desde la raíz."""
from regionales import regionales
import json
import re
import subprocess
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markdown_it import MarkdownIt
from markupsafe import Markup
from catalogo import NAV, UNITS, LABS, BOOKS
from criterios import GUIAS, CHECKLIST
from lectura import sections, questions, deck
from graficos import icon, glyph, miniature
from experimentos import EXPERIMENTOS
from sesiones import SESIONES, TALLERES

SRC = Path(__file__).resolve().parent
DOCS = SRC.parent / "docs"
SITE = "https://jfespinoza.github.io/mcd-tda-2027-1/"
REPO = "https://github.com/jfespinoza/mcd-tda-2027-1"
COLAB = "https://colab.research.google.com/github/jfespinoza/mcd-tda-2027-1/blob/main/docs/cuadernos/"
INTRO = ("Análisis Topológico de Datos de la Maestría en Ciencia de Datos de la Universidad de Sonora. "
         "Curso 2027-1 con laboratorios interactivos, cuadernos y taller de investigación.")
env=Environment(loader=FileSystemLoader(SRC/"plantillas"), autoescape=select_autoescape(["html"]),
                undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
env.globals.update(nav=NAV,units=UNITS, labs=LABS, books=BOOKS, icon=icon, glyph=glyph,site=SITE,repo=REPO,colab=COLAB)
md=MarkdownIt("commonmark",{"html":True,"typographer":False}).enable("table")
formulas={}
pages={}


def tex(match):
    expr=match[2].strip()
    key=(expr,len(match[1])==2)
    if key not in formulas:
        formulas[key]=f"ECUACIONC{len(formulas)}FC"
    return formulas[key]


def rich(source):
    """Las expresiones van entre $ o $$ y se convierten a HTML + MathML al final."""
    body=md.render(re.sub(r"(\${1,2})(.+?)\1",tex,source,flags=re.S))
    body=re.sub(r"<table>",'<div class="tablebox" tabindex="0" role="region" aria-label="Tabla desplazable"><table>',body)
    return Markup(body.replace("</table>","</table></div>"))


def gloss(source):
    return Markup(rich(source).strip().removeprefix("<p>").removesuffix("</p>"))


def write_text(path,text):
    path.parent.mkdir(exist_ok=True,parents=True)
    if not path.exists() or path.read_text(encoding="utf-8")!=text:
        path.write_text(text,encoding="utf-8")


def page(url,template,title,description=INTRO,*,scripts=(),styles=(),math=False,**options):
    context=dict(url=url,current=url.partition("/")[0],r="../"*url.count("/"),title=title,
                 description=description,scripts=scripts,styles=styles,math=math,**options)
    pages[url]=env.get_template(template+".html").render(**context)


def render():
    replacements={}
    if formulas:
        js="""const k=require("./docs/assets/katex/katex.min.js");
        const all=JSON.parse(require("fs").readFileSync(0,"utf8"));
        console.log(JSON.stringify(all.map(([s,displayMode])=>k.renderToString(s,{displayMode,
          strict:"error",throwOnError:true,trust:false}))));"""
        proc=subprocess.run(["node","-e",js],cwd=SRC.parent,capture_output=True,text=True,input=json.dumps(list(formulas)))
        if proc.returncode:
            raise ValueError(proc.stderr[-1800:])
        replacements=dict(zip(formulas.values(),json.loads(proc.stdout),strict=True))
    for url,html in pages.items():
        final=re.sub(r"ECUACIONC\d+FC",lambda m:replacements[m[0]],html)
        write_text(DOCS/url/"index.html",final.strip()+"\n")
    write_text(DOCS/"sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
         ''.join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in pages)+"</urlset>\n")
    write_text(DOCS/".nojekyll","")
    print(f"{len(pages)} páginas, {len(formulas)} expresiones matemáticas distintas.")


env.filters.update(rich=rich,gloss=gloss)

def build():
    page("","inicio","Análisis Topológico de Datos · MCD 2027-1",scripts=("topologia","muestra","portada"))
    datos=regionales()
    for key,values in datos.items():
        write_text(DOCS/f"assets/js/{key}.js",f"/* Generado desde datos/{key}.csv */\nwindow.{key}="+
                   json.dumps(values,separators=(",",":"))+";\n")
    assert LABS.keys()==EXPERIMENTOS.keys()
    page("laboratorio/","laboratorio","Laboratorio interactivo", styles=("interior","lab"),miniature=miniature)
    items=list(LABS.values())
    for i,item in enumerate(items):
        info=EXPERIMENTOS[item.slug]
        scripts=["topologia","taller"]
        if item.slug in datos:
            scripts.append(item.slug)
        scripts.append(info.script)
        page(f"laboratorio/{item.slug}/","experimento",item.title,item.question,styles=("interior","lab"),math=True,
             item=item,n=f"{i+1:02}",scripts=scripts,info=info,u=UNITS[int(item.unit)-1],nxt=items[(i+1)%len(items)])
    assert len(SESIONES)==28 and len(TALLERES)==4
    deckstarts={}
    for unit in UNITS:
        for i,slide in enumerate(deck(unit),start=1):
            found=re.search(r"^Sesión (\d+)",slide.kind)
            if found:
                deckstarts.setdefault(int(found[1]),i)
            if slide.kind.startswith("Sesiones 27"):
                deckstarts.setdefault(27,i)
                deckstarts.setdefault(28,i)
    assert len(deckstarts)==28,deckstarts
    page("programa/","programa","Programa del curso",scripts=("calendario",),styles=("interior",),
          sessions=SESIONES,deckstarts=deckstarts,extras=TALLERES,weekdays=["Lunes","Martes","Miércoles","Jueves","Viernes"])
    page("unidades/","unidades","Unidades de estudio",styles=("interior",))
    quizbank=questions()
    for i,u in enumerate(UNITS):
        slug=f"unidades/{u.id}/"
        quiz,transfer=quizbank[u.id]
        page(slug,"unidad",u.title,u.question,styles=("interior",),math=True,u=u,
             sections=sections(u.id),quiz=quiz,transfer=transfer,miniature=miniature,
             previous=UNITS[i-1] if i else None,nxt=UNITS[i+1] if i+1<len(UNITS) else None)
        page(slug+"aula/","aula",f"Aula · {u.title}",u.question,styles=("interior","aula"),
             scripts=("aula",),math=True,u=u,slides=deck(u),miniature=miniature)
    for key,options in GUIAS.items():
        page(key+"/","guia",**options,sections=sections(key),checklist=CHECKLIST,
             math=True,styles=("interior",),scripts=("proyecto",) if key=="proyecto" else ())
    page("bitacora/","bitacora","Bitácora de decisiones",sessions=SESIONES,styles=("interior","bitacora"),scripts=("bitacora",))
    page("clinica/","clinica","Clínica de proyectos",scripts=("clinica",),styles=("interior","clinica"))
    # CONTENIDOS
    render()

if __name__=="__main__":
    build()
