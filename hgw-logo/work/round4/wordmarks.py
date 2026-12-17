"""Three own-brand wordmark styles, one per family. All live HTML text in Host Grotesk, brand colours only.
Edge   (retro handhelds): slanted at the logo's 12°, model in a cut tag, chamfer-pixel checker flag.
Round  (gamepads):        sticker letters drawn like the logo: Misty face, ink outline, solid depth down-right.
Arcade (retro TV consoles): 80s marquee caps, scanline stripes through the letters, violet extrude, lime offset."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round3'))
from r3lib import V, L, CH, MW, INK, V_LT, V_DK, W, DEEP

SK = -12   # slant = the logo's tilt


def _sk(t, fs, col, ls=-.035, extra=''):
    return (f'<span style="display: inline-block; transform: skewX({SK}deg); font-weight: 800; font-size: {fs:.0f}px; letter-spacing: {ls}em; '
            f'line-height: .92; color: {col}; white-space: nowrap; {extra}">{t}</span>')


def checker(h, col=L, n=4):
    """Chamfer-pixel chequered flag: the old 'edgy' pixel lives on in the handhelds family."""
    u = h / 3; c = u * 1.1; d = ''
    for j in range(3):
        for i in range(n):
            if (i + j) % 2 == 0 and not (i == n - 1 and j == 2):
                x, y = i * c + (2 - j) * u * .25, j * c; k = u * .25
                d += f'M{x:.1f} {y:.1f}h{u:.1f}v{u-k:.1f}l{-k:.1f} {k:.1f}h{k-u:.1f}z'
    w = n * c + u
    return f'<svg width="{w:.0f}" height="{3*c:.0f}" viewBox="0 0 {w:.0f} {3*c:.0f}" style="display: inline-block; vertical-align: middle"><path d="{d}" fill="{col}"/></svg>'


def edge(name, tag=None, fs=80, fg=W, tagbg=L, tagfg=CH, desc=None, desc_col=None, flag=False):
    cut = fs * .2
    t = ''
    if tag:
        t = (f'<span style="display: inline-block; margin-left: {fs*.1:.0f}px; padding: {fs*.08:.0f}px {fs*.3:.0f}px {fs*.12:.0f}px {fs*.26:.0f}px; background: {tagbg}; '
             f'clip-path: polygon({cut:.0f}px 0, 100% 0, calc(100% - {cut:.0f}px) 100%, 0 100%)">{_sk(tag, fs * .92, tagfg)}</span>')
    f = f'<span style="margin-left: {fs*.18:.0f}px">{checker(fs * .55, tagbg)}</span>' if flag else ''
    d = (f'<div style="margin-top: {fs*.22:.0f}px; font-size: {max(11, fs*.16):.0f}px; font-weight: 700; letter-spacing: .42em; color: {desc_col or fg}; '
         f'white-space: nowrap">{desc}</div>') if desc else ''
    return f'<div style="display: inline-block"><div style="display: flex; align-items: center">{_sk(name, fs, fg)}{t}{f}</div>{d}</div>'


def edge_band(name, fs=40, bg=L, fg=CH, flag_col=None):
    cut = fs * .5
    return (f'<div style="display: inline-flex; align-items: center; gap: {fs*.4:.0f}px">'
            f'<div style="padding: {fs*.2:.0f}px {fs*.9:.0f}px {fs*.26:.0f}px; background: {bg}; clip-path: polygon({cut:.0f}px 0, 100% 0, calc(100% - {cut:.0f}px) 100%, 0 100%)">'
            f'{_sk(name, fs, fg)}</div>{checker(fs * 1.1, flag_col or bg)}</div>')


def round_(name, tag=None, fs=80, fill=MW, ink=CH, tagbg=V, tagfg=MW, desc=None, desc_col=None):
    d = max(3, round(fs * .085)); sw = max(3, fs * .1)
    sh = ','.join(f'{i}px {i}px 0 {ink}' for i in range(1, d + 1))
    word = (f'<span style="display: inline-block; font-weight: 800; font-size: {fs:.0f}px; letter-spacing: .01em; line-height: 1; color: {fill}; '
            f'-webkit-text-stroke: {sw:.0f}px {ink}; paint-order: stroke fill; text-shadow: {sh}; white-space: nowrap">{name}</span>')
    t = ''
    if tag:
        td = max(2, round(fs * .05)); tsh = ','.join(f'{i}px {i}px 0 {ink}' for i in range(1, td + 1))
        t = (f'<span style="display: inline-block; margin-left: {fs*.16:.0f}px; transform: rotate(-8deg) translateY({-fs*.28:.0f}px); background: {tagbg}; color: {tagfg}; '
             f'font-weight: 800; font-size: {fs*.3:.0f}px; padding: {fs*.06:.0f}px {fs*.18:.0f}px; border: {max(2, fs*.035):.0f}px solid {ink}; border-radius: 999px; box-shadow: {tsh}; white-space: nowrap">{tag}</span>')
    de = (f'<div style="margin-top: {fs*.24:.0f}px; font-size: {max(12, fs*.19):.0f}px; font-weight: 700; color: {desc_col or ink}">{desc}</div>') if desc else ''
    return f'<div style="display: inline-block"><div style="display: flex; align-items: flex-start">{word}{t}</div>{de}</div>'


def arcade(name, fs=80, top=MW, stripe=V, ext=V_DK, off=L, tag=None, desc=None, desc_col=None):
    n = name.upper(); d = max(3, round(fs * .07)); o = fs * .1
    base = (f'font-weight: 800; font-size: {fs:.0f}px; letter-spacing: .07em; line-height: 1; white-space: nowrap; display: inline-block')
    sh = ','.join(f'{i}px {i}px 0 {ext}' for i in range(1, d + 1))
    stripes = (f'linear-gradient(to bottom, {top} 0%, {top} 52%, {stripe} 52%, {stripe} 58%, {top} 58%, {top} 66%, {stripe} 66%, {stripe} 74%, '
               f'{top} 74%, {top} 80%, {stripe} 80%, {stripe} 90%, {top} 90%, {top} 94%, {stripe} 94%)')
    word = (f'<div style="position: relative; display: inline-block">'
            f'<span style="{base}; color: {off}; position: absolute; left: {o:.0f}px; top: {o:.0f}px">{n}</span>'
            f'<span style="{base}; color: {ext}; position: absolute; left: 0; top: 0; text-shadow: {sh}">{n}</span>'
            f'<span style="{base}; position: relative; color: transparent; background: {stripes}; -webkit-background-clip: text; background-clip: text">{n}</span></div>')
    t = (f'<span style="display: inline-block; margin-left: {fs*.3:.0f}px; border: 2px solid {off}; color: {off}; font-weight: 800; font-size: {fs*.24:.0f}px; '
         f'letter-spacing: .12em; padding: {fs*.05:.0f}px {fs*.14:.0f}px; border-radius: {fs*.1:.0f}px">{tag}</span>') if tag else ''
    de = (f'<div style="margin-top: {fs*.3:.0f}px; font-size: {max(11, fs*.15):.0f}px; font-weight: 700; letter-spacing: .32em; color: {desc_col or off}; white-space: nowrap">{desc}</div>') if desc else ''
    return f'<div style="display: inline-block"><div style="display: flex; align-items: center">{word}{t}</div>{de}</div>'
