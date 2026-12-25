"""Versión portátil del curso. Se incluyen exclusivamente recursos públicos."""
from pathlib import Path
import re
from base64 import b64encode
from paquetes import DOCS, package

SUFFIXES = {".html", ".js", ".css", ".woff2", ".svg", ".png", ".txt", ".md",
            ".csv", ".ipynb", ".pdf", ".zip"}
FOLDERS = {"assets","bitacora","clinica","cuadernos","datos","evaluacion","laboratorio",
           "materiales","programa","proyecto","recursos","unidades"}
HELPTEXT = """Análisis Topológico de Datos · MCD 2027-1 · Universidad de Sonora

1. Extrae todos los archivos. Para empezar, abre index.html en un navegador reciente.
   Mantén las subcarpetas en su sitio. Los experimentos se calculan en el navegador.
2. En materiales están los apuntes, el programa, las hojas, los talleres y la guía del proyecto en PDF.
   Encontrarás además los paquetes de los cuadernos y del proyecto.
3. Si el navegador restringe el acceso a archivos locales, puedes abrir una terminal
   dentro de esta carpeta con Python instalado, ejecutar
       python -m http.server 8700 --bind 127.0.0.1
   y visitar http://127.0.0.1:8700/ en ese mismo equipo.
4. La bitácora se conserva al guardar el JSON y volver a abrirlo. No guardes información
   personal en un equipo compartido. El plan de fechas se puede descargar como CSV.
5. Colab, las fuentes enlazadas y los códigos QR requieren conexión. Para ejecutar
   los cuadernos sin red instala el entorno con antelación. Consulta Recursos.
6. La versión en línea puede tener actualizaciones posteriores.
   https://jfespinoza.github.io/mcd-tda-2027-1/

Los datos conservan sus fichas en datos/. Licencias de terceros en assets/licencias/.
"""


def inline(css):
    """Las fuentes locales viajan en el CSS para poder abrir las páginas con file://."""
    def uri(match):
        font = (css.parent/match[1]).resolve()
        assert font.is_relative_to(DOCS/"assets") and font.is_file()
        return "url(data:font/woff2;base64,"+b64encode(font.read_bytes()).decode()+")"
    return re.sub(r"url\(([^)]+\.woff2)\)",uri,css.read_text()).encode("utf8")


def main():
    files={"LEEME.txt":HELPTEXT.encode("utf8")}
    for path in DOCS.rglob("*"):
        if not path.is_file():
            continue
        rel=path.relative_to(DOCS)
        if rel.as_posix() in {".nojekyll","sitemap.xml","materiales/curso-tda.zip"}:
            continue
        if (path.is_symlink() or path.suffix not in SUFFIXES or
                any(s.startswith(".") for s in rel.parts) or
                (rel!=Path("index.html") and rel.parts[0] not in FOLDERS)):
            raise ValueError(f"Revisar recurso antes de publicar: {path}")
        if path.suffix==".woff2":
            continue
        if path.suffix==".html":
            src=path.read_text(encoding="utf8")
            src=re.sub(r'  <link rel="preload"[^>]+>\n','',src)
            if rel==Path("recursos/index.html"):
                old='<a href="../materiales/curso-tda.zip">descarga el sitio completo</a>'
                assert old in src
                src=src.replace(old,"conserva esta copia del sitio")
            files[rel.as_posix()]=src.encode("utf8")
        elif path.suffix==".css":
            files[rel.as_posix()]=inline(path)
        else:
            files[rel.as_posix()]=path
    package("curso-tda",files)


if __name__ == "__main__":
    main()
