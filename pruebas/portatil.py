"""Prueba el sitio portátil extraído, con la red del navegador desactivada."""
from pathlib import Path
import tempfile
import re
from base64 import b64decode
from zipfile import ZipFile

from navegador import ROOT, navegador, sitio


def main():
    errors=[]
    with tempfile.TemporaryDirectory(prefix="curso sin red ") as directory:
        with ZipFile(ROOT/"materiales/curso-tda.zip") as archive:
            assert all(f.startswith("curso-tda/") and ".." not in Path(f).parts for f in archive.namelist())
            archive.extractall(directory)
        base=Path(directory)/"curso-tda"
        assert "curso-tda.zip" not in (base/"recursos/index.html").read_text()
        for path in ROOT.rglob("*"):
            rel=path.relative_to(ROOT)
            if not path.is_file() or rel.as_posix() in {".nojekyll","sitemap.xml","materiales/curso-tda.zip","recursos/index.html"}:
                continue
            if path.suffix==".html":
                src=re.sub(r'  <link rel="preload"[^>]+>\n','',path.read_text())
                assert (base/rel).read_text()==src
            elif path.suffix==".woff2":
                continue
            elif path.suffix==".css":
                urls=re.findall(r"url\(([^)]+\.woff2)\)",path.read_text())
                values=re.findall(r"url\(data:font/woff2;base64,([^)]+)\)",(base/rel).read_text())
                assert [b64decode(v) for v in values]==[(path.parent/url).read_bytes() for url in urls]
            else:
                assert (base/rel).read_bytes()==path.read_bytes(),rel
        with sitio() as (browser, _):
            page=navegador(browser,base.as_uri(),errors)
            page.context.set_offline(True)
            page.on("requestfailed",lambda r: errors.append((r.url,r.failure)))
            page.goto((base/"index.html").as_uri())
            page.evaluate("document.fonts.ready")
            assert page.evaluate("document.fonts.check('500 30px News') && document.fonts.check('500 13px DM')")
            assert page.locator("#conteo span").first.text_content()=="β₀ = 1"
            page.locator(".hero a.primary").click()
            assert "/unidades/01/" in page.url
            page.locator(".unit-head a.primary").click()
            page.locator("#next").click()
            page.keyboard.press("ArrowRight")
            page.locator(".slide.active iframe").content_frame.locator("#observed circle").first.wait_for()
            for lab in sorted((base/"laboratorio").glob("*/index.html")):
                page.goto(lab.as_uri())
                assert page.locator("#insight").text_content(),lab
            page.goto((base/"programa/index.html").as_uri())
            page.locator("#day1").select_option("1")
            page.locator("#day2").select_option("3")
            assert page.locator(".week").count()==16
            page.goto((base/"bitacora/index.html").as_uri())
            assert page.locator("#predict").is_visible()
            page.close()
    assert not errors,errors[:8]
    print("Copia portátil íntegra. Funcionan portada, navegación, presentación, calendario, bitácora y laboratorios sin red.")


if __name__=="__main__":
    main()
