#!/usr/bin/env python3
"""
GitHub profile README generator (neon / dark theme).

1. profile.json me apni details bharo
2. `python generate.py` chalao
3. README.md + assets/ folder ban jayega -> apne <username>/<username> repo me push kar do
"""
import json
import pathlib
import urllib.parse as up
from html import escape

ROOT = pathlib.Path(__file__).parent
cfg = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))

CYAN, PURPLE, GREEN, ORANGE, PINK = "00f0ff", "b026ff", "3ecf8e", "ffaa00", "ff4785"
CYCLE = [CYAN, PURPLE, GREEN, ORANGE, PINK]
USER = cfg["github_username"]

# brand colours for common techs (logo slug, colour)
KNOWN = {
    "c": ("c", "00599C"), "c++": ("cplusplus", "00599C"), "javascript": ("javascript", "F7DF1E"),
    "typescript": ("typescript", "3178C6"), "python": ("python", "00f0ff"), "java": ("openjdk", "ED8B00"),
    "react": ("react", "61DAFB"), "vite": ("vite", "646CFF"), "html5": ("html5", "E34F26"),
    "css3": ("css3", "1572B6"), "express": ("express", "white"), "django": ("django", "092E20"),
    "flask": ("flask", "white"), "fastapi": ("fastapi", "009688"), "graphql": ("graphql", "E10098"),
    "mysql": ("mysql", "4479A1"), "postgresql": ("postgresql", "4169E1"), "mongodb": ("mongodb", "47A248"),
    "sqlite": ("sqlite", "003B57"), "redis": ("redis", "DC382D"), "supabase": ("supabase", "3ECF8E"),
    "prisma": ("prisma", "white"), "firebase": ("firebase", "FFCA28"), "tensorflow": ("tensorflow", "FF6F00"),
    "pytorch": ("pytorch", "EE4C2C"), "docker": ("docker", "2496ED"), "git": ("git", "F05032"),
    "streamlit": ("streamlit", "FF4B4B"), "netlify": ("netlify", "00C7B7"), "kotlin": ("kotlin", "7F52FF"),
    "go": ("go", "00ADD8"), "rust": ("rust", "white"), "php": ("php", "777BB4"), "linux": ("linux", "white"),
}


def q(s):
    return up.quote(s, safe="")


def shield_label(s):
    return q(s.replace("-", "--").replace("_", "__").replace(" ", "_"))


def badge(label, logo="", logo_color="white", color="161b22", style="flat-square", label_color="0d1117"):
    url = f"https://img.shields.io/badge/{shield_label(label)}-{label_color}?style={style}"
    if logo:
        url += f"&logo={logo}&logoColor={logo_color}"
    url += f"&color={color}"
    return f'<img src="{url}" alt="{escape(label)}"/>'


def tech_badge(item):
    """'React' | 'Next.js:nextdotjs:white' | 'RAG::' (no logo)"""
    parts = item.split(":")
    name = parts[0]
    if len(parts) >= 2:
        slug = parts[1]
        col = parts[2] if len(parts) > 2 and parts[2] else "white"
    else:
        slug, col = KNOWN.get(name.lower(), (name.lower().replace(" ", "").replace(".", ""), "white"))
    return badge(name, slug, col)


def social_url(kind, v):
    return f"mailto:{v}" if kind == "email" else v


SOCIAL_STYLE = {
    "github": ("github", CYAN), "linkedin": ("linkedin", PURPLE), "leetcode": ("leetcode", PINK),
    "x": ("x", CYAN), "instagram": ("instagram", PURPLE), "email": ("gmail", PINK),
}


def social_badges(style="for-the-badge"):
    out = [f'<a href="https://github.com/{USER}">'
           + badge("GitHub", "github", CYAN, style=style) + "</a>"]
    for kind, val in cfg["socials"].items():
        if not val or "YOUR_" in val:
            continue
        logo, col = SOCIAL_STYLE.get(kind, (kind, CYAN))
        out.append(f'<a href="{escape(social_url(kind, val))}">'
                   + badge(kind.capitalize() if kind != "x" else "X", logo, col, style=style) + "</a>")
    return " ".join(out)


