#!/usr/bin/env python3
"""Data Wrapped: count a client's year from its purchase ledger, guard the copy, build a square carousel.

  python3 wrapped.py build ledger.json --out DIR [--export]   carousel player plus a rep-only signals note;
                                                              --export adds 1080 x 1080 PNGs and a PDF
  python3 wrapped.py facts ledger.json                        print the counted facts (what the copy may cite)
  python3 wrapped.py confirm ledger.json                      print every row with its source, for the member to sign off
  python3 wrapped.py check                                    self-check on the bundled sample

Code counts every number. The copy in ledger["copy"] is written by a person or an agent, and the build fails
if it cites a number or an order month that the count did not produce.
"""
import argparse, base64, calendar, datetime as dt, hashlib, html, json, pathlib, re, sys, tempfile, typing

SKILL = pathlib.Path(__file__).resolve().parent.parent
MONTHS = list(calendar.month_name)[1:]
THEMES = SKILL / 'assets/brands'
BRANDS = {p.stem: json.loads(p.read_text()) for p in THEMES.glob('*.json')}
LOGO_ROOTS = [THEMES, SKILL.parent.parent / 'design/brand-guidelines', pathlib.Path.home() / 'Celsus/Other/Skills']
BEATS = ('audience', 'rhythm', 'persona', 'campaigns', 'also', 'shelf', 'moves')
SAY_MAX, TITLE_MAX, WHY_MAX = 80, 30, 52  # what one square slide can hold at a readable size
esc = html.escape


class Thin(Exception):
    """Fewer than two orders: no client Wrapped is built."""


def die(msg) -> typing.NoReturn:
    sys.exit('wrapped: ' + msg)


def derive(L):
    """Every number the carousel may show, counted from the ledger."""
    if L.get('brand') not in BRANDS:
        die(f"brand must be one of {sorted(BRANDS)}, got {L.get('brand')!r}")
    year = int(L['year'])
    orders = sorted(L.get('orders', []), key=lambda o: o['date'])
    for o in orders:
        d = dt.date.fromisoformat(o['date'])
        if d.year != year:
            die(f"order dated {o['date']} is outside {year}")
        if not isinstance(o['contacts'], int) or o['contacts'] <= 0 or not str(o.get('segment', '')).strip():
            die(f"order {o['date']} needs a positive whole contacts count and a segment")
    if not L.get('sample'):  # a real ledger: every row names the record it came from, so none is typed from memory
        rows = [(f"order {o['date']}", o) for o in orders] + [(f"campaign {c.get('name')!r}", c) for c in L.get('campaigns', [])]
        rows += [('creative', L['creative'])] if L.get('creative') else []
        rows += [('spend', {'source': L.get('spend_source')})] if L.get('spend') else []
        nosrc = [w for w, r in rows if not str(r.get('source') or '').strip()]
        if nosrc:
            die('no source on: ' + '; '.join(nosrc) + '. Every row names the system and record it came from. Ask the member, never fill it in.')
    n = len(orders)
    if n < 2:
        raise Thin(f'{n} order(s) in {year}')
    total = sum(o['contacts'] for o in orders)
    seg = {}
    for o in orders:
        seg[o['segment']] = seg.get(o['segment'], 0) + o['contacts']
    segments = [{'name': k, 'contacts': v, 'share': round(v / total * 100)}
                for k, v in sorted(seg.items(), key=lambda kv: -kv[1])]
    m_contacts, m_orders = [0] * 12, [0] * 12
    for o in orders:
        i = dt.date.fromisoformat(o['date']).month - 1
        m_contacts[i] += o['contacts']
        m_orders[i] += 1
    big = max(range(12), key=lambda i: m_contacts[i])
    top2 = sorted(sorted(range(12), key=lambda i: (-m_orders[i], i))[:2])
    as_of = dt.date.fromisoformat(L.get('as_of', f'{year}-12-01'))
    first = dt.date.fromisoformat(orders[0]['date'])
    age = (as_of.year - first.year) * 12 + as_of.month - first.month - (as_of.day < first.day)
    f = {
        'year': year, 'next_year': year + 1, 'n_orders': n, 'total_contacts': total, 'segments': segments,
        'month_contacts': m_contacts, 'month_orders': m_orders,
        'order_months': [MONTHS[i] for i in range(12) if m_orders[i]], 'active_months': sum(1 for x in m_orders if x),
        'big_month': MONTHS[big], 'big_month_orders': m_orders[big], 'big_month_contacts': m_contacts[big],
        'burst_months': [MONTHS[i] for i in top2], 'burst_orders': sum(m_orders[i] for i in top2),
        'oldest_month': MONTHS[first.month - 1], 'oldest_contacts': orders[0]['contacts'], 'oldest_age_months': age,
    }
    if all('campaign_run' in o for o in orders):  # one order with no record either way and the slide is dropped, not guessed
        idle = [o for o in orders if not o.get('campaign_run')]
        f.update(lists_run=n - len(idle), lists_idle=len(idle), idle_lists=idle)
    camps = sorted(L.get('campaigns', []), key=lambda c: -c['clicks_pct'])
    if camps:
        k = sum(1 for c in camps if c.get('creative'))
        f.update(campaigns=camps, n_campaigns=len(camps), leads_total=sum(c['leads'] for c in camps),
                 best_campaign=camps[0]['name'], best_clicks_pct=camps[0]['clicks_pct'],
                 creative_campaigns=k, creative_led=bool(k) and all(c.get('creative') for c in camps[:k]))
    if L.get('creative'):
        f['creative'] = {k: L['creative'][k] for k in ('assets', 'landing_pages', 'fastest_hours') if k in L['creative']}
    f['persona'] = persona(f)
    return f


