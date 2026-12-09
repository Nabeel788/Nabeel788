#!/usr/bin/env python3
"""Builds the SVG cards used by the profile README.

    python3 scripts/build.py

Every card is written twice, as *-dark.svg and *-light.svg, and the README
picks one with <picture> so it follows the visitor's GitHub theme.
Edit the data blocks below, then run the matching command.
Standard library only.
"""
import re
import textwrap
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = ASSETS / "icons"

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

# Client work (private code). Sources: https://nabeel788.vercel.app and Nabeel.
PROJECTS = [
    ("clinicfill", "ClinicFill", "UK clinic cover marketplace",
     "Marketplace matching UK clinics with compliance-verified practitioners for shift cover.",
     ["Compliance onboarding", "Staff bank", "Bookings"]),
    ("freecvtool", "FreeCVTool", "AI resume builder",
     "Resume builder using the Nubela API for LinkedIn data and Google Document AI for parsing.",
     ["Laravel", "Vue.js", "Document AI"]),
    ("nowpatient", "NowPatient", "Telehealth platform",
     "Telehealth platform work: Azure sign-in, Slack webhooks and optimised SQL procedures.",
     ["Laravel", "Livewire", "Filament"]),
    ("holidayhunters", "Holiday Hunters", "Travel booking",
     "Travel booking site: hotel data from the iVector API, PPS payments, booking and account flows.",
     ["iVector API", "PPS payments"]),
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
             txt(104, 80, "3.5+ YEARS BUILDING FOR THE WEB", t, 14, "muted", 600,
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
             txt(76, 64, "3.5+ YEARS BUILDING FOR THE WEB", t, 17, "muted", 600, extra=' letter-spacing="1.4"'),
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

def main():
    build_banner()
    build_banner_mobile()
    build_stack()
    build_projects()
    print("done")


if __name__ == "__main__":
    main()
