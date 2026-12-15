#!/usr/bin/env python3
"""Generates every SVG asset, README.md, the workflow and docs/index.html.   Run:  python tools/build.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *  # noqa: E402,F403
import art  # noqa: E402
import generate_stats as gs  # noqa: E402

CW = 398


def one(h, inner, d=0):
    return svg(410, h + 30, card(6, 8, CW, h, inner, d))


# ------------------------------------------------------------------ hero (desktop = same design as before, + mobile stack)
def hero_left():
    b = [f'<rect x="56" y="62" width="338" height="32" rx="16" fill="#fff" fill-opacity=".75" stroke="{P1}" stroke-width="2"/>'
         f'<g transform="translate(76,79)"><path class="pulse" fill="{P3}" d="M0 5C-9-2-5-9 0-4C5-9 9-2 0 5Z"/></g>'
         + T(92, 83, "welcome to my little digital world", 14, INK, "700", MONO, tl=288),
         word("IMENE", 56, 124, 10, 0), word("CHEHATA", 56, 214, 10, .5),
         f'<rect x="56" y="318" width="412" height="44" rx="22" fill="#FFF7FB" stroke="{P1}" stroke-width="2"/>'
         + T(76, 347, "Big Data & Data Science Student", 20, INK, "700", MONO, tl=372) +
         '<rect class="tcv" x="72" y="324" width="384" height="32" fill="#FFF7FB"/>'
         f'<rect class="blinkc" x="446" y="326" width="9" height="28" fill="{P3}"/>']
    chips, x = "", 56
    for lab, cl in [("AI", P3), ("BIG DATA", P1), ("DATA SCIENCE", "#B58BE8"), ("OPTIMIZATION", P3)]:
        w = len(lab) * 8 + 32
        chips += (f'<g transform="translate({x},390)"><g class="bb" style="animation-delay:-{x % 5}s"><rect width="{w}" height="28" rx="14" fill="#fff" '
                  f'fill-opacity=".8" stroke="{cl}" stroke-width="2"/>' + T(w / 2, 19, lab, 12, INK, "700", MONO, "middle", len(lab) * 8) + '</g></g>')
        x += w + 10
    b.append(chips)
    b.append(f'<g transform="translate(66,460)"><path class="pulse" fill="{P3}" d="M0 0C-8-9-8-18 0-18C8-18 8-9 0 0Z"/><circle cy="-11" r="3" fill="#fff"/></g>'
             + T(84, 458, "Tunisia", 14, INK2, "700", MONO, tl=56))
    return "".join(b)


HERO_CSS = GIRL_CSS + (".tcv{transform-box:fill-box;transform-origin:100% 50%;animation:tcv 10s infinite}"
                       "@keyframes tcv{0%,6%{transform:scaleX(1);animation-timing-function:steps(31,end)}38%,88%{transform:scaleX(0)}94%,100%{transform:scaleX(1)}}")


def hero():
    b = [bgrect(1000, 560, 30),
         f'<g filter="url(#blur)" opacity=".7"><circle class="drift" cx="120" cy="110" r="90" fill="{P2}"/>'
         f'<circle class="drift" style="animation-delay:-4s" cx="880" cy="470" r="110" fill="{P4}"/>'
         '<circle class="drift" style="animation-delay:-2s" cx="420" cy="500" r="70" fill="#FFD6E8"/></g>', hero_left()]
    for (x, y, s, d) in [(40, 40, 7, 0), (330, 60, 5, .5), (480, 130, 6, 1), (130, 300, 4, 1.5), (490, 320, 6, .8), (60, 520, 6, 1.9),
                         (390, 520, 5, .3), (250, 36, 4, 1.1), (30, 200, 4, 2.2), (975, 30, 5, 1.4), (990, 300, 4, .9)]:
        b.append(star(x, y, s, d, "#fff" if d < 1.5 else P1))
    for (x, y, s, d) in [(90, 520, 1.3, 0), (300, 540, 1, 2.5), (470, 500, 1.2, 4.5), (200, 530, .9, 6)]:
        b.append(heart(x, y, s, d, P3 if d < 3 else P4))
    b.append(scene())
    b.append(butterfly("M40,300 C140,200 260,340 380,250 S480,170 330,130 S100,240 40,300", 24, P3, 0, 1.1))
    b.append(butterfly("M60,540 C180,450 300,550 440,500 S500,440 380,420 S120,570 60,540", 28, "#C58BF2", 3, 1))
    b.append(butterfly("M960,110 C910,160 880,100 830,150 S900,230 960,110", 14, P1, 1, .9))
    return svg(1000, 560, "".join(b), HERO_CSS)


def hero_mobile():
    """Same design, stacked: name block on top, desk scene below (readable on phones)."""
    b = [bgrect(470, 980, 30),
         f'<g filter="url(#blur)" opacity=".7"><circle class="drift" cx="60" cy="80" r="80" fill="{P2}"/>'
         f'<circle class="drift" style="animation-delay:-4s" cx="420" cy="700" r="100" fill="{P4}"/>'
         '<circle class="drift" style="animation-delay:-2s" cx="120" cy="900" r="70" fill="#FFD6E8"/></g>',
         f'<g transform="translate(-30,-28)">{hero_left()}</g>']
    for (x, y, s, d) in [(24, 24, 6, 0), (446, 40, 5, .5), (440, 260, 5, 1), (20, 440, 5, 1.5), (448, 960, 5, .8), (24, 960, 5, 1.9)]:
        b.append(star(x, y, s, d, "#fff" if d < 1.5 else P1))
    for (x, y, s, d) in [(60, 460, 1.1, 0), (400, 450, 1, 3)]:
        b.append(heart(x, y, s, d, P3))
    b.append(f'<g transform="translate(-500,430)">{scene()}</g>')
    b.append(butterfly("M30,300 C120,200 240,340 360,260 S440,190 300,150 S80,240 30,300", 22, P3, 0, 1))
    b.append(butterfly("M440,520 C380,480 300,540 240,500 S400,430 440,520", 16, "#C58BF2", 2, .9))
    return svg(470, 980, "".join(b), HERO_CSS)


# ------------------------------------------------------------------ headings
def heading(text):
    w = 560
    tw = len(text) * 17
    left = w / 2 - tw / 2 - 26
    dash = f'stroke="{P1}" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 8" fill="none"'
    b = [f'<path class="dash" d="M30 36H{left:.0f}" {dash}/>', f'<path class="dash" d="M{w-left:.0f} 36H{w-30}" {dash}/>',
         T(w / 2 + 2, 46, text, 26, "#C77DB8", "700", MONO, "middle", tw), T(w / 2, 44, text, 26, P3, "700", MONO, "middle", tw),
         star(22, 36, 8, 0, P3), star(w - 22, 36, 8, .8, "#C58BF2")]
    return svg(w, 72, "".join(b))


# ------------------------------------------------------------------ about cards (each 410 wide => 2 per row on desktop, 1 per row on phones)
def about_intro():
    L = ["Hi, I'm Imene, a Big Data & Data Science", "student from Tunisia. I'm curious about", "AI, data analysis, intelligent systems and",
         "optimization, and I love exploring how", "data can power smarter systems."]
    inner = (T(28, 46, "hello, world!", 22, P3, "700", MONO) + "".join(T(28, 80 + i * 24, s, 15, INK) for i, s in enumerate(L)) +
             f'<g transform="translate(352,52)"><path class="spin" fill="{P3}" d="M0 -22L6 -6L22 0L6 6L0 22L-6 6L-22 0L-6 -6Z"/></g>'
             + star(370, 100, 5, .5, "#C58BF2") + star(340, 120, 4, 1, P1))
    return one(208, inner, 0)


def about_lang():
    pin = f'<g transform="translate(38,52)"><g class="bb"><path fill="{P3}" d="M0 0C-8-9-8-18 0-18C8-18 8-9 0 0Z"/><circle cy="-11" r="3" fill="#fff"/></g></g>'
    inner = pin + T(56, 48, "Tunisia", 18, INK, "700", MONO) + T(24, 86, "languages", 12, INK2, "700", MONO)
    for i, (nm, lab, wd) in enumerate([("Arabic", "native", 150), ("French", "fluent", 135), ("English", "B2", 98)]):
        y = 112 + i * 30
        inner += (T(24, y + 4, nm, 13.5, INK, "700") + f'<rect x="96" y="{y-6}" width="150" height="10" rx="5" fill="{P4}"/>'
                  f'<rect class="grow" style="animation-delay:{i*.3}s" x="96" y="{y-6}" width="{wd}" height="10" rx="5" fill="{P3 if i != 1 else P1}"/>'
                  + T(260, y + 4, lab, 12.5, INK2, "700", MONO))
    inner += heart(354, 50, 1.2, 0, P1, "bb") + star(370, 100, 5, .4, P3)
    return one(208, inner, 1)


def about_edu():
    cap = (f'<g transform="translate(340,52)"><g class="bb"><path fill="{P3}" d="M0 -12L26 0L0 12L-26 0Z"/>'
           f'<path fill="{P1}" d="M-14 5V16Q0 24 14 16V5L0 12Z"/><path d="M26 0V14" stroke="#C58BF2" stroke-width="2.5"/></g></g>')
    inner = (cap + pill(24, 24, 56, 22, "NOW") + T(24, 76, "M2 Big Data & Data Science", 18, INK, "700") +
             T(24, 98, "Horizon School of Digital Technologies", 13.5, INK2) +
             f'<path d="M24 114H{CW-24}" stroke="{P1}" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>' +
             pill(24, 128, 74, 22, "BACHELOR", "#C58BF2") + T(24, 176, "Computer Systems Engineering", 16, INK, "700") +
             T(24, 198, "Embedded Systems & IoT", 13.5, INK2) + T(24, 218, "ISITCOM Hammam Sousse", 13.5, INK2))
    return one(250, inner, 2)


def about_exp():
    plane = (f'<g transform="translate(340,50)"><g class="bb" style="animation-duration:2.4s"><path fill="{P3}" '
             'd="M-20 -3H8L-2 -16H4L20 -3H26Q30 0 26 3H20L4 16H-2L8 3H-20Z"/></g></g>')
    inner = (plane + pill(24, 24, 76, 22, "PROJECT") + T(24, 76, "Final-year project at Nouvelair", 16, INK, "700") +
             T(24, 98, "AI-based flight schedule optimization tool", 13.5, INK2) +
             f'<path d="M24 114H{CW-24}" stroke="{P1}" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>' +
             pill(24, 128, 92, 22, "INTERNSHIP", "#C58BF2") + T(24, 176, "Socoste TAV", 16, INK, "700") +
             T(24, 196, "Habib Bourguiba International Airport", 13.5, INK2) +
             T(24, 216, "FIDS/AODB systems, parking management,", 13.5, INK2) +
             T(24, 234, "sensors, servers & network infrastructure", 13.5, INK2))
    return one(250, inner, 1)


def about_interests():
    inner = T(28, 42, "what I'm into", 18, P3, "700", MONO)
    items = [("Artificial Intelligence", P3), ("Big Data", P1), ("Data Science", "#C58BF2"), ("Data Analysis", P1),
             ("Intelligent Systems", "#C58BF2"), ("Optimization", P3)]
    rows, cur, cw = [], [], 0
    for t, c in items:
        w = len(t) * 8.2 + 36
        add = (14 if cur else 0) + w
        if cur and cw + add > CW - 40:
            rows.append(cur)
            cur, cw, add = [], 0, w
        cur.append((t, c, w))
        cw += add
    rows.append(cur)
    for r, row in enumerate(rows):
        x = (CW - (sum(w for _, _, w in row) + 14 * (len(row) - 1))) / 2
        for k, (t, c, w) in enumerate(row):
            inner += (f'<g transform="translate({x:.0f},{62+r*50})"><g class="bb" style="animation-delay:-{k+r}s;animation-duration:{3+k*.4:.1f}s">'
                      f'<rect width="{w:.0f}" height="38" rx="19" fill="#fff" fill-opacity=".9" stroke="{c}" stroke-width="2.5"/>'
                      + T(w / 2, 25, t, 14, INK, "700", SANS, "middle") + '</g></g>')
            x += w + 14
    inner += star(364, 30, 6, 0, P3) + heart(30, 214, .9, 0, P1, "bb")
    return one(230, inner, 3)


def about_status():
    inner = (T(24, 42, "currently working on...", 16, P3, "700", MONO) + f'<circle class="pulse" cx="364" cy="36" r="6" fill="#7BC496"/>' +
             T(350, 40, "live", 11, INK2, "700", MONO, "end") +
             T(24, 90, "Pursuing my M2 in Big Data & Data Science", 14.5, INK, "700") +
             T(24, 114, "exploring AI, data analysis & optimization", 13, INK2) +
             f'<rect x="24" y="142" width="350" height="12" rx="6" fill="{P4}"/><rect class="grow" style="animation-duration:5s" x="24" y="142" width="270" height="12" rx="6" fill="url(#pk)"/>' +
             T(24, 184, "loading new ideas ...", 12, INK2, "normal", MONO) + star(360, 190, 6, 0, P3) + heart(330, 200, .9, 1, P1, "bb"))
    return one(230, inner, 2)


# ------------------------------------------------------------------ journey (vertical, phone-friendly)
def journey():
    path = "M50 0Q80 59 50 118T50 236T50 354T50 472T50 590"
    b = [bgrect(410, 560, 28),
         f'<path d="{path}" stroke="{P4}" stroke-width="9" fill="none" opacity=".8" stroke-linecap="round"/>',
         f'<path class="dash" d="{path}" stroke="{P3}" stroke-width="4" fill="none" stroke-dasharray="2 8" stroke-linecap="round"/>']
    nodes = [("Bachelor's degree", "Embedded Systems & IoT", "ISITCOM Hammam Sousse"), ("Internship", "Socoste TAV", "Airport systems, sensors, networks"),
             ("Final-year project", "Nouvelair", "AI flight schedule optimization"), ("M2 (now)", "Big Data & Data Science", "Horizon School of Digital Tech.")]
    for i, (t1, t2, t3) in enumerate(nodes):
        cy = 118 + i * 118 - 0
        cy = 118 + i * 118
        b.append(f'<path d="M64 {cy}H90" stroke="{P1}" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>')
        b.append(f'<circle cx="50" cy="{cy}" r="12" fill="#fff" stroke="{P3}" stroke-width="4"/><circle cx="50" cy="{cy}" r="5" fill="{P3}" class="pulse" style="animation-delay:{i*.5}s"/>')
        b.append(f'<g transform="translate(92,{cy-48})"><rect width="302" height="96" rx="16" fill="#fff" fill-opacity=".88" stroke="{P1}" stroke-width="2"/>'
                 + T(18, 30, t1, 14.5, P3, "700", MONO) + T(18, 54, t2, 15, INK, "700", SANS) + T(18, 76, t3, 12.5, INK2, "normal", SANS) + '</g>')
    b.append(f'<g><animateMotion dur="10s" repeatCount="indefinite" path="{path}"/><g transform="translate(-20,0)"><path fill="{P3}" d="M0 7C-12-3-7-14 0-7C7-14 12-3 0 7Z" class="pulse"/></g></g>')
    b.append(star(380, 40, 6, 0, "#fff") + star(370, 540, 6, .8, P1) + star(200, 20, 4, 1.2, "#fff") + star(30, 540, 4, .4, "#fff"))
    return svg(410, 560, "".join(b))


# ------------------------------------------------------------------ extras: terminal + music (410 wide cards)
def terminal():
    TB = "#42233A"
    b = ['<g transform="translate(6,8)">', f'<rect width="{CW}" height="262" rx="22" fill="{TB}" stroke="{P1}" stroke-width="3" filter="url(#sh)"/>',
         f'<path d="M0 22a22 22 0 0 1 22-22h{CW-44}a22 22 0 0 1 22 22v18H0z" fill="#5A3050"/>',
         f'<circle cx="26" cy="20" r="5.5" fill="{P3}"/><circle cx="44" cy="20" r="5.5" fill="{P1}"/><circle cx="62" cy="20" r="5.5" fill="{P4}"/>',
         T(240, 24, "imene@digital-world: ~", 12, P2, "700", MONO, "middle", 160)]
    L = [("imene@world:~$ ", "whoami", 0), ("> ", "Imene Chehata | Big Data & Data Science student", 1),
         ("imene@world:~$ ", "cat interests.txt", 0), ("> ", "AI, Big Data, Data Science, optimization", 1),
         ("imene@world:~$ ", "python dream.py", 0), ("> ", "Dreaming in Python...", 1)]
    css = ""
    for i, (pr, cmd, out) in enumerate(L):
        y = 72 + i * 28
        n = len(pr) + len(cmd)
        w = n * 7.5
        b.append(f'<text x="20" y="{y}" font-family="{MONO}" font-size="12.5" textLength="{w}"><tspan fill="{P3 if out else P1}">{esc(pr)}</tspan>'
                 f'<tspan fill="{P4 if out else "#FFF0F6"}">{esc(cmd)}</tspan></text>')
        b.append(f'<rect class="tc{i}" x="18" y="{y-14}" width="{w+8}" height="21" fill="{TB}"/>')
        s = 3 + i * 12
        css += (f".tc{i}{{transform-box:fill-box;transform-origin:100% 50%;animation:t{i} 22s infinite}}"
                f"@keyframes t{i}{{0%,{s}%{{transform:scaleX(1);animation-timing-function:steps({n},end)}}{s+8}%,92%{{transform:scaleX(0)}}93%,100%{{transform:scaleX(1)}}}}")
    yy = 72 + 6 * 28
    b.append(f'<text x="20" y="{yy}" font-family="{MONO}" font-size="12.5" fill="{P1}" textLength="{15*7.5}">imene@world:~$ </text>')
    b.append(f'<rect class="blinkc" x="{20+15*7.5+3}" y="{yy-12}" width="8" height="16" fill="{P3}"/>')
    b.append(heart(366, 236, 1, 0, P3) + star(350, 80, 5, 0, P1) + '</g>')
    return svg(410, 292, "".join(b), css)


def music():
    vinyl = (f'<g transform="translate(88,100)"><g class="spin" style="animation-duration:5s"><circle r="50" fill="#42233A"/><circle r="40" fill="none" stroke="#5A3050" stroke-width="2"/>'
             f'<circle r="30" fill="none" stroke="#5A3050" stroke-width="2"/><circle r="18" fill="{P3}"/><path fill="#fff" d="M0 7C-9-1-5-9 0-4C5-9 9-1 0 7Z"/><circle r="2.5" fill="#42233A" cy="-10"/></g></g>')
    eqs = "".join(f'<rect class="eq" style="animation-delay:-{i*.17:.2f}s;animation-duration:{.6+i*.11:.2f}s" x="{164+i*14}" y="110" width="8" height="34" rx="3" fill="{[P3,P1,"#C58BF2"][i%3]}"/>' for i in range(6))
    inner = (vinyl + T(164, 56, "now playing", 11, INK2, "700", MONO) + T(164, 82, "lofi beats to debug to", 15, INK, "700") +
             T(164, 102, "visual-only player", 12, INK2) + eqs +
             f'<rect x="24" y="184" width="350" height="8" rx="4" fill="{P4}"/><rect class="grow" style="animation-duration:12s" x="24" y="184" width="210" height="8" rx="4" fill="{P3}"/>'
             f'<path d="M156 222l-14 9 14 9zM170 222l-14 9 14 9z" fill="{INK}"/><rect x="192" y="221" width="7" height="20" rx="2" fill="{INK}"/><rect x="204" y="221" width="7" height="20" rx="2" fill="{INK}"/>'
             f'<path d="M236 222l14 9-14 9zM250 222l14 9-14 9z" fill="{INK}"/>' + star(360, 40, 6, 0, P3) + heart(350, 232, .9, 2, P1, "bb"))
    return one(262, inner, 2)


# ------------------------------------------------------------------ footer (centered, phone-friendly)
def footer():
    back, front = girl("wave")
    b = [bgrect(480, 330, 30),
         f'<g class="wvx"><path d="M0 306q55-22 110 0t110 0t110 0t110 0t110 0t110 0" fill="none" stroke="{P4}" stroke-width="10" stroke-linecap="round"/>'
         f'<path d="M0 322q55-22 110 0t110 0t110 0t110 0t110 0t110 0" fill="none" stroke="{P2}" stroke-width="10" stroke-linecap="round"/></g>',
         '<rect x="140" y="188" width="200" height="14" rx="7" fill="#fff" fill-opacity=".85"/>',
         f'<g transform="translate(174,58) scale(6)" shape-rendering="crispEdges">{back}{front}</g>',
         f'<g class="bb"><rect x="30" y="60" width="106" height="36" rx="12" fill="#fff" stroke="{P1}" stroke-width="2.5"/><path d="M136 72l16 8-16 8z" fill="#fff" stroke="{P1}" stroke-width="2.5" stroke-linejoin="round"/>'
         f'<rect x="134" y="74" width="4" height="12" fill="#fff"/>' + T(83, 83, "bye bye!", 14, INK, "700", MONO, "middle", 72) + '</g>',
         T(242, 242, "thanks for stopping by!", 24, "#C77DB8", "700", MONO, "middle", 331), T(240, 240, "thanks for stopping by!", 24, P3, "700", MONO, "middle", 331),
         T(240, 266, "see you soon in my little digital world.", 14, INK2, "700", SANS, "middle"),
         T(240, 288, "made with pixels, curiosity and a lot of coffee.", 12.5, INK2, "normal", SANS, "middle"),
         star(40, 40, 7, 0, "#fff") + star(440, 40, 6, .6, P3) + star(420, 150, 5, 1.2, "#fff") + heart(60, 230, 1.1, 0) + heart(420, 232, 1, 3, P4) + heart(110, 240, .9, 5, P1),
         butterfly("M470,200 C420,160 380,210 340,170 S420,90 470,200", 16, "#C58BF2", 0, .9)]
    return svg(480, 330, "".join(b), GIRL_CSS + ".wvx{animation:wvx 5s linear infinite}@keyframes wvx{to{transform:translateX(-110px)}}")


README = """<div align="center">