# ------------------------------------------------------------------ SVG assets
def svg_defs():
    return ('<defs><filter id="g" x="-20%" y="-50%" width="140%" height="200%">'
            '<feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/>'
            '<feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')


FONT = "font-family=\"'Segoe UI','Inter',Arial,sans-serif\""


def banner_svg():
    name = escape(cfg["name"])
    title = escape(cfg["title"])
    tag = escape(cfg.get("tagline", ""))
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="320" stroke="#12182b" stroke-width="1"/>'
                   for x in range(0, 1201, 40))
    grid += "".join(f'<line x1="0" y1="{y}" x2="1200" y2="{y}" stroke="#12182b" stroke-width="1"/>'
                    for y in range(0, 321, 40))
    return f'''<svg width="1200" height="320" viewBox="0 0 1200 320" xmlns="http://www.w3.org/2000/svg">
{svg_defs()}
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#05070f"/><stop offset="1" stop-color="#0d1020"/></linearGradient>
<linearGradient id="tx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#{CYAN}"/><stop offset="1" stop-color="#{PURPLE}"/></linearGradient>
<radialGradient id="o1"><stop offset="0" stop-color="#{PURPLE}" stop-opacity=".35"/><stop offset="1" stop-color="#{PURPLE}" stop-opacity="0"/></radialGradient>
<radialGradient id="o2"><stop offset="0" stop-color="#{CYAN}" stop-opacity=".30"/><stop offset="1" stop-color="#{CYAN}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1200" height="320" rx="16" fill="url(#bg)"/>
{grid}
<circle cx="1050" cy="60" r="220" fill="url(#o1)"/>
<circle cx="140" cy="290" r="200" fill="url(#o2)"/>
<rect x="1.5" y="1.5" width="1197" height="317" rx="15" fill="none" stroke="#1f2742" stroke-width="2"/>
<text x="600" y="75" text-anchor="middle" {FONT} font-size="15" letter-spacing="6" fill="#{CYAN}" filter="url(#g)">&lt; HELLO WORLD /&gt;</text>
<text x="600" y="165" text-anchor="middle" {FONT} font-size="68" font-weight="800" fill="url(#tx)" filter="url(#g)">{name}</text>
<text x="600" y="215" text-anchor="middle" {FONT} font-size="24" fill="#c9d1d9">{title}</text>
<text x="600" y="255" text-anchor="middle" {FONT} font-size="16" font-style="italic" fill="#8b949e">{tag}</text>
<line x1="450" y1="285" x2="750" y2="285" stroke="#{PURPLE}" stroke-width="3" filter="url(#g)">
<animate attributeName="opacity" values="1;.35;1" dur="3s" repeatCount="indefinite"/></line>
</svg>'''


def divider_svg():
    return f'''<svg width="800" height="40" viewBox="0 0 800 40" xmlns="http://www.w3.org/2000/svg">
{svg_defs()}
<line x1="100" y1="20" x2="700" y2="20" stroke="#1a1a24" stroke-width="2"/>
<line x1="300" y1="20" x2="500" y2="20" stroke="#{PURPLE}" stroke-width="3" filter="url(#g)"/>
<polygon points="400,15 405,20 400,25 395,20" fill="#{CYAN}" filter="url(#g)"/>
<polygon points="100,17 103,20 100,23 97,20" fill="#333"/><polygon points="700,17 703,20 700,23 697,20" fill="#333"/>
</svg>'''


def header_svg(title, color):
    return f'''<svg width="800" height="48" viewBox="0 0 800 48" xmlns="http://www.w3.org/2000/svg">
{svg_defs()}
<rect x="1" y="1" width="798" height="46" rx="8" fill="#0a0e1c" stroke="#1a233a" stroke-width="2"/>
<rect x="1" y="1" width="6" height="46" rx="3" fill="#{color}" filter="url(#g)"/>
<text x="24" y="31" {FONT} font-size="18" font-weight="700" letter-spacing="1" fill="#{color}" filter="url(#g)">{escape(title)}</text>
</svg>'''


