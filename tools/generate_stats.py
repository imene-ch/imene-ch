#!/usr/bin/env python3
"""Builds the pink GitHub stats cards from REAL data (GitHub GraphQL API).
Used by .github/workflows/update-profile.yml (needs GITHUB_TOKEN + GITHUB_REPOSITORY_OWNER).
No third-party service, no username to type: it reads the owner of the repository.
Local preview with fake numbers (never shipped):  python tools/generate_stats.py --demo OUTDIR
"""
import datetime
import json
import os
import random
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *  # noqa: E402,F403

OUT = os.path.join(ROOT, "assets", "generated")
LV = ["#FBE3EE", P2, P1, P3, "#C2185B"]
LANG_COL = [P3, P1, "#C58BF2", P2, "#B58BE8", "#F7A8D2"]
CARD_W, STAT_H, GRAPH_W, GRAPH_H = 398, 230, 800, 196

QUERY = """query($login:String!){user(login:$login){login
repositories(ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,first:100){totalCount nodes{stargazerCount
languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": "bearer " + token, "Content-Type": "application/json", "User-Agent": "pink-profile"})
    with urllib.request.urlopen(req, timeout=30) as r:
        j = json.load(r)
    if "errors" in j or not j.get("data", {}).get("user"):
        raise SystemExit("GitHub API error: " + json.dumps(j)[:400])
    u = j["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    langs, stars = {}, 0
    for rp in u["repositories"]["nodes"]:
        stars += rp["stargazerCount"]
        for e in rp["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return dict(login=u["login"], repos=u["repositories"]["totalCount"], stars=stars,
                total=cal["totalContributions"], days=days, langs=langs)


def streaks(days):
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    cur = 0
    seq = list(days)
    if seq and seq[-1][0] >= today and seq[-1][1] == 0:
        seq = seq[:-1]  # today is not over yet: the streak is still alive
    for _, c in reversed(seq):
        if c > 0:
            cur += 1
        else:
            break
    best = run = 0
    for _, c in days:
        run = run + 1 if c > 0 else 0
        best = max(best, run)
    return cur, best


def one(w, h, inner, d=0):
    return svg(w + 12, h + 30, card(6, 8, w, h, inner, d))


def render_stats(d):
    cur, best = streaks(d["days"])
    inner = T(24, 42, "my github, in pink", 16, P3, "700", MONO) + T(374, 42, "@" + d["login"], 12, INK2, "700", MONO, "end")
    tiles = [(f"{d['total']}", "contributions, past year"), (f"{cur}", "current streak (days)"),
             (f"{best}", "longest streak, past year"), (f"{d['repos']}", "public repositories")]
    for i, (num, lab) in enumerate(tiles):
        x, y = 24 + (i % 2) * 184, 64 + (i // 2) * 80
        inner += (f'<rect x="{x}" y="{y}" width="166" height="68" rx="14" fill="{P5}" stroke="{P4}" stroke-width="2"/>'
                  + T(x + 14, y + 33, num, 26, P3, "700", MONO) + T(x + 14, y + 55, lab, 11.5, INK2, "700", SANS))
    inner += star(364, 28, 5, 0, P1) + heart(352, 212, .8, 0, P1, "bb")
    return one(CARD_W, STAT_H, inner, 0)


def render_langs(d):
    inner = T(24, 42, "most used languages", 16, P3, "700", MONO)
    tot = sum(d["langs"].values())
    items = sorted(d["langs"].items(), key=lambda kv: -kv[1])[:6]
    if not tot:
        inner += T(24, 90, "no language data yet", 13, INK2, "normal", SANS)
    for i, (name, size) in enumerate(items):
        y = 76 + i * 25
        pct = size / tot * 100
        wd = max(6, 176 * pct / 100 / (items[0][1] / tot))
        c = LANG_COL[i % len(LANG_COL)]
        inner += (T(24, y + 4, name[:18], 12, INK, "700", MONO) + f'<rect x="150" y="{y-6}" width="176" height="11" rx="5.5" fill="{P4}" opacity=".6"/>'
                  f'<rect class="grow" style="animation-delay:{i*.25}s" x="150" y="{y-6}" width="{wd:.0f}" height="11" rx="5.5" fill="{c}"/>'
                  + T(374, y + 4, f"{pct:.1f}%", 12, INK2, "700", MONO, "end"))
    inner += star(364, 28, 5, .6, "#C58BF2")
    return one(CARD_W, STAT_H, inner, 1)


def render_graph(d):
    days = d["days"]
    mx = max([c for _, c in days] + [1])
    css = ".px{transform-box:fill-box;transform-origin:center;animation:fi .6s ease-out both}@keyframes fi{from{opacity:0;transform:scale(.3)}}"
    inner = T(24, 38, "contribution garden", 16, P3, "700", MONO) + T(776, 38, f"{d['total']} public contributions in the past year", 12, INK2, "700", SANS, "end")
    first = datetime.date.fromisoformat(days[0][0])
    off = (first.weekday() + 1) % 7
    for k, (ds, c) in enumerate(days):
        col, row = (k + off) // 7, (k + off) % 7
        lv = 0 if c == 0 else (1 if c / mx <= .25 else 2 if c / mx <= .5 else 3 if c / mx <= .75 else 4)
        inner += (f'<rect class="px" style="animation-delay:{col*.03:.2f}s" x="{29+col*14}" y="{60+row*14}" width="11" height="11" rx="2.5" fill="{LV[lv]}"/>')
    inner += T(600, 182, "less", 11, INK2, "700", MONO, "end")
    for i, c in enumerate(LV):
        inner += f'<rect x="{608+i*16}" y="172" width="11" height="11" rx="2.5" fill="{c}"/>'
    inner += T(700, 182, "more", 11, INK2, "700", MONO) + heart(30, 178, .8, 0, P1, "bb")
    return svg(GRAPH_W + 12, GRAPH_H + 30, card(6, 8, GRAPH_W, GRAPH_H, inner, 2), css)


def waiting(w, h, title):
    inner = (T(w / 2, h / 2 - 4, title, 16, P3, "700", MONO, "middle") +
             T(w / 2, h / 2 + 20, "filled in automatically by the profile workflow", 12.5, INK2, "normal", SANS, "middle") +
             star(w / 2 - 150, h / 2 - 12, 6, 0, P1) + star(w / 2 + 150, h / 2 + 10, 6, .8, "#C58BF2"))
    return svg(w + 12, h + 30, card(6, 8, w, h, inner, 0))


def waiting_svgs():
    return {"stats.svg": waiting(CARD_W, STAT_H, "your stats are on their way"),
            "languages.svg": waiting(CARD_W, STAT_H, "your languages are on their way"),
            "graph.svg": waiting(GRAPH_W, GRAPH_H, "your contribution garden is growing"),
            "github-snake.svg": waiting(GRAPH_W, 150, "the snake is waking up")}


def write_all(d, out):
    os.makedirs(out, exist_ok=True)
    for name, fn in [("stats.svg", render_stats), ("languages.svg", render_langs), ("graph.svg", render_graph)]:
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(fn(d))


def demo():
    rnd = random.Random(7)
    base = datetime.date(2026, 12, 15) - datetime.timedelta(days=370)
    days = [((base + datetime.timedelta(days=i)).isoformat(), rnd.choice([0, 0, 0, 1, 2, 3, 5, 8])) for i in range(371)]
    return dict(login="demo", repos=7, stars=0, total=sum(c for _, c in days), days=days,
                langs={"Python": 50000, "Jupyter Notebook": 30000, "Java": 14000, "JavaScript": 9000, "PHP": 5000, "HTML": 3000})


if __name__ == "__main__":
    if "--demo" in sys.argv:
        write_all(demo(), sys.argv[sys.argv.index("--demo") + 1])
    else:
        login = os.environ.get("GITHUB_REPOSITORY_OWNER") or (sys.argv[1] if len(sys.argv) > 1 else "")
        token = os.environ.get("GITHUB_TOKEN", "")
        if not login or not token:
            raise SystemExit("Set GITHUB_REPOSITORY_OWNER and GITHUB_TOKEN (the workflow does it for you).")
        write_all(fetch(login, token), OUT)
    print("stats ok")
