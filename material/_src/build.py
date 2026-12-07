"""Genera los trípticos por nicho y el folleto general de Vinku (PDF A4) a partir de los textos de las webs de nicho.

Uso: python3 material/_src/build.py   (necesita playwright y las fuentes de /tmp/igfonts o IGFONTS)
Los textos salen de niches.json (volcado de vinku-es/src/content/niches.ts). Logo siempre v2.
"""
import html, io, json, os, pathlib, shutil
import qrcode, qrcode.image.svg
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
F = os.environ.get("IGFONTS", "/tmp/igfonts/node_modules")
LOGO = (ROOT.parent / "social/_kit/logo/vinku-logo-horizontal.svg").read_text()
LOGO_CLARO = (ROOT.parent / "social/_kit/logo/vinku-logo-horizontal-claro.svg").read_text()
N = json.loads((ROOT / "_src/niches.json").read_text())
WA = "+34 746 05 56 22"
NAMES = {"peluquerias": "Peluquerías y estética", "panaderias": "Panaderías y pastelerías", "fisioterapia": "Fisioterapia", "talleres": "Talleres",
         "instaladores": "Instaladores", "tiendas": "Tiendas", "almacenes": "Almacenes y distribución", "clinicas": "Clínicas dentales y veterinarias", "restaurantes": "Restaurantes"}
e = lambda s: html.escape(str(s))

def qr(url: str) -> str:
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); img.save(b); s = b.getvalue().decode()
    return s[s.index("<svg"):]

CSS = f"""
@font-face{{font-family:Fraunces;src:url(file://{F}/@fontsource-variable/fraunces/files/fraunces-latin-full-normal.woff2) format('woff2');font-weight:100 900}}
@font-face{{font-family:Fraunces;src:url(file://{F}/@fontsource-variable/fraunces/files/fraunces-latin-full-italic.woff2) format('woff2');font-weight:100 900;font-style:italic}}
""" + "".join(f"@font-face{{font-family:'DM Sans';src:url(file://{F}/@fontsource/dm-sans/files/dm-sans-latin-{w}-normal.woff2) format('woff2');font-weight:{w}}}" for w in (400, 500, 600, 700)) + """
@page{size:A4 landscape;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'DM Sans';color:#2A2420;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{width:297mm;height:210mm;display:grid;grid-template-columns:repeat(3,99mm);page-break-after:always;overflow:hidden}
.p{padding:13mm 10mm 11mm;position:relative;overflow:hidden;display:flex;flex-direction:column}
.cream{background:#FBF6EF}.sea{background:#1E5470;color:#FBF6EF}.blush{background:#F6DDD2}
h1{font-family:Fraunces;font-weight:600;font-size:25pt;line-height:1.08;letter-spacing:-.01em}
h2{font-family:Fraunces;font-weight:600;font-size:15pt;line-height:1.15;margin-bottom:4mm}
h3{font-size:9.5pt;font-weight:700;margin-bottom:.8mm}
p,li{font-size:9pt;line-height:1.4}
.eye{font-size:7.5pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#C4532F;margin-bottom:3mm}
.sea .eye{color:#F6DDD2}
.muted{color:#5d5650}.sea .muted{color:#d9e4ea}
ul.ck{list-style:none}ul.ck li{padding-left:5mm;position:relative;margin-bottom:1.6mm}
ul.ck li:before{content:"";position:absolute;left:0;top:1.3mm;width:2.4mm;height:2.4mm;border-radius:50%;background:#C4532F}
.item{margin-bottom:3.2mm}
.num{display:inline-flex;width:5.5mm;height:5.5mm;border-radius:50%;background:#C4532F;color:#fff;font-size:8pt;font-weight:700;align-items:center;justify-content:center;margin-right:2mm;flex-shrink:0}
.step{display:flex;align-items:flex-start;margin-bottom:3mm}
.plan{border:1px solid #e7d9c8;border-radius:3mm;padding:2.6mm 3mm;margin-bottom:2.2mm;background:#fff}
.plan.f{border:1.5px solid #C4532F}
.plan .row{display:flex;justify-content:space-between;align-items:baseline}
.plan .name{font-weight:700;font-size:10pt}.plan .price{font-family:Fraunces;font-weight:600;font-size:13pt;color:#1E5470}
.plan .per{font-size:7pt;color:#5d5650}.plan .setup{font-size:7.2pt;color:#5d5650;margin:.4mm 0 1mm}
.plan li{font-size:7.6pt;line-height:1.3;margin-bottom:.4mm}
.chip{display:inline-block;font-size:7pt;font-weight:700;color:#C4532F;letter-spacing:.08em;text-transform:uppercase}
.logo svg{height:11mm;width:auto}
.circle{position:absolute;border-radius:50%;background:#F6DDD2}
.qr svg{width:30mm;height:30mm;background:#fff;padding:2mm;border-radius:2mm}
.foot{margin-top:auto;font-size:7.5pt}
.vs{display:grid;grid-template-columns:1fr;gap:2.5mm;margin-top:2mm}
.box{border-radius:3mm;padding:3mm}
.box.no{background:#efe7dc}.box.yes{background:#1E5470;color:#FBF6EF}
.box h3{font-size:8.5pt}.box li{font-size:8pt}
"""

