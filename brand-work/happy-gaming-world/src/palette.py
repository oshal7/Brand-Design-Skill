#!/usr/bin/env python3
"""Happy Gaming World colour + gradient tokens (v2).

Principle: the palette is drawn *between the logo's own two colours*. Violet-700 is the logo violet (#3E00DF),
Violet-100 is the logo lavender (#F1ECFF); every other violet step is interpolated in OKLCH along that axis, so
tints and shades can never drift away from the mark. One accent (Volt) sits near the violet's complement.
Neutrals (Ink) are violet-tinted so greys never look dead next to the brand colours.

Run: python3 palette.py  -> writes ../tokens/tokens.css and ../tokens/tokens.json
"""
import json
import os

from colorlib import contrast, hex2oklch, oklch2hex

STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]

# ---- Violet: anchored on the two logo colours --------------------------------------------------------------
LOGO_VIOLET, LOGO_LAV = "#3E00DF", "#F1ECFF"
_vL, _vC, _vH = hex2oklch(LOGO_VIOLET)          # .433 / .270 / 276
_lL, _lC, _lH = hex2oklch(LOGO_LAV)             # .953 / .026 / 298
VIOLET_SPEC = {   # step: (L, C, H)  hue eases from lavender's 298 (tints) to the logo's 276 (core), holds for shades
    50: (0.975, 0.014, 298), 100: None, 200: (0.900, 0.060, 294), 300: (0.820, 0.115, 292),
    400: (0.700, 0.185, 288), 500: (0.580, 0.245, 284), 600: (0.500, 0.268, 279), 700: None,
    800: (0.360, 0.215, 277), 900: (0.285, 0.165, 278), 950: (0.210, 0.110, 280),
}
VIOLET = {s: (LOGO_LAV if s == 100 else LOGO_VIOLET if s == 700 else oklch2hex(*VIOLET_SPEC[s])) for s in STEPS}

# ---- Volt: the accent. H 118 = lime that leans toward the violet's complement (warmer, more electric) --------
VOLT_SPEC = {
    50: (0.985, 0.045, 112), 100: (0.965, 0.100, 114), 200: (0.945, 0.160, 116), 300: (0.925, 0.205, 118),
    400: (0.890, 0.215, 120), 500: (0.840, 0.205, 122), 600: (0.740, 0.180, 124), 700: (0.620, 0.150, 126),
    800: (0.500, 0.120, 128), 900: (0.390, 0.090, 130), 950: (0.290, 0.065, 132),
}
VOLT = {s: oklch2hex(*VOLT_SPEC[s]) for s in STEPS}

# ---- Ink: violet-tinted neutrals ---------------------------------------------------------------------------
INK_L = {50: .985, 100: .960, 200: .920, 300: .860, 400: .720, 500: .580, 600: .470, 700: .380, 800: .290,
         900: .210, 950: .160}
INK_C = {50: .006, 100: .010, 200: .014, 300: .018, 400: .022, 500: .026, 600: .030, 700: .036, 800: .042,
         900: .048, 950: .045}
INK = {s: oklch2hex(INK_L[s], INK_C[s], 285) for s in STEPS}

# ---- Functional (UI states only, never brand surfaces) -------------------------------------------------------
FUNCTIONAL = {
    "success": oklch2hex(0.62, 0.17, 150), "success-bg": oklch2hex(0.95, 0.05, 150),
    "warning": oklch2hex(0.70, 0.16, 70), "warning-bg": oklch2hex(0.96, 0.05, 80),
    "error": oklch2hex(0.58, 0.20, 25), "error-bg": oklch2hex(0.95, 0.03, 25),
    "info": VIOLET[600], "info-bg": VIOLET[50],
}

CORE = {  # named brand colours = specific ramp steps
    "Happy Violet": ("violet-700", VIOLET[700]),
    "Lavender": ("violet-100", VIOLET[100]),
    "Volt": ("volt-300", VOLT[300]),
    "Deep Violet": ("violet-900", VIOLET[900]),
    "Night": ("ink-950", INK[950]),
    "Paper": ("ink-50", INK[50]),
}

# ---- Gradients: built only from neighbouring steps of ONE ramp; light from top-left ---------------------------
#   type, css geometry, stops [(token, hex, position%)], use, text colours allowed
def _g(kind, geom, stops):
    s = ", ".join(f"{h} {p}%" for _, h, p in stops)
    return f"{kind}-gradient({geom}, {s})"


def stop(ramp, step, pos):
    r = {"violet": VIOLET, "volt": VOLT, "ink": INK}[ramp]
    return (f"{ramp}-{step}", r[step], pos)