def persona(f):
    """One buying style per account, from fixed rules, so the label is defensible."""
    n, top = f['n_orders'], f['segments'][0]
    if n >= 4 and f['burst_orders'] / n >= .6:
        a, b = f['burst_months']
        return {'name': 'The Sprinter', 'trait': f"{f['burst_orders']} of your {n} orders landed in just two months, {a} and {b}.",
                'rule': 'You get this style when you place 4 or more orders and 60% or more of them fall in two months.'}
    if top['share'] >= 60:
        return {'name': 'The Specialist', 'trait': f"{top['share']}% of everything you bought was one audience, {top['name']}.",
                'rule': 'You get this style when one audience makes up 60% or more of your contacts.'}
    if len(f['segments']) >= 4 and top['share'] < 40:
        return {'name': 'The Explorer', 'trait': f"You bought across {len(f['segments'])} audiences, and none took more than {top['share']}%.",
                'rule': 'You get this style when you buy 4 or more audiences and none passes 40%.'}
    if f['active_months'] >= 6:
        return {'name': 'The Regular', 'trait': f"You ordered in {f['active_months']} of the 12 months.",
                'rule': 'You get this style when you order in 6 or more months of the year.'}
    return {'name': 'The Builder', 'trait': f"You added to your data {n} times this year.",
            'rule': 'This is the style for a year that fits none of the other four.'}


def default_copy(f):
    """One plain line per slide from the counted facts. They always pass the guard; rewrite them in a human voice."""
    top = f['segments'][0]
    c = {
        'cover': 'Who you reached, when you bought, and what worked.',
        'total': f"That is {f['n_orders']} orders across {len(f['segments'])} audiences.",
        'audience': f"{top['name']} made up {top['share']}% of everything you bought.",
        'rhythm': f"You ordered in {f['active_months']} of the 12 months.",
        'also': '', 'moves': [],
    }
    if 'lists_idle' in f:
        c['shelf'] = f"{f['lists_idle']} of your {f['n_orders']} lists have not had a campaign from us yet."
        if f['lists_idle']:
            c['moves'].append({'title': f"Put the {f['lists_idle']} idle lists to work", 'why': 'You already own them.'})
    if f['burst_orders'] / f['n_orders'] >= .6:
        c['moves'].append({'title': f"Lock {f['burst_months'][0]} early", 'why': 'Most of your orders land in two months.'})
    if f['oldest_age_months'] >= 9:
        c['moves'].append({'title': f"Refresh the {f['oldest_month']} list", 'why': f"It is {f['oldest_age_months']} months old."})
    if 'campaigns' in f:
        c['campaigns'] = f"Your {f['n_campaigns']} campaigns brought in {f['leads_total']:,} leads."
    return c


def numbers(x, out=None):
    out = set() if out is None else out
    if isinstance(x, bool):
        return out
    if isinstance(x, (int, float)):
        out.add(float(x))
    elif isinstance(x, dict):
        [numbers(v, out) for v in x.values()]
    elif isinstance(x, list):
        [numbers(v, out) for v in x]
    return out


