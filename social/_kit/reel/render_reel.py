"""Graba un reel de Vinku (plantilla HTML 1080 × 1920 con reel.js) a MP4.

Uso:
  npm i --prefix /tmp/igfonts @fontsource-variable/fraunces @fontsource/dm-sans
  python3 render_reel.py <plantilla.html> [salida.mp4]

Hace una captura por fotograma (30 fps) y la junta con ffmpeg (H.264, sin audio:
la música se pone en Instagram si se quiere). Avisa si algún texto se sale del lienzo.
"""
import os, pathlib, shutil, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

FPS = 30
F = os.environ.get("IGFONTS", "/tmp/igfonts/node_modules")
CSS = (
    f"@font-face{{font-family:Fraunces;src:url(file://{F}/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2) format('woff2');font-weight:100 900}}"
    f"@font-face{{font-family:Fraunces;src:url(file://{F}/@fontsource-variable/fraunces/files/fraunces-latin-full-italic.woff2) format('woff2');font-weight:100 900;font-style:italic}}"
    + "".join(f"@font-face{{font-family:'DM Sans';src:url(file://{F}/@fontsource/dm-sans/files/dm-sans-latin-{w}-normal.woff2) format('woff2');font-weight:{w}}}" for w in (400, 500, 600, 700))
)


def main(src: str, out: str | None) -> None:
    src_p = pathlib.Path(src).resolve()
    out_p = pathlib.Path(out or src_p.with_suffix(".mp4")).resolve()
    frames = pathlib.Path(tempfile.mkdtemp(prefix="reel-"))
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome, args=["--allow-file-access-from-files"]) if chrome else p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(src_p.as_uri() + "#capture")
        pg.add_style_tag(content=CSS)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        dur = pg.evaluate("window.reelDuration")
        n = int(round(dur * FPS))
        stage = pg.locator(".stage")
        for i in range(n):
            pg.evaluate(f"window.reelRender({i / FPS})")
            stage.screenshot(path=str(frames / f"f{i:05d}.png"))
        # Texto fuera del lienzo en el último fotograma de cada escena
        over = pg.evaluate("""() => { const out = new Set();
          for (const t of [3, 9, 12, window.reelDuration - 0.1]) { window.reelRender(t);
            for (const e of document.querySelectorAll('.stage *')) {
              if (getComputedStyle(e).visibility === 'hidden' || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
              const r = e.getBoundingClientRect();
              if (r.right > 1081 || r.bottom > 1921 || r.left < -1) out.add(e.textContent.trim().slice(0, 40)); } }
          return [...out]; }""")
        b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(frames / "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out_p)], check=True)
    shutil.rmtree(frames)
    print(out_p.name, f"{dur}s", f"{out_p.stat().st_size / 1e6:.1f} MB", ("¡TEXTO FUERA! " + " | ".join(over)) if over else "ok")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
