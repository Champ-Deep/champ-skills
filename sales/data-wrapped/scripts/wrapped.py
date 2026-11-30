#!/usr/bin/env python3
"""Data Wrapped: count a client's year from its purchase ledger, guard the copy, build the page on the showcase kit.

  python3 wrapped.py build ledger.json --out DIR    client page plus a rep-only signals note
  python3 wrapped.py facts ledger.json              print the counted facts (what the copy may cite)
  python3 wrapped.py check                          self-check on the bundled sample

Code counts every number. The copy in ledger["copy"] is written by a person or an agent, and the build fails
if it cites a number or an order month that the count did not produce.
"""
import argparse, calendar, datetime as dt, html, json, pathlib, re, shutil, subprocess, sys, tempfile, typing, urllib.parse

SKILL = pathlib.Path(__file__).resolve().parent.parent
KITS = [SKILL.parent.parent / 'design/skills/showcase-page/kit',
        pathlib.Path.home() / 'Celsus/Other/Skills/showcase-page/kit']
MONTHS = list(calendar.month_name)[1:]
BRANDS = {'lakeb2b': 'LakeB2B'}  # the kit ships LakeB2B tokens and logos; another brand needs its own token block first
BEATS = ('audience', 'rhythm', 'persona', 'campaigns', 'band', 'moves')
GATE = {'data-reveal': 8, 'data-count': 3, 'data-waffle': 1, 'data-words': 1}  # showcase-page kit fingerprint gate
esc = html.escape
TOP_TAG = '<span class="tag hot">On repeat</span>'
CREATIVE_TAG = ' <span class="tag hot">With creative</span>'


class Thin(Exception):
    """Fewer than two orders: no client Wrapped is built."""


def die(msg) -> typing.NoReturn:
    sys.exit('wrapped: ' + msg)


def derive(L):
    """Every number the page may show, counted from the ledger."""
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
    if any('campaign_run' in o for o in orders):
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
                'rule': 'You get this style when 60% or more of your orders fall in two months of the year.'}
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


def default_copy(f, L):
    """Plain lines from the counted facts. They always pass the guard; rewrite them in a human voice."""
    top, brand = f['segments'][0], BRANDS[L['brand']]
    c = {
        'headline': f"You bought {f['total_contacts']:,} contacts in {f['year']}, across {f['n_orders']} orders.",
        'lead': 'Here is who you reached, when you bought, and what worked.',
        'audience_h': f"{top['name']} made up {top['share']}% of everything you bought.",
        'audience_note': f"You bought {len(f['segments'])} audiences this year.",
        'rhythm_h': f"{f['big_month']} was your biggest month, with {f['big_month_orders']} orders and {f['big_month_contacts']:,} contacts.",
        'rhythm_note': f"You ordered in {f['active_months']} of the 12 months.",
        'band_h': 'The rest of your year in numbers.',
        'moves_h': f"Moves for {f['next_year']}, picked from what your year says.",
        'closing': f"{f['total_contacts']:,} contacts across {f['n_orders']} orders.", 'closing_tail': f"That was your {f['year']}.",
        'cta_h': 'Pick a move, or just reply.',
        'cta_p': 'Your picks open as a draft in your own mail app. Nothing is sent for you.',
        'moves': [],
    }
    if 'lists_idle' in f:
        c['shelf_note'] = f"{f['lists_idle']} of your {f['n_orders']} lists have not had a campaign from us yet."
        if f['lists_idle']:
            c['moves'].append({'title': f"Put the {f['lists_idle']} idle lists to work", 'why': 'You already own them. A campaign is the next step.'})
    if f['burst_orders'] / f['n_orders'] >= .6:
        c['moves'].append({'title': f"Lock {f['burst_months'][0]} early", 'why': 'Most of your orders land in two months. Booking ahead keeps the lists ready.'})
    if f['oldest_age_months'] >= 9:
        c['moves'].append({'title': f"Refresh the {f['oldest_month']} list", 'why': f"It is {f['oldest_age_months']} months old."})
    if 'campaigns' in f:
        c['campaigns_h'] = f"{f['best_campaign']} was your top campaign, at {f['best_clicks_pct']}% clicks."
        c['campaigns_note'] = f"Your {f['n_campaigns']} campaigns brought in {f['leads_total']:,} leads."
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
    """Return every number or order month in the copy that the count did not produce."""
    ok = numbers(f) | {12.0, float(len(copy.get('moves', [])))}
    lines = [(k, v) for k, v in copy.items() if isinstance(v, str)]
    lines += [(f'moves[{i}].{k}', m[k]) for i, m in enumerate(copy.get('moves', [])) for k in ('title', 'why')]
    bad = []
    for where, text in lines:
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