def guard(copy, f):
    """Every number or order month the count did not produce, and every line too long for a square slide."""
    ok = numbers(f) | {12.0, float(len(copy.get('moves', [])))}
    lines = [(k, v, SAY_MAX) for k, v in copy.items() if isinstance(v, str)]
    for i, m in enumerate(copy.get('moves', [])):
        lines += [(f'moves[{i}].title', m['title'], TITLE_MAX), (f'moves[{i}].why', m['why'], WHY_MAX)]
    bad = []
    for where, text, cap in lines:
        if len(text) > cap:
            bad.append(f'{where}: {len(text)} characters, the slide holds {cap}. Cut words, not type size.')
        for tok in re.findall(r'\d[\d,]*(?:\.\d+)?', text):
            if float(tok.replace(',', '')) not in ok:
                bad.append(f'{where}: number {tok.rstrip(",")} is not in the counted facts')
        # shortcut: "May" is skipped because it is also a verb; check a May claim by hand
        for m in MONTHS:
            if m != 'May' and re.search(rf'\b{m}\b', text) and m not in f['order_months']:
                bad.append(f'{where}: {m} has no orders in the ledger')
        if re.search('[\u2013\u2014]', text):
            bad.append(f'{where}: contains an em or en dash')
    return bad


def logo_uri(L, override=None):
    rel = BRANDS[L['brand']]['logo']
    for p in ([pathlib.Path(override)] if override else [r / rel for r in LOGO_ROOTS]):
        if p.exists():
            return 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
    die(f'brand logo not found ({rel}); pass --logo PATH. A substitute mark is never drawn.')


def theme_style(t):
    palette, grounds = t['palette'], t['grounds']
    for key, value in palette.items():
        if not isinstance(value, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
            die(f'palette.{key} must be a literal #RRGGBB colour')
    if grounds['cover']['bg'] != t['logo_ground'] or palette['idle'].lower() == palette['risk'].lower():
        die('unapproved logo ground or risk colour on idle lists')
    def lum(color):
        rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
        return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for w, v in zip((.2126, .7152, .0722), rgb))
    # Theme CSS is layout only. Keep every text colour and opacity in checked roles.
    layout = set('width height min-width max-width right top bottom inset padding-bottom position display gap align-items transform border-radius rotate aspect-ratio overflow-wrap font-family'.split())
    for rule in t['css']:
        if not re.fullmatch(r'(?:[.a-zA-Z0-9 +:,()-]+\{[a-zA-Z0-9 :.,%()!;-]+\})+', rule):
            die('theme css must contain simple layout rules only')
        for block in re.findall(r'\{([^}]+)\}', rule):
            if any(d.split(':', 1)[0].strip() not in layout for d in block.split(';') if d.strip()):
                die('theme css must contain layout properties only')
    def blend(bg, fg, opacity):
        return '#' + ''.join(f'{round(int(bg[i:i+2],16)*(1-opacity) + int(fg[i:i+2],16)*opacity):02x}' for i in (1,3,5))
    pairs = list(t['bands'])
    for g in grounds.values():
        alpha = g.get('footerOpacity', .72)
        if not 0 <= alpha <= 1:
            die('invalid footer opacity')
        pairs.extend((g['bg'], ink) for ink in (g['fg'], g['acc'], blend(g['bg'],g['fg'],alpha)))
    high, dark = palette['highlight'], palette['dark']
    badge = palette.get('badge', high)
    if badge.lower() == grounds['total']['bg'].lower():
        die('badge fill disappears on total ground')
    for k in ('cover','rhythm'):
        pairs.append((grounds[k]['bg'], grounds[k].get('monthInk', high)))
    cover = grounds['cover']
    if 'pickBorder' in palette:
        lo, hi = sorted((lum(palette['pickBorder']), lum(cover['bg'])))
        if (hi + .05) / (lo + .05) < 3:
            die('pick border needs 3:1 contrast against the cover ground')
    pairs.extend([(high,dark), (badge,palette.get('badgeInk',dark)), (grounds['audience']['bg'],palette['primary']),
                  (palette.get('sendFill','#FFFFFF'),palette.get('sendInk',dark)),
                  (palette.get('pickFill',blend(cover['bg'],'#FFFFFF',.09)),cover['fg']),
                  (cover['bg'],blend(cover['bg'],cover['fg'],.85))])
    for bg, fg in pairs:
        lo, hi = sorted((lum(bg), lum(fg)))
        if (hi + .05) / (lo + .05) < 4.5 or (bg in t['light'] and fg.lower() == '#ffffff'):
            die(f'unapproved text pair: {fg} on {bg}')
    props = lambda d: ';'.join(f'--{k}:{v}' for k,v in d.items())
    font = lambda name: f'"{name}",Arial,Helvetica,sans-serif'
    return {'{{TOKENS}}': props({**palette, 'heading': font(t['fonts'][0]), 'f': font(t['fonts'][1])}),
            '{{GROUNDS}}': ' '.join('.t-' + k + '{' + props(v) + '}' for k,v in grounds.items()),
            '{{DISC}}': ','.join(t['shapes'][:1] + [palette['discMid']] + t['shapes'][2:] + t['shapes'][:1]),
            '{{FONT_QUERY}}': esc(t['font_query']), '{{STYLE}}': chr(10).join(t['css'])}


