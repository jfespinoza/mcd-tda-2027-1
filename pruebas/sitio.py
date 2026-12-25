"""Integridad de documentos, enlaces, fórmulas, descargas y archivos portátiles."""
import re
import struct
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree
from zipfile import ZipFile

import nbformat
from bs4 import BeautifulSoup
from pypdf import PdfReader

P = Path(__file__).resolve().parents[1] / "docs"
URL = "https://jfespinoza.github.io/mcd-tda-2027-1/"
COLAB = "https://colab.research.google.com/github/jfespinoza/mcd-tda-2027-1/blob/main/docs/"
pages = {}
external = set()
books = set()
linked = set()
bad = []


def follow(src, url):
    full = urljoin(URL + src, url)
    if full.startswith(COLAB):
        books.add(full[len(COLAB):])
        full = URL + full[len(COLAB):]
    if not full.startswith(URL):
        if not url.startswith("https://"):
            bad.append((src, url, "fuera del árbol"))
        external.add(full)
        return
    file = urlsplit(full[len(URL):])
    path = unquote(file.path) or "index.html"
    if path.endswith("/"):
        path += "index.html"
    if not (P/path).is_file():
        bad.append((src, url, "ausente"))
    if path.endswith(".html") and file.fragment:
        if unquote(file.fragment) not in pages.get(path, set()):
            bad.append((src, url, "ancla inexistente"))
    linked.add(path)


def main():
    assert (P/".nojekyll").exists()
    img = (P/"assets/portada.png").read_bytes()
    assert struct.unpack(">II",img[16:24]) == (1200,630)
    html = {}
    titles = set()
    for f in P.rglob("*.html"):
        text = f.read_text()
        name = f.relative_to(P).as_posix()
        assert not re.search(r"ECUACIONC\d+FC|katex-error|undefined/|/tmp/|/home/|/srv/", text), name
        soup = BeautifulSoup(text,"html.parser")
        assert soup.html["lang"].startswith("es") and len(soup.find_all("h1")) == 1
        assert soup.title.string not in titles, name
        titles.add(soup.title.string)
        assert soup.select_one("link[rel='canonical']")["href"] == URL+name.removesuffix("index.html")
        ids = [node["id"] for node in soup.select("[id]")]
        assert len(ids) == len(set(ids)), name
        assert len(soup.select("span.katex")) == len(soup.find_all("math")), name
        assert not soup.select("form.quiz, #verifica input, #verifica button")
        if soup.select_one("section#verifica"):
            assert len(soup.select("#verifica article.conversation")) == 4, name
            for group in soup.select("#verifica article.conversation"):
                assert len(group.select("details > summary + p")) == 3, name
        pages[name] = set(ids)
        html[name] = soup
    sitemap = ElementTree.parse(P/"sitemap.xml")
    assert {node.text for node in sitemap.iterfind(".//{*}loc")} == {URL+p.removesuffix("index.html") for p in pages}
    for name,soup in html.items():
        for attr in ("href", "src", "data-src"):
            for element in soup.find_all(attrs={attr:True}):
                follow(name, element[attr])
        follow(name, soup.select_one("meta[property='og:image']")["content"])
    for f in P.rglob("*.css"):
        for match in re.findall(r"url\((.*?)\)",f.read_text()):
            follow(f.relative_to(P).as_posix(),match.strip("\"'"))
    assert not bad,bad
    files = {f.relative_to(P).as_posix() for f in (P/"cuadernos").glob("*.ipynb")}
    assert books == files, books.symmetric_difference(files)
    archives = list((P/"materiales").glob("*.zip"))
    assert archives
    for path in archives:
        with ZipFile(path) as archive:
            assert archive.testzip() is None
            for f in archive.namelist():
                assert not f.startswith("/") and ".." not in Path(f).parts
                rel = f.partition("/")[2]
                if rel.startswith(("cuadernos/","datos/")):
                    assert (P/rel).read_bytes() == archive.read(f),f
            if path.name.startswith("laboratorios"):
                assert {f.partition("/")[2] for f in archive.namelist() if f.endswith(".ipynb")} == files
    for f in books:
        data = nbformat.read(P/f,as_version=4)
        nbformat.validate(data)
        assert not any(cell.outputs or cell.execution_count for cell in data.cells if cell.cell_type == "code")
    for f in P.rglob("*.pdf"):
        doc = PdfReader(f)
        assert len(doc.pages)==(58 if f.name=="apuntes.pdf" else 4)
        for page in doc.pages:
            assert page.extract_text().strip()
            for ann in page.get("/Annots",[]):
                action=ann.get_object().get("/A",{})
                if "/URI" in action:
                    follow(f.relative_to(P).as_posix(),str(action["/URI"]))
        if f.name=="apuntes.pdf":
            assert len(doc.named_destinations)>=25
    assert not set(pages).difference(linked)
    print(f"{len(html)} páginas, {len(linked)} destinos locales, {len(books)} cuadernos, "
          f"{len(archives)} paquetes, {len(external)} enlaces externos inventariados.")


if __name__ == "__main__":
    main()