<picture>
  <source media="(max-width: 700px)" srcset="assets/hero-mobile.svg">
  <img src="assets/hero.svg" width="100%" alt="Imene Chehata, Big Data and Data Science student. A tiny pixel girl codes at her pink desk.">
</picture>

<br><br>

<img src="assets/sections/h-about.svg" width="560" alt="about me">

<br>

<img src="assets/cards/about-intro.svg" width="400" alt="Hello, I'm Imene, a Big Data and Data Science student from Tunisia">
<img src="assets/cards/about-lang.svg" width="400" alt="Based in Tunisia. Languages: Arabic native, French fluent, English B2">
<br>
<img src="assets/cards/about-edu.svg" width="400" alt="M2 Big Data and Data Science at Horizon School of Digital Technologies. Bachelor's in Computer Systems Engineering (Embedded Systems and IoT) at ISITCOM Hammam Sousse">
<img src="assets/cards/about-exp.svg" width="400" alt="Final-year project at Nouvelair and internship at Socoste TAV, Habib Bourguiba International Airport">
<br>
<img src="assets/cards/about-interests.svg" width="400" alt="Interests: Artificial Intelligence, Big Data, Data Science, Data Analysis, Intelligent Systems, Optimization">
<img src="assets/cards/about-status.svg" width="400" alt="Currently pursuing my M2 in Big Data and Data Science">