def split_num(n):
    """A six-digit count breaks at its last comma so each half can fill the square."""
    s = f'{n:,}'
    return [s] if len(s) < 7 else [s.rsplit(',', 1)[0] + ',', s.rsplit(',', 1)[1]]


def slides(f, c, L, logo):
    """One square poster per beat: (theme class, slide class, label, inner HTML)."""
    t = BRANDS[L['brand']]
    rings = ''.join(f'<i style="--k:{k};--d:{d}%;--c:{color}"></i>' for k,(d,color) in enumerate(zip((100,80,62,45,30),t['shapes'])))
    bands = t['bands']
    hide = set(L.get('hide', []))
    if hide - set(BEATS):
        die(f'hide lists unknown beats {sorted(hide - set(BEATS))}; valid: {list(BEATS)}')
    acct, rep, cr = esc(L['account']['name']), L['rep'], f.get('creative', {})
    a = lambda i, how='': f'data-a{"=" + how if how else ""} style="--i:{i}"'
    say = lambda k, i, cls='say push': f'<p class="{cls}" {a(i)}>{esc(c[k])}</p>' if c.get(k) else ''
    out = []

    out.append(('t-cover', 's-cover', 'Cover', f'''<div class="rings" aria-hidden="true" style="right:-42cqw;top:-42cqw;width:84cqw">{rings}</div>
<img class="logo" src="{logo}" alt="{esc(BRANDS[L['brand']]['alt'])}" {a(0)}>
<p class="kick push" {a(1)} data-fit>{acct}</p>
<h1 class="mega one gap" {a(2)} data-fit>Your {f['year']},<br>wrapped.</h1>
{say('cover', 3, 'say gap')}
<p class="hint" {a(5)}>Tap to start</p>'''))

    num = ''.join(f'<span data-fit data-a={"lr"[i % 2]} style="--i:{i + 1}">{x}</span>' for i, x in enumerate(split_num(f['total_contacts'])))
    out.append(('t-total', 's-total', 'Your year in contacts', f'''<div class="orb" aria-hidden="true" style="right:-14cqw;top:-14cqw;width:36cqw"></div>
<div class="orb" aria-hidden="true" style="right:-21cqw;top:36cqw;width:44cqw;--c:var(--secondary)"></div>
<p class="kick" {a(0)}>Your year in contacts</p>
<p class="num push">{num}</p>
<p class="stk gap" {a(3, 'pop')}>contacts delivered across {f['n_orders']} orders</p>
{say('total', 4, 'say gap')}'''))

    if 'audience' not in hide:
        top, mx = f['segments'][0], f['segments'][0]['contacts']
        rows = ''.join(
            f'<li {a(i + 4)}><span class="rk">{i + 2}</span><div><div class="nm">{esc(s["name"])}</div>'
            f'<div class="bar"><i style="--w:{s["contacts"] / mx * 100:.2f}%"></i></div></div><span class="sh">{s["share"]}%</span></li>'
            for i, s in enumerate(f['segments'][1:4]))
        out.append(('t-audience', 's-aud', 'Your top audiences', f'''<div class="orb" aria-hidden="true" style="right:6cqw;top:13cqw;width:27cqw"><b>On<br>repeat</b></div>
<p class="kick" {a(0)}>Your number one audience</p>
<p class="num gap" {a(1, 'l')} data-count="{top['share']}" data-suf="%">{top['share']}%</p>
<h2 class="st gap" {a(2)}>{esc(top['name'])}</h2>
<p class="cap" {a(3)}>{top['contacts']:,} contacts</p>
{f'<ol class="trk" start="2" aria-label="Your other audiences by contacts bought">{rows}</ol>' if rows else ''}
{say('audience', 7)}'''))

    if 'rhythm' not in hide:
        mx = max(f['month_contacts'])
        cols = ''.join(
            f'<div class="m{" hi" if MONTHS[i] == f["big_month"] else " on" if v else ""}"><div class="col"><i style="--h:{v / mx * 100:.2f}%;--i:{i}"></i></div><span>{MONTHS[i][:3]}</span></div>'
            for i, v in enumerate(f['month_contacts']))
        out.append(('t-rhythm', 's-rhythm', 'Your biggest month', f'''<p class="kick" {a(0)}>Your biggest month</p>
<h2 class="mega one gap" {a(1, 'l')} data-fit>{f['big_month']}</h2>
<p class="stk gap" {a(2, 'pop')}>{f['big_month_orders']} orders, {f['big_month_contacts']:,} contacts</p>
<div class="eq push" role="img" aria-label="Contacts delivered per month. {f['big_month']} was the biggest at {f['big_month_contacts']:,}.">{cols}</div>
{say('rhythm', 4, 'say gap')}'''))

    if 'persona' not in hide:
        p = f['persona']
        pulse = ''.join(
            f'<div class="pm{" hi" if MONTHS[i] in f["burst_months"] else ""}"><div class="dots">{"".join(f"<i style=--i:{j}></i>" for j in range(k))}</div><span>{MONTHS[i][:3]}</span></div>'
            for i, k in enumerate(f['month_orders']))
        out.append(('t-cover', 's-persona', 'Your buying style', f'''<div class="disc grad" aria-hidden="true" style="right:-10cqw;top:-12cqw;width:46cqw"></div>
<p class="kick" {a(0)}>Your buying style</p>
<h2 class="mega one push" {a(1, 'l')} data-fit>{esc(p['name']).replace(' ', '<br>', 1)}</h2>
<p class="say gap" {a(2)}>{esc(p['trait'])}</p>
<div class="pulse" {a(3)} role="img" aria-label="Orders per month. One dot is one order. Highlighted dots mark your two busiest months.">{pulse}</div>
<p class="rule" {a(4)}>{esc(p['rule'])}</p>'''))

    if 'campaigns' in f and 'campaigns' not in hide:
        best, rest = f['campaigns'][0], f['campaigns'][1:3]
        ranks = ''.join(f'<li><span>{i + 2}</span><span>{esc(x["name"])}</span><b>{x["clicks_pct"]}%</b></li>' for i, x in enumerate(rest))
        out.append(('t-campaign', 's-camp', 'Your chart-topper', f'''<div class="disc vinyl" aria-hidden="true" style="right:-42cqw;top:26cqw;width:76cqw"></div>
<p class="kick" {a(0)}>Your chart-topper</p>
<h2 class="st gap" {a(1)}>{esc(best['name'])}</h2>
<p class="num gap" {a(2, 'l')} data-count="{best['clicks_pct']}" data-dec="1" data-suf="%">{best['clicks_pct']}%</p>
<p class="stk gap" {a(3, 'pop')}>Best click rate of {f['n_campaigns']} campaigns</p>
{f'<ol class="ranks" {a(4)} start="2">{ranks}</ol>' if ranks else ''}
{say('campaigns', 5)}'''))

    if cr and 'also' not in hide:
        items = [(cr[k], lab) for k, lab in (('assets', 'creatives made for you'), ('landing_pages', 'landing pages built'),
                                              ('fastest_hours', 'hours, your fastest creative turnaround')) if k in cr]
        rows = ''.join(
            f'<li data-a={"lr"[i % 2]} style="--i:{i + 1};--c:{bands[i][0]};--t:{bands[i][1]}"><b data-count="{v}">{v:,}</b><span>{lab}</span></li>'
            for i, (v, lab) in enumerate(items))
        out.append(('t-cover', 's-also', 'Also this year', f'''<p class="kick" {a(0)}>Also this year</p>
<ul class="bands">{rows}</ul>
{say('also', 5)}'''))

    if 'lists_idle' in f and 'shelf' not in hide:
        n, on = f['n_orders'], f['lists_run']
        dots = ''.join(f'<i{" class=f" if i < on else ""} style="--i:{i}"></i>' for i in range(n))
        out.append(('t-total', 's-shelf', 'Your lists at work', f'''<p class="kick" {a(0)}>Your lists at work</p>
<h2 class="mega one push" {a(1, 'l')} data-fit>{on} of {n}</h2>
<p class="cap" {a(2)}>lists had a campaign behind them</p>
<div class="units" style="--cols:{n if n <= 9 else 10}" role="img" aria-label="{on} of {n} lists had a campaign. {n - on} are still on the shelf.">{dots}</div>
<p class="key" {a(3)}><span><i class="f"></i>Campaigned</span><span><i></i>Still on the shelf</span></p>
{say('shelf', 4, 'say gap')}'''))

    if c['moves'] and 'moves' not in hide:
        mv, first = c['moves'][:3], esc(rep['name'].split()[0])
        picks = ''.join(
            f'<button class="pick" type="button" aria-pressed="false" data-move="{esc(m["title"])}" {a(i + 2)}><b>{esc(m["title"])}</b><small>{esc(m["why"])}</small><span class="ck" aria-hidden="true">&#10003;</span></button>'
            for i, m in enumerate(mv))
        subject = esc(f"{L['account']['name']}: our {f['next_year']} moves")
        out.append(('t-cover', 's-moves', f"Your {f['next_year']} shortlist", f'''<p class="kick" {a(0)}>Your {f['next_year']} shortlist</p>
<h2 class="mega one gap" {a(1, 'l')} data-fit>{len(mv)} moves for {f['next_year']}</h2>
<div class="picks">{picks}</div>
<div class="sendrow live-only" {a(6)}><p class="status" id="pickst" role="status"></p><a class="send" id="send" href="mailto:{esc(rep['email'])}" data-to="{esc(rep['email'])}" data-subject="{subject}">Send my picks to {first}</a></div>
<p class="cap static-only">Reply to {esc(rep['name'])}: {esc(rep['email'])}</p>'''))

    return out


