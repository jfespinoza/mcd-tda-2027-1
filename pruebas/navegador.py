"""Pruebas de navegación sin conexión. AXE_JS permite incluir axe-core local."""
import functools
import http.server
import json
import os
import shutil
import threading
from contextlib import contextmanager
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "docs"


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def sitio():
    handler = functools.partial(Quiet, directory=ROOT)
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with sync_playwright() as pw:
            exe = os.getenv("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
            chrome = pw.chromium.launch(executable_path=exe)
            try:
                yield chrome, f"http://127.0.0.1:{server.server_port}/"
            finally:
                chrome.close()
                server.shutdown()


def navegador(browser, origin, errors):
    page = browser.new_page(locale="es-MX", reduced_motion="reduce")
    page.set_default_timeout(5000)
    page.on("pageerror", lambda error: errors.append((page.url, str(error))))
    page.on("response", lambda r: errors.append((r.url, r.status)) if r.status >= 400 else None)
    page.on("request", lambda r: errors.append(("Petición externa", r.url))
            if not r.url.startswith((origin, "blob:", "data:")) else None)
    return page


def main():
    axe = os.getenv("AXE_JS")
    errors = []
    findings = {}
    pages = sorted(path.relative_to(ROOT).as_posix() for path in ROOT.rglob("index.html"))
    sizes = [(1440, 900), (1024, 768), (768, 1024), (390, 844), (320, 568)]
    with sitio() as (browser, origin):
        page = navegador(browser, origin, errors)
        for path in pages:
            page.set_viewport_size(dict(width=sizes[0][0],height=sizes[0][1]))
            page.goto(origin + path)
            page.evaluate("document.fonts.ready")
            if axe:
                page.add_script_tag(path=axe)
                findings[path] = page.evaluate("""async()=> (await axe.run(document,{
                    runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']},
                    resultTypes:['violations']
                  })).violations.map(v=>[v.id,v.nodes.map(n=>[n.target,n.failureSummary])])""")
            for w, h in sizes:
                page.set_viewport_size({"width":w,"height":h})
                page.evaluate("document.fonts.ready")
                result = page.evaluate("""()=>{
                  const d=document.documentElement;let a=[];
                  if(d.scrollWidth>d.clientWidth+1)a.push(['ancho',d.scrollWidth]);
                  const m=document.querySelectorAll('[id]');
                  if(new Set([...m].map(x=>x.id)).size!==m.length)a.push('id repetido');
                  for(let n of document.querySelectorAll('a,button,input,select,textarea')){
                    if(!n.getClientRects().length || n.disabled)continue;
                    if(n.matches('a,button')&&!(n.textContent.trim()||n.ariaLabel||n.title||n.querySelector('img[alt]')))
                        a.push(['sin nombre',n.outerHTML.slice(0,60)]);
                    if(n.matches('input,select,textarea')&&!(n.labels?.length||n.ariaLabel||n.hasAttribute('aria-labelledby')))
                        a.push(['sin etiqueta',n.outerHTML.slice(0,60)]);
                  }
                  return a;
                }""")
                if result:
                    errors.append((path,w,result))
        page.close()
    if axe:
        bad = {path:x for path,x in findings.items() if x}
        if os.getenv("AXE_OUT"):
            Path(os.environ["AXE_OUT"]).write_text(json.dumps(bad,indent=1))
        errors.extend((path,[(name,len(items)) for name,items in violations])
                      for path, violations in bad.items())
    if errors:
        raise AssertionError(json.dumps(errors,ensure_ascii=False,indent=1))
    print(f"{len(pages)} páginas × {len(sizes)} tamaños. Sin solicitudes externas ni desbordes."
          + (" Pruebas automáticas de axe-core superadas." if axe else ""))


if __name__ == "__main__":
    main()
