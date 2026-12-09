#!/usr/bin/env python3
"""Builds the SVG cards used by the profile README.

    python3 scripts/build.py static   # banner, tech stack and project cards
    python3 scripts/build.py stats    # GitHub stats cards (needs GITHUB_TOKEN)

Every card is written twice, as *-dark.svg and *-light.svg, and the README
picks one with <picture> so it follows the visitor's GitHub theme.
Edit the data blocks below, then run the matching command.
Standard library only.
"""
import datetime as dt
import json
import os
import re
import sys
import textwrap
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"
LOGIN = "Nabeel788"

# ---------------------------------------------------------------- profile data

STACK = {
    "stack-core": [
        ("Backend", ["Laravel", "PHP", "Python", "FastAPI"]),
        ("Frontend", ["React", "NextJS", "VueJS"]),
        ("Database", ["MySQL", "PostgreSQL"]),
    ],
    "stack-ai-cloud": [
        ("AI", ["OpenAI"], "LLM integrations · AI features"),
        ("Cloud & DevOps", ["AWS", "Docker"]),
        ("Tools & Payments", ["Git", "Stripe"]),
    ],
}

# Client work listed on https://nabeel788.vercel.app (no public repos).
PROJECTS = [
    ("freecvtool", "FreeCVTool", "AI resume builder",
     "Resume builder using the Nubela API for LinkedIn data and Google Document AI for parsing.",
     ["Laravel", "Vue.js", "Document AI"]),
    ("nowpatient", "NowPatient", "Telehealth platform",
     "Telehealth platform work: Azure sign-in, Slack webhooks and optimised SQL procedures.",
     ["Laravel", "Livewire", "Filament"]),
    ("climbseo", "ClimbSEO", "SEO analysis",
     "Full-stack SEO analysis tool with SpyFu data, keyword tables and Venn-diagram comparisons.",
     ["Laravel", "SpyFu API", "AI"]),
    ("landperc", "LandPerc", "Septic permit management",
     "Permit management with Monday.com sync, client dashboards, forms and admin tools.",
     ["PHP", "Concrete CMS", "Monday.com API"]),
]

# ---------------------------------------------------------------- theme

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
THEMES = {
    "dark": dict(bg="#0d1117", card="#151b23", border="#30363d", text="#e6edf3",
                 muted="#9198a1", faint="#262c36", accent="#8c9eff", chip="#1f2632",
                 icon="Dark"),
    "light": dict(bg="#ffffff", card="#ffffff", border="#d1d9e0", text="#1f2328",
                  muted="#59636e", faint="#eef1f4", accent="#4c5fd5", chip="#f2f4f7",
                  icon="Light"),
}
CARD_W = 410  # two cards fit side by side on desktop and stack on phones


def write(name, theme, body, w, h, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)}">'
           f'<title>{escape(title)}</title>{body}</svg>\n')
    out = ASSETS / f"{name}-{theme}.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg)


def card(t, w, h):
    return (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" '
            f'fill="{t["card"]}" stroke="{t["border"]}"/>')


def txt(x, y, s, t, size=14, color="text", weight=400, family=FONT, anchor="start", extra=""):
    fill = t.get(color, color)
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(str(s))}</text>')


def heading(t, label, x=24, y=34):
    return txt(x, y, label.upper(), t, 11, "muted", 600, extra=' letter-spacing="1.4"')


def icon(name, t, x, y, size):
    path = ICONS / f"{name}-{t['icon']}.svg"
    if not path.exists():
        path = ICONS / f"{name}.svg"
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", path.read_text().strip())
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 256 256">{inner}</svg>'


def chip(t, x, y, label, size=11):
    w = int(len(label) * size * 0.6) + 18
    return (f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="{t["chip"]}" '
            f'stroke="{t["border"]}"/>' + txt(x + w / 2, y + 15, label, t, size, "muted", 500, anchor="middle")), w

# ---------------------------------------------------------------- static cards


