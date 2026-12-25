#!/usr/bin/env python3
"""Build a count hero landing page from templates/count-hero/template.html and a JSON config.

Usage:
  python scripts/build_count_hero.py templates/count-hero/example-config.json out/index.html

The page draws exactly `count` dots, one per record, so the number in the headline is shown to scale.
Every figure and claim in the config must come from the live site or the client. Mark anything unchecked
in `footer_note`. The script refuses to write a page that still has an empty token or a long dash.
"""
import base64, html, json, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "templates", "count-hero", "template.html")
FONT_URLS = {
    "sans": ("Geist", "https://cdn.jsdelivr.net/npm/@fontsource-variable/geist/files/geist-latin-wght-normal.woff2"),
    "mono": ("Geist Mono", "https://cdn.jsdelivr.net/npm/@fontsource-variable/geist-mono/files/geist-mono-latin-wght-normal.woff2"),
}
CHECK = '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7.5l3 3 7-7" stroke="currentColor" stroke-width="1.8"/></svg>'


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def font_css(cfg, base):
    out = []
    for key, (family, url) in FONT_URLS.items():
        data = None
        local = (cfg.get("fonts") or {}).get(key)
        if local:
            data = b64(os.path.join(base, local))
        else:
            try:
                data = base64.b64encode(urllib.request.urlopen(url, timeout=20).read()).decode()
            except Exception as e:  # offline build: fall back to system fonts
                print(f"warning: could not fetch {family} ({e}); the page will use system fonts", file=sys.stderr)
        if data:
            out.append(f'@font-face{{font-family:"{family}";font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,{data}) format("woff2")}}')
    return "\n".join(out)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    cfg_path, out_path = sys.argv[1], sys.argv[2]
    base = os.path.dirname(os.path.abspath(cfg_path))
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    e = html.escape
    count = int(cfg["count"])
    count_text = f"{count:,}"
    logo = cfg.get("logo")
    if logo:
        ext = os.path.splitext(logo)[1].lstrip(".").lower().replace("svg", "svg+xml").replace("jpg", "jpeg")
        logo_uri = f"data:image/{ext};base64,{b64(os.path.join(base, logo))}"
    else:  # a plain wordmark so the page never shows a broken image
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="260" height="54"><text x="0" y="36" font-family="system-ui,sans-serif" font-size="24" font-weight="600" fill="#fff">{e(cfg["brand"])}</text></svg>'
        logo_uri = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
    theme = cfg.get("theme") or {}
    theme_css = ":root{" + "".join(f"--{k}:{v};" for k, v in theme.items()) + "}" if theme else ""
    chips = "".join(
        f'<button type="button" class="chip" aria-pressed="{"true" if i == 0 else "false"}">{CHECK}{e(c)}</button>'
        for i, c in enumerate(cfg["chips"])
    )
    stats = "".join(f"<div><b>{e(s[0])}</b><span>{e(s[1])}</span></div>" for s in cfg["stats"])
    steps = "".join(
        f'<div class="reveal" style="--i:{i}"><span class="mono">{i + 1:02d} {e(s[0])}</span><b>{e(s[1])}</b><p>{e(s[2])}</p></div>'
        for i, s in enumerate(cfg["proof_steps"])
    )
    faq = cfg["faq"]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Dataset", "name": cfg["list_name"], "description": cfg["meta_description"], "url": cfg["page_url"],
             "creator": {"@type": "Organization", "name": cfg["brand"]}},
            {"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ],
    }
    tokens = {
        "PAGE_TITLE": e(cfg["page_title"]), "META_DESCRIPTION": e(cfg["meta_description"]), "BRAND": e(cfg["brand"]),
        "COUNT": str(count), "COUNT_TEXT": count_text, "EYEBROW": e(cfg["eyebrow"]),
        "H1_PLAIN": e(cfg["h1_plain"]), "H1_ACCENT": e(cfg["h1_accent"]), "LEDE": e(cfg["lede"]),
        "FORM_NOTE": e(cfg["form_note"]), "CHIPS_HTML": chips, "STATS_HTML": stats,
        "RECORD_HEADING": e(cfg["record_heading"]), "RECORD_SUB": e(cfg["record_sub"]),
        "PROOF_SENTENCE_HTML": cfg["proof_sentence_html"], "STEPS_HTML": steps,
        "RELATED_HEADING": e(cfg["related_heading"]), "RELATED_SUB": e(cfg["related_sub"]),
        "CLOSING_LINE": e(cfg["closing_line"]), "FOOTER_NOTE": e(cfg["footer_note"]),
        "HOME_URL": e(cfg["home_url"]), "ALL_LISTS_URL": e(cfg["all_lists_url"]), "LIST_BASE_URL": cfg["list_base_url"],
        "EMAIL": e(cfg["email"]), "PHONE_TEXT": e(cfg["phone_text"]), "PHONE_DIGITS": re.sub(r"\D", "", cfg["phone_text"]),
        "FIELDS_JSON": json.dumps(cfg["fields"]), "USES_JSON": json.dumps(cfg["uses"]),
        "LISTS_JSON": json.dumps(cfg["related_lists"]), "FAQ_JSON": json.dumps(faq), "JSONLD": json.dumps(ld),
        "LOGO_DATA_URI": logo_uri, "THEME_CSS": theme_css, "FONT_FACE_CSS": font_css(cfg, base),
    }
    page = open(TEMPLATE, encoding="utf-8").read()
    for k, v in tokens.items():
        page = page.replace("{{" + k + "}}", v)
    left = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", page)))
    if left:
        sys.exit(f"unfilled tokens: {left}")
    if re.search("[\u2013\u2014\u00a7]", page):
        sys.exit("the page contains a long dash or a section sign; fix the config")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)) or ".", exist_ok=True)
    open(out_path, "w", encoding="utf-8").write(page)
    print(f"wrote {out_path}: {len(page):,} bytes, {count_text} dots")


if __name__ == "__main__":
    main()
