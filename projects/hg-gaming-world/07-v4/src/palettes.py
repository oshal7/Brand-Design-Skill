"""Four colour directions for HG Gaming World, derived from the positioning. WCAG contrast computed."""
PALETTES = [
 dict(key="ember", name="Ember & Ink", rec=True,
      idea="Precision (deep ink) held by warmth (ember). Orange is unclaimed by the console brands (PlayStation blue, Xbox/Razer green, Nintendo red, RGB purple), reads approachable and rewarding, and the ink stops it reading as discount.",
      risk="Orange is busy in Indian consumer apps (Swiggy, Amazon accents); own it through the ink + bone pairing, never orange alone.",
      ink="#16141A", accent="#FF5A1F", light="#F6F2EC", mid="#8C8794", accent2="#FFB38A", deep="#2A2630"),
 dict(key="plum", name="Plum & Coral",
      idea="Sophisticated and premium-not-intimidating. Plum is gaming-adjacent but grown-up (not neon purple); coral is the human, friendly note.",
      risk="Sits closest to the purple gamer cliché and Twitch; needs the coral to stay warm.",
      ink="#1E1024", accent="#FF6A55", light="#F5EFF4", mid="#8E7F93", accent2="#C9B2FF", deep="#3A1F47"),
 dict(key="sun", name="Graphite & Sun",
      idea="The most literal 'Happy': sunny yellow on graphite has the highest shelf and signage visibility, optimistic and loud.",
      risk="Yellow fails as text or lines on light (≈1.5:1); close to Flipkart and hazard/price-tag yellow; most 'retail', least 'premium'.",
      ink="#1B1C20", accent="#FFC933", light="#F7F6F1", mid="#8A8B93", accent2="#FFE08A", deep="#2C2D33"),
 dict(key="petrol", name="Petrol & Apricot",
      idea="The 'trusted advisor': dependable petrol teal, warm apricot. Calm, expert, the least intimidating; strong for repairs and service.",
      risk="Least gaming energy; teal can drift toward fintech or healthcare.",
      ink="#0C1F22", accent="#0F5C5F", light="#F4F0E8", mid="#7E8C8C", accent2="#FFAA6E", deep="#123A3D"),
]
def _lin(c):
    c = c / 255; return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lum(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4)); return 0.2126*_lin(r) + 0.7152*_lin(g) + 0.0722*_lin(b)
def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
def rgb(h): h = h.lstrip("#"); return ", ".join(str(int(h[i:i+2], 16)) for i in (0, 2, 4))
if __name__ == "__main__":
    for p in PALETTES:
        print(p["name"], {k: round(contrast(p[a], p[b]), 2) for k, (a, b) in {"accent/light": ("accent", "light"), "accent/ink": ("accent", "ink"), "accent2/ink": ("accent2", "ink"), "ink/light": ("ink", "light")}.items()})