<br><br>

<img src="assets/sections/h-stack.svg" width="560" alt="tech stack">

<br>

<img src="assets/sections/stack-languages.svg" width="250" alt="languages">
<img src="https://skillicons.dev/icons?i=py,java,c,js,php,r&amp;perline=6&amp;theme=light" height="48" alt="Python, Java, C, JavaScript, PHP, R">
<br>
<img src="assets/sections/stack-web.svg" width="250" alt="web and data">
<img src="https://skillicons.dev/icons?i=html,css,mysql&amp;perline=3&amp;theme=light" height="48" alt="HTML, CSS, MySQL">
<br>
<img src="assets/sections/stack-tools.svg" width="250" alt="tools and notebooks">
<img src="https://skillicons.dev/icons?i=git,github,jupyter&amp;perline=3&amp;theme=light" height="48" alt="Git, GitHub, Jupyter Notebook">
<img src="assets/icons/colab.svg" height="48" alt="Google Colab">

<br><br>

<img src="assets/sections/h-projects.svg" width="560" alt="projects">

<br>

<img src="assets/cards/project-flight.svg" width="400" alt="AI-Based Flight Schedule Optimization, Nouvelair final-year project">
<img src="assets/cards/project-parking.svg" width="400" alt="Smart Parking Sensor Systems, Socoste TAV internship">