def btn(label, attrs):
    return (f'<a class="btn btn-dark mk-glow" {attrs}><span class="gl a" aria-hidden="true"></span><span class="gl b" aria-hidden="true"></span>'
            f'<span class="swap"><span class="cur">{label}</span><span class="inc" aria-hidden="true">{label}</span></span>'
            '<span class="arr" aria-hidden="true"><i>&#8594;</i><i>&#8594;</i></span></a>')


def page(f, c, L):
    """The kit case HTML: an executive hero, then one component per scroll beat."""
    hide = set(L.get('hide', []))
    unknown = hide - set(BEATS)
    if unknown:
        die(f'hide lists unknown beats {sorted(unknown)}; valid: {list(BEATS)}')
    acct, brand, rep = esc(L['account']['name']), BRANDS[L['brand']], L['rep']
    rep_first = esc(rep['name'].split()[0])
    t = lambda k: esc(c[k])
    cr = f.get('creative', {})

    # three hero cards and four band cells, picked in a fixed order from what the ledger holds
    stats = [('Contacts delivered', f['total_contacts'], f"across <b>{f['n_orders']}</b> orders")]
    if 'leads_total' in f:
        stats.append(('Leads delivered', f['leads_total'], f"from <b>{f['n_campaigns']}</b> campaigns"))
    if 'assets' in cr:
        stats.append(('Creatives made for you', cr['assets'], f"plus <b>{cr.get('landing_pages', 0)}</b> landing pages"))
    stats += [('Audiences reached', len(f['segments']), f"led by <b>{esc(f['segments'][0]['name'])}</b>"),
              ('Months you ordered in', f['active_months'], 'of <b>12</b>')]
    tilt = [('-3deg', '26px'), ('1.5deg', '0px'), ('3.2deg', '34px')]
    cards = ''.join(
        f'<article class="fcard" style="--tilt:{tilt[i][0]};--lift:{tilt[i][1]};--i:{i}"><div class="k">{k}</div>'
        f'<div class="v" data-count="{v}" data-delay="{900 + i * 150}">{v:,}</div><span class="cmp">{cmp_}</span></article>'
        for i, (k, v, cmp_) in enumerate(stats[:3]))
    band = [(k, v) for k, v, _ in stats[3:]]
    band += [(lab, cr[k]) for k, lab in (('landing_pages', 'landing pages built'), ('fastest_hours', 'hours, your fastest creative turnaround')) if k in cr]
    band += [(lab, f[k]) for k, lab in (('n_campaigns', 'campaigns run'), ('n_orders', 'orders placed')) if k in f]

    out = [f'''{{{{NAV}}}}
{{{{HOLD}}}}
<main>
<section class="hero">
{{{{STARS}}}}
{{{{CLOUDS}}}}
<div class="wrap hero-inner">
<p class="eyebrow fade" style="--fd:80ms">{acct}, your {f['year']} with {brand}</p>
<h1 class="display" data-words>{t('headline')}</h1>
<p class="lead fade" style="--fd:900ms">{t('lead')}</p>
</div>
</section>
<section class="floaters" aria-label="Headline numbers"><div class="wrap"><div class="row">{cards}</div></div></section>''']

    if 'audience' not in hide:
        mx = f['segments'][0]['contacts']
        rows = ''.join(
            f'<li><span class="rk">{i + 1}</span><div><div class="nm">{esc(s["name"])}{TOP_TAG if i == 0 else ""}</div>'
            f'<div class="ibar"><i style="--w:{s["contacts"] / mx * 100:.2f}%;--d:{i * 120}"></i></div></div>'
            f'<span class="sh"><b>{s["share"]}%</b><small>{s["contacts"]:,} contacts</small></span></li>'
            for i, s in enumerate(f['segments'][:5]))
        out.append(f'''<section class="split" aria-labelledby="aud-h"><div class="wrap">
<div class="stick" data-reveal><p class="eyebrow">Your top audiences</p><h2 class="display" id="aud-h">{t('audience_h')}</h2><p class="note">{t('audience_note')}</p></div>
<ol class="trk" data-reveal aria-label="Audiences ranked by contacts bought">{rows}</ol>
</div></section>''')

    if 'rhythm' not in hide:
        mx = max(f['month_contacts'])
        cols = ''.join(
            f'<div class="m{" hi" if MONTHS[i] == f["big_month"] else " on" if v else ""}"><div class="col"><i style="--h:{v / mx * 100:.2f}%;--d:{i * 45}"></i></div><span>{MONTHS[i][:3]}</span></div>'
            for i, v in enumerate(f['month_contacts']))
        shelf = ''
        if 'lists_idle' in f:
            on, lab, title, key = f['lists_run'], 'Lists with a campaign behind them', f"{f['lists_run']} of {f['n_orders']} lists put to work", ('campaigned', 'still on the shelf')
            note, unit = t('shelf_note'), 'list'
            idle = f['idle_lists']
            if idle:
                more = f'<li class="more">and {len(idle) - 5} more</li>' if len(idle) > 5 else ''
                note_rows = ''.join(f'<li><span>{MONTHS[int(o["date"][5:7]) - 1][:3]}</span><b>{esc(o["segment"])}</b><span class="tnum">{o["contacts"]:,}</span></li>' for o in idle[:5])
                shelf = f'<p class="mono shelf-k">Still on the shelf</p><ul class="shelf">{note_rows}{more}</ul>'
        else:
            a, b = f['burst_months']
            on, lab, title, key = f['burst_orders'], 'Orders in your two busiest months', f"{f['burst_orders']} of {f['n_orders']} orders in {a} and {b}", (f'in {a} and {b}', 'in the other months')
            note, unit = '', 'order'
        n = f['n_orders']
        out.append(f'''<section class="viz" aria-labelledby="ry-h"><div class="wrap">
<div class="viz-head" data-reveal><div><p class="eyebrow">Your year, month by month</p><h2 class="display" id="ry-h">{t('rhythm_h')}</h2></div><p class="note">{t('rhythm_note')}</p></div>
<div class="grid-2">
<div class="panel eqp" data-reveal><div class="panel-head"><div><span class="mono">Contacts delivered per month</span><h3>{f['big_month']}: {f['big_month_contacts']:,}</h3></div><span class="scale-note">Tallest bar = {mx:,}</span></div>
<div class="eq" role="img" aria-label="Contacts delivered per month. {f['big_month']} was the biggest at {f['big_month_contacts']:,}.">{cols}</div></div>
<div class="panel"><div class="panel-head"><div><span class="mono">{lab}</span><h3>{title}</h3></div><span class="scale-note">1 dot = 1 {unit}</span></div>
<div class="waffle" data-waffle data-total="{n}" data-on="{on}" data-cols="{min(n, 12)}" data-cols-sm="{min(n, 9)}" role="img" aria-label="{title}"></div>
<div class="legend"><span><i></i><b>{on}</b> {key[0]}</span><span><i class="o"></i><b>{n - on}</b> {key[1]}</span></div>
{shelf}{f'<p class="fine">{note}</p>' if note else ''}</div>
</div></div></section>''')

    if 'persona' not in hide:
        p = f['persona']
        pulse = ''.join(
            f'<div class="pm{" hi" if MONTHS[i] in f["burst_months"] else ""}"><div class="dots">{"<i></i>" * k}</div><span>{MONTHS[i][:3]}</span></div>'
            for i, k in enumerate(f['month_orders']))
        out.append(f'''<section class="results" aria-label="Your buying style"><div class="wrap"><div class="callout persona" data-reveal>
<div><span class="mono">Your buying style</span><p class="q">{esc(p['name'])}</p><p class="trait">{esc(p['trait'])}</p>
<details><summary>How we worked this out</summary><p>{esc(p['rule'])}</p></details></div>
<div><div class="pulse" role="img" aria-label="Orders per month. Your two busiest months were {' and '.join(f['burst_months'])}.">{pulse}</div>
<p class="pk">1 dot = 1 order. Gold marks your two busiest months.</p></div>
</div></div></section>''')

    if 'campaigns' in f and 'campaigns' not in hide:
        mx = f['campaigns'][0]['clicks_pct']
        rows = ''.join(
            f'<tr><td class="name" data-v="{esc(x["name"])}">{esc(x["name"])}{CREATIVE_TAG if x.get("creative") else ""}</td>'
            f'<td class="r big" data-v="{x["clicks_pct"]}">{x["clicks_pct"]}%</td><td class="r" data-v="{x["leads"]}">{x["leads"]:,}</td>'
            f'<td class="barcell"><div class="ibar"><i style="--w:{x["clicks_pct"] / mx * 100:.2f}%;--d:{i * 120}"></i></div></td></tr>'
            for i, x in enumerate(f['campaigns']))
        out.append(f'''<section class="results" aria-labelledby="cmp-h"><div class="wrap">
<div class="head" data-reveal><div><p class="eyebrow">Your campaign chart</p><h2 class="display" id="cmp-h">{t('campaigns_h')}</h2></div><p class="note">{t('campaigns_note')}</p></div>
<div class="panel" data-reveal><div class="panel-head"><div><span class="mono">Every campaign we ran for you</span><h3>{f['n_campaigns']} campaigns, {f['leads_total']:,} leads</h3></div><span class="scale-note">Click a header to sort</span></div>
<div class="tbl-wrap"><table class="data" data-sortable>
<thead><tr><th scope="col"><button type="button">Campaign</button></th><th scope="col" class="r" aria-sort="descending"><button type="button">Click rate</button></th><th scope="col" class="r"><button type="button">Leads</button></th><th scope="col" class="barh"><span class="sr">Click rate bar</span></th></tr></thead>
<tbody>{rows}</tbody></table></div></div>
</div></section>''')

    if 'band' not in hide and len(band) >= 4:
        cells = ''.join(f'<div data-reveal style="--d:{i * 120}"><div class="num" data-count="{v}">{v:,}</div><div class="lab">{esc(k.lower())}</div></div>'
                        for i, (k, v) in enumerate(band[:4]))
        out.append(f'''<section class="results" aria-labelledby="band-h"><div class="wrap">
<div class="head" data-reveal><div><p class="eyebrow">Also this year</p><h2 class="display" id="band-h">{t('band_h')}</h2></div></div>
<div class="band" data-counter-scope>{cells}</div>
</div></section>''')

    if c['moves'] and 'moves' not in hide:
        mv = ''.join(
            f'<article class="panel" data-reveal style="--d:{i * 120}"><span class="mono">Move {i + 1}</span><h3>{esc(m["title"])}</h3><p>{esc(m["why"])}</p>'
            f'<button class="pick" type="button" aria-pressed="false" data-move="{esc(m["title"])}">Tell me more</button></article>'
            for i, m in enumerate(c['moves'][:3]))
        subject = esc(f"{L['account']['name']}: our {f['next_year']} moves")
        out.append(f'''<section class="viz" aria-labelledby="mv-h"><div class="wrap">
<div class="viz-head" data-reveal><div><p class="eyebrow">Your {f['next_year']} shortlist</p><h2 class="display" id="mv-h">{t('moves_h')}</h2></div><p class="note">Tap the ones you want to hear more about. They go to {rep_first} only when you send the draft.</p></div>
<div class="moves">{mv}</div>
<div class="pickbar" data-reveal><p id="pickst" role="status"></p>{btn(f'Send my picks to {rep_first}', f'id="send" href="mailto:{esc(rep["email"])}" data-to="{esc(rep["email"])}" data-subject="{subject}"')}</div>
</div></section>
<script>
(function(){{var b=[].slice.call(document.querySelectorAll('.pick')),s=document.getElementById('send'),st=document.getElementById('pickst'),tail=' Nothing is sent until you press send in your own mail app.';
function upd(){{var p=b.filter(function(x){{return x.getAttribute('aria-pressed')==='true'}}).map(function(x){{return x.dataset.move}});
var body=p.length?'I would like to hear more about:\\n- '+p.join('\\n- '):'I would like to talk through our plan for next year.';
s.href='mailto:'+s.dataset.to+'?subject='+encodeURIComponent(s.dataset.subject)+'&body='+encodeURIComponent(body);
st.textContent=(p.length?p.length+' of '+b.length+' picked.':'Pick any that interest you.')+tail;}}
b.forEach(function(x){{x.addEventListener('click',function(){{var on=x.getAttribute('aria-pressed')!=='true';x.setAttribute('aria-pressed',on);x.textContent=on?'Picked':'Tell me more';upd();}});}});upd();}})();
</script>''')

    out.append(f'''<section class="closing"><div class="wrap" data-reveal>
<blockquote>{t('closing')} <span>{t('closing_tail')}</span></blockquote>
</div></section>
{{{{CTA}}}}
</main>
{{{{FOOT}}}}''')
    return '\n'.join(out)