START = [("Vamos a tu negocio", "Vemos cómo trabajas hoy, en persona y sin compromiso."),
         ("Te lo dejamos montado", "Con tus servicios o productos, tus horarios y tus clientes. No tienes que cambiar tu caja."),
         ("Lo pruebas con tus datos", "Antes de decidir. Sin permanencia: aviso de 15 días."),
         ("Te acompañamos", "Soporte por WhatsApp en 24 h laborables y hasta 2 cambios al mes incluidos.")]

def contact_panel(url: str, path: str) -> str:
    return f"""<div class="p sea">
  <div class="circle" style="width:70mm;height:70mm;right:-30mm;top:-30mm;opacity:.15"></div>
  <div class="logo">{LOGO_CLARO}</div>
  <p class="muted" style="margin-top:3mm">Software y automatización para negocios</p>
  <h2 style="margin-top:12mm">Pide tu demo<br>con tus datos</h2>
  <div class="qr" style="margin:2mm 0 4mm">{qr(url)}</div>
  <p><b>vinku.es{e(path)}</b></p>
  <p>WhatsApp {WA}</p>
  <p>hola@vinku.es</p>
  <p class="foot muted">Sin permanencia · Te lo dejamos funcionando · Soporte por WhatsApp en 24 h laborables</p>
</div>"""

def start_panel() -> str:
    s = "".join(f'<div class="step"><span class="num">{i+1}</span><div><h3>{e(t)}</h3><p class="muted">{e(d)}</p></div></div>' for i, (t, d) in enumerate(START))
    return f"""<div class="p blush"><div class="eye">Cómo empezamos</div><h2>Sin cambiar cómo trabajas</h2>{s}
  <p class="foot muted">Funciona con la caja que ya tienes: no tienes que cambiar tu TPV.</p></div>"""

def triptych(key: str, n: dict) -> str:
    url = f"https://vinku.es{n['path']}"
    cover = f"""<div class="p cream">
  <div class="circle" style="width:90mm;height:90mm;right:-40mm;top:-35mm"></div>
  <div class="logo" style="position:relative">{LOGO}</div>
  <div style="margin-top:auto;position:relative">
    <div class="eye">{e(n['hero']['eyebrow'])}</div>
    <h1>{e(n['hero']['title'])}</h1>
    <p class="muted" style="margin-top:4mm;font-size:10pt">{e(n['hero']['subtitle'])}</p>
  </div>
  <p class="foot muted" style="margin-top:8mm">Todo tu negocio en un panel. Y una IA que atiende por ti.</p>
</div>"""
    pains = "".join(f'<div class="item"><h3>{e(i["title"])}</h3><p class="muted">{e(i["text"])}</p></div>' for i in n["pains"]["items"])
    c = n["compare"]
    vs = (f'<div class="vs"><div class="box no"><h3>{e(c["without"]["title"])}</h3><ul class="ck">' + "".join(f"<li>{e(x)}</li>" for x in c["without"]["items"]) +
          f'</ul></div><div class="box yes"><h3>{e(c["with"]["title"])}</h3><ul class="ck">' + "".join(f"<li>{e(x)}</li>" for x in c["with"]["items"]) + "</ul></div></div>")
    p1 = f'<div class="p cream"><div class="eye">{e(NAMES[key])}</div><h2>{e(n["pains"]["title"])}</h2>{pains}{vs}</div>'
    steps = "".join(f'<div class="step"><span class="num">{i+1}</span><div><h3>{e(s["title"])}</h3><p class="muted">{e(s["text"])}</p></div></div>' for i, s in enumerate(n["steps"]["items"][:4]))
    feats = "".join(f"<li>{e(x)}</li>" for x in n["panelFeatures"][:5])
    p2 = f'<div class="p cream" style="border-left:1px dashed #e7d9c8;border-right:1px dashed #e7d9c8"><div class="eye">Cómo funciona</div><h2>{e(n["steps"]["title"])}</h2>{steps}<h3 style="margin-top:2mm">{e(n["panelTitle"])}</h3><ul class="ck" style="margin-top:1.5mm">{feats}</ul></div>'
    plans = ""
    for pl in n["pricing"]["plans"]:
        fl = "".join(f"<li>· {e(x)}</li>" for x in pl["features"][:4])
        plans += f'<div class="plan{" f" if pl.get("featured") else ""}"><span class="chip">{e(pl["eyebrow"])}</span><div class="row"><span class="name">{e(pl["name"])}</span><span><span class="price">{e(pl["price"])}</span><span class="per">{e(pl["period"])}</span></span></div><p class="setup">{e(pl["setup"])}</p><ul style="list-style:none">{fl}</ul></div>'
    notes = " ".join(f'{e(x.get("lead", ""))} {e(x["text"])}' for x in n["pricing"]["notes"])
    p3 = f'<div class="p cream"><div class="eye">Precios</div><h2>{e(n["pricing"]["title"])}</h2>{plans}<p class="foot muted" style="font-size:7pt">{notes}</p></div>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="sheet">{start_panel()}{contact_panel(url, n["path"])}{cover}</div>'
            f'<div class="sheet">{p1}{p2}{p3}</div></body></html>')

