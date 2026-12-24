"""Genera los PNG del logo C2 (bloques de juguete) de Peque Juega.
Uso (desde la raíz del repo): python3 tools/marca/generar.py marca
Necesita playwright y Chrome. Fuente Fredoka (OFL, licencia en LICENCIA-Fredoka-OFL.txt).
Después: tools/animado/logo.png = logo-pequejuega-transparente.png a 700 px de ancho;
docs/img/logo-pequejuega.png (360 px), docs/img/icono-180.png y icono-48.png desde perfil-pequejuega.png.
"""
import sys, pathlib
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else AQUI / "out")
OUT.mkdir(parents=True, exist_ok=True)

INK = "#2B2D42"

# Bloques (viewBox 380x340), idéntico al artboard C2
BLOQUES = f"""<svg viewBox="0 0 380 340" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:100%;overflow:visible">
<ellipse cx="190" cy="318" rx="160" ry="14" fill="{INK}" opacity="0.15"/>
<g stroke="{INK}" stroke-width="7" stroke-linejoin="round">
<g transform="rotate(-5 100 240)"><polygon points="40,180 66,154 186,154 160,180" fill="#FF9E9E"/><polygon points="160,180 186,154 186,274 160,300" fill="#D94343"/><rect x="40" y="180" width="120" height="120" rx="12" fill="#FF6B6B"/></g>
<g transform="rotate(4 270 240)"><polygon points="210,180 236,154 356,154 330,180" fill="#9BE3F7"/><polygon points="330,180 356,154 356,274 330,300" fill="#2BA8D6"/><rect x="210" y="180" width="120" height="120" rx="12" fill="#4CC9F0"/></g>
<g transform="rotate(-3 185 100)"><polygon points="125,62 151,36 271,36 245,62" fill="#FFE68A"/><polygon points="245,62 271,36 271,156 245,182" fill="#F2B705"/><rect x="125" y="62" width="120" height="120" rx="12" fill="#FFD23F"/></g>
</g>
<g transform="rotate(-5 100 240)"><text x="100" y="272" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="88" fill="#FFFFFF" stroke="{INK}" stroke-width="7" paint-order="stroke">P</text></g>
<g transform="rotate(4 270 240)"><text x="270" y="272" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="88" fill="#FFFFFF" stroke="{INK}" stroke-width="7" paint-order="stroke">J</text></g>
<g transform="rotate(-3 185 100)">
<circle cx="164" cy="112" r="10" fill="{INK}"/><circle cx="206" cy="112" r="10" fill="{INK}"/>
<circle cx="167" cy="108" r="3.5" fill="#FFF"/><circle cx="209" cy="108" r="3.5" fill="#FFF"/>
<circle cx="148" cy="138" r="10" fill="#FF6B9D" opacity="0.6"/><circle cx="222" cy="138" r="10" fill="#FF6B9D" opacity="0.6"/>
<path d="M166 138 q19 24 38 0 z" fill="#FF6B6B" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
</g>
<path d="M318 70 C292 52 294 28 310 28 C317 28 318 33 318 36 C319 33 321 28 327 28 C343 28 345 52 318 70 Z" fill="#FF6B9D" stroke="{INK}" stroke-width="6" stroke-linejoin="round" transform="rotate(12 318 50)"/>
<path d="M58 120 l6 -12 M46 132 l-13 -4 M70 104 l2 -14" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
</svg>"""

def estrella(x, y, s, color):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0 -31 l9 19 21 3 -15 14 4 21 -19 -10 -19 10 4 -21 -15 -14 21 -3z" '
            f'fill="{color}" stroke="{INK}" stroke-width="{5/s:.2f}" stroke-linejoin="round"/>')

