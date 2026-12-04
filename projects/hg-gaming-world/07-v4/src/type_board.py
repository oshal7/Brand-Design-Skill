import sys; sys.path.insert(0,'.')
from board_lib import *
from lockup import lockup
from wordmark import word
from svgutil import geom_svg
from PIL import Image
FD = "/home/user/Brand-Design-Skill/projects/hg-gaming-world"
FN = "/tmp/claude-0/s/796714144857/scratchpad/fonts"
css = f"""@font-face{{font-family:HGWS;src:url('{FD}/07-v4/font/HGWSans-Regular.ttf');font-weight:400}}
@font-face{{font-family:HGWS;src:url('{FD}/07-v4/font/HGWSans-Medium.ttf');font-weight:500}}
@font-face{{font-family:HGWS;src:url('{FD}/07-v4/font/HGWSans-Wordmark.ttf');font-weight:560}}
@font-face{{font-family:HGWS;src:url('{FD}/07-v4/font/HGWSans-SemiBold.ttf');font-weight:600}}
@font-face{{font-family:HGWS;src:url('{FD}/07-v4/font/HGWSans-Bold.ttf');font-weight:700}}
@font-face{{font-family:HGWD;src:url('{FD}/03-typography/font/HGWDisplay-Black.ttf')}}
@font-face{{font-family:HGWDM;src:url('{FN}/hgwd/HGWDisplay-Medium.ttf')}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:14px}} .k{{font:600 13px Inter;color:#FF4D1F;letter-spacing:.06em;text-transform:uppercase;margin-bottom:10px}}"""
def lk(fam, w, extra=""):
    return f"<div style='display:flex;align-items:center;gap:26px'>{mark_svg(118)}<div style=\"font-family:{fam};font-weight:{w};font-size:45px;line-height:1.05;{extra}\">Happy<br>Gaming World</div></div>"
b = "<h1>Typeface: HGW Sans, set at 560, with grip corners</h1><p class=lede>Why nothing matched before, what the lower weights showed, and the system that follows.</p>"
b += f"""<div class=two>
<div class=card style=margin:0><div class=k>1 · Why the earlier type never matched</div>{lk('HGWD',400)}
<p class=note style='margin-top:18px'>The v4 mark is a <b>hairline drawing with a heavy shadow</b>: outline H/50, depth 0.15 H, sharp cut terminals.
Every earlier test paired it with heavy, solid, soft-cornered type (HGW Display Black, Unbounded, Dela Gothic). That type has the same visual weight as the shadow, so it fights it,
and its round terminals contradict the mark's sharp ones.</p></div>
<div class=card style=margin:0><div class=k>2 · HGW Display at lower weights</div>
<div style="font-family:HGWDM;font-size:64px;line-height:1.05">Happy Gaming<br>World HGW</div>
<p class=note style='margin-top:18px'>Rebuilt at Medium as you asked. The diagonal-corner rule works by morphology, and below ExtraBold the stems are thinner than the radius:
the W loses parts, joins break, the i gets an artefact. On Rubik the rule was also barely visible, because Rubik rounds every corner already.
<b>A lighter HGW Display isn't a fix.</b></p></div></div>"""
b += "<h2>3 · The shortlist at the same weight (≈ 560)</h2><div class=two>"
for fam, note, extra in [("Hubot Sans", "<b>Chosen.</b> Rounded-rectangle bowls with flat sides (the block shape), sharp stem corners, small notches at joins (the slits), a squared y. Precise, engineered: the hardware specialist.", "font-stretch:100%"),
    ("Space Grotesk", "Squared single-storey g like the mark's g, but quirky, retro-techy and heavily used in crypto and dev tools. Trendy, so it dates.", ""),
    ("Geologica", "Warm and sturdy; the best 'trusted advisor' voice, but its soft humanist shapes share nothing with the blocks.", "font-variation-settings:'SHRP' 0"),
    ("Rubik", "HGW Display's base. Friendly, but rounded everywhere: the casual note the positioning rules out.", "")]:
    q = "'" + fam + "'"
    b += f"<div class=card style=margin:0>{lk(q, 560, extra)}<p class=note style='margin-top:14px'><b style='color:#0B0B0F'>{fam}.</b> {note}</p></div>"