<br><br>

<img src="assets/sections/h-journey.svg" width="560" alt="my coding journey">

<br>

<img src="assets/cards/journey.svg" width="400" alt="Journey: Bachelor's degree, internship at Socoste TAV, final-year project at Nouvelair, M2 in Big Data and Data Science">

<br><br>

<img src="assets/sections/h-extras.svg" width="560" alt="little extras">

<br>

<img src="assets/cards/terminal.svg" width="400" alt="Animated terminal: whoami, cat interests, python dream.py">
<img src="assets/cards/music.svg" width="400" alt="Visual-only music player: lofi beats to debug to">

<br><br>

<img src="assets/sections/h-stats.svg" width="560" alt="github in pink">

<br>

<img src="assets/generated/stats.svg" width="400" alt="GitHub stats: contributions, streaks and repositories">
<img src="assets/generated/languages.svg" width="400" alt="Most used languages">
<br>
<img src="assets/generated/graph.svg" width="800" alt="Contribution garden: my contributions over the past year">
<br>
<img src="assets/generated/github-snake.svg" width="800" alt="A pink snake eating my contribution graph">

<br><br>

<img src="assets/footer.svg" width="480" alt="A tiny pixel girl waves goodbye: thanks for stopping by">

</div>

<!--
  Optional extra: an interactive version of the heroine (she follows the mouse) lives in /docs.
  Enable it in Settings > Pages > Deploy from branch > main > /docs, then add a link
  to https://<your-username>.github.io/<your-username>/ above the footer if you want visitors to find it.
