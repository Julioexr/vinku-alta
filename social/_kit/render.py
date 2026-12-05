"""Renderiza a PNG todos los .html de una carpeta (posts de Instagram de Vinku).

Uso:
  npm i --prefix /tmp/igfonts @fontsource-variable/fraunces @fontsource/dm-sans
  pip install --break-system-packages playwright && python3 -m playwright install chromium   # si no hay Chrome
  python3 render.py <carpeta>            # escribe <nombre>.png al lado de cada .html

Cada .html es un único <div> de 1080 px de ancho con la altura en su estilo
(1350 px para posts 4:5, 1920 px para historias/destacadas). Las fuentes se
cargan desde /tmp/igfonts (sin acceso a Google Fonts). Avisa si algo desborda.
"""
import os, pathlib, re, shutil, sys
from playwright.sync_api import sync_playwright

F = os.environ.get("IGFONTS", "/tmp/igfonts/node_modules")
CSS = (
    f"@font-face{{font-family:Fraunces;src:url(file://{F}/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2) format('woff2');font-weight:100 900}}"
    f"@font-face{{font-family:Fraunces;src:url(file://{F}/@fontsource-variable/fraunces/files/fraunces-latin-full-italic.woff2) format('woff2');font-weight:100 900;font-style:italic}}"
    + "".join(
        f"@font-face{{font-family:'DM Sans';src:url(file://{F}/@fontsource/dm-sans/files/dm-sans-latin-{w}-normal.woff2) format('woff2');font-weight:{w}}}"
        for w in (400, 500, 600, 700)
    )
)


def main(folder: str) -> None:
    src = pathlib.Path(folder)
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, args=["--allow-file-access-from-files"]) if chrome else p.chromium.launch(args=["--allow-file-access-from-files"])
        for f in sorted(src.glob("*.html")):
            t = f.read_text()
            body = t.split("<body", 1)[1].split(">", 1)[1].rsplit("</body>", 1)[0] if "<body" in t else t
            h = int(re.search(r"height:\s*(\d+)px", body).group(1))
            tmp = src / "_tmp_render.html"
            tmp.write_text(f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{CSS} body{{margin:0}}</style></head><body>{body}</body></html>")
            pg = b.new_page(viewport={"width": 1080, "height": h})
            pg.goto("file://" + str(tmp.resolve()))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(f.with_suffix(".png")), clip={"x": 0, "y": 0, "width": 1080, "height": h})
            # Texto que se sale del lienzo (la maqueta del móvil puede cortarse abajo a propósito: se ignora lo que
            # esté dentro de un elemento con data-bleed) o texto cortado en ancho.
            over = pg.evaluate("""() => [...document.querySelectorAll('body *')].filter(e => !e.closest('[data-bleed]')
                && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).filter(e => {
                const r = e.getBoundingClientRect();
                return r.right > 1081 || r.bottom > innerHeight + 1 || e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible';
              }).map(e => e.textContent.trim().slice(0, 40))""")
            print(f.with_suffix(".png").name, h, ("¡DESBORDA! " + " | ".join(over)) if over else "ok")
            pg.close()
            tmp.unlink()
        b.close()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
