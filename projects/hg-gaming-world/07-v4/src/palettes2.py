"""Colour round 2: six palettes from the positioning, applied to the three chosen faces.
Roles: ink (text, line), paper (light ground), signature (the brand colour), support (second warm/cool note),
on_dark (which colour carries the brand on ink), mid (neutral for secondary text/borders)."""
from palettes import contrast, rgb
PALETTES = [
 dict(key="ember", name="Ember & Ink", rec=True,
      idea="Precision (near-black ink) held by warmth (ember orange). Orange is unclaimed by the console brands (PlayStation blue, Xbox and Razer green, Nintendo red, the RGB purple), reads approachable and rewarding, and the ink and bone keep it premium rather than discount.",
      risk="Orange is common in Indian consumer apps; own it through the ink + bone pairing, never orange alone.",
      ink="#16141A", paper="#F6F2EC", signature="#FF5A1F", support="#FFB38A", on_dark="#FF5A1F", mid="#8C8794", deep="#2A2630"),
 dict(key="petrol", name="Petrol & Apricot",
      idea="The trusted advisor: deep petrol teal is dependable and calm, apricot is the human warmth. The least intimidating; strongest for repairs, service and advice.",
      risk="Least gaming energy; teal can drift toward fintech or healthcare. Needs apricot to stay friendly.",
      ink="#0C1F22", paper="#F4F0E8", signature="#0F5C5F", support="#FFAA6E", on_dark="#FFAA6E", mid="#7E8C8C", deep="#123A3D"),
 dict(key="green", name="Racing Green & Brass",
      idea="Sophisticated and built-to-last: deep green and brass read like quality hardware and a specialist's workshop. Premium without shouting; very distinct from neon gaming.",
      risk="Can feel heritage or finance; must not drift toward Xbox/Razer green (keep it deep and desaturated).",
      ink="#0E1A15", paper="#F3EFE6", signature="#1F4D3A", support="#C9A15A", on_dark="#C9A15A", mid="#7F8A82", deep="#16332A"),
 dict(key="oxblood", name="Oxblood & Peach",
      idea="Warm and grown-up: oxblood is rich and confident, peach is friendly and rewarding. Premium-not-intimidating in one pair.",
      risk="Deep reds can read wine, fashion or luxury; too close to red becomes Nintendo/YouTube. Keep it brown-red.",
      ink="#1A1012", paper="#F7F0EA", signature="#7A1F2B", support="#FFB59A", on_dark="#FFB59A", mid="#8F8085", deep="#3A1B20"),
 dict(key="plum", name="Plum & Coral",
      idea="Gaming-adjacent but grown-up: plum is the night-time play colour without neon; coral is the human, happy note.",
      risk="Closest to the purple gamer cliché (Twitch); coral must lead in daylight use.",
      ink="#1E1024", paper="#F5EFF4", signature="#FF6A55", support="#C9B2FF", on_dark="#FF6A55", mid="#8E7F93", deep="#3A1F47"),
 dict(key="sun", name="Graphite & Sun",
      idea="The most literal ‘Happy’: sunny yellow on graphite has the highest shelf and signage visibility; optimistic and loud.",
      risk="Yellow fails as text or lines on light (≈1.5:1); close to Flipkart and price-tag yellow; most ‘retail’, least ‘premium’.",
      ink="#1B1C20", paper="#F7F6F1", signature="#FFC933", support="#FFE08A", on_dark="#FFC933", mid="#8A8B93", deep="#2C2D33"),
]
if __name__ == "__main__":
    for p in PALETTES:
        print(p["name"], {k: round(contrast(p[a], p[b]), 2) for k, (a, b) in {"sig/paper": ("signature", "paper"), "on_dark/ink": ("on_dark", "ink"), "ink/paper": ("ink", "paper")}.items()})
