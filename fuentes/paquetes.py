"""Distribución de prácticas y plantillas. El ZIP no recoge cuadernos de terceros."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from catalogo import BOOKS

SRC=Path(__file__).resolve().parent
ROOT=SRC.parent
DOCS=ROOT/"docs"
M=DOCS/"materiales"
EPOCH=1798156800
STAMP=(2026,12,25,0,0,0)
ARTICULO=["articulo.tex","articulo.md","LEEME.md","01-protocolo.md","02-lectura.md",
          "03-afirmaciones.csv","04-revista.md","05-dictamen.md","06-respuesta.md"]
REPLICA=["LEEME.md","puntos.csv","referencia.csv","reproducir.py"]


def package(name,files):
    path=M/(name+".zip")
    with ZipFile(path,"w") as z:
        for rel,data in sorted(files.items()):
            item=ZipInfo(f"{name}/{rel}",date_time=STAMP)
            item.compress_type=ZIP_DEFLATED
            item.external_attr=0o100644 << 16
            item.create_system=3
            z.writestr(item,data if isinstance(data,bytes) else data.read_bytes())
    with ZipFile(path) as z:
        assert z.testzip() is None
        print(path.name, len(z.namelist()),"archivos")


def latex():
    with tempfile.TemporaryDirectory() as t:
        shutil.copyfile(SRC/"proyecto/articulo.tex",Path(t)/"articulo.tex")
        env=dict(os.environ,SOURCE_DATE_EPOCH=str(EPOCH),FORCE_SOURCE_DATE="1",TZ="UTC")
        for _ in range(2):
            cmd=["pdflatex","-interaction=nonstopmode","-halt-on-error","-no-shell-escape","articulo.tex"]
            p=subprocess.run(cmd,cwd=t,capture_output=True,env=env)
            if p.returncode:
                raise RuntimeError(p.stdout.decode(errors="replace")[-1500:])
        assert "Overfull" not in (Path(t)/"articulo.log").read_text(errors="replace")
        return (Path(t)/"articulo.pdf").read_bytes()


def main():
    data=["golfo.csv","procedencia.txt","temperatura.csv","temperatura.txt","cabeceras.csv","cabeceras.txt"]
    intro="""# Prácticas de Análisis Topológico de Datos · 2027-1

Universidad de Sonora · Maestría en Ciencia de Datos

Descomprime la carpeta completa. Conserva juntas las carpetas cuadernos y datos.
Para trabajar en un entorno propio utiliza Python 3.12 y crea un entorno virtual.
Se requiere conexión para instalar las dependencias por primera vez.

## Linux y macOS

    python3.12 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python -m jupyter lab

## Windows con PowerShell

    py -3.12 -m venv .venv
    .venv\\Scripts\\python.exe -m pip install -r requirements.txt
    .venv\\Scripts\\python.exe -m jupyter lab

Abre el cuaderno elegido y guarda una copia privada. Lee la pregunta antes de ejecutar.
Los CSV proceden del USGS y las redes contribuyentes, INEGI y NASA POWER.
Consulta los tres archivos de procedencia para las atribuciones, versiones y límites.

[Apuntes y lecturas](https://jfespinoza.github.io/mcd-tda-2027-1/recursos/)

## Índice

"""
    intro+="".join(f"- {b.id}. {b.title} · unidad {b.unit}\n" for b in BOOKS.values())
    intro+="\nLos 17 cuadernos se consultan según el problema. El 17 explora filtraciones por escala y densidad. No se entregan prácticas por separado.\n"
    package("laboratorios-tda",{
        "LEEME.md":intro.encode("utf-8"),"requirements.txt":ROOT/"requirements.txt",
        "bitacora.md":M/"bitacora.md",
        **{"datos/"+f:DOCS/"datos"/f for f in data},
        **{"cuadernos/"+b.file:DOCS/"cuadernos"/b.file for b in BOOKS.values()}})
    package("proyecto-tda",{
        "bitacora.md":M/"bitacora.md","vista-previa.pdf":latex(),
        **{f:SRC/"proyecto"/f for f in ARTICULO},
        **{"reproduccion/"+f:SRC/"proyecto/reproduccion"/f for f in REPLICA}})

if __name__=="__main__":
    main()