def focus_svg():
    items = cfg.get("focus", [])
    h = 70 + 35 * len(items)
    rows = ""
    for i, it in enumerate(items):
        y = 70 + i * 35
        c = PURPLE if i % 2 == 0 else CYAN
        w = int(310 * max(0, min(100, it["percent"])) / 100)
        rows += (f'<text x="20" y="{y}" {FONT} font-size="11" fill="#c9d1d9">{escape(it["label"])}</text>'
                 f'<text x="330" y="{y}" text-anchor="end" {FONT} font-size="11" fill="#8b949e">{it["percent"]}%</text>'
                 f'<rect x="20" y="{y+10}" width="310" height="6" rx="3" fill="#1f2438"/>'
                 f'<rect x="20" y="{y+10}" width="{w}" height="6" rx="3" fill="#{c}" filter="url(#g)"/>')
    return f'''<svg width="350" height="{h}" viewBox="0 0 350 {h}" xmlns="http://www.w3.org/2000/svg">
{svg_defs()}
<rect width="350" height="{h}" rx="12" fill="#060913" stroke="#1f2438" stroke-width="2"/>
<text x="20" y="35" {FONT} font-size="14" font-weight="bold" fill="#{CYAN}" letter-spacing="1" filter="url(#g)">CURRENT FOCUS</text>
<line x1="20" y1="45" x2="330" y2="45" stroke="#1f2438"/>
{rows}</svg>'''


# ------------------------------------------------------------------ README sections
def section(title, color, body):
    key = "".join(ch for ch in title.lower() if ch.isalnum())[:20] or "section"
    (ROOT / "assets/headers").mkdir(parents=True, exist_ok=True)
    (ROOT / f"assets/headers/{key}.svg").write_text(header_svg(title, color), encoding="utf-8")
    return (f'<img src="assets/headers/{key}.svg" width="100%" alt="{escape(title)}"/>\n\n{body}\n\n'
            f'<div align="center"><img src="assets/dividers/neon-divider.svg" width="100%" alt=""/></div>\n')


def two_col(cells):
    rows = ""
    for i in range(0, len(cells), 2):
        pair = cells[i:i + 2]
        tds = "".join(f'<td width="50%" valign="top">\n{c}\n</td>\n' for c in pair)
        if len(pair) == 1:
            tds += '<td width="50%"></td>\n'
        rows += f"<tr>\n{tds}</tr>\n"
    return f'<table width="100%">\n{rows}</table>'


def build_about():
    traits = " ".join(badge(t, color="161b22") for t in cfg.get("traits", []))
    left = (f'<p>{cfg["about"]}</p>\n<p>{cfg.get("about_2", "")}</p>\n<p>{traits}</p>')
    right = '<img src="assets/focus.svg" width="100%" alt="Current Focus"/>'
    body = (f'<table width="100%"><tr>\n<td width="55%" valign="top">\n{left}\n</td>\n'
            f'<td width="45%" valign="middle" align="center">\n{right}\n</td>\n</tr></table>\n\n'
            f'<p align="center"><i>❝ {escape(cfg["quote"])} ❞</i><br/>— <b>{escape(cfg["name"])}</b></p>')
    return section("👤 About Me", CYAN, body)


def build_skills():
    cells = []
    for i, grp in enumerate(cfg["skills"]):
        badges = " ".join(tech_badge(x) for x in grp["items"])
        cells.append(f'<b>{escape(grp["title"])}</b><br/><br/>\n{badges}')
    return section("💠 Tech Stack", CYAN, two_col(cells))


