# Executive one-pager gate: fold, length, overflow, dashes, page errors, answerable asks, headline chain.
# usage: python3 measure.py <file.html> [--shots]    exits 1 when a check fails
import sys, re
from playwright.sync_api import sync_playwright

path = sys.argv[1]; shots = '--shots' in sys.argv
html = open(path, encoding='utf-8').read()
if '<html' not in html.lower():  # artifact-style fragment: wrap like the publisher does
    html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + html + '</body></html>'
dashes = len(re.findall('[\u2013\u2014]', html))
fails = [f'dashes {dashes}'] if dashes else []
out, page = [], None
with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:  # bundled browser missing: the gate is about the page, not the install
        b = p.chromium.launch(channel='chrome')
    for w, h, theme in [(390, 844, 'light'), (1440, 900, 'light'), (390, 844, 'dark')]:
        pg = b.new_page(viewport={'width': w, 'height': h}, color_scheme=theme)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.set_content(html, wait_until='networkidle')
        r = pg.evaluate('''() => {
          const txt=e=>e.textContent.trim().replace(/\\s+/g,' ');
          const f=[...document.querySelectorAll('[data-fold]')].map(e=>{const b=e.getBoundingClientRect();return {t:txt(e).slice(0,40),ok:b.bottom<=innerHeight&&b.height>0}});
          return {H:document.documentElement.scrollHeight,over:document.documentElement.scrollWidth>innerWidth,fold:f,
            asks:[...document.querySelectorAll('[data-ask]')].map(a=>({t:txt(a.querySelector('h1,h2,h3,h4')||a).slice(0,60),replies:a.querySelectorAll('[data-reply]').length})),
            chain:[...document.querySelectorAll('h1,h2')].map(txt)};}''')
        miss = [x['t'] for x in r['fold'] if not x['ok']]
        out.append(f"{w}px {theme}: height {r['H']}px, overflow {'YES' if r['over'] else 'no'}, fold {len(r['fold'])-len(miss)}/{len(r['fold'])}" + (f" MISSING {miss}" if miss else '') + (f", page errors {errs}" if errs else ''))
        if r['over']: fails.append(f'overflow at {w} {theme}')
        if miss and w == 390: fails.append(f'fold at 390 {theme}: {miss}')
        if errs: fails.append(f'page errors at {w} {theme}')
        page = page or r
        if shots:
            pg.screenshot(path=f'shot-{w}-{theme}-top.png')
            if theme == 'light': pg.screenshot(path=f'shot-{w}-{theme}-full.png', full_page=True)
        pg.close()
    b.close()
print('\n'.join(out)); print(f'dashes {dashes}')
# rule 17: an ask the reader cannot answer from the page is a failed ask
if not page['asks']:
    print('asks 0: mark each ask with data-ask, or confirm this is an FYI page')
for a in page['asks']:
    print(f"ask: {a['t']} | reply controls {a['replies']}")
    if not a['replies']: fails.append(f"ask with no reply control: {a['t']}")
# headline chain: read these alone, top to bottom. They must make the argument without the body.
print('headline chain:'); print('\n'.join('  ' + c for c in page['chain']))
print('FAIL: ' + '; '.join(fails) if fails else 'PASS (heights are printed, not judged: check them against the budget for the mode)')
sys.exit(1 if fails else 0)
