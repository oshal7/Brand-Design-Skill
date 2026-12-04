import sys; sys.path.insert(0,'.')
from lockup import lockup
from svgutil import geom_svg
from board_lib import page
from palettes import PALETTES, contrast, rgb
L = lockup("two-line")
def lk(depth, face, text, h=96):
    return geom_svg([(L["ink"], depth), (L["face"], face), (L["text"], text)], h=h)
F = "/home/user/Brand-Design-Skill/projects/hg-gaming-world/07-v4/font/HGWSans-SemiBold.ttf"
css = f"@font-face{{font-family:Hub;src:url('{F}');font-weight:600}} .tile{{border-radius:14px;padding:30px;display:flex;align-items:center;justify-content:center;min-height:190px}} .sw{{flex:1;border-radius:10px;padding:12px 14px;font:500 12px/1.4 Inter;min-height:92px;display:flex;flex-direction:column;justify-content:flex-end}}"
b = "<h1>Colour directions, after the type</h1><p class=lede>Four palettes built from the positioning: technology made accessible, reliable and rewarding; the precision of a hardware specialist with the warmth of a trusted advisor. Each one avoids the console brands' colours. The mark always takes two colours: depth, outline and controls in one, the face in the other.</p>"
for p in PALETTES:
    dark_acc = p["accent2"] if p["key"] == "petrol" else p["accent"]
    tag = " <span style='background:#16141A;color:#fff;border-radius:99px;padding:3px 10px;font:600 12px Inter;vertical-align:middle'>recommended</span>" if p.get("rec") else ""
    sw = ""
    for k, lab in [("ink", "Ink"), ("accent", "Signature"), ("light", "Paper"), ("mid", "Mid"), ("accent2", "Support"), ("deep", "Deep")]:
        c = p[k]; fg = "#fff" if contrast(c, "#ffffff") > contrast(c, "#000000") else "#111"
        sw += f"<div class=sw style='background:{c};color:{fg}'><b>{lab}</b>{c}<br>RGB {rgb(c)}</div>"
    ui = f"""<div class=tile style='background:{p['ink']};flex-direction:column;align-items:flex-start;justify-content:center;gap:10px'>
      <div style="font:600 26px Hub;color:{p['light']};white-space:nowrap">PS5 Slim</div><div style="font:600 24px Hub;color:{dark_acc}">₹44,990</div>
      <div style="font:600 15px Hub;background:{dark_acc};color:{p['ink']};border-radius:10px;padding:11px 16px;white-space:nowrap">Book a repair</div></div>"""
    cr = f"Signature on Paper {contrast(p['accent'], p['light']):.1f}:1 · Signature on Ink {contrast(p['accent'], p['ink']):.1f}:1 · Support on Ink {contrast(p['accent2'], p['ink']):.1f}:1 · Ink on Paper {contrast(p['ink'], p['light']):.1f}:1"
    b += f"""<h2>{p['name']}{tag}</h2><div class=card>
      <div style='display:flex;gap:8px;margin-bottom:18px'>{sw}</div>
      <div style='display:grid;grid-template-columns:repeat(3,minmax(0,1.3fr)) minmax(0,1fr);gap:12px'>
        <div class=tile style='background:{p['light']}'>{lk(p['accent'], '#FFFFFF', p['ink'])}</div>
        <div class=tile style='background:{p['ink']}'>{lk(dark_acc, p['light'], p['light'])}</div>
        <div class=tile style='background:{p['accent']}'>{lk(p['ink'], p['light'], p['ink'] if contrast(p['ink'], p['accent']) > contrast(p['light'], p['accent']) else p['light'])}</div>
        {ui}</div>
      <p class=note style='margin:16px 0 4px'><b style='color:#0B0B0F'>Why:</b> {p['idea']}</p><p class=note style='margin:0 0 4px'><b style='color:#0B0B0F'>Risk:</b> {p['risk']}</p><p class=note style='margin:0'>{cr}</p></div>"""
open(sys.argv[1], "w").write(page(b, css=css, width=1700))