def build_projects():
    cells = []
    for i, p in enumerate(cfg["projects"]):
        col = CYCLE[i % len(CYCLE)]
        tags = " ".join(tech_badge(t) for t in p["tags"])
        links = ""
        if p.get("live"):
            links += (f'<a href="{escape(p["live"])}">'
                      + badge("🔗 Live Demo", color=col, style="flat-square") + "</a> ")
        if p.get("source"):
            links += (f'<a href="{escape(p["source"])}">'
                      + badge("💻 Source Code", color="1f2742", style="flat-square") + "</a>")
        cells.append(
            f'<b>{p["emoji"]} {escape(p["name"])}</b><br/>\n'
            f'{badge(p["subtitle"], color=col, label_color="0d1117")}\n'
            f'<p>{escape(p["desc"])}</p>\n<p>{tags}</p>\n<p>{links}</p>')
    return section("🚀 Featured Projects", CYAN, two_col(cells))


def build_repos():
    cells = []
    for r in cfg.get("repos", []):
        cells.append(
            f'<a href="https://github.com/{USER}/{escape(r["name"])}"><b>{r["emoji"]} {escape(r["name"])}</b></a>'
            f'<p>{escape(r["desc"])}</p>{tech_badge(r["lang"])}')
    return section("📦 More Repositories", PURPLE, two_col(cells)) if cells else ""


def build_stats():
    base = "https://github-readme-stats.vercel.app/api"
    body = (
        '<p align="center">\n'
        f'<img src="{base}?username={USER}&theme=tokyonight&hide_border=true&include_all_commits=true&count_private=true" alt="GitHub Stats" height="170"/>\n'
        f'<img src="{base}/top-langs/?username={USER}&theme=tokyonight&hide_border=true&layout=compact" alt="Top Languages" height="170"/>\n'
        '</p>\n'
        '<p align="center">\n'
        f'<img src="https://streak-stats.demolab.com?user={USER}&theme=tokyonight&hide_border=true" alt="GitHub Streak"/>\n'
        '</p>\n'
        '<p align="center">\n'
        f'<img src="https://raw.githubusercontent.com/{USER}/{USER}/output/github-contribution-grid-snake-dark.svg" alt="Snake animation" width="100%"/>\n'
        '</p>')
    return section("📊 GitHub Stats", CYAN, body)


def build_achievements():
    cells = []
    for a in cfg.get("achievements", []):
        cells.append(f'<p align="center">{a["emoji"]}<br/><b>{escape(a["value"])}</b><br/>'
                     f'<sub>{escape(a["label"])}</sub></p>')
    body = two_col(cells)
    lc = cfg.get("leetcode_username", "")
    if lc and "YOUR_" not in lc:
        body += (f'\n\n<p align="center"><img src="https://leetcard.jacoblin.cool/{lc}?theme=dark&font=Noto%20Sans&ext=activity" '
                 f'alt="LeetCode Card"/></p>')
    return section("🏆 Achievements & Coding Metrics", PURPLE, body)


def build_footer():
    return (f'<div align="center">\n<p><b>{escape(cfg["footer"])}</b></p>\n<p>{social_badges("flat-square")}</p>\n'
            f'<img src="https://komarev.com/ghpvc/?username={USER}&label=PROFILE_VIEWS&color=00f0ff&style=for-the-badge" alt="Profile Views"/>\n</div>\n')


def main():
    (ROOT / "assets/dividers").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/banner.svg").write_text(banner_svg(), encoding="utf-8")
    (ROOT / "assets/dividers/neon-divider.svg").write_text(divider_svg(), encoding="utf-8")
    (ROOT / "assets/focus.svg").write_text(focus_svg(), encoding="utf-8")

    head = (f'<div align="center">\n<img src="assets/banner.svg" width="100%" alt="{escape(cfg["name"])} banner"/>\n\n'
            f'<p align="center">{social_badges()}</p>\n\n'
            f'<img src="assets/dividers/neon-divider.svg" width="100%" alt=""/>\n</div>\n\n')
    readme = head + "\n".join([build_about(), build_skills(), build_projects(), build_repos(),
                               build_stats(), build_achievements(), build_footer()])
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print("✅ README.md + assets/ ban gaye (username:", USER + ")")


if __name__ == "__main__":
    main()