MODULES = [("Reservas y agenda", "Citas por profesional, reserva online y recordatorios por correo."),
           ("Asistente de IA", "Atiende WhatsApp y el chat de tu web a cualquier hora y deja la cita o el encargo en tu panel."),
           ("Encargos", "Pedidos por día y hora de recogida, con máximo por producto."),
           ("Sala y comandero", "Mesas en vivo, comandas con fotos y pantalla de cocina."),
           ("Equipo", "Cuadrante de turnos, fichaje desde el móvil o la tablet y vacaciones."),
           ("Stock y pedidos", "Avisos antes de quedarte sin género y pedido al proveedor calculado."),
           ("Almacén", "Preparación de pedidos con el móvil, ubicaciones, recuentos y embalaje."),
           ("Partes y presupuestos", "Para talleres e instaladores: trabajos, piezas y firma del cliente."),
           ("Control del negocio", "Ventas, caja, coste de personal y lo más vendido, en un vistazo.")]

def brochure() -> str:
    mods = "".join(f'<div class="item"><h3>{e(t)}</h3><p class="muted">{e(d)}</p></div>' for t, d in MODULES)
    secs = "".join(f"<li>{e(v)}</li>" for v in NAMES.values())
    css = CSS.replace("@page{size:A4 landscape;margin:0}", "@page{size:A4 portrait;margin:0}")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}
.a4{{width:210mm;height:297mm;display:grid;grid-template-rows:auto 1fr auto;overflow:hidden;page-break-after:always}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:0 9mm}}</style></head><body>
<div class="a4">
  <div class="p cream" style="padding:16mm 16mm 8mm">
    <div class="circle" style="width:120mm;height:120mm;right:-50mm;top:-60mm"></div>
    <div class="logo" style="position:relative">{LOGO}</div>
    <div class="eye" style="margin-top:12mm;position:relative">Software y automatización para negocios</div>
    <h1 style="font-size:32pt;position:relative">Todo tu negocio en un panel.<br><i style="color:#C4532F;font-weight:500">Y una IA que atiende por ti.</i></h1>
    <p class="muted" style="margin-top:5mm;font-size:11pt;max-width:150mm">Tu negocio, organizado y atendido. Sin cambiar cómo trabajas: funciona con la caja que ya tienes, no tienes que cambiar tu TPV.</p>
  </div>
  <div class="p cream" style="padding:6mm 16mm">
    <div class="eye">Lo que puedes tener</div>
    <div class="cols">{mods}</div>
  </div>
  <div style="display:grid;grid-template-columns:1fr 1fr 70mm">
    <div class="p blush" style="padding:9mm 9mm 9mm 16mm"><div class="eye">Para tu sector</div><ul class="ck">{secs}</ul></div>
    <div class="p blush" style="padding:9mm"><div class="eye">Cómo empezamos</div>{"".join(f'<div class="step"><span class="num">{i+1}</span><div><h3>{e(t)}</h3></div></div>' for i,(t,_) in enumerate(START))}
      <p class="muted">Desde 35 €/mes + IVA · Sin permanencia</p></div>
    <div class="p sea" style="padding:9mm;align-items:flex-start"><div class="qr">{qr("https://vinku.es")}</div><p style="margin-top:3mm"><b>vinku.es</b></p><p>WhatsApp {WA}</p><p>hola@vinku.es</p></div>
  </div>
</div></body></html>"""

def main():
    out = ROOT
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    jobs = [(out / k / f"vinku-triptico-{k}.pdf", triptych(k, n), True) for k, n in N.items()]
    jobs.append((out / "general" / "vinku-folleto.pdf", brochure(), False))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        pg = b.new_page()
        for path, doc, land in jobs:
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = ROOT / "_src" / "tmp.html"; tmp.write_text(doc)
            pg.goto(tmp.as_uri()); pg.wait_for_timeout(300)
            over = pg.evaluate("""() => [...document.querySelectorAll('.p')].filter(el => el.scrollHeight > el.clientHeight + 2).map(el => (el.querySelector('h2,h1,.eye')||el).textContent.slice(0,40))""")
            if over: print("DESBORDA", path.name, over)
            pg.pdf(path=str(path), landscape=land, format="A4", print_background=True, prefer_css_page_size=True)
            pg.screenshot(path=str(path.with_suffix(".png")), full_page=True)
            print("ok", path.relative_to(ROOT))
        b.close()
    (ROOT / "_src" / "tmp.html").unlink(missing_ok=True)

if __name__ == "__main__":
    main()
