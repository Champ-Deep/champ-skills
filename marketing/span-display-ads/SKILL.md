---
name: "span-display-ads"
description: "Create SPAN Google Display ad creatives (responsive display images plus every IAB banner size, horizontal and vertical) from a campaign brief, on brand and policy-safe."
---

# SPAN Display Ad Creatives

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Turns a campaign brief (keyword plan, landing page notes, audience) into a full set of Google Display creatives for SPAN Global Services: concepts, copy, responsive display ad (RDA) images and exact-pixel uploaded banners in every standard horizontal and vertical size.

Always load `span-brand-guidelines` first. Run `no-ai-slop` on all copy before delivery. Never use em dashes or en dashes anywhere (copy, file names, captions, replies).

## 1. Intake (from the brief, ask only what is missing)

- **Technology or segment.** SPAN ads always target one specific technology or segment (MSP, MSSP, Cloud MSP, a named software's users). Never a broad category like "technology users list".
- **Offer.** Default is the free sample. Do not print a sample size or database count unless the user has confirmed it; unverified counts never go on a creative.
- **Landing page.** The ad headline should be the landing page's first line, ideally word for word.
- **Audience.** Display is for remarketing (visitors who did not convert) and custom segments (people who searched the high-intent keywords or browse ZoomInfo, Apollo, Lusha). Push back if the brief wants cold broad prospecting. Recommend excluding mobile app and game placements and converted users.
- **Logo.** Ask for the transparent SPAN logo (brand book source in Atlas/Context Docs/SPAN Global Services/). Until supplied, use a text wordmark "SPAN Global Services" and flag it as a placeholder. Never put the logo in a white box.

## 2. Concepts

Propose 2 to 4 concepts, each one idea only. Proven SPAN patterns:

1. **Record Card** (strongest): show one sample contact record (company, title, partly blurred email, size, technology tags). Proves data quality before the click. Use a fictional company in drafts and say a real masked record should replace it before launch.
2. **Stack Filter**: filter chips with ticks ("Runs an RMM", "Sells cybersecurity", "50 to 200 employees") and a match bar with no number. Sells the technographic angle. Use category words, never third-party vendor logos (disapproval risk).
3. **Segment Series**: one ad per form dropdown option (for example MSP, MSSP, Cloud MSP) with a segment chip, line icon and shared layout. Clean and scalable, but generic icons are weak; best used as a variant layer on concept 1.
4. **Comeback** (remarketing only): plain type, "Your sample is waiting" style. Only promise "no sales call" if the team honours it.

Present options side by side, ask the user to pick what works from each, then combine the picks into one final set. After delivery, ask for critique and fold the changes back into this skill.

## 3. Copy limits (RDA text assets)

| Asset | Limit | Count |
|---|---|---|
| Headline | 30 chars | up to 5 |
| Long headline | 90 chars | 1 |
| Description | 90 chars | up to 5 |
| Business name | 25 chars | "Span Global Services" |

Voice: name the segment explicitly, be specific, no "data vendor" or "email list provider" language, no hype. Title case headlines.

## 4. Sizes to deliver

**Responsive display ad images** (no baked-in button, Google adds its own CTA):
- Landscape 1.91:1 at 1200x628, square 1:1 at 1200x1200, up to 5 each, under 5 MB.
- Logo 1:1 1200x1200 and 4:1 1200x300, transparent PNG.
- Text on the image at or under roughly 20% of the area; keep all key content in the central 80% (outer 10% is crop zone).

**Uploaded banners** (button allowed, max 150 KB each):

| Name | Size | Shape |
|---|---|---|
| Leaderboard | 728x90 | horizontal |
| Large leaderboard | 970x90 | horizontal |
| Billboard | 970x250 | horizontal |
| Banner | 468x60 | horizontal |
| Mobile leaderboard | 320x50 | horizontal |
| Large mobile | 320x100 | horizontal |
| Skyscraper | 160x600 | vertical |
| Half page | 300x600 | vertical |
| Medium rectangle | 300x250 | add when asked; highest inventory |

## 5. Design rules (SPAN light theme)

- Background Off-White #F5F7F9 with a 1px #D9E3E9 border (light banners need a visible edge). Visual panels in Light Green Tint #E8F5EE, cards white with #D9E3E9 border and a soft shadow.
- Headlines Montserrat 800 in #1E2A32; body Inter 400 in #4D6070; labels Space Mono uppercase in #8FA0AC; wordmark Montserrat 700 in SPAN Green #1B6B3A.
- CTA: rectangular, 4px radius (never a pill), SPAN Green gradient #1B6B3A to #2D9B55, white Inter 500 text (never bold). One button per banner. Short CTA ("Free Sample") on 468 wide and smaller, and on 160x600.
- Max three text elements: headline, one support line, CTA. Minimum sizes: headline 14px on 320x50, 20px on 728x90, 21px on 160x600; nothing under 9px.
- Leaderboards: wordmark, headline, compact visual (only at 728 and wider), button in one row. Towers: wordmark, chip, headline, support line directly under it, visual centred in the remaining space, full-width button at the bottom.
- No people, stock photos, globes or network lines. No short rule above labels, no section signs.

## 6. Production routes

**Higgsfield (RDA hero images, quick concept drafts).** Use `gpt_image_2_5`, quality high, resolution 2k, aspect 16:9 (crop to 1200x628 after) and 1:1. Preflight cost with `get_cost`, submit with `generate_image_batch`, poll `jobs_wait`, show once with `show_generation_by_ids`. The model is rate limited: resubmit failed items in a second batch. Put exact text in quotes in the prompt and say "render every piece of text exactly as written". Download and read every image to check spelling and edge crowding before showing it. Higgsfield cannot make extreme ratios (8:1 leaderboards, 1:4 skyscrapers), so never use it for those.

**Code render (all exact-size banners).** HTML and CSS templates rendered by Playwright Chromium at device scale 1, giving exact pixels, real brand fonts and small files. Reference implementation below. Setup in the working folder:

```
npm i @fontsource/montserrat @fontsource/inter
python3 build.py out
```

Fonts must be embedded as base64 data URIs; file:// font URLs silently fall back to a serif. Edit the CONCEPTS and SEGMENTS dicts for a new campaign; add a visual module and a branch in strip, tower and billboard for a new concept.

## 7. Quality gates (all must pass before delivery)

1. Every file is the exact pixel size and under 150 KB (script prints both).
2. Spill check reports 0 for every file (no element outside the frame).
3. Read each contact sheet image: brand fonts actually rendered (no serif fallback), no wrapped emails or clipped words, chips not stretched, no dead gaps in towers.
4. Copy within limits, no dashes, no unverified numbers, no-ai-slop pass.
5. RDA images have no fake buttons and keep text inside the central 80%.

## 8. Delivery

Send one contact sheet per concept (rendered at 2x for review) plus a zip of all exact-size PNGs named `{concept}_{w}x{h}.png`. Reply with the verdict first (which concept wins and why), then one or two issues per concept, then the launch checklist: real logo, real masked record, crop RDA images, remove buttons from RDA versions, placement exclusions, frequency cap 3 to 5 per week, refresh every 4 to 6 weeks.

## Reference implementation: build.py

```python
"""SPAN display banner builder. Renders concept x size to exact PNGs plus contact sheets.
Usage: python3 build.py [outdir]"""
import sys, pathlib, subprocess, base64
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
FONTS = ROOT / "node_modules/@fontsource"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "out"
OUT.mkdir(parents=True, exist_ok=True)

def font(fam, w):
    f = FONTS / fam.lower() / "files" / f"{fam.lower()}-latin-{w}-normal.woff2"
    return "data:font/woff2;base64," + base64.b64encode(f.read_bytes()).decode()

CSS = f"""
@font-face{{font-family:Montserrat;font-weight:600;src:url({font('Montserrat',600)})}}
@font-face{{font-family:Montserrat;font-weight:700;src:url({font('Montserrat',700)})}}
@font-face{{font-family:Montserrat;font-weight:800;src:url({font('Montserrat',800)})}}
@font-face{{font-family:Inter;font-weight:400;src:url({font('Inter',400)})}}
@font-face{{font-family:Inter;font-weight:500;src:url({font('Inter',500)})}}
@font-face{{font-family:Inter;font-weight:600;src:url({font('Inter',600)})}}
:root{{--bg:#F5F7F9;--surface:#fff;--border:#D9E3E9;--green:#1B6B3A;--green2:#2D9B55;
--tint:#E8F5EE;--teal:#00D4AA;--text:#1E2A32;--dim:#4D6070;--muted:#8FA0AC}}
*{{box-sizing:border-box;margin:0;padding:0}}
.ad{{position:relative;overflow:hidden;background:var(--bg);border:1px solid var(--border);font-family:Inter;color:var(--text);display:flex}}
.wm{{font-family:Montserrat;font-weight:700;color:var(--green);letter-spacing:-.01em;white-space:nowrap}}
.h{{font-family:Montserrat;font-weight:800;color:var(--text);letter-spacing:-.02em;line-height:1.08}}
.sub{{color:var(--dim);line-height:1.35}}
.btn{{background:linear-gradient(90deg,var(--green),var(--green2));color:#fff;font-weight:500;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;white-space:nowrap}}
.card{{background:var(--surface);border:1px solid var(--border);border-radius:8px;box-shadow:0 4px 14px rgba(15,43,60,.08)}}
.panel{{background:var(--tint);border-radius:10px;display:flex;align-items:center;justify-content:center}}
.chip{{align-self:flex-start;width:max-content;background:var(--tint);color:var(--green);font-weight:600;border-radius:999px;white-space:nowrap;display:inline-block}}
.tag{{font-family:'Space Mono',monospace;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}}
.lbl{{color:var(--muted)}}
.blur{{filter:blur(2.5px)}}
.tick{{display:inline-flex;align-items:center;justify-content:center;background:var(--green2);border-radius:3px;color:#fff;flex:none}}
.row{{display:flex;align-items:center}}
"""

# ---- campaign content: edit per campaign ----
SEGMENTS = {
    "msp":   ("MSP", "MSP Owners, Verified", "server"),
    "mssp":  ("MSSP", "MSSP Buyers, Ready to Reach", "shield"),
    "cloud": ("Cloud MSP", "Cloud MSP Contacts", "cloud"),
}
CONCEPTS = {
    "c1-record": dict(h="See a Real MSP Record First", sub="Verified MSP owner and IT lead contacts.", cta="Request Free Sample", short="Free Sample"),
    "c2-filter": dict(h="Filter MSPs by What They Run", sub="Target MSPs by tools, services and size.", cta="Get a Free Sample", short="Free Sample"),
}
for k, (chip, head, ic) in SEGMENTS.items():
    CONCEPTS[f"c3-{k}"] = dict(h=head, sub="Free sample before you buy.", cta="Request Free Sample", short="Free Sample", seg=chip, icon=ic)
RECORD = [("Company", "Northbridge IT Solutions"), ("Title", "Owner / CEO"),
          ("Email", 'j.m<span class="blur">ark.ellis</span>@northbridge-it.com'), ("Employees", "51 to 200")]
TAGS = ("RMM", "PSA", "Backup")
FILTERS = ["Runs an RMM", "Sells cybersecurity", "50 to 200 employees"]

ICONS = {
 "server": '<rect x="6" y="6" width="30" height="9" rx="2"/><rect x="6" y="18" width="30" height="9" rx="2"/><rect x="6" y="30" width="22" height="9" rx="2"/><circle cx="11" cy="10.5" r="1.2" fill="currentColor"/><circle cx="11" cy="22.5" r="1.2" fill="currentColor"/><circle cx="11" cy="34.5" r="1.2" fill="currentColor"/><path d="M33 31l8 8m-4-12a5 5 0 1 0 4 8"/>',
 "shield": '<path d="M24 5l15 6v11c0 10-7 17-15 21C16 39 9 32 9 22V11z"/><path d="M17 24l5 5 10-11"/>',
 "cloud": '<path d="M15 36h-2a9 9 0 0 1-1-18 12 12 0 0 1 23-2 9 9 0 0 1 1 20h-3"/><path d="M24 40V24m-6 6l6-6 6 6"/>',
}
def icon(name, px):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48" fill="none" stroke="#1B6B3A" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round" style="color:#1B6B3A">{ICONS[name]}</svg>')
def tick(px):
    return (f'<span class="tick" style="width:{px}px;height:{px}px"><svg width="{px*.7}" height="{px*.7}" viewBox="0 0 12 12" '
            f'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 6.3l2.4 2.4L9.6 3.6"/></svg></span>')

# ---- visual modules, scaled by s ----
def record_card(s, compact=False):
    rows = [RECORD[0], RECORD[1], RECORD[3]] if compact else RECORD
    body = "".join(f'<div class="row" style="gap:{8*s}px;margin-top:{5*s}px;font-size:{11*s}px"><span class="lbl" style="width:{58*s}px;flex:none">{a}</span>'
                   f'<span style="font-weight:500">{b}</span></div>' for a, b in rows)
    ch = (f'<div style="display:flex;gap:{5*s}px;margin-top:{8*s}px">' + "".join(
          f'<span class="chip" style="font-size:{9.5*s}px;padding:{3*s}px {8*s}px">{t}</span>' for t in TAGS) + '</div>')
    return f'<div class="card" style="padding:{10*s}px {12*s}px"><span class="tag" style="font-size:{8.5*s}px">Sample record</span>{body}{ch}</div>'
def record_strip(s):
    return (f'<div class="card row" style="padding:{7*s}px {11*s}px;gap:{10*s}px;font-size:{11*s}px"><span class="tag" style="font-size:{8*s}px">Sample</span>'
            f'<span style="font-weight:600">Owner / CEO</span><span class="lbl">Northbridge IT</span><span>{RECORD[2][1]}</span></div>')
def record_mini():
    return (f'<div class="card" style="padding:7px 10px;font-size:10.5px;line-height:1.5"><span class="tag" style="font-size:8px">Sample record</span>'
            f'<div><b style="font-weight:600">Owner / CEO</b> <span class="lbl">Northbridge IT</span></div><div>{RECORD[2][1]}</div></div>')
def filter_card(s):
    rows = "".join(f'<div class="row" style="gap:{7*s}px;margin-top:{7*s}px;font-size:{11.5*s}px">{tick(13*s)}<span>{t}</span></div>' for t in FILTERS)
    bar = (f'<div class="lbl" style="font-size:{9.5*s}px;margin-top:{10*s}px">Matching MSPs</div><div style="height:{6*s}px;border-radius:9px;background:#E3EAEE;margin-top:{4*s}px">'
           f'<div style="width:78%;height:100%;border-radius:9px;background:linear-gradient(90deg,#00D4AA,#1B6B3A)"></div></div>')
    return f'<div class="card" style="padding:{10*s}px {13*s}px"><div style="font-family:Montserrat;font-weight:700;font-size:{12*s}px">Filters</div>{rows}{bar}</div>'
def filter_strip(n):
    items = ["Runs an RMM", "Sells cybersecurity", "50 to 200 staff"][:n]
    return '<div class="row" style="gap:6px">' + "".join(
        f'<span class="card row" style="gap:5px;padding:5px 8px;font-size:10.5px;border-radius:6px">{tick(11)}{t}</span>' for t in items) + "</div>"
def segment_visual(c, s):
    return f'<div class="panel" style="width:{88*s}px;height:{88*s}px">{icon(c["icon"], int(48*s))}</div>'
def segment_chip(c, s):
    return f'<span class="chip" style="font-size:{10*s}px;padding:{3*s}px {9*s}px">{c["seg"]}</span>'
def btn(text, fs, py, px, extra=""):
    return f'<span class="btn" style="font-size:{fs}px;padding:{py}px {px}px;{extra}">{text}</span>'

# ---- layouts ----
def strip(key, c, w, h):
    pad = max(10, round(h*0.16)); small = h <= 60
    hs = {50: 14, 60: 15, 90: 20, 100: 17}[h]
    parts = []
    if w >= 468 and not small:
        parts.append(f'<div class="wm" style="font-size:{11 if w<900 else 12}px;width:{86 if w<900 else 96}px;line-height:1.15;white-space:normal">SPAN Global Services</div>')
    parts.append('<div style="flex:1;min-width:0">' + (segment_chip(c, .85) + '<div style="height:4px"></div>' if "seg" in c and h >= 90 else "")
                 + f'<div class="h" style="font-size:{hs}px">{c["h"]}</div>'
                 + (f'<div class="sub" style="font-size:12px;margin-top:4px">{c["sub"]}</div>' if h == 100 else "") + '</div>')
    if w >= 728:
        if key.startswith("c1"): parts.append(record_strip(1.05) if w >= 900 else record_mini())
        elif key.startswith("c2"): parts.append(filter_strip(3 if w >= 900 else 2))
        else: parts.append(f'<div class="panel" style="width:{h-2*pad}px;height:{h-2*pad}px;border-radius:8px">{icon(c["icon"], int((h-2*pad)*.62))}</div>')
    parts.append(btn(c["short"] if w <= 468 else c["cta"], 12 if small else 14, 7 if small else 10, 12 if small else 18))
    return f'<div class="ad row" style="width:{w}px;height:{h}px;padding:0 {pad}px;gap:{max(10,round(w*0.022))}px">' + "".join(parts) + "</div>"

def tower(key, c, w, h):
    wide = w >= 300; pad = 22 if wide else 12; hs = 30 if wide else 21
    if key.startswith("c1"): vis = record_card(.86 if wide else .7, compact=not wide)
    elif key.startswith("c2"): vis = filter_card(1.0 if wide else .7)
    else: vis = segment_visual(c, 1.25 if wide else .95)
    chip = segment_chip(c, 1 if wide else .85) if "seg" in c else ""
    wrap = (f'<div class="panel" style="padding:{14 if wide else 8}px {12 if wide else 0}px;margin:0 {0 if wide else -4}px">{vis}</div>'
            if not key.startswith("c3") else f'<div style="display:flex;justify-content:center">{vis}</div>')
    return (f'<div class="ad" style="width:{w}px;height:{h}px;padding:{pad+4}px {pad}px {pad}px;flex-direction:column">'
            f'<div class="wm" style="font-size:{12 if wide else 10}px">SPAN Global Services</div><div style="margin-top:{26 if wide else 20}px">{chip}</div>'
            f'<div class="h" style="font-size:{hs}px;margin-top:{8 if chip else 0}px">{c["h"]}</div>'
            f'<div class="sub" style="font-size:{14 if wide else 11.5}px;margin-top:{10 if wide else 8}px">{c["sub"]}</div>'
            f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;padding:{12 if wide else 8}px 0">{wrap}</div>'
            + btn(c["cta"] if wide else c["short"], 15 if wide else 12, 12 if wide else 9, 10, "width:100%") + "</div>")

def billboard(key, c, w, h):
    vis = record_card(.92) if key.startswith("c1") else filter_card(.95) if key.startswith("c2") else segment_visual(c, 1.6)
    chip = segment_chip(c, 1) + '<div style="height:8px"></div>' if "seg" in c else ""
    return (f'<div class="ad row" style="width:{w}px;height:{h}px;padding:0 34px;gap:34px">'
            f'<div style="flex:1.15;display:flex;flex-direction:column;justify-content:center;height:100%">'
            f'<div class="wm" style="font-size:12px;margin-bottom:16px">SPAN Global Services</div>{chip}'
            f'<div class="h" style="font-size:32px">{c["h"]}</div><div class="sub" style="font-size:14px;margin-top:8px">{c["sub"]}</div>'
            f'<div style="margin-top:16px">{btn(c["cta"], 15, 11, 22)}</div></div><div class="panel" style="flex:1;height:{h-44}px">{vis}</div></div>')

SIZES = [("leaderboard", 728, 90, strip), ("large-leaderboard", 970, 90, strip), ("billboard", 970, 250, billboard),
         ("banner", 468, 60, strip), ("mobile-leaderboard", 320, 50, strip), ("large-mobile", 320, 100, strip),
         ("skyscraper", 160, 600, tower), ("half-page", 300, 600, tower)]

def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{background:#fff}}</style></head><body>{body}</body></html>'

SPILL = """()=>{const a=document.querySelector('.ad');const r=a.getBoundingClientRect();return [...a.querySelectorAll('*')].filter(e=>{const q=e.getBoundingClientRect();
 return q.width&&(q.right>r.right+.5||q.bottom>r.bottom+.5||q.left<r.left-.5||q.top<r.top-.5)}).length}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    for key, c in CONCEPTS.items():
        sheet = []
        for name, w, h, fn in SIZES:
            frag = fn(key, c, w, h)
            pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg.set_content(page(frag)); pg.wait_for_timeout(150)
            f = OUT / f"{key}_{w}x{h}.png"
            pg.screenshot(path=str(f), clip={"x": 0, "y": 0, "width": w, "height": h})
            spill = pg.evaluate(SPILL); pg.close()
            subprocess.run(["convert", str(f), "-strip", "-define", "png:compression-level=9", str(f)])
            print(f"{f.name:40s} {f.stat().st_size/1024:6.1f} KB  spill={spill}")
            sheet.append(f'<div style="margin:0 0 28px"><div style="font:600 13px Inter;color:#4D6070;margin-bottom:8px">{name} {w}x{h}</div>{frag}</div>')
        body = (f'<div style="padding:32px;display:flex;flex-wrap:wrap;gap:0 40px;align-items:flex-start;width:1100px">'
                f'<div style="width:100%;font:800 22px Montserrat;margin-bottom:20px">{key}</div>' + "".join(sheet) + "</div>")
        pg = b.new_page(viewport={"width": 1100, "height": 800}, device_scale_factor=2)
        pg.set_content(page(body)); pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / f"_sheet_{key}.png"), full_page=True); pg.close()
    b.close()
```