def build_banner():
    w, h = 1200, 330
    for name, t in THEMES.items():
        dots = (f'<pattern id="d" width="22" height="22" patternUnits="userSpaceOnUse">'
                f'<circle cx="1.5" cy="1.5" r="1.5" fill="{t["faint"]}"/></pattern>')
        glow = (f'<radialGradient id="g" cx="0.86" cy="0.2" r="0.55">'
                f'<stop offset="0" stop-color="{t["accent"]}" stop-opacity="0.16"/>'
                f'<stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>'
                f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0.35" stop-color="{t["card"]}"/>'
                f'<stop offset="1" stop-color="{t["card"]}" stop-opacity="0"/></linearGradient>')
        b = [f'<defs>{dots}{glow}<clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath></defs>',
             f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{t["card"]}"/>',
             f'<rect width="{w}" height="{h}" fill="url(#d)"/><rect width="{w}" height="{h}" fill="url(#fade)"/>',
             f'<rect width="{w}" height="{h}" fill="url(#g)"/></g>',
             f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" stroke="{t["border"]}"/>',
             f'<rect x="64" y="74" width="28" height="3" rx="1.5" fill="{t["accent"]}"/>',
             txt(104, 80, "LAHORE, PAKISTAN  ·  3.5+ YEARS BUILDING FOR THE WEB", t, 14, "muted", 600,
                 extra=' letter-spacing="1.6"'),
             txt(62, 156, "Nabeel Ahmad", t, 72, "text", 700, extra=' letter-spacing="-1.5"'),
             txt(64, 204, "Full Stack Engineer", t, 30, "text", 500)
             + f'<text x="349" y="204" font-family="{FONT}" font-size="30" font-weight="400" fill="{t["muted"]}">|</text>'
             + txt(372, 204, "AI Enthusiast", t, 30, "accent", 500),
             txt(64, 254, "Scalable web applications and practical AI-powered products,", t, 19, "muted"),
             txt(64, 280, "built with Laravel, Python, React and the OpenAI API.", t, 19, "muted")]
        # terminal-style card on the right
        cx, cy, cw, ch = 846, 70, 290, 190
        b.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="{t["bg"]}" '
                 f'stroke="{t["border"]}"/>')
        for i, col in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
            b.append(f'<circle cx="{cx+22+i*16}" cy="{cy+22}" r="5" fill="{col}" opacity="0.85"/>')
        b.append(txt(cx + cw - 18, cy + 27, "profile.json", t, 12, "muted", 400, MONO, "end"))
        b.append(f'<line x1="{cx}" x2="{cx+cw}" y1="{cy+42}" y2="{cy+42}" stroke="{t["border"]}"/>')
        rows = [("role", '"full-stack"'), ("backend", '"laravel, fastapi"'),
                ("frontend", '"react, next, vue"'), ("ai", '"openai, llms"'), ("cloud", '"aws, docker"')]
        for i, (k, v) in enumerate(rows):
            y = cy + 72 + i * 25
            b.append(f'<text x="{cx+22}" y="{y}" font-family="{MONO}" font-size="14">'
                     f'<tspan fill="{t["accent"]}">{k}</tspan><tspan fill="{t["muted"]}">: </tspan>'
                     f'<tspan fill="{t["text"]}">{escape(v)}</tspan></text>')
        write("banner", name, "".join(b), w, h, "Nabeel Ahmad — Full Stack Engineer | AI Enthusiast")