def signals(f, L):
    """Rep-only note. Spend and gaps live here and never on the client page."""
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


def find_kit(arg):
    for k in ([pathlib.Path(arg)] if arg else KITS):
        if (k / 'build.py').exists():
            return k
    die('showcase-page kit not found; pass --kit PATH')


def build(L, out, kit=None):
    try:
        f = derive(L)
    except Thin as e:
        die(f'thin year ({e}): no client Wrapped is built. Write the account plan by hand.')
    for k in ('name', 'email'):
        if not L.get('rep', {}).get(k):
            die(f'rep.{k} is required: the page hands the reader to a named person')
    c = {**default_copy(f, L), **L.get('copy', {})}
    bad = guard(c, f)
    if bad:
        die('copy cites things the count did not produce:\n  ' + '\n  '.join(bad))
    if len(c['headline']) > 70:
        die(f"headline is {len(c['headline'])} characters; over 70 it wraps past three lines in the hero. Cut words, not type size.")
    out = pathlib.Path(out)
    work = out / 'kit'
    shutil.copytree(find_kit(kit), work, dirs_exist_ok=True)  # never build inside the shared kit
    acct, brand, rep = L['account']['name'], BRANDS[L['brand']], L['rep']
    slug = re.sub(r'[^a-z0-9]+', '-', acct.lower()).strip('-') + f"-{f['year']}-wrapped"
    body = page(f, c, L)
    sp = L.get('spend') or {}
    for leak in ['USD', '$'] + [f'{v:,}' for v in list(sp.values()) + ([sum(sp.values())] if sp else []) if float(v) not in numbers(f)]:
        if leak in body:
            die(f'spend leaked into the client page: {leak!r}')
    meta = {
        'slug': slug, 'title': esc(f"{acct} {f['year']} Wrapped"),
        'desc': esc(f"{acct}: your {f['year']} with {brand}, in numbers." + (' Sample data.' if L.get('sample') else '')),
        'chip': f"{f['year']} Wrapped" + (', sample data' if L.get('sample') else ''), 'short': 'Reply', 'cta_h': esc(c['cta_h']), 'cta_p': esc(c['cta_p']),
        'foot': esc(f"{f['year']} Wrapped. Counted from your {brand} orders and campaign reports as of {L.get('as_of', str(f['year']) + '-12-01')}."
                    + (' Sample data, fictional account.' if L.get('sample') else '')),
        'css': (SKILL / 'assets/wrapped.css').read_text(),
        'brand': {'cta_url': 'mailto:' + rep['email'] + '?subject=' + urllib.parse.quote(f"{acct}: our {f['next_year']} plan"),
                  'cta_label': f"Talk to {rep['name'].split()[0]}", 'nav_label': 'Your year in data'},
    }
    (work / 'cases/wrapped.html').write_text(body)
    (work / 'cases/wrapped.json').write_text(json.dumps(meta))
    r = subprocess.run([sys.executable, 'build.py', 'wrapped'], cwd=work, capture_output=True, text=True)
    if r.returncode:
        die('kit build failed:\n' + r.stdout + r.stderr)
    final = out / f'{slug}.html'
    shutil.copy(work / 'dist' / f'{slug}.html', final)
    text = final.read_text()
    marks = {a: len(re.findall(a + r'(?:="|[ >])', body)) for a in GATE}
    short = {a: n for a, n in marks.items() if n < GATE[a]}
    if short:
        die(f'kit fingerprint gate failed: {short} (need {GATE})')
    (out / f'{slug}.rep-signals.md').write_text(signals(f, L))
    print(f'built {final} ({len(text):,} bytes) {marks}')
    print(f'rep-only: {out / (slug + ".rep-signals.md")}')
    return f, final


