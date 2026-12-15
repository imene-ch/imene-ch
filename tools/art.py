#!/usr/bin/env python3
"""Shared art helpers (pixel font, girl, scene, cards). Used by build.py and generate_stats.py."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P1, P2, P3, P4, P5 = "#EF93C4", "#F8BBD0", "#FF69B4", "#E6C6F5", "#FFF0F6"
INK, INK2 = "#6B2F55", "#A5557F"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Courier New',monospace"
SANS = "'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"


def W(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


COMMON = """
.tw{animation:tw 3s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes tw{0%,100%{opacity:.2;transform:scale(.5)}50%{opacity:1;transform:scale(1.15)}}
.fu{animation:fu 8s ease-in infinite}
@keyframes fu{0%{transform:translateY(0);opacity:0}12%{opacity:.9}100%{transform:translateY(-120px);opacity:0}}
.bb{animation:bb 3.4s ease-in-out infinite alternate}
@keyframes bb{from{transform:translateY(0)}to{transform:translateY(-6px)}}
.flap{animation:flap .45s ease-in-out infinite alternate}
@keyframes flap{from{transform:scaleX(1)}to{transform:scaleX(.3)}}
.drift{animation:dr 9s ease-in-out infinite alternate}
@keyframes dr{from{transform:translate(0,0)}to{transform:translate(26px,18px)}}
.blinkc{animation:bc 1s steps(1) infinite}
@keyframes bc{50%{opacity:0}}
.spin{animation:sp 6s linear infinite;transform-box:fill-box;transform-origin:center}
@keyframes sp{to{transform:rotate(360deg)}}
.pulse{animation:pu 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes pu{0%,100%{transform:scale(1)}50%{transform:scale(1.25)}}
.dash{animation:ds 1.5s linear infinite}
@keyframes ds{to{stroke-dashoffset:-10}}
.grow{transform-box:fill-box;transform-origin:0 50%;animation:gr 7s ease-out infinite}
@keyframes gr{0%{transform:scaleX(0)}25%,100%{transform:scaleX(1)}}
.nb{animation:nb 2.8s ease-in-out infinite alternate}
@keyframes nb{from{transform:translateY(0)}to{transform:translateY(-7px)}}
.eq{transform-box:fill-box;transform-origin:50% 100%;animation:eq .8s ease-in-out infinite alternate}
@keyframes eq{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
"""

BASE_DEFS = (
    f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P5}"/>'
    f'<stop offset=".5" stop-color="#F9D3E5"/><stop offset="1" stop-color="{P4}"/></linearGradient>'
    f'<linearGradient id="pk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P3}"/>'
    f'<stop offset="1" stop-color="#C58BF2"/></linearGradient>'
    f'<filter id="sh" x="-10%" y="-10%" width="120%" height="135%"><feDropShadow dx="0" dy="6" stdDeviation="6" '
    f'flood-color="{P1}" flood-opacity=".28"/></filter>'
    '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter>'
    '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#fff" opacity=".6"/></pattern>'
    '<pattern id="wall" width="36" height="36" patternUnits="userSpaceOnUse"><rect width="36" height="36" fill="#FDE3EF"/>'
    '<rect width="18" height="36" fill="#FFEAF4"/></pattern>'
)


def svg(w, h, body, css="", vb=None):
    vb = vb or f"0 0 {w} {h}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">'
            f'<defs>{BASE_DEFS}</defs><style>{COMMON}{css}</style>{body}</svg>')


def T(x, y, s, size=15, fill=INK, weight="normal", font=SANS, anchor="start", tl=None, ex=""):
    t = f' textLength="{tl}"' if tl else ""
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{t} {ex}>{esc(s)}</text>')


def star(x, y, s=8, d=0, c="#fff"):
    a = s * .28
    dur = 2.4 + (d * 7 % 2)
    return (f'<g transform="translate({x},{y})"><path class="tw" style="animation-delay:{d}s;animation-duration:{dur:.1f}s" '
            f'fill="{c}" d="M0 -{s}L{a} -{a}L{s} 0L{a} {a}L0 {s}L-{a} {a}L-{s} 0L-{a} -{a}Z"/></g>')


def heart(x, y, s=1, d=0, c=P3, cls="fu", dur=8):
    return (f'<g transform="translate({x},{y}) scale({s})"><path class="{cls}" style="animation-delay:{d}s;animation-duration:{dur}s" '
            f'fill="{c}" d="M0 5C-9-2-5-9 0-4C5-9 9-2 0 5Z"/></g>')


def butterfly(path, dur, c1=P3, d=0, s=1):
    wing = (f'<ellipse cx="-8" cy="-5" rx="8" ry="6" transform="rotate(-25 -8 -5)" fill="{c1}" opacity=".85"/>'
            f'<ellipse cx="-6" cy="5" rx="5" ry="4" fill="{c1}" opacity=".7"/>'
            f'<ellipse cx="8" cy="-5" rx="8" ry="6" transform="rotate(25 8 -5)" fill="{c1}" opacity=".85"/>'
            f'<ellipse cx="6" cy="5" rx="5" ry="4" fill="{c1}" opacity=".7"/>')
    return (f'<g><animateMotion dur="{dur}s" begin="{d}s" repeatCount="indefinite" path="{path}"/>'
            f'<g transform="scale({s})"><g class="flap">{wing}</g><rect x="-1" y="-6" width="2" height="12" rx="1" fill="#7a3b5e"/></g></g>')


def bgrect(w, h, r=28):
    return (f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)"/><rect width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'
            f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{r}" fill="none" stroke="{P4}" stroke-width="3"/>')


def card(x, y, w, h, inner, d=0, stroke=P1):
    return (f'<g transform="translate({x},{y})"><g class="bb" style="animation-delay:-{d}s;animation-duration:{4 + d % 3}s">'
            f'<rect width="{w}" height="{h}" rx="22" fill="#fff" fill-opacity=".8" stroke="{stroke}" stroke-width="2" filter="url(#sh)"/>{inner}</g></g>')


def pill(x, y, w, h, label, fill=P3, tc="#fff", size=11, font=MONO, weight="700"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}"/>'
            + T(x + w / 2, y + h / 2 + size * .36, label, size, tc, weight, font, "middle"))


# ---------------------------------------------------------------- pixel font
G = {
    'I': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    'M': ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#", "#...#"],
    'E': ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    'N': ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    'C': [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    'H': ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    'A': [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
}


def pxr(rows, color, p=1, dx=0, dy=0, op=None):
    o = ""
    extra = f' fill-opacity="{op}"' if op else ""
    for y, r in enumerate(rows):
        x = 0
        while x < len(r):
            if r[x] != '#':
                x += 1
                continue
            j = x
            while j < len(r) and r[j] == '#':
                j += 1
            o += f'<rect x="{x*p+dx}" y="{y*p+dy}" width="{(j-x)*p}" height="{p}" fill="{color}"{extra}/>'
            x = j
    return o


def lerp(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))


def word(txt, x, y, p=10, d0=0):
    out, cx, n = [], x, len(txt)
    for i, ch in enumerate(txt):
        t = i / max(n - 1, 1)
        col = lerp(P3, P1, t * 2) if t < .5 else lerp(P1, "#C58BF2", (t - .5) * 2)
        g = G[ch]
        shape = (pxr(g, "#C77DB8", p, 5, 5) + pxr(g, col, p) + pxr(g[:2], "#fff", p, 0, 0, .3))
        out.append(f'<g transform="translate({cx},{y})" shape-rendering="crispEdges"><g class="nb" '
                   f'style="animation-delay:{d0 + i * .18:.2f}s">{shape}</g></g>')
        cx += 6 * p
    return "".join(out)


# ---------------------------------------------------------------- the girl
HEAD = [
    "....HHHH......HHHH....",
    "...HHhHHH....HHHhHH...",
    "...HHHHHHHHHHHHHHHH...",
    "..HHhhHHHHHHHHHHhhHH..",
    "..HHHHHHHHHHHHHHHHHH..",
    "..HHHHHHHHHHHHHHHHHH..",
    "..HHHSHHHHHHHHHHSHHH..",
    "..HHHSSSHHHHHHSSSHHH..",
    "..HHSSSSSSSSSSSSSSHH..",
    "..HHSSSSSSSSSSSSSSHH..",
    "..HHSSSSSSSSSSSSSSHH..",
    "..HHSSSSSSSSSSSSSSHH..",
    "..HHSBBSSSSSSSSBBSHH..",
    "..HHSSSSSSSSSSSSSSHH..",
    "...HHSSSSSSSSSSSSHH...",
    "....HHHHSSSSSSHHHH....",
]
BODY = [
    "..PPPPPPSSSSSSPPPPPP..",
    "....PPPPPPPPPPPPPP....",
    "....PPPPPLPPLPPPPP....",
    "....PPPPPPPPPPPPPP....",
    "....PPPPPPPPPPPPPP....",
    "....PPPPPPPPPPPPPP....",
]
for _r in HEAD + BODY:
    assert len(_r) == 22, _r
PAL = dict(H="#4B2E43", h="#6D4A62", S="#FFDCC8", B="#FF9FBF", P="#F67DB9", L="#E6C6F5")


def px(rows, oy=0):
    o = ""
    for y, r in enumerate(rows):
        x = 0
        while x < len(r):
            c = r[x]
            if c == '.':
                x += 1
                continue
            j = x
            while j < len(r) and r[j] == c:
                j += 1
            o += f'<rect x="{x}" y="{y+oy}" width="{j-x}" height="1" fill="{PAL[c]}"/>'
            x = j
    return o


def mkf(n=4):
    css = ""
    for i in range(n):
        s = i * 100 / n
        e = s + 100 / n - 2
        if i == 0:
            kf = f"0%{{opacity:1}}{e:.1f}%{{opacity:1}}{e+1.5:.1f}%{{opacity:0}}100%{{opacity:0}}"
        else:
            kf = (f"0%,{s-.1:.1f}%{{opacity:0}}{s+1.5:.1f}%,{e:.1f}%{{opacity:1}}"
                  f"{min(e+1.5, 99.9):.1f}%,100%{{opacity:0}}")
        css += f"@keyframes m{i}{{{kf}}}.m{i}{{opacity:0;animation:m{i} 16s linear infinite}}"
    return css


GIRL_CSS = mkf() + """
.look{animation:lk 7s steps(1) infinite}
@keyframes lk{0%,100%{transform:translate(0,0)}18%{transform:translate(-1px,0)}40%{transform:translate(1px,0)}58%{transform:translate(1px,-1px)}78%{transform:translate(0,0)}}
.blink{animation:bk 4.6s infinite;transform-box:fill-box;transform-origin:center}
@keyframes bk{0%,90%,100%{transform:scaleY(1)}93%{transform:scaleY(.12)}}
.tilt{animation:tl 5s ease-in-out infinite alternate}
@keyframes tl{from{transform:rotate(-1.6deg)}to{transform:rotate(1.6deg)}}
.armL{animation:ty .32s ease-in-out infinite alternate}
.armR{animation:ty .32s ease-in-out infinite alternate;animation-delay:-.16s}
@keyframes ty{from{transform:translateY(0)}to{transform:translateY(-.55px)}}
.wv{animation:wv .55s ease-in-out infinite alternate}
@keyframes wv{from{transform:rotate(8deg)}to{transform:rotate(38deg)}}
.sw{animation:sw 1.2s ease-in infinite}
@keyframes sw{0%{transform:translateY(-1px);opacity:0}30%{opacity:1}100%{transform:translateY(3px);opacity:0}}
.fg{animation:fg 2.2s ease-out infinite}
@keyframes fg{0%{transform:translateY(0);opacity:0}20%{opacity:1}100%{transform:translateY(-5px);opacity:0}}
.hop{animation:hop .5s ease-out}
@keyframes hop{30%{transform:translateY(-14px)}}
.cl{transform-box:fill-box;transform-origin:0 50%;animation:cl 5s steps(8) infinite}
@keyframes cl{0%{transform:scaleX(0)}55%,90%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.stm{animation:stm 3s ease-in-out infinite}
@keyframes stm{0%{transform:translateY(0);opacity:0}40%{opacity:.8}100%{transform:translateY(-14px);opacity:0}}
.sway{animation:swy 3.5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}
@keyframes swy{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}
.glow{animation:gl 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes gl{0%,100%{opacity:.6;transform:scale(1)}50%{opacity:1;transform:scale(1.18)}}
"""


def girl(mode):
    bows = ('<rect x="2" y="1" width="2" height="2" fill="#E6C6F5"/><rect x="18" y="1" width="2" height="2" fill="#E6C6F5"/>'
            '<rect x="14" y="3" width="1" height="3" fill="#E6C6F5"/><rect x="13" y="4" width="3" height="1" fill="#E6C6F5"/>')
    eyes = ('<g class="look"><g class="blink"><rect x="6" y="9" width="2" height="3" fill="#3B2230"/>'
            '<rect x="14" y="9" width="2" height="3" fill="#3B2230"/><rect x="6" y="9" width="1" height="1" fill="#fff"/>'
            '<rect x="14" y="9" width="1" height="1" fill="#fff"/></g></g>')
    mouth = ('<g fill="#C2185B"><rect x="9" y="13" width="1" height="1"/><rect x="10" y="14" width="2" height="1"/>'
             '<rect x="12" y="13" width="1" height="1"/></g>')
    head = (f'<g transform="translate(10.5,15)"><g class="tilt"><g transform="translate(-10.5,-15)">'
            f'{px(HEAD)}{bows}{eyes}{mouth}</g></g></g>')
    back = head + px(BODY, 16)
    if mode == "desk":
        drop = ('<g class="m1"><g transform="translate(20.3,9)"><path class="sw" fill="#8ED0F0" '
                'd="M0 -2C1.6 .2 1.6 1.8 0 1.8C-1.6 1.8 -1.6 .2 0 -2Z"/></g></g>')
        hearts = ('<g class="m2"><g transform="translate(-1,6) scale(.16)"><path class="fg" fill="#FF69B4" d="M0 5C-9-2-5-9 0-4C5-9 9-2 0 5Z" transform="scale(1)"/></g>'
                  '<g transform="translate(23,5) scale(.16)"><path class="fg" style="animation-delay:-1s" fill="#EF93C4" d="M0 5C-9-2-5-9 0-4C5-9 9-2 0 5Z"/></g></g>')
        stars = '<g class="m3">' + star(-1, 7, 1.4, 0, P3) + star(23, 8, 1.6, .6, "#C58BF2") + star(21, 2, 1.1, 1.1, P1) + '</g>'
        back += drop + hearts + stars
        front = ('<g class="armL"><rect x="1" y="16" width="3" height="4.2" fill="#D9529A"/>'
                 '<rect x="1" y="19.6" width="3" height="1.6" fill="#FFDCC8"/></g>'
                 '<g class="armR"><rect x="18" y="16" width="3" height="4.2" fill="#D9529A"/>'
                 '<rect x="18" y="19.6" width="3" height="1.6" fill="#FFDCC8"/></g>')
    else:
        front = ('<rect x="1" y="16" width="3" height="5.4" fill="#D9529A"/><rect x="1" y="21" width="3" height="1.6" fill="#FFDCC8"/>'
                 '<g transform="translate(19.5,17)"><g class="wv"><rect x="-1.5" y="-8.5" width="3" height="8.5" fill="#D9529A"/>'
                 '<rect x="-1.5" y="-10.4" width="3" height="2" fill="#FFDCC8"/></g></g>')
    return back, front


BUBBLE = ('<path d="M644 118h182a10 10 0 0 1 10 10v30a10 10 0 0 1-10 10H752l-17 16-17-16H644a10 10 0 0 1-10-10v-30a10 10 0 0 1 10-10z" '
          f'fill="#fff" stroke="{P1}" stroke-width="2.5"/>')


def scene(interactive=False):
    X, Y, Wd, H = 510, 40, 450, 480
    back, front = girl("desk")
    o = [f'<clipPath id="pc"><rect x="{X}" y="{Y}" width="{Wd}" height="{H}" rx="24"/></clipPath>',
         f'<rect x="{X}" y="{Y}" width="{Wd}" height="{H}" rx="24" fill="#FDE3EF" stroke="{P1}" stroke-width="3" filter="url(#sh)"/>',
         '<g clip-path="url(#pc)">',
         f'<rect x="{X}" y="{Y}" width="{Wd}" height="{H}" fill="url(#wall)"/>']
    # window with moon
    o.append('<g transform="translate(538,98)"><rect width="88" height="78" rx="8" fill="#B9A0E6" stroke="#fff" stroke-width="5"/>'
             '<circle cx="30" cy="28" r="12" fill="#FFF0F6"/><circle cx="37" cy="23" r="11" fill="#B9A0E6"/>'
             + star(62, 20, 5, .3) + star(55, 50, 4, 1.1) + star(18, 58, 3.5, 1.7) + star(72, 62, 3, .7) +
             '<path d="M44 0V78M0 39H88" stroke="#fff" stroke-width="3"/></g>')
    # floating code hologram
    spec = [(0, 60, P3), (12, 46, "#C58BF2"), (12, 70, P1), (24, 38, P3), (12, 56, "#C58BF2"), (0, 30, P1)]
    lines = "".join(f'<rect class="cl" style="animation-delay:{i*.5}s" x="{540+ind}" y="{232+i*10.5}" width="{w}" height="6" rx="3" fill="{c}"/>'
                    for i, (ind, w, c) in enumerate(spec))
    o.append(f'<g class="bb"><rect x="526" y="206" width="120" height="96" rx="10" fill="#fff" fill-opacity=".82" stroke="{P1}" stroke-width="2"/>'
             f'<circle cx="540" cy="218" r="3" fill="{P1}"/><circle cx="550" cy="218" r="3" fill="{P4}"/><circle cx="560" cy="218" r="3" fill="{P2}"/>{lines}</g>')
    # speech bubble (cycling messages)
    msgs = [("Hello, I'm Imene!", 735, 17), ("Currently debugging...", 735, 22), ("Dreaming in Python", 718, 18), ("Building something cool!", 735, 24)]
    txt = "".join(T(x, 148, s, 13, INK, "700", MONO, "middle", n * 7.8, f'class="m{i}"') for i, (s, x, n) in enumerate(msgs))
    txt += ('<g class="m2"><g transform="translate(800,142) scale(1.1)"><path fill="#FF69B4" d="M0 5C-9-2-5-9 0-4C5-9 9-2 0 5Z"/></g></g>')
    o.append(f'<g class="msgs"><g class="bb" style="animation-duration:2.6s">{BUBBLE}{txt}</g></g>')
    if interactive:
        o.append(f'<g id="say" style="display:none"><g class="bb">{BUBBLE}'
                 f'<text id="sayT" x="735" y="148" font-family="{MONO}" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle"></text></g></g>')
    # shelf
    o.append('<rect x="852" y="206" width="96" height="8" rx="3" fill="#E0A5C6"/>'
             f'<rect x="860" y="176" width="10" height="30" fill="{P3}"/><rect x="872" y="182" width="9" height="24" fill="#C9A0E8"/>'
             '<rect x="883" y="178" width="10" height="28" fill="#BDE8D0"/><rect x="912" y="190" width="20" height="16" rx="3" fill="#F8BBD0"/>'
             '<g class="sway"><ellipse cx="918" cy="182" rx="4" ry="9" fill="#8FD1A8"/><ellipse cx="926" cy="180" rx="4" ry="10" fill="#7BC496"/></g>')
    # girl (back layer)
    o.append(f'<g class="gp"><g transform="translate(647,215) scale(8)" shape-rendering="crispEdges">{back}</g></g>')
    # desk
    o.append('<rect x="510" y="375" width="450" height="14" fill="#F9C9DF"/><rect x="510" y="375" width="450" height="3" fill="#FFE3EF"/>'
             '<rect x="510" y="389" width="450" height="140" fill="#F4A8CC"/>'
             '<rect x="560" y="405" width="150" height="90" rx="8" fill="#F7B7D6" stroke="#D9529A" stroke-width="2"/>'
             '<rect x="760" y="405" width="150" height="90" rx="8" fill="#F7B7D6" stroke="#D9529A" stroke-width="2"/>'
             '<circle cx="635" cy="430" r="6" fill="#FFF0F6" stroke="#D9529A" stroke-width="2"/><circle cx="835" cy="430" r="6" fill="#FFF0F6" stroke="#D9529A" stroke-width="2"/>')
    # laptop (seen from behind)
    o.append('<rect x="680" y="370" width="110" height="7" rx="3" fill="#D7B8EE"/>'
             '<rect x="688" y="346" width="94" height="26" rx="5" fill="#E6C6F5" stroke="#C9A0E8" stroke-width="2"/>'
             '<g transform="translate(735,359)"><g class="glow"><path fill="#FF69B4" d="M0 6C-11-2-6-11 0-5C6-11 11-2 0 6Z"/></g></g>'
             + star(703, 356, 4, .4, "#fff") + star(767, 354, 3.5, 1.2, "#fff"))
    # mug + steam, books, plant
    o.append('<g transform="translate(846,350)"><rect width="26" height="25" rx="5" fill="#fff" stroke="#EF93C4" stroke-width="2"/>'
             '<path d="M26 7q9 0 9 7t-9 6" fill="none" stroke="#EF93C4" stroke-width="2.5"/><rect x="3" y="3" width="20" height="5" rx="2" fill="#8B5A3C"/>'
             '<path class="stm" d="M8 -4q-4-5 0-9" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
             '<path class="stm" style="animation-delay:-1.2s" d="M16 -4q-4-5 0-9" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>'
             f'<rect x="884" y="363" width="62" height="12" rx="2" fill="{P3}"/><rect x="890" y="351" width="50" height="12" rx="2" fill="#C9A0E8"/>'
             '<rect x="886" y="339" width="56" height="12" rx="2" fill="#F8BBD0"/><rect x="890" y="343" width="22" height="2" fill="#fff" opacity=".8"/>'
             '<rect x="548" y="352" width="34" height="23" rx="4" fill="#FFF0F6" stroke="#EF93C4" stroke-width="2"/>'
             '<g class="sway"><ellipse cx="560" cy="340" rx="5" ry="12" fill="#8FD1A8" transform="rotate(-18 560 340)"/>'
             '<ellipse cx="572" cy="338" rx="5" ry="13" fill="#7BC496" transform="rotate(14 572 338)"/><ellipse cx="566" cy="336" rx="4" ry="12" fill="#9FDDB5"/></g>')
    # girl (front layer: arms)
    o.append(f'<g class="gp"><g transform="translate(647,215) scale(8)" shape-rendering="crispEdges">{front}</g></g>')
    o.append(heart(880, 330, 1.1, 0) + heart(600, 350, .9, 3) + star(930, 250, 5, .2, P3) + star(520, 330, 4, 1.4, "#fff"))
    # retro title bar
    o.append(f'<rect x="{X}" y="{Y}" width="{Wd}" height="30" fill="{P1}"/>'
             + T(530, 60, "imene_world.exe", 13, "#fff", "700", MONO, tl=120) +
             '<circle cx="905" cy="55" r="5" fill="#fff" opacity=".9"/><circle cx="923" cy="55" r="5" fill="#fff" opacity=".7"/><circle cx="941" cy="55" r="5" fill="#fff" opacity=".5"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- hero
# ---------------------------------------------------------------- headings / pills / buttons
def stackpill(label):
    w = 260
    b = (f'<g class="bb"><rect x="6" y="6" width="{w-12}" height="44" rx="22" fill="url(#bg)" stroke="{P1}" stroke-width="2.5" filter="url(#sh)"/>'
         + T(w / 2, 34, label, 16, INK, "700", MONO, "middle", len(label) * 10) + '</g>' + star(24, 28, 6, 0, P3) + star(w - 24, 28, 6, .9, "#C58BF2"))
    return svg(w, 58, b)


def button(label, w, c1=P3, c2="#C58BF2"):
    b = (f'<defs><linearGradient id="bt" x1="0" x2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
         f'<clipPath id="bc"><rect width="{w}" height="52" rx="26"/></clipPath></defs>'
         f'<rect width="{w}" height="52" rx="26" fill="url(#bt)"/><g clip-path="url(#bc)"><rect class="shine" x="-60" y="-10" width="30" height="80" fill="#fff" opacity=".35" transform="skewX(-20)"/></g>'
         f'<rect x="2" y="2" width="{w-4}" height="48" rx="24" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/>'
         + T(w / 2, 32, label, 15, "#fff", "700", MONO, "middle", len(label) * 9.2) + star(24, 26, 5, 0, "#fff") + star(w - 24, 26, 5, 1, "#fff"))
    css = f".shine{{animation:sh 3.5s ease-in-out infinite}}@keyframes sh{{0%{{transform:skewX(-20deg) translateX(0)}}60%,100%{{transform:skewX(-20deg) translateX({w+120}px)}}}}"
    return svg(w, 52, b, css)


# ---------------------------------------------------------------- about
# ---------------------------------------------------------------- projects
def project(kind):
    w, h = 420, 310
    top = f'<path d="M0 26a26 26 0 0 1 26-26h368a26 26 0 0 1 26 26v94H0z" fill="url(#bg)"/><rect y="0" width="{w}" height="120" fill="url(#dots)" opacity=".7"/>'
    if kind == 1:
        ill = (f'<path d="M30 100Q210 4 390 62" stroke="{P3}" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round" fill="none" class="dash"/>'
               f'<g><animateMotion dur="6s" repeatCount="indefinite" rotate="auto" path="M30 100Q210 4 390 62"/><path fill="{P3}" d="M-12 -2H5L-1 -10H3L13 -2H17Q20 0 17 2H13L3 10H-1L5 2H-12Z"/></g>')
        for i, (x, wd, c) in enumerate([(40, 90, P1), (70, 120, "#C58BF2"), (110, 70, P3)]):
            ill += f'<rect class="grow" style="animation-delay:{i*.4}s" x="{x}" y="{82+i*11}" width="{wd}" height="7" rx="3.5" fill="{c}" opacity=".7"/>'
        ill += f'<g transform="translate(350,26)"><circle r="14" fill="#fff" stroke="{P1}" stroke-width="2.5"/><path d="M0-8V0L6 4" stroke="{P3}" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>'
        ill += star(150, 30, 6, 0, "#fff") + star(300, 20, 5, 1, P3)
        title, lines, tags = "AI-Based Flight Schedule Optimization", ["Nouvelair final-year project: an AI-based tool", "that optimizes flight schedules."], ["AI", "Optimization", "Aviation"]
    else:
        ill = ""
        for i in range(3):
            ill += f'<rect x="{110+i*80}" y="62" width="64" height="44" rx="6" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/>'
        for r in range(3):
            ill += (f'<circle class="pulse" style="animation:ring 2.4s ease-out infinite;animation-delay:{r*.8}s" cx="190" cy="48" r="20" fill="none" stroke="{P3}" stroke-width="2.5"/>')
        ill += (f'<circle cx="190" cy="48" r="5" fill="{P3}"/><g class="car"><rect x="198" y="74" width="48" height="22" rx="8" fill="{P3}"/>'
                '<rect x="208" y="68" width="28" height="12" rx="5" fill="#FFB3D6"/><circle cx="210" cy="98" r="5" fill="#6B2F55"/><circle cx="234" cy="98" r="5" fill="#6B2F55"/></g>'
                f'<g transform="translate(52,60)"><circle r="22" fill="#fff" stroke="{P1}" stroke-width="3"/>'
                + T(0, 9, "P", 26, P3, "700", MONO, "middle") + '</g>' + star(360, 28, 6, .5, "#fff") + star(320, 90, 4, 1, P3))
        title, lines, tags = "Smart Parking Sensor Systems", ["Socoste TAV internship at Habib Bourguiba", "International Airport: parking management,", "sensors, servers and network infrastructure."], ["Sensors", "Parking", "Servers", "Networks"]
    body = [f'<rect width="{w}" height="{h}" rx="26" fill="#fff" fill-opacity=".92" stroke="{P1}" stroke-width="2.5" filter="url(#sh)"/>', top, f'<rect width="{w}" height="{h}" rx="26" fill="none" stroke="{P1}" stroke-width="2.5"/>', ill,
            T(24, 152, title, 17.5, INK, "700")]
    body += [T(24, 176 + i * 19, s, 13, INK2) for i, s in enumerate(lines)]
    x = 24
    for t in tags:
        tw = len(t) * 7.4 + 24
        body.append(pill(x, 238, tw, 24, t, P4, INK, 12, SANS))
        x += tw + 8
    lab = "Nouvelair | final-year project" if kind == 1 else "Socoste TAV | internship"
    lw = len(lab) * 7.8 + 32
    body.append(f'<rect x="24" y="270" width="{lw}" height="28" rx="14" fill="{P3}"/>' + T(24 + lw / 2, 289, lab, 12.5, "#fff", "700", MONO, "middle", len(lab) * 7.5))
    css = ("@keyframes ring{0%{transform:scale(.3);opacity:1}100%{transform:scale(1.8);opacity:0}}"
           ".car{animation:car 6s ease-in-out infinite}@keyframes car{0%{transform:translateX(150px);opacity:0}10%{opacity:1}45%,85%{transform:translateX(0);opacity:1}95%,100%{transform:translateX(0);opacity:0}}")
    body[3] = body[3].replace('class="pulse"', 'class="rg"')
    css += ".rg{transform-box:fill-box;transform-origin:center}"
    return svg(w + 12, h + 30, '<g transform="translate(6,8)">' + "".join(body) + "</g>", css)


# ---------------------------------------------------------------- journey
# ---------------------------------------------------------------- terminal
# ---------------------------------------------------------------- widgets (status + music)
# ---------------------------------------------------------------- footer
COLAB = ('<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48"><rect width="48" height="48" rx="10" fill="#F4F2ED"/>'
         '<path d="M17 15a9 9 0 0 0 0 18" fill="none" stroke="#F9AB00" stroke-width="6" stroke-linecap="round"/>'
         '<path d="M31 15a9 9 0 0 1 0 18" fill="none" stroke="#E8710A" stroke-width="6" stroke-linecap="round"/></svg>')

# ---------------------------------------------------------------- GitHub Pages (real JS: she follows the cursor)
PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Imene Chehata | Big Data &amp; Data Science</title>
<style>
:root{--p1:#EF93C4;--p2:#F8BBD0;--p3:#FF69B4;--p4:#E6C6F5;--p5:#FFF0F6;--ink:#6B2F55;--ink2:#A5557F}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);font:16px/1.6 'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif;
background:linear-gradient(160deg,#FFF0F6,#F9D3E5 55%,#E6C6F5) fixed;min-height:100vh;overflow-x:hidden}
main{max-width:1100px;margin:0 auto;padding:32px 20px 60px}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center}
.hero h1{margin:0;line-height:0}.hero svg{width:100%;height:auto;display:block}
.sub{font:700 1.15rem ui-monospace,Menlo,Consolas,monospace;margin:18px 0 6px}
.hint{color:var(--ink2);margin:0 0 18px}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;padding:12px 22px;border-radius:999px;background:linear-gradient(90deg,var(--p3),#C58BF2);color:#fff;text-decoration:none;font:700 .95rem ui-monospace,Menlo,Consolas,monospace;transition:transform .15s}
.btn:hover,.btn:focus-visible{transform:translateY(-3px);outline:3px solid #fff}
.btn.alt{background:#fff;color:var(--ink);border:2px solid var(--p1)}
#world{width:100%;height:auto;cursor:pointer;touch-action:manipulation}
.look,.tilt{transition:transform .12s}
h2{font:700 1.5rem ui-monospace,Menlo,Consolas,monospace;color:var(--p3);margin:56px 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.card{background:rgba(255,255,255,.8);border:2px solid var(--p1);border-radius:22px;padding:18px 20px;box-shadow:0 8px 22px rgba(239,147,196,.25)}
.card h3{margin:0 0 4px;font-size:1.05rem}.card p{margin:0;color:var(--ink2)}
.tag{font:700 .75rem ui-monospace,Menlo,monospace;background:var(--p3);color:#fff;border-radius:99px;padding:2px 10px;display:inline-block;margin-bottom:8px}
.chips{display:flex;flex-wrap:wrap;gap:10px}.chips span{background:#fff;border:2px solid var(--p1);border-radius:999px;padding:6px 16px;font-weight:700}
footer{margin-top:60px;text-align:center;color:var(--ink2)}footer a{color:var(--p3)}
@media(max-width:800px){.hero{grid-template-columns:1fr}}
@keyframes pop{from{transform:translateY(0) scale(.4);opacity:1}to{transform:translateY(-90px) scale(1.2);opacity:0}}
.fx{animation:pop 1.1s ease-out forwards;transform-box:fill-box;transform-origin:center}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body><main>
<section class="hero"><div>
<h1 aria-label="Imene Chehata">__NAME__</h1>
<p class="sub">Big Data &amp; Data Science Student</p>
<p class="hint">Move your mouse: she watches it. Click or tap her: she reacts.</p>
<div class="btns"><a class="btn" id="gh" href="https://github.com">Back to my GitHub</a><a class="btn alt" href="#about">About me</a></div>
</div><div>__SCENE__</div></section>
<h2 id="about">about me</h2><div class="grid">
<div class="card"><span class="tag">NOW</span><h3>M2 Big Data &amp; Data Science</h3><p>Horizon School of Digital Technologies, Tunisia</p></div>
<div class="card"><span class="tag">BACHELOR</span><h3>Computer Systems Engineering</h3><p>Embedded Systems &amp; IoT, ISITCOM Hammam Sousse</p></div>
<div class="card"><span class="tag">PROJECT</span><h3>Final-year project at Nouvelair</h3><p>An AI-based flight schedule optimization tool.</p></div>
<div class="card"><span class="tag">INTERNSHIP</span><h3>Socoste TAV</h3><p>Habib Bourguiba International Airport: FIDS/AODB systems, parking management, sensors, servers and network infrastructure.</p></div>
<div class="card"><span class="tag">LANGUAGES</span><h3>Arabic, French, English</h3><p>Arabic (native), French (fluent), English (B2).</p></div></div>
<h2>interests</h2><div class="chips"><span>Artificial Intelligence</span><span>Big Data</span><span>Data Science</span><span>Data Analysis</span><span>Intelligent Systems</span><span>Optimization</span></div>
<h2>tech stack</h2><div class="chips"><span>Python</span><span>Java</span><span>C</span><span>JavaScript</span><span>PHP</span><span>HTML</span><span>CSS</span><span>MySQL</span><span>R</span><span>Git</span><span>GitHub</span><span>Jupyter Notebook</span><span>Google Colab</span></div>
<footer><p>Thanks for visiting my little digital world. <a id="gh2" href="https://github.com">See my GitHub</a></p></footer>
</main>
<script>
(function(){
var u=location.hostname.slice(-10)==='.github.io'?location.hostname.split('.')[0]:'';
if(u){['gh','gh2'].forEach(function(i){document.getElementById(i).href='https://github.com/'+u})}
var look=document.querySelector('.look'),tilt=document.querySelector('.tilt'),msgs=document.querySelector('.msgs'),
say=document.getElementById('say'),sayT=document.getElementById('sayT'),world=document.getElementById('world'),
gps=document.querySelectorAll('.gp'),fx=document.getElementById('fx'),timer;
function aim(e){
  var r=tilt.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);
  look.style.animation='none';tilt.style.animation='none';
  var lx=Math.abs(dx)<40?0:(dx>0?1:-1),ly=Math.abs(dy)<50?0:(dy>0?1:-1);
  look.style.transform='translate('+lx+'px,'+ly+'px)';
  tilt.style.transform='rotate('+Math.max(-6,Math.min(6,dx/60))+'deg)';
}
function reset(){look.style.animation='';tilt.style.animation='';look.style.transform='';tilt.style.transform='';}
addEventListener('pointermove',aim);
document.documentElement.addEventListener('mouseleave',reset);
var lines=['Hehe, hi!','You found me!','Debugging paused for you','Hello, visitor!'];
world.addEventListener('pointerdown',function(){
  say.style.display='';msgs.style.display='none';sayT.textContent=lines[Math.floor(Math.random()*lines.length)];
  gps.forEach(function(g){g.classList.remove('hop');void g.getBoundingClientRect();g.classList.add('hop')});
  for(var i=0;i<7;i++){var h=document.createElementNS('http://www.w3.org/2000/svg','path');
    h.setAttribute('d','M0 5C-9-2-5-9 0-4C5-9 9-2 0 5Z');h.setAttribute('fill',i%2?'#FF69B4':'#EF93C4');
    h.setAttribute('transform','translate('+(690+i*16)+','+(205+(i%3)*8)+') scale(1.2)');h.setAttribute('class','fx');
    h.style.animationDelay=(i*.06)+'s';fx.appendChild(h);(function(n){setTimeout(function(){n.remove()},1400)})(h);}
  clearTimeout(timer);timer=setTimeout(function(){say.style.display='none';msgs.style.display=''},2600);
});
})();
</script></body></html>"""