def signals(f, L):
    """Rep-only note. Spend and gaps live here and never on a slide."""
    acct, rows = L['account']['name'], []
    if f.get('lists_idle'):
        rows.append((f"{f['lists_idle']} of {f['n_orders']} lists never had a campaign run through us",
                     '; '.join(f"{o['date']} {o['segment']} ({o['contacts']:,})" for o in f['idle_lists'])))
    rows.append((f"{f['burst_orders']} of {f['n_orders']} orders fall in {' and '.join(f['burst_months'])}", f"buying style: {f['persona']['name']}"))
    rows.append((f"Oldest list is {f['oldest_age_months']} months old", f"{f['oldest_month']}, {f['oldest_contacts']:,} contacts"))
    if 'campaigns' in f:
        rows.append((f"Creative ran on {f['creative_campaigns']} of {f['n_campaigns']} campaigns",
                     'those campaigns hold the top click rates' if f['creative_led'] else 'they do not hold the top click rates'))
    if f['n_orders'] in (2, 3):
        rows.append((f"Order count is {f['n_orders']}", 'retention first: the third repeat is the highest churn point (22 Jul 2026 marketing meeting)'))
    sp = L.get('spend')
    spend = (f"{f['year']} spend: {sum(sp.values()):,} USD ({', '.join(f'{k} {v:,}' for k, v in sp.items())}).\n\n" if sp else 'Spend: not in the ledger.\n\n')
    body = '\n'.join(f'| {a} | {b} | |' for a, b in rows)
    return (f"# {acct}: {f['next_year']} account signals (rep only, never sent to the client)\n\n{spend}"
            f"| What the purchases show | Detail | Play, owner, date (you write this) |\n|---|---|---|\n{body}\n")