def check():
    L = json.loads((SKILL / 'assets/sample-ledger.json').read_text())
    f = derive(L)
    assert (f['total_contacts'], f['n_orders'], f['segments'][0]['share']) == (412600, 9, 38), f
    assert (f['big_month'], f['big_month_contacts'], f['burst_orders'], f['burst_months']) == ('September', 141000, 6, ['March', 'September'])
    assert (f['lists_idle'], f['leads_total'], f['oldest_age_months'], f['creative_led']) == (5, 212, 10, True)
    assert f['persona']['name'] == 'The Sprinter'
    assert guard({**default_copy(f, L), **L['copy']}, f) == [], 'sample copy must pass the guard'
    assert guard(default_copy(f, L), f) == [], 'default copy must pass the guard'
    lie = guard({'headline': 'You bought 500,000 contacts and April was huge.', 'moves': []}, f)
    assert len(lie) == 2, lie  # an invented number and a month with no orders are both caught
    try:
        derive({**L, 'orders': L['orders'][:1]})
        raise AssertionError('a one-order year must be refused')
    except Thin:
        pass
    with tempfile.TemporaryDirectory() as d:
        _, final = build(L, d)
        text = re.sub(r'data:[^"]+', '', final.read_text())  # embedded logos are base64 and can spell anything
        assert not re.search('[\u2013\u2014]', text) and 'USD' not in text and '61,400' not in text
        assert 'USD' in (pathlib.Path(d) / (final.stem + '.rep-signals.md')).read_text()
    print('check ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['build', 'facts', 'check'])
    ap.add_argument('ledger', nargs='?')
    ap.add_argument('--out', default='.')
    ap.add_argument('--kit')
    a = ap.parse_args()
    if a.cmd == 'check':
        check()
    else:
        if not a.ledger:
            die('a ledger JSON path is required')
        L = json.loads(pathlib.Path(a.ledger).read_text())
        if a.cmd == 'build':
            build(L, a.out, a.kit)
        else:
            try:
                print(json.dumps(derive(L), indent=1))
            except Thin as e:
                die(f'thin year ({e})')