GRADIENTS = [
    dict(name="Hyperspace", token="gradient-hyperspace", kind="radial", geom="120% 120% at 15% 10%",
         stops=[stop("violet", 500, 0), stop("violet", 700, 50), stop("violet", 900, 100)],
         role="Hero", use="Hero banners, splash screens, app-icon tile, key visuals.",
         text=["#FFFFFF", VOLT[300]]),
    dict(name="Violet Glide", token="gradient-violet-glide", kind="linear", geom="160deg",
         stops=[stop("violet", 600, 0), stop("violet", 800, 100)],
         role="Surface", use="UI banners, featured cards, promo strips. Calm enough for daily product use.",
         text=["#FFFFFF", VOLT[300]]),
    dict(name="Volt Glow", token="gradient-volt-glow", kind="radial", geom="110% 90% at 50% 0%",
         stops=[stop("volt", 100, 0), stop("volt", 300, 55), stop("volt", 500, 100)],
         role="Campaign", use="Posters, store screenshots, out-of-home. The loudest gradient: campaign only.",
         text=[VIOLET[700], VIOLET[900]]),
    dict(name="Lavender Mist", token="gradient-lavender-mist", kind="linear", geom="180deg",
         stops=[stop("violet", 50, 0), stop("violet", 100, 60), stop("violet", 200, 100)],
         role="Light surface", use="Light-mode page sections, onboarding, help, email headers.",
         text=[VIOLET[700], INK[900]]),
    dict(name="Night Arcade", token="gradient-night-arcade", kind="radial", geom="90% 70% at 50% 0%",
         stops=[stop("violet", 900, 0), stop("ink", 950, 70)],
         role="Dark surface", use="Dark-mode canvas behind game artwork; lets thumbnails carry the colour.",
         text=["#FFFFFF", VOLT[300]]),
    dict(name="Charge", token="gradient-charge", kind="linear", geom="90deg",
         stops=[stop("volt", 500, 0), stop("volt", 200, 100)],
         role="Micro accent", use="Progress, XP and loading bars, streaks. Small areas only (under 5% of a screen).",
         text=[VIOLET[900]]),
]
for g in GRADIENTS:
    g["css"] = _g(g["kind"], g["geom"], g["stops"])
    g["min_contrast"] = {t: round(min(contrast(t, h) for _, h, _ in g["stops"]), 2) for t in g["text"]}


def write_tokens(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    css = [":root {"]
    for name, ramp in (("violet", VIOLET), ("volt", VOLT), ("ink", INK)):
        css += [f"  --hgw-{name}-{s}: {h};" for s, h in ramp.items()]
    css += [f"  --hgw-{k}: {v};" for k, v in FUNCTIONAL.items()]
    css += ["", "  /* brand aliases */"] + [f"  --hgw-{n.lower().replace(' ', '-')}: var(--hgw-{t});" for n, (t, _) in CORE.items()]
    css += ["", "  /* gradients (interpolated in OKLCH where supported) */"]
    for g in GRADIENTS:
        css.append(f"  --hgw-{g['token']}: {g['css']};")
    css += ["}", "",
            "@supports (background: linear-gradient(in oklch, red, blue)) {", "  :root {"]
    for g in GRADIENTS:
        css.append(f"    --hgw-{g['token']}: {g['css'].replace('(', '(in oklch ', 1) if g['kind'] == 'linear' else g['css']};")
    css += ["  }", "}"]
    open(os.path.join(out_dir, "tokens.css"), "w").write("\n".join(css) + "\n")
    data = {"color": {"violet": VIOLET, "volt": VOLT, "ink": INK, "functional": FUNCTIONAL,
                      "core": {n: {"token": t, "hex": h} for n, (t, h) in CORE.items()}},
            "gradient": {g["token"]: {"name": g["name"], "type": g["kind"], "geometry": g["geom"],
                                      "stops": [{"token": t, "hex": h, "position": p} for t, h, p in g["stops"]],
                                      "use": g["use"], "text": g["text"], "minContrast": g["min_contrast"]}
                         for g in GRADIENTS}}
    json.dump(data, open(os.path.join(out_dir, "tokens.json"), "w"), indent=2)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write_tokens(os.path.join(here, "..", "tokens"))
    for name, ramp in (("violet", VIOLET), ("volt", VOLT), ("ink", INK)):
        print(name, " ".join(f"{s}:{h}" for s, h in ramp.items()))
    print(FUNCTIONAL)
    for g in GRADIENTS:
        print(g["name"], g["min_contrast"])