def build_banner_mobile():
    w, h = 640, 380
    for name, t in THEMES.items():
        glow = (f'<radialGradient id="g" cx="0.9" cy="0.05" r="0.7">'
                f'<stop offset="0" stop-color="{t["accent"]}" stop-opacity="0.18"/>'
                f'<stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>')
        b = [f'<defs>{glow}</defs>',
             f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="{t["card"]}" stroke="{t["border"]}"/>',
             f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#g)"/>',
             f'<rect x="40" y="58" width="24" height="3" rx="1.5" fill="{t["accent"]}"/>',
             txt(76, 64, "LAHORE, PAKISTAN · 3.5+ YEARS", t, 17, "muted", 600, extra=' letter-spacing="1.4"'),
             txt(38, 140, "Nabeel Ahmad", t, 66, "text", 700, extra=' letter-spacing="-1.2"'),
             txt(40, 192, "Full Stack Engineer", t, 32, "text", 500),
             txt(40, 236, "AI Enthusiast", t, 32, "accent", 500),
             txt(40, 296, "Scalable web apps and practical AI", t, 23, "muted"),
             txt(40, 328, "products with Laravel, Python, React", t, 23, "muted"),
             txt(40, 356, "and the OpenAI API.", t, 23, "muted")]
        write("banner-mobile", name, "".join(b), w, h, "Nabeel Ahmad — Full Stack Engineer | AI Enthusiast")


def build_stack():
    size, gap, row_h = 40, 10, 68
    for key, rows in STACK.items():
        h = 52 + row_h * len(rows) + 8
        for name, t in THEMES.items():
            b = [card(t, CARD_W, h)]
            for i, row in enumerate(rows):
                label, icons, note = (row + (None,))[:3]
                y = 52 + i * row_h
                if i:
                    b.append(f'<line x1="24" x2="{CARD_W-24}" y1="{y-6}" y2="{y-6}" stroke="{t["faint"]}"/>')
                b.append(txt(24, y + 26, label, t, 13, "muted", 600))
                for j, ic in enumerate(icons):
                    b.append(icon(ic, t, 166 + j * (size + gap), y + 2, size))
                if note:
                    nx = 166 + len(icons) * (size + gap) + 4
                    b.append(txt(nx, y + 26, note, t, 12.5, "muted"))
            title = "; ".join(f"{r[0]}: {', '.join(r[1])}" for r in rows)
            b.insert(1, heading(t, "Core stack" if key == "stack-core" else "AI, cloud & tools"))
            write(key, name, "".join(b), CARD_W, h, title)


def build_projects():
    w, h = CARD_W, 178
    for slug, title, kind, desc, stack in PROJECTS:
        for name, t in THEMES.items():
            b = [card(t, w, h),
                 f'<rect x="24" y="24" width="8" height="8" rx="2" fill="{t["accent"]}"/>',
                 txt(40, 32, kind.upper(), t, 11, "muted", 600, extra=' letter-spacing="1.2"'),
                 txt(24, 62, title, t, 20, "text", 700)]
            for i, line in enumerate(textwrap.wrap(desc, 52)[:3]):
                b.append(txt(24, 90 + i * 20, line, t, 13.5, "muted"))
            x = 24
            for s in stack:
                c, cw = chip(t, x, h - 42, s)
                b.append(c)
                x += cw + 8
            write(f"projects/{slug}", name, "".join(b), w, h, f"{title} — {kind}. {desc}")

# ---------------------------------------------------------------- stats


def gql(query, variables, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]


