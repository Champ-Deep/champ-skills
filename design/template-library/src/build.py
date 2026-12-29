#!/usr/bin/env python3
"""Build standalone template pages from .src/pages/*.html.
Each page file starts with a JSON header line: <!--{"title":..,"brand":"cg|lake","desc":..,"nav":"dark|light"}-->
Placeholders: {{LOGO}} (nav logo pair), {{LOGO_FOOT}}, {{SAMPLE}}.
Fails on any em or en dash in the output."""
import base64, json, pathlib, re, subprocess, sys

SRC = pathlib.Path(__file__).parent
OUT = SRC.parent / "examples"
OUT.mkdir(exist_ok=True)

def b64(name):
    return "data:image/png;base64," + base64.b64encode((SRC / "logo" / name).read_bytes()).decode()

LOGOS = {k: b64(f) for k, f in {"cg_l": "cg_light.png", "cg_r": "cg_rev.png", "lake_l": "lake_light.png", "lake_r": "lake_rev.png"}.items()}
FONTS = ("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Inter+Tight:wght@600;700;800"
         "&family=JetBrains+Mono:wght@500;600&family=Montserrat:wght@400;500;600;700;800&family=Fraunces:opsz,wght@9..144,600"
         "&family=IBM+Plex+Mono:wght@500;600&display=swap")
BRAND_CSS = ("html[data-brand=cg] .bl-lake,html[data-brand=lake] .bl-cg{display:none!important}")

def logo_pair(cls=""):
    out = []
    for b, alt in (("cg", "Champions Group"), ("lake", "LakeB2B")):
        out.append(f'<img class="logo r bl-{b} {cls}" src="{LOGOS[b+"_r"]}" alt="{alt}">')
        out.append(f'<img class="logo l bl-{b} {cls}" src="{LOGOS[b+"_l"]}" alt="{alt}">')
    return "".join(out)

def logo_foot():
    return "".join(f'<img class="bl-{b}" src="{LOGOS[b+"_l"]}" alt="{alt}">' for b, alt in (("cg", "Champions Group"), ("lake", "LakeB2B")))

SWITCH = ('<div class="bswitch" aria-label="Preview brand"><span>Brand</span>'
          '<button type="button" data-b="cg">Champions Group</button><button type="button" data-b="lake">LakeB2B</button><a href="index.html">All templates</a></div>')
HEROES = (("lift","Lift"),("radar","Radar"),("confluence","Confluence"),("beam","Beam"),("stack","Stack"),("dusk","Dusk"),("aurora","Aurora"),("orbit","Orbit"))
SWITCH_H = SWITCH.replace('<a href="index.html">', '<i class="sep"></i><span>Hero</span>' + "".join(f'<button type="button" data-h="{k}">{v}</button>' for k, v in HEROES) + '<a href="index.html">')
SAMPLE = '<p class="label" style="margin-top:6px">Sample content for a template preview. Swap in real figures before use.</p>'

def build(path):
    raw = path.read_text()
    m = re.match(r"<!--(\{.*?\})-->\n", raw)
    meta = json.loads(m.group(1)); body = raw[m.end():]
    body = body.replace("{{LOGO}}", logo_pair()).replace("{{LOGO_FOOT}}", logo_foot()).replace("{{SAMPLE}}", SAMPLE)
    css = (SRC / "kit.css").read_text(); js = (SRC / "kit.js").read_text()
    extra_css = ""
    mcss = re.search(r"<style>(.*?)</style>", body, re.S)
    if mcss:
        extra_css = mcss.group(1); body = body[:mcss.start()] + body[mcss.end():]
    scripts = re.findall(r"<script>(.*?)</script>", body, re.S)
    body = re.sub(r"<script>.*?</script>", "", body, flags=re.S)
    page_js = "\n".join("{" + x + "}" for x in scripts)
    html = f"""<!DOCTYPE html>
<html lang="en" data-brand="{meta['brand']}" data-hero="{meta.get('hero','dusk')}" data-switch="1">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta['title']}</title>
<meta name="claude:search" content="{meta['desc']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<style>
/* VOICE: {meta.get('voice','confident and plain')}
   IDEA: {meta.get('idea','')}
   PICTURE: {meta.get('picture','')}
   COLOUR and TYPE: brand token block from the kit, accent only on what the reader acts on
   LAYOUT: full width to 1600px, bands edge to edge */
{css}
{BRAND_CSS}
{extra_css}
</style>
</head>
<body>
<div class="progress" aria-hidden="true"></div>
{body}
{'' if meta.get('noswitch') else (SWITCH_H if meta.get('heroes') else SWITCH)}
<script>
{js}
</script>
<script>
{page_js}
</script>
</body>
</html>
"""
    bad = len(re.findall("[\u2013\u2014]", html))
    if bad:
        sys.exit(f"{path.name}: {bad} em or en dashes")
    if "\u00a7" in html:
        sys.exit(f"{path.name}: section sign found")
    (OUT / path.name).write_text(html)
    return path.name, len(html)

if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.name for p in (SRC / "pages").glob("*.html"))
    for n in names:
        print(*build(SRC / "pages" / n))
    # Champ's 21 signs of AI slop, and his other corrections, on what was just built
    gate = SRC.parents[2] / ".proof" / "proof.py"
    if gate.exists():
        res = subprocess.run([sys.executable, str(gate), "check", *[str(OUT / n) for n in names], "--config", str(gate.parent / "config.json")], capture_output=True, text=True)
        if res.returncode:
            sys.exit(res.stdout + res.stderr)
        print("proof.py: 0 findings")