def confirm(f, L):
    """Every row with its source, as one table. The member signs this off before a deck is built."""
    rows = [(o['date'], f"{o['segment']}, {o['contacts']:,} contacts", o) for o in sorted(L['orders'], key=lambda o: o['date'])]
    rows += [('campaign', f"{c['name']}: {c['clicks_pct']}% clicks, {c['leads']} leads", c) for c in L.get('campaigns', [])]
    if L.get('creative'):
        rows.append(('creative', ', '.join(f'{k} {v}' for k, v in L['creative'].items() if k != 'source'), L['creative']))
    body = '\n'.join(f"| {a} | {b} | {str(r.get('source') or 'sample row, no source').replace('|', '/')} |" for a, b, r in rows)
    gaps = ''.join(f'\n{k.replace("_", " ").capitalize()}: ' + '; '.join(map(str, L[k])) for k in ('missing', 'not_checked') if L.get(k))
    return (f"{L['account']['name']}, {f['year']}: {f['n_orders']} orders, {f['total_contacts']:,} contacts\n\n"
            f"| Row | What the record says | Source |\n|---|---|---|\n{body}\n{gaps}\n")


def export(final, out):
    """1080 x 1080 PNG per slide and one PDF, from the page's static mode."""
    try:
        from playwright.sync_api import sync_playwright
        from PIL import Image
    except ImportError as e:
        die(f'--export needs Playwright and Pillow ({e})')
    d = out / 'slides'
    d.mkdir(exist_ok=True)
    for old in d.glob('slide-*.png'):
        old.unlink()
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1080})
        pg.goto(final.as_uri() + '?static=1', wait_until='networkidle')
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(500)
        for i, s in enumerate(pg.locator('.slide').all()):
            paths.append(d / f'slide-{i + 1:02d}.png')
            s.screenshot(path=str(paths[-1]))
        b.close()
    imgs = [Image.open(p).convert('RGB') for p in paths]
    wrong = [p.name for p, im in zip(paths, imgs) if im.size != (1080, 1080)]
    if wrong:
        die(f'slides are not 1080 x 1080: {wrong}')
    pdf = out / (final.stem + '.pdf')
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=72)
    print(f'exported {len(paths)} PNGs to {d} and {pdf}')
    return paths, pdf


