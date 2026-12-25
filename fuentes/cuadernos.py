"""Convierte las guías de laboratorio en cuadernos Jupyter/Colab sin salidas privadas."""
import re
from pathlib import Path
import nbformat as nb
from catalogo import BOOKS

HERE=Path(__file__).parent
OUT=HERE.parent/"docs"/"cuadernos"
SITE="https://jfespinoza.github.io/mcd-tda-2027-1/"
PINS={"ripser":"ripser==0.7.1","gudhi":"gudhi==3.13.0","persim":"persim==0.4.3"}
EXTRAS=["","gudhi","gudhi","ripser","ripser persim","ripser","gudhi","gudhi","gudhi ripser","ripser","gudhi","ripser","ripser","ripser","","gudhi","gudhi"]
SETUP='''import sys
from importlib import metadata, util
import subprocess

deps = {deps}
faltan = [spec for mod, spec in deps.items() if util.find_spec(mod) is None]
if faltan:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", *faltan])

import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import pdist, squareform

SEMILLA = 202701
rng = np.random.default_rng(SEMILLA)
azul, naranja, verde = "#2149d7", "#bd4012", "#126c60"
plt.rcParams.update(dict(
    **{{"figure.figsize": (9, 3.8), "figure.dpi": 120, "axes.spines.top": False,
       "axes.spines.right": False, "axes.titlelocation": "left", "axes.titleweight": "bold",
       "axes.prop_cycle": plt.cycler(color=[azul, naranja, verde, "#725598"])}}))
print("Python", sys.version.split()[0], "· semilla", SEMILLA)
print(" · ".join(p+" "+metadata.version(p) for p in ["numpy","scipy","matplotlib",*(v.split("==")[0] for v in deps.values())]))'''

def generate():
    OUT.mkdir(exist_ok=True,parents=True)
    for code,b in BOOKS.items():
        src=HERE/"cuadernos"/(code+".md")
        cells=[]
        def add(kind,text):
            text=text.strip()
            if not text:return
            create=nb.v4.new_code_cell if kind=="py" else nb.v4.new_markdown_cell
            cell=create(source=text,id=f"tda-{code}-{len(cells):02}")
            if kind=="py":
                compile(text,b.file,"exec")
            cells.append(cell)
        add("md",f"""[Análisis Topológico de Datos]({SITE}) · Universidad de Sonora · MCD 2027-1  /  [Unidad {b.unit}]({SITE}unidades/{b.unit}/)

# {code}. {b.title}

Guarda una copia propia antes de editar. Ejecuta en orden con CPU. Las comprobaciones comparan resultados matemáticos concretos. Al terminar, reinicia el entorno y vuelve a ejecutar todo para detectar dependencias ocultas.""")
        pieces=re.split(r"^~~~python\s*\n(.*?)^~~~\s*$",src.read_text(),flags=re.M|re.S)
        add("md",pieces[0])
        modules=EXTRAS[int(code)-1].split()
        pins={k:PINS[k] for k in modules}
        if code=="09":
            pins["sklearn"]="scikit-learn==1.10.0"
        add("md","## Preparación\n\nEste cuaderno usa NumPy, SciPy y Matplotlib. La celda muestra las versiones del entorno."+
            (" Si faltan bibliotecas adicionales, instala únicamente "+", ".join(pins.values())+" en el entorno de ejecución." if pins else ""))
        add("py",SETUP.format(deps=pins))
        for i,text in enumerate(pieces[1:]):
            add("py" if i%2==0 else "md",text)
        add("md",f"""## Cierre

En tu [bitácora]({SITE}bitacora/?cuaderno={code}), distingue el resultado comprobado, su interpretación y lo que aún no puedes concluir. Registra la decisión que tomarías de otra manera en un conjunto nuevo. Si usaste IA, incluye una propuesta concreta y la prueba independiente que aplicaste.

[Volver a la unidad]({SITE}unidades/{b.unit}/) · [Entorno y recursos]({SITE}recursos/)""")
        doc=nb.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"},"colab":{"name":b.file,"provenance":[]}})
        nb.validate(doc)
        path=OUT/b.file
        text=nb.writes(doc)+"\n"
        if not path.exists() or path.read_text()!=text:path.write_text(text)
        print(b.file,len(cells),"celdas")

if __name__=="__main__":
    generate()
