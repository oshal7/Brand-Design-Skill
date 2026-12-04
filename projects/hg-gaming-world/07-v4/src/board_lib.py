"""Shared bits for v4 boards: fonts, mark SVG inline, page shell."""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from mark import build, bounds, svg as msvg
FONTS = "/tmp/claude-0/s/796714144857/scratchpad/fonts"
FACES = {  # css family -> (file, wght range)
 "Rubik": "Rubik.ttf", "Sora": "Sora.ttf", "Space Grotesk": "SpaceGrotesk.ttf", "Bricolage Grotesque": "BricolageGrotesque.ttf",
 "Hubot Sans": "HubotSans.ttf", "Mona Sans": "MonaSans.ttf", "Unbounded": "Unbounded.ttf", "Plus Jakarta Sans": "PlusJakartaSans.ttf",
 "Manrope": "Manrope.ttf", "Outfit": "Outfit.ttf", "Lexend": "Lexend.ttf", "Instrument Sans": "InstrumentSans.ttf",
 "Geologica": "Geologica.ttf", "Funnel Display": "FunnelDisplay.ttf", "Gabarito": "Gabarito.ttf", "Readex Pro": "ReadexPro.ttf",
 "Schibsted Grotesk": "SchibstedGrotesk.ttf", "Red Hat Display": "RedHatDisplay.ttf", "Onest": "Onest.ttf", "Urbanist": "Urbanist.ttf",
 "Archivo": "Archivo.ttf", "Anybody": "Anybody.ttf", "Parkinsans": "Parkinsans.ttf", "Rethink Sans": "RethinkSans.ttf",
 "Figtree": "Figtree.ttf", "DM Sans": "DMSans.ttf", "Albert Sans": "AlbertSans.ttf", "Hanken Grotesk": "HankenGrotesk.ttf",
}
def fontface_css(extra=None):
    css = "".join(f"@font-face{{font-family:'{k}';src:url('{FONTS}/{v}');font-weight:100 1000}}" for k, v in FACES.items())
    for fam, path, w in (extra or []):
        css += f"@font-face{{font-family:'{fam}';src:url('{path}');font-weight:{w}}}"
    return css
_mark_cache = {}
def mark_svg(h=120, ink="#0B0B0F", face="#FFFFFF", depth=None, tilt=None, style="outline"):
    key = (tilt, style)
    if key not in _mark_cache:
        L = build(tilt=tilt, style=style); _mark_cache[key] = (L, bounds([g for _, g in L], 0))
    L, vb = _mark_cache[key]
    s = msvg(L, vb, {"ink": ink, "face": face})
    w = h * vb[2] / vb[3]
    return s.replace("<svg ", f'<svg height="{h}" width="{w:.1f}" style="flex:none" ', 1)
def page(body, css="", bg="#EEEEF2", width=1800, title=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{fontface_css()}{css}
*{{box-sizing:border-box}} body{{margin:0;background:{bg};font-family:Inter;color:#0B0B0F;width:{width}px;padding:56px}}
h1{{font:700 40px/1.1 'Inter Display',Inter;margin:0 0 10px;letter-spacing:-.01em}} .lede{{font:400 17px/1.5 Inter;color:#55556A;max-width:1350px;margin:0 0 32px}}
.card{{background:#fff;border-radius:18px;padding:28px 32px;margin-bottom:14px}} .lab{{font:600 14px Inter}} .note{{font:400 13px/1.45 Inter;color:#6A6A7E}}
h2{{font:600 20px Inter;margin:34px 0 14px}}
</style></head><body>{body}</body></html>"""