b += "</div>"
wm = word(["Happy", "Gaming World"], 240, grip_r=0.382)
b += f"""<h2>4 · The wordmark: one custom detail</h2><div class=card style='display:flex;gap:50px;align-items:center'>{geom_svg([(wm,'#0B0B0F')], h=330)}
<div class=note style='font-size:15px;max-width:520px'><b style='color:#0B0B0F'>Grip corners.</b> The mark rounds exactly two corners, the h block's top-left and the g block's bottom-right, at R = H/φ².
The wordmark rounds the same two, on its first letter (H, top-left) and its last (d, bottom-right), at the same ratio: 0.382 × cap height.
It holds in every layout (one line, two, three, HG World, caps) and survives at 20 px.<br><br>
<b style='color:#0B0B0F'>Weight 560.</b> Between Medium and SemiBold: the stem is ≈ 3.5 outline widths at lockup size. It matches the density of the mark's face and controls, not of its shadow.<br><br>
<b style='color:#0B0B0F'>Title case, tracking −1.2%, leading 1.42 × cap.</b> The two-line block is exactly one block (H) tall.</div></div>"""
spec = "".join(f"<div style='font-family:HGWS;font-weight:{w};font-size:42px;line-height:1.25;white-space:nowrap'><span class=note style='display:inline-block;width:130px;font-size:13px'>{n} {w}</span>Level up your setup ₹44,990</div>" for w, n in [(400, "Regular"), (500, "Medium"), (560, "Wordmark"), (600, "SemiBold"), (700, "Bold")])
b += f"""<h2>5 · HGW Sans: the brand typeface</h2><div class=two><div class=card style=margin:0>{spec}
<div style='font-family:HGWS;font-weight:500;font-size:30px;line-height:1.35;margin-top:16px'>ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 ₹$€£ &amp;@#%?!</div>
<p class=note>Hubot Sans (SIL OFL 1.1), instanced at the brand weights, with a <b>plain zero</b>: the stock zero has a dot inside, wrong for a retailer that prints thousands of prices.
Renamed HGW Sans as the licence requires ("Hubot" is a Reserved Font Name). The grip corners stay logo-only.</p></div>
<div class=card style='margin:0;background:#16141A;color:#F6F2EC;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:12px'>
{geom_svg([(g, c) for g, c in [(lockup('one-line')['ink'], '#FF5A1F'), (lockup('one-line')['face'], '#F6F2EC'), (lockup('one-line')['text'], '#F6F2EC')]], h=38)}
<div style='font-family:HGWS;font-weight:600;font-size:66px;line-height:1.02;letter-spacing:-.02em;margin-top:26px'>Level up<br>your setup.</div>
<div style='font-family:HGWS;font-weight:600;font-size:26px;color:#FF5A1F'>PS5 Slim · ₹44,990 · Controller repair in 48 h</div>
<div style='font:400 17px/1.55 Inter;color:#B9B4C0;max-width:560px'>Body and UI text: Inter 400/500/600. Consoles, accessories, repairs and wallet top-ups, explained honestly by people who know the hardware.</div>
<div style='display:flex;gap:10px;margin-top:8px'><span style='font:600 16px HGWS;background:#FF5A1F;color:#16141A;border-radius:10px;padding:13px 20px'>Book a repair</span><span style='font:600 16px HGWS;border:1.5px solid #4A4550;color:#F6F2EC;border-radius:10px;padding:12px 20px'>Compare consoles</span></div>
<div class=note style='color:#8C8794;margin-top:6px'>Headlines HGW Sans SemiBold · prices HGW Sans SemiBold · body Inter · shown in Ember & Ink</div></div></div>"""
open(sys.argv[1], "w").write(page(b, css=css, width=1800))
