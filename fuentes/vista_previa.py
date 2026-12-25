"""Genera la tarjeta social desde la portada ya construida, sin datos externos."""
from imprimir import DOCS, chrome, sync_playwright


def main():
    with sync_playwright() as pw:
        browser = chrome(pw)
        page = browser.new_page(viewport={"width": 1200, "height": 630}, locale="es-MX")
        page.goto((DOCS/"index.html").as_uri())
        page.add_style_tag(content="""
            :root {--gutter:64px}
            .topbar nav,.actions,.figure-top,.figpanel,.course-meta,.start {display:none}
            .hero {height:550px;padding:4px 0 24px;gap:0;grid-template-columns:45% 55%}
            .hero .lede {font-size:23px;max-width:20em}
            .hero h1 {font-size:98px;margin:34px 0 20px}
            .hero-figure {margin-right:-28px}
            .topinner::after {content:'Maestría en Ciencia de Datos';font-size:20px;font-weight:550}
            .eyebrow,.brand-year {font-size:16px}
        """)
        page.evaluate("document.fonts.ready")
        assert page.locator("#filtracion circle").count() > 10
        target = DOCS/"assets/portada.png"
        blob = page.screenshot()
        if not target.exists() or target.read_bytes() != blob:
            target.write_bytes(blob)
        browser.close()


if __name__ == "__main__":
    main()