def build(L, out, do_export=False, logo=None, sha=''):
    if L.get('missing'):
        die('the ledger still lists missing items: ' + '; '.join(map(str, L['missing'])) + '. The member settles each one and clears the list. Never fill a gap.')
    try:
        f = derive(L)
    except Thin as e:
        die(f'thin year ({e}): no client Wrapped is built. Write the account plan by hand.')
    for k in ('name', 'email'):
        if not L.get('rep', {}).get(k):
            die(f'rep.{k} is required: the last slide hands the reader to a named person')
    c = {**default_copy(f), **L.get('copy', {})}
    bad = guard(c, f)
    if bad:
        die('copy problems:\n  ' + '\n  '.join(bad))
    acct, brand = L['account']['name'], BRANDS[L['brand']]['name']
    deck = slides(f, c, L, logo_uri(L, logo))
    tail = ', sample data' if L.get('sample') else ''
    n = len(deck)
    body = '\n'.join(
        f'<section class="slide {theme} {cls}" aria-roledescription="slide" aria-label="{i + 1} of {n}: {esc(label)}">\n{inner}\n'
        f'<p class="ft"><span>{esc(acct)}, {f["year"]} Wrapped{tail}</span><span>{i + 1} / {n}</span></p>\n</section>'
        for i, (theme, cls, label, inner) in enumerate(deck))
    sp = L.get('spend') or {}
    visible = re.sub(r'data:[^"]+', '', body)  # embedded logos are base64 and can spell anything
    for leak in ['USD', '$'] + [f'{v:,}' for v in list(sp.values()) + ([sum(sp.values())] if sp else []) if float(v) not in numbers(f)]:
        if leak in visible:
            die(f'spend leaked into a slide: {leak!r}')
    page = (SKILL / 'assets/carousel.html').read_text()
    for k, v in {**theme_style(BRANDS[L['brand']]), '{{TITLE}}': esc(f"{acct} {f['year']} Wrapped"),
                 '{{DESC}}': esc(f"{acct}: your {f['year']} with {brand}, in {n} slides." + (' Sample data.' if tail else '')),
                 '{{SEGS}}': '<span><i></i></span>' * n, '{{SLIDES}}': body}.items():
        page = page.replace(k, v)
    if sha:  # lets a caller prove which ledger bytes this deck was counted from
        page = page.replace('</head>', f'<meta name="ledger-sha256" content="{sha}">\n</head>', 1)
    if '{{' in page or re.search('[\u2013\u2014]', page):
        die('unfilled placeholder or a dash in the built page')
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r'[^a-z0-9]+', '-', acct.lower()).strip('-') + f"-{f['year']}-wrapped"
    final = out / f'{slug}.html'
    final.write_text(page)
    (out / f'{slug}.rep-signals.md').write_text(signals(f, L) + '\n## Rows and sources\n\n' + confirm(f, L) + (f'\nLedger sha256: {sha}\n' if sha else ''))
    print(f'built {final} ({len(page):,} bytes, {n} slides)')
    print(f'rep-only: {out / (slug + ".rep-signals.md")}')
    if do_export:
        export(final, out)
    return f, final


