#!/usr/bin/env python3
"""Build a list-shelf microsite (microsite template v1) from one site.json.

Usage:
    python3 build.py <site-folder> [--out <file.html>]

<site-folder> holds site.json and the transparent logo it names. The output is one
self-contained HTML file (logo embedded as a data URI, every list a real link,
JSON-LD ItemList). Copy edits go in site.json, never in the built HTML.
"""
import argparse
import base64
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
E = html.escape

# Orbit positions for the group chips around the headline number (up to 6 groups).
POS = [("6%", "10%"), ("64%", "6%"), ("-2%", "46%"), ("70%", "44%"), ("8%", "80%"), ("58%", "84%")]
BANNED = {"\u2014": "em dash", "\u2013": "en dash", "\u00a7": "section sign"}


def fail(msg):
    sys.exit(f"build stopped: {msg}")


def chunks(seq, n):
    return [seq[i:i + n] for i in range(0, len(seq), n)]


def build(site_dir: pathlib.Path) -> str:
    site = json.loads((site_dir / "site.json").read_text())
    lib = json.loads((HERE / "icons.json").read_text())
    icons, social_icons = lib["icons"], lib["social"]
    tpl = (ROOT / "template.html").read_text()

    B = site["base_url"].rstrip("/")
    if not B.startswith("https://"):
        fail("base_url must be https")
    groups = site["groups"]
    if not 2 <= len(groups) <= 6:
        fail("the shelf and orbit are designed for 2 to 6 buyer groups")
    for g in groups:
        if g["icon"] not in icons:
            fail(f"unknown icon {g['icon']!r} for group {g['id']}; pick one of {sorted(icons)}")
    c, ct, th = site["copy"], site["contact"], site["theme"]
    u = lambda p: p if p.startswith("http") else B + p
    n_lists = sum(len(g["lists"]) for g in groups)
    logo_path = site_dir / site["logo"]
    if not logo_path.exists():
        fail("logo file missing; never draw a substitute logo")
    logo = "data:image/png;base64," + base64.b64encode(logo_path.read_bytes()).decode()

    shelf = []
    for gi, g in enumerate(groups):
        for li, (name, path, kw) in enumerate(g["lists"]):
            label = name.replace(" Lists", "").replace(" List", "")
            shelf.append(
                f'<button class="box" type="button" data-g="{g["id"]}" data-name="{E(name)}" data-href="{u(path)}" '
                f'data-kw="{E((name + " " + kw + " " + g["name"]).lower())}" data-who="{E(g["who"])}" data-gname="{E(g["name"])}" '
                f'style="--i:{gi * 3 + li}"><span class="tape"></span><span class="bl">{E(label)}</span><span class="bg">{E(g["short"])}</span></button>')

    chips = '<button class="chip on" type="button" data-f="all">All lists</button>' + "".join(
        f'<button class="chip" type="button" data-f="{g["id"]}">{E(g["name"])}</button>' for g in groups)

    floats = "".join(
        f'<a class="float" href="#lists" style="left:{x};top:{y};--c:{g["color"]};--d:-{i * 0.9:.1f}s"><i></i>{E(g["name"])}</a>'
        for i, (g, (x, y)) in enumerate(zip(groups, POS)))

    names = [(n, p) for g in groups for n, p, _ in g["lists"]]
    row = lambda items: "".join(f'<a href="{u(p)}">{E(n)}</a>' for n, p in items)
    half = names[:(len(names) + 1) // 2], names[(len(names) + 1) // 2:]
    marquee = "".join(f'<div class="tr{" rev" if k else ""}">{row(h)}{row(h)}</div>' for k, h in enumerate(half))

    panels = []
    for k, g in enumerate(groups):
        lis = "".join(f'<li><a href="{u(p)}"><span>{E(n)}</span><i aria-hidden="true">&#8599;</i></a></li>' for n, p, _ in g["lists"])
        hub = f'<a class="hub2" href="{u(g["hub"][1])}">{E(g["hub"][0])}</a>' if g.get("hub") else ""
        panels.append(
            f'<article class="pn{" on" if k == 0 else ""}" data-g="{g["id"]}"><button class="pn-h" type="button" aria-expanded="{"true" if k == 0 else "false"}" '
            f'aria-controls="pb-{g["id"]}"><span class="pn-ico">{icons[g["icon"]]}</span><span class="pn-t">{E(g["name"])}</span>'
            f'<span class="pn-c">{len(g["lists"])} lists</span></button><div class="stack" aria-hidden="true"><span></span><span></span><span></span></div>'
            f'<div class="pn-b" id="pb-{g["id"]}"><h3>{E(g["name"])}</h3><p>{E(g["who"])}</p><ul>{lis}</ul>{hub}</div></article>')

    cols = chunks(groups, 2)
    fc = []
    for i, pr in enumerate(cols):
        inner = "".join(f'<h5>{E(g["name"])}</h5><ul>' + "".join(f'<li><a href="{u(p)}">{E(n)}</a></li>' for n, p, _ in g["lists"]) + '</ul>' for g in pr)
        fc.append(f'<div><h4>Lists</h4>{inner}</div>' if i == 0 else f'<div><h4 aria-hidden="true">&#160;</h4>{inner}</div>')

    by_name = {n: (g, p) for g in groups for n, p, _ in g["lists"]}
    picks = "\n        ".join(
        f'<div class="bf-grp"><small>{E(g["name"])}</small><div>' + "".join(
            f'<button class="lpk" type="button" aria-pressed="false" data-name="{E(n)}" style="--c:{g["color"]}">{E(n)}</button>'
            for n, _, _ in g["lists"]) + '</div></div>' for g in groups)
    pins = []
    for pin in site.get("globe_pins", []):
        lists = []
        for n in pin["lists"]:
            if n not in by_name:
                fail(f"globe pin {pin['name']!r} names {n!r}, which is not a list in groups")
            lists.append([n, u(by_name[n][1])])
        g = by_name[pin["lists"][0]][0]
        pins.append({"name": pin["name"], "lat": pin["lat"], "lon": pin["lon"], "group": g["name"], "color": g["color"], "lists": lists})
    if not 2 <= len(pins) <= 12:
        fail("globe_pins needs 2 to 12 pins, each naming real lists")
    globe_keys = "".join(f'<button type="button" style="--c:{p["color"]}"><i></i>{E(p["name"])}</button>' for p in pins)
    land = json.loads((HERE / "land.json").read_text())["points"]

    css = lambda sel: [f'.{sel}[data-g={g["id"]}]{{--c:{g["color"]}}}' for g in groups]
    box = css("box")

    mcards = "\n        ".join(
        f'<div class="mcard"><b data-count="{m["n"]}">{m["n"]}</b><div><strong>{E(m["title"])}</strong><span>{E(m["text"])}</span></div></div>'
        for m in site["metric_cards"])
    steps = "\n      ".join(
        f'<li><span class="ic">{icons[s["icon"]]}</span><div><span class="k">Step {i + 1}</span><h3>{E(s["title"])}</h3><p>{E(s["text"])}</p></div></li>'
        for i, s in enumerate(site["steps"]))
    faq = "\n      ".join(
        f'<div class="it"><button type="button" aria-expanded="false">{E(f["q"])}<span aria-hidden="true">+</span></button>'
        f'<div class="pane"><div><p>{E(f["a"])}</p></div></div></div>' for f in site["faq"])
    social = "\n          ".join(
        f'<a href="{E(s["url"])}" aria-label="{E(social_icons[s["kind"]]["label"])}">{social_icons[s["kind"]]["svg"]}</a>' for s in site.get("social", []))
    company = "\n        ".join("".join(f'<li><a href="{u(p)}">{E(t)}</a></li>' for t, p in ch) for ch in chunks(site["company_links"], 3))
    hl = site.get("hub_line")
    hub_line = (f'<span>{E(hl["label"])}: ' + ", ".join(f'<a href="{u(p)}">{E(t)}</a>' for t, p in hl["links"]) + '</span>') if hl else ""
    search_meta = f'<meta name="claude:search" content="{E(site["search_meta"])}">' if site.get("search_meta") else ""

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": site["org_name"], "url": B + "/", "telephone": ct["phone"], "email": ct["email"]},
        {"@type": "ItemList", "name": site["itemlist_name"], "numberOfItems": n_lists,
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u(p)} for i, (n, p) in enumerate(names)]}]}

    fills = {
        "TITLE": E(site["title"]), "SEARCH_META": search_meta, "META_DESC": E(site["meta_description"]),
        "BRAND": th["brand"], "BRAND_INK_LIGHT": th["brand_ink_light"], "BRAND_INK_DARK": th["brand_ink_dark"], "NAVY": th["navy"],
        "CSS_BOX": "".join(box[:3]) + "\n" + "".join(box[3:]), "CSS_BC": "".join(css("bc")), "CSS_PN": "".join(css("pn")),
        "BRAND_NAME": E(site["brand_name"]), "ABOUT_URL": u(ct["about_path"]),
        "EYEBROW": E(c["eyebrow"]), "H1": c["h1_html"], "SUBHEAD": E(c["subhead"]), "SEARCH_HINT": E(c["search_hint"]),
        "LIST_NOUN": E(c["list_noun"]), "CLUSTER_CORE": E(c["cluster_core"]), "CLUSTER_H2": E(c["cluster_h2"]),
        "CLUSTER_HL": E(c["cluster_highlight"]), "CLUSTER_SUB": E(c["cluster_sub"]), "MCARDS": mcards, "STEPS": steps,
        "FAQ": faq, "FOOT_BLURB": E(c["foot_blurb"]), "SOCIAL": social, "COMPANY_LINKS": company,
        "LEGAL": E(c["legal"]), "HUB_LINE": hub_line, "WORDMARK": E(c["wordmark"]),
        "SHELF": "".join(shelf), "CHIPS": chips, "FLOATS": floats, "PANELS": "".join(panels), "FOOTCOLS": "".join(fc),
        "MARQUEE": marquee, "LOGO": logo, "PICKS": picks, "GLOBE_KEYS": globe_keys,
        "PINS": json.dumps(pins, separators=(",", ":")).replace("</", "<\\/"), "LAND": json.dumps(land, separators=(",", ":")),
        "BUILD_H2": c["build_h2_html"], "BUILD_SUB": E(c["build_sub"]),
    }
    out = re.sub(r"{{([A-Z0-9_]+)}}", lambda m: fills.get(m.group(1), m.group(0)), tpl)
    # Second pass: tokens that copy may carry ({{N}}, {{PHONE}}).
    globals_ = {"N": str(n_lists), "QUOTE": u(ct["quote_path"]), "B": B, "PHONE": E(ct["phone"]), "TEL": ct["tel"],
                "MAIL": E(ct["email"]), "LD": json.dumps(ld)}
    out = re.sub(r"{{([A-Z0-9_]+)}}", lambda m: globals_.get(m.group(1), m.group(0)), out)

    left = sorted(set(re.findall(r"{{[A-Z0-9_]+}}", out)))
    if left:
        fail(f"unfilled tokens {left}")
    for ch, label in BANNED.items():
        if ch in out:
            fail(f"{label} found in output; rewrite the copy in site.json")
    if re.search(r'href="http://', out):
        fail("http link found; every URL must be https")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site")
    ap.add_argument("--out")
    a = ap.parse_args()
    site_dir = pathlib.Path(a.site)
    out = build(site_dir)
    dest = pathlib.Path(a.out) if a.out else site_dir / "dist" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)
    print("wrote", dest, len(out), "bytes")


if __name__ == "__main__":
    main()