def punto(x, y, r, color, sw=5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{INK}" stroke-width="{sw}"/>'

def cruz(x, y, l, color, sw=7):
    return f'<path d="M{x} {y-l} v{2*l} M{x-l} {y} h{2*l}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'

def nombre(px, gap=None, sombra=True):
    g = gap if gap is not None else round(px * 0.19)
    st = max(3, round(px * 0.081))
    sh = f"text-shadow:0 {round(px*0.068)}px 0 {INK};" if sombra else ""
    span = f"-webkit-text-stroke:{st}px {INK};paint-order:stroke fill;{sh}"
    return (f'<div style="display:flex;gap:{g}px;align-items:baseline;font-size:{px}px;font-weight:700;line-height:1;letter-spacing:{px/74:.1f}px;white-space:nowrap">'
            f'<span style="color:#FF6B6B;{span}">Peque</span><span style="color:#4CC9F0;{span}">Juega</span></div>')

def pagina(w, h, cuerpo, fondo="transparent"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fredoka;font-weight:700;src:url(fredoka-latin-700-normal.woff2) format('woff2')}}
@font-face{{font-family:Fredoka;font-weight:600;src:url(fredoka-latin-600-normal.woff2) format('woff2')}}
html,body{{margin:0;background:{fondo}}}
#r{{width:{w}px;height:{h}px;position:relative;overflow:hidden;font-family:Fredoka,sans-serif;color:{INK}}}
.abs{{position:absolute}}
</style></head><body><div id="r">{cuerpo}</div></body></html>"""

def deco(w, h, items):
    return f'<svg class="abs" style="left:0;top:0" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{"".join(items)}</svg>'

def centro(html, top=None):
    t = f"top:{top}px;" if top is not None else "top:0;bottom:0;"
    return f'<div class="abs" style="left:0;right:0;{t}display:flex;flex-direction:column;align-items:center;justify-content:center">{html}</div>'

piezas = {}

# 1) Logo completo, como el artboard C2 (1080x1080)
s = 1.8
piezas["logo-pequejuega-1080.png"] = (1080, 1080, pagina(1080, 1080,
    deco(1080, 1080, [f'<circle cx="540" cy="441" r="387" fill="#D6F3FC"/>',
        estrella(126, 171, 1.8, "#FFD23F"), punto(954, 540, 22, "#6BCB77", 9), punto(112, 594, 16, "#B388EB", 9),
        cruz(909, 151, 25, "#FF8C42", 12), cruz(216, 124, 16, "#4CC9F0", 11)])
    + centro(f'<div style="width:{380*s:.0f}px;height:{340*s:.0f}px">{BLOQUES}</div><div style="height:{8*s:.0f}px"></div>' + nombre(round(74*s))),
    "#FFF6E0"), None)

# 2) Icono para fotos de perfil (recorte circular): solo bloques, sin texto
piezas["perfil-pequejuega.png"] = (1080, 1080, pagina(1080, 1080,
    deco(1080, 1080, [estrella(205, 235, 1.5, "#FFD23F"), punto(935, 690, 20, "#6BCB77", 8),
        punto(180, 640, 14, "#B388EB", 8), cruz(860, 230, 22, "#FF8C42", 11)])
    + centro('<div style="width:760px;height:680px;margin-top:40px">' + BLOQUES + '</div>'),
    "#D6F3FC"), None)

# 3) Logo completo con fondo transparente (reels, página de enlaces)
piezas["logo-pequejuega-transparente.png"] = (1000, 980, pagina(1000, 980,
    centro('<div style="width:760px;height:680px">' + BLOQUES + '</div><div style="height:14px"></div>' + nombre(148)), "transparent"), "png")

# 4) Banner de YouTube 2560x1440 (zona segura 1546x423 en el centro)
items = [estrella(560, 470, 1.6, "#FFD23F"), punto(2030, 520, 22, "#6BCB77", 9), punto(470, 960, 18, "#B388EB", 9),
         cruz(1990, 930, 26, "#FF8C42", 12), cruz(700, 1010, 18, "#4CC9F0", 10), estrella(2180, 760, 1.1, "#FF6B9D"),
         punto(330, 720, 12, "#FF6B6B", 7), cruz(2300, 560, 16, "#4CC9F0", 10)]
piezas["banner-youtube-2560x1440.png"] = (2560, 1440, pagina(2560, 1440, deco(2560, 1440, items)
    + centro('<div style="display:flex;align-items:center;gap:56px">'
             '<div style="width:440px;height:394px">' + BLOQUES + '</div>'
             '<div style="display:flex;flex-direction:column;gap:26px">' + nombre(150) +
             '<div style="font-size:50px;font-weight:600;line-height:1.1">Ideas de juego sin pantallas para tu peque</div></div></div>'),
    "#FFF6E0"), None)

# 5) Portada de Facebook 1640x624 (en móvil se recortan los lados: contenido en el centro)
items = [estrella(250, 150, 1.2, "#FFD23F"), punto(1420, 140, 18, "#6BCB77", 8), punto(200, 470, 14, "#B388EB", 8),
         cruz(1450, 470, 22, "#FF8C42", 11), estrella(1520, 300, 0.9, "#FF6B9D"), cruz(120, 300, 15, "#4CC9F0", 9)]
piezas["portada-facebook-1640x624.png"] = (1640, 624, pagina(1640, 624, deco(1640, 624, items)
    + centro('<div style="display:flex;align-items:center;gap:40px">'
             '<div style="width:400px;height:358px">' + BLOQUES + '</div>'
             '<div style="display:flex;flex-direction:column;gap:20px">' + nombre(112) +
             '<div style="font-size:38px;font-weight:600;line-height:1.1">Ideas de juego sin pantallas<br>para tu peque</div></div></div>'),
    "#FFF6E0"), None)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page()
    for nombre_f, (w, h, html, modo) in piezas.items():
        f = AQUI / "_tmp.html"
        f.write_text(html, encoding="utf-8")
        pg.set_viewport_size({"width": w, "height": h})
        pg.goto(f.as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(200)
        pg.locator("#r").screenshot(path=str(OUT / nombre_f), omit_background=(modo == "png"))
        print("ok", nombre_f)
    b.close()
(AQUI / "_tmp.html").unlink(missing_ok=True)
(OUT / "bloques.svg").write_text(BLOQUES.replace('style="display:block;width:100%;height:100%;overflow:visible"', 'width="380" height="340"'), encoding="utf-8")