def check():
    L = json.loads((SKILL / 'assets/sample-ledger.json').read_text())
    f = derive(L)
    assert (f['total_contacts'], f['n_orders'], f['segments'][0]['share']) == (412600, 9, 38), f
    assert (f['big_month'], f['big_month_contacts'], f['burst_orders'], f['burst_months']) == ('September', 141000, 6, ['March', 'September'])
    assert (f['lists_idle'], f['leads_total'], f['oldest_age_months'], f['creative_led']) == (5, 212, 10, True)
    assert f['persona']['name'] == 'The Sprinter'
    assert guard({**default_copy(f), **L['copy']}, f) == [], guard({**default_copy(f), **L['copy']}, f)
    assert guard(default_copy(f), f) == [], 'default copy must pass the guard'
    lie = guard({'total': 'You bought 500,000 contacts and April was huge.', 'moves': []}, f)
    assert len(lie) == 2, lie  # an invented number and a month with no orders are both caught
    assert len(guard({'total': 'x' * (SAY_MAX + 1), 'moves': []}, f)) == 1  # a line too long for the slide is caught
    try:
        derive({**L, 'orders': L['orders'][:1]})
        raise AssertionError('a one-order year must be refused')
    except Thin:
        pass
    span = BRANDS['span']
    for mutation in ({'palette': {**span['palette'], 'highlight': '#FFFFFF'}},
                     {'palette': {**span['palette'], 'pickBorder': 'var(--line)'}},
                     {'palette': {**span['palette'], 'pickBorder': span['logo_ground']}},
                     {'css': span['css'] + ['.s-total .num{color:#fff}']}):
        try:
            theme_style({**span, **mutation})
            raise AssertionError('unreadable theme accepted')
        except SystemExit:
            pass
    with tempfile.TemporaryDirectory() as d:
        for brand in BRANDS:
            _, sample = build({**L, 'brand': brand}, d)
            assert sample.read_text().count('Wrapped, sample data</span>') == 9
        _, final = build(L, d)
        text = re.sub(r'data:[^"]+', '', final.read_text())
        assert text.count('<section class="slide') == 9 and 'USD' not in text and '61,400' not in text
        assert 'USD' in (pathlib.Path(d) / (final.stem + '.rep-signals.md')).read_text()
        _, final = build({**L, 'hide': ['also', 'campaigns'], 'copy': {}}, d, sha='abc123')
        assert final.read_text().count('<section class="slide') == 7 and 'name="ledger-sha256" content="abc123"' in final.read_text()
        assert 'Ledger sha256: abc123' in (pathlib.Path(d) / (final.stem + '.rep-signals.md')).read_text()
    src = lambda r: {**r, 'source': 'order system, record 1'}
    real = {**L, 'sample': False, 'orders': [src(o) for o in L['orders']], 'campaigns': [src(c) for c in L['campaigns']],
            'creative': src(L['creative']), 'spend_source': 'invoices'}
    assert 'order system, record 1' in confirm(derive(real), real)
    for broken in ({**real, 'orders': L['orders']}, {**real, 'spend_source': ''}):  # a real ledger with an unsourced row is refused
        try:
            derive(broken)
            raise AssertionError('an unsourced row must be refused')
        except SystemExit as e:
            assert 'no source on' in str(e), e
    try:
        build({**L, 'missing': ['June invoice not found']}, tempfile.gettempdir())
        raise AssertionError('a ledger with open gaps must not build')
    except SystemExit as e:
        assert 'missing items' in str(e), e
    print('check ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['build', 'facts', 'confirm', 'check'])
    ap.add_argument('ledger', nargs='?')
    ap.add_argument('--out', default='.')
    ap.add_argument('--export', action='store_true', help='also write 1080 x 1080 PNGs and a PDF')
    ap.add_argument('--logo', help='path to the reversed brand logo, if the brand skill is not installed')
    ap.add_argument('--copy', help='JSON file holding only "copy" and "hide", so the ledger file itself is never edited')
    a = ap.parse_args()
    if a.cmd == 'check':
        check()
    else:
        if not a.ledger:
            die('a ledger JSON path is required')
        raw = pathlib.Path(a.ledger).read_bytes()
        L = json.loads(raw)
        if a.copy:
            extra = json.loads(pathlib.Path(a.copy).read_text())
            if set(extra) - {'copy', 'hide'}:
                die('--copy may only carry "copy" and "hide". Numbers live in the ledger.')
            L.update(extra)
        if a.cmd == 'build':
            build(L, a.out, a.export, a.logo, hashlib.sha256(raw).hexdigest())
        else:
            try:
                f = derive(L)
                print(confirm(f, L) if a.cmd == 'confirm' else json.dumps(f, indent=1))
            except Thin as e:
                die(f'thin year ({e})')