def fetch(token, include_private):
    years = gql("""query($l:String!){user(login:$l){createdAt
      contributionsCollection{contributionYears}}}""", {"l": LOGIN}, token)["user"]
    days = {}
    for year in years["contributionsCollection"]["contributionYears"]:
        start = f"{year}-01-01T00:00:00Z"
        end = f"{year}-12-31T23:59:59Z"
        cal = gql("""query($l:String!,$f:DateTime!,$t:DateTime!){user(login:$l){
          contributionsCollection(from:$f,to:$t){contributionCalendar{
          weeks{contributionDays{date contributionCount}}}}}}""",
                  {"l": LOGIN, "f": start, "t": end}, token)
        for wk in cal["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in wk["contributionDays"]:
                days[d["date"]] = d["contributionCount"]
    privacy = "" if include_private else ", privacy:PUBLIC"
    repos = gql("""query($l:String!){user(login:$l){repositories(first:100, ownerAffiliations:OWNER,
      isFork:false%s){totalCount nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){
      edges{size node{name color}}}}}}}""" % privacy, {"l": LOGIN}, token)["user"]["repositories"]
    langs = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            langs.setdefault(n, [0, e["node"]["color"] or "#8b949e"])[0] += e["size"]
    return days, langs, repos["totalCount"]


def streaks(days, today):
    dates = sorted(days)
    longest = run = 0
    for d in dates:
        run = run + 1 if days[d] else 0
        longest = max(longest, run)
    cur = 0
    d = today if days.get(today.isoformat()) else today - dt.timedelta(days=1)
    while days.get(d.isoformat()):
        cur += 1
        d -= dt.timedelta(days=1)
    return cur, longest


def build_stats(days, langs, repo_count, include_private):
    today = dt.date.today()
    total = sum(days.values())
    year_ago = (today - dt.timedelta(days=365)).isoformat()
    last_year = sum(v for k, v in days.items() if k > year_ago)
    cur, longest = streaks(days, today)
    active = sum(1 for k, v in days.items() if k > year_ago and v)

    # --- overview card
    h = 178
    cells = [("Total contributions", f"{total:,}"), ("Last 12 months", f"{last_year:,}"),
             ("Active days (12 mo)", f"{active}"), ("Repositories", f"{repo_count}")]
    for name, t in THEMES.items():
        b = [card(t, CARD_W, h), heading(t, "Contributions")]
        for i, (label, val) in enumerate(cells):
            col, row = i % 2, i // 2
            x, y = 24 + col * 186, 82 + row * 60
            b.append(txt(x, y, val, t, 26, "accent" if i == 0 else "text", 700))
            b.append(txt(x, y + 20, label, t, 12, "muted"))
        write("stats/overview", name, "".join(b), CARD_W, h, "; ".join(f"{l}: {v}" for l, v in cells))

    # --- streak card: numbers + last 16 weeks heatmap
    start = today - dt.timedelta(days=today.weekday() + 1 + 7 * 15)  # a Sunday, 16 weeks back
    grid = [(start + dt.timedelta(days=i)) for i in range(7 * 16)]
    vals = [days.get(d.isoformat(), 0) for d in grid if d <= today]
    hi = max(vals) if vals and max(vals) else 1
    for name, t in THEMES.items():
        b = [card(t, CARD_W, h), heading(t, "Streak"),
             txt(24, 82, f"{cur}", t, 26, "accent", 700), txt(24, 102, "Current streak (days)", t, 12, "muted"),
             txt(24, 142, f"{longest}", t, 26, "text", 700), txt(24, 162, "Longest streak (days)", t, 12, "muted")]
        cell, gap = 11, 3
        gx = CARD_W - 24 - 16 * (cell + gap) + gap
        for i, d in enumerate(grid):
            if d > today:
                continue
            v = days.get(d.isoformat(), 0)
            x, y = gx + (i // 7) * (cell + gap), 56 + (i % 7) * (cell + gap)
            if v:
                fill, op = t["accent"], 0.3 + 0.7 * v / hi
            else:
                fill, op = t["faint"], 1
            b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}" '
                     f'opacity="{op:.2f}"><title>{d:%b %d}: {v}</title></rect>')
        b.append(txt(CARD_W - 24, 162, "last 16 weeks", t, 11, "muted", anchor="end"))
        write("stats/streak", name, "".join(b), CARD_W, h,
              f"Current streak: {cur} days; longest streak: {longest} days")

    # --- languages card
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    tot = sum(v[0] for _, v in top) or 1
    for name, t in THEMES.items():
        b = [card(t, CARD_W, h),
             heading(t, "Top languages" + ("" if include_private else " · public repos")),
             f'<clipPath id="bar"><rect x="24" y="52" width="{CARD_W-48}" height="8" rx="4"/></clipPath>',
             '<g clip-path="url(#bar)">']
        x = 24.0
        for lang, (size, color) in top:
            bw = (CARD_W - 48) * size / tot
            b.append(f'<rect x="{x:.1f}" y="52" width="{bw + 0.5:.1f}" height="8" fill="{color}"/>')
            x += bw
        b.append("</g>")
        for i, (lang, (size, color)) in enumerate(top):
            col, row = i % 2, i // 2
            lx, ly = 24 + col * 186, 92 + row * 28
            b.append(f'<circle cx="{lx+5}" cy="{ly-4}" r="5" fill="{color}"/>')
            b.append(txt(lx + 18, ly, lang, t, 13, "text", 500))
            b.append(txt(lx + 172, ly, f"{size / tot * 100:.1f}%", t, 12, "muted", 400, anchor="end"))
        write("stats/languages", name, "".join(b), CARD_W, h,
              "Top languages: " + ", ".join(f"{l} {s / tot * 100:.1f}%" for l, (s, _) in top))

    # --- activity card: monthly totals, last 12 months
    months = []
    y, m = today.year, today.month
    for _ in range(12):
        months.append((y, m))
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    months.reverse()
    totals = [sum(v for k, v in days.items() if k.startswith(f"{yy}-{mm:02d}")) for yy, mm in months]
    peak = max(totals) or 1
    for name, t in THEMES.items():
        b = [card(t, CARD_W, h), heading(t, "Activity · last 12 months"),
             txt(CARD_W - 24, 34, f"{last_year:,} contributions", t, 11.5, "muted", 400, anchor="end")]
        bw, gap, base, top_h = 24, 6, 146, 90
        for i, ((yy, mm), v) in enumerate(zip(months, totals)):
            x = 24 + i * (bw + gap)
            bh = max(3, top_h * v / peak)
            b.append(f'<rect x="{x}" y="{base-bh:.1f}" width="{bw}" height="{bh:.1f}" rx="4" '
                     f'fill="{t["accent"]}" opacity="{0.35 + 0.65 * v / peak:.2f}"><title>{v}</title></rect>')
            b.append(txt(x + bw / 2, base + 18, dt.date(yy, mm, 1).strftime("%b")[0], t, 10.5, "muted",
                         anchor="middle"))
        write("stats/activity", name, "".join(b), CARD_W, h,
              "Monthly contributions: " + ", ".join(f"{dt.date(yy, mm, 1):%b %Y} {v}"
                                                     for (yy, mm), v in zip(months, totals)))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "static"
    if mode == "static":
        build_banner(); build_banner_mobile(); build_stack(); build_projects()
    elif mode == "stats":
        private_token = os.environ.get("PROFILE_TOKEN")
        token = private_token or os.environ["GITHUB_TOKEN"]
        days, langs, count = fetch(token, bool(private_token))
        build_stats(days, langs, count, bool(private_token))
    elif mode == "placeholder":  # shown only until the first workflow run
        for slug, label in [("overview", "Contributions"), ("streak", "Streak"),
                            ("activity", "Activity · last 12 months"), ("languages", "Top languages")]:
            for name, t in THEMES.items():
                write(f"stats/{slug}", name, card(t, CARD_W, 178) + heading(t, label)
                      + txt(24, 100, "Updating…", t, 15, "muted"), CARD_W, 178, f"{label}: updating")
    elif mode == "demo":  # sample data, for checking the layout offline
        import random
        random.seed(1)
        today = dt.date.today()
        days = {(today - dt.timedelta(days=i)).isoformat(): random.choice([0, 0, 1, 2, 4, 7])
                for i in range(700)}
        build_stats(days, {"PHP": [500, "#4F5D95"], "Blade": [300, "#f7523f"], "JavaScript": [250, "#f1e05a"],
                           "Vue": [150, "#41b883"], "CSS": [120, "#663399"], "HTML": [90, "#e34c26"]}, 14, False)
    print("done:", mode)


if __name__ == "__main__":
    main()