-->
"""

WORKFLOW = """name: Update profile (stats + snake)

on:
  schedule:
    - cron: "17 */12 * * *"
  workflow_dispatch:
  push:
    branches: [main]
    paths-ignore:
      - "assets/generated/**"

permissions:
  contents: write

jobs:
  update:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4

      - name: Draw the snake from the contribution graph
        uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/github-snake.svg?color_snake=%23FF69B4&color_dots=%23FBE3EE,%23F8BBD0,%23EF93C4,%23FF69B4,%23C2185B

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Build the pink stats cards (real data from the GitHub API)
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: python tools/generate_stats.py

      - name: Commit the refreshed SVGs
        run: |
          mkdir -p assets/generated
          cp dist/github-snake.svg assets/generated/github-snake.svg
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add assets/generated
          git diff --cached --quiet || (git commit -m "chore: refresh pink stats and snake" && git push)
"""


def main():
    W("assets/hero.svg", hero())
    W("assets/hero-mobile.svg", hero_mobile())
    scn = svg(470, 500, scene(True), GIRL_CSS, vb="500 30 470 500").replace("<svg ", '<svg id="world" ', 1).replace("</svg>", '<g id="fx"></g></svg>')
    W("assets/character/desk-scene.svg", svg(470, 500, scene(), GIRL_CSS, vb="500 30 470 500"))
    W("assets/character/wave.svg", footer())
    W("assets/footer.svg", footer())
    nm = svg(440, 190, word("IMENE", 0, 0, 10) + word("CHEHATA", 0, 95, 10, .5), vb="-4 -10 450 190")
    W("docs/index.html", art.PAGE.replace("__NAME__", nm).replace("__SCENE__", scn))
    for n, t in [("about", "about me"), ("stack", "tech stack"), ("projects", "projects"), ("journey", "my coding journey"),
                 ("extras", "little extras"), ("stats", "github in pink")]:
        W(f"assets/sections/h-{n}.svg", heading(t))
    for n, f in [("about-intro", about_intro), ("about-lang", about_lang), ("about-edu", about_edu), ("about-exp", about_exp),
                 ("about-interests", about_interests), ("about-status", about_status), ("journey", journey),
                 ("terminal", terminal), ("music", music)]:
        W(f"assets/cards/{n}.svg", f())
    W("assets/cards/project-flight.svg", project(1))
    W("assets/cards/project-parking.svg", project(2))
    W("assets/sections/stack-languages.svg", stackpill("languages"))
    W("assets/sections/stack-web.svg", stackpill("web & data"))
    W("assets/sections/stack-tools.svg", stackpill("tools & notebooks"))
    W("assets/icons/colab.svg", art.COLAB)
    for n, s in gs.waiting_svgs().items():  # shown only until the first workflow run replaces them with real data
        W(f"assets/generated/{n}", s)
    W("README.md", README)
    W(".github/workflows/update-profile.yml", WORKFLOW)
    print("built")


if __name__ == "__main__":
    main()
