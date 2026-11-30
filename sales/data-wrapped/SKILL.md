---
name: data-wrapped
description: "Use when a client needs a Wrapped year-in-review page."
version: 1.0.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [sales, client-report, wrapped, year-in-review, showcase, account-plan]
    related_skills: [showcase-page, executive-one-pager, lakeb2b-brand-guidelines, no-ai-slop, visual-verify, client-programme-review]
---

# Data Wrapped

A Spotify Wrapped for a client's year with us: what they bought, who they reached, when they moved, which campaigns earned the clicks, and three moves for next year they can answer from the page. Triggers: "Wrapped", "year in review for a client", "data wrapped", "account year recap", "what did this account buy this year, make it fun".

One run gives two files, for two readers:

| File | Reader | Holds |
|---|---|---|
| `<account>-<year>-wrapped.html` | the client | volumes, results, their buying style, three moves. Never a price |
| `<account>-<year>-wrapped.rep-signals.md` | the rep only | spend, the idle lists by name, the gaps. The rep writes the plays |

The page is composed on the `showcase-page` kit, which is what gives it the LakeB2B hero (night sky into sunset, word-by-word headline, three tilted stat cards that count up). That opening follows the `executive-one-pager` rule: the answer and three numbers with comparators sit on screen one. Everything after it is one playful component per scroll beat. Do not hand-write a standalone page: in a same-brief bake-off the kit page was the one Deep picked, and the two hand-written ones were the plainest.

## The rule that makes it safe: code counts, you write

`scripts/wrapped.py` counts every number from the ledger. You write the words. The build fails if your copy cites a number, or names an order month, that the count did not produce. So a wrong figure cannot reach a client through a confident sentence, which is the failure a year-end recap is most likely to have.

The guard only knows the ledger. It cannot check a claim made in words ("finished first and second"), so read `facts` before you write one. Do not add outside comparisons (a stadium, an industry average): the number would fail the guard, and a comparison with no source is an invented fact.

## Steps

### 1. Build the ledger

One JSON file per account. Copy `assets/sample-ledger.json` and replace every value. Real rows come from the order system and the campaign reports. Never type a number from memory or from a chat message.

| Key | Required | Notes |
|---|---|---|
| `brand` | yes | `lakeb2b` is the only brand built in. See Other brands |
| `year`, `account.name` | yes | every order date must fall in `year` |
| `rep.name`, `rep.email` | yes | the page hands the reader to a named person |
| `orders[]` | yes, 2 or more | `date`, `contacts` (whole number), `segment`, optional `campaign_run` (true if we ran a campaign on that list) |
| `campaigns[]` | no | `name`, `clicks_pct`, `leads`, optional `creative` (true if our creative team made it) |
| `creative` | no | `assets`, `landing_pages`, `fastest_hours` |
| `spend` | no | rep note only. The build fails if a spend figure reaches the client page |
| `as_of` | no | date the count was taken, default 1 December of `year` |
| `hide` | no | beats to drop: `audience`, `rhythm`, `persona`, `campaigns`, `band`, `moves` |
| `sample` | no | true marks the page as sample data in the nav chip and footer |
| `copy` | no | your words. See step 3 |

A year with fewer than two orders is refused: there is no story to tell, and a thin Wrapped reads as a reminder of how little they bought. Write that account's plan by hand.

### 2. Read the count

```bash
python3 scripts/wrapped.py facts ledger.json
```

This prints every number you may cite, plus the buying style. The style comes from fixed rules so the label can be defended to the client: Sprinter (60% or more of orders in two months), Specialist (one audience is 60% or more), Explorer (4 or more audiences, none over 40%), Regular (orders in 6 or more months), Builder (none of those). The page shows the rule behind a disclosure.

### 3. Write the copy

Put your lines in `copy`. Any key you leave out falls back to a plain line built from the count, which is correct and flat. Your job is the voice.

| Key | Where it shows | Budget |
|---|---|---|
| `headline` | hero | 60 characters. The build fails over 70, because it wraps past three lines |
| `lead` | under the headline | one or two sentences. Do not repeat the eyebrow (account, year, brand) |
| `audience_h`, `audience_note` | top audiences beat | heading is a full sentence with the number |
| `rhythm_h`, `rhythm_note`, `shelf_note` | month by month beat | |
| `campaigns_h`, `campaigns_note` | campaign chart beat | |
| `band_h` | four-number band | |
| `moves_h`, `moves[]` (`title`, `why`) | next year's shortlist | three moves. Title starts with a verb, 6 words. Why is 20 words and names the evidence |
| `closing`, `closing_tail` | closing line | the most concrete fact on the page. The tail is greyed |
| `cta_h`, `cta_p` | final panel | |

Voice rules. These are what make it read as written by a person who looked at their year:

1. **Talk to them about them.** "You bought", "you kept coming back to", never "LakeB2B delivered". The year is theirs.
2. **Say what the number means in the same sentence.** "September was your biggest month, with 3 orders" beats a stat with a label.
3. **Name the behaviour, do not grade it.** "You buy in bursts" is an observation. "Inconsistent purchasing" is a report card.
4. **Every number carries its comparator from the count.** 6 of your 9 orders. 38% of everything you bought.
5. **The playfulness lives in the frame.** A tracklist, a chart-topper, a buying style. Not in exclamation marks, emoji or hype words.
6. **One idea per line, short words.** A note is 25 words at most.
7. **A weak number is hidden, never spun.** If the best click rate is poor, add `campaigns` to `hide`. The rep decides, and says so in the handoff.
8. Run `no-ai-slop` in Gate mode on every line before you build. No em or en dashes: the build fails on one.

### 4. Build

```bash
python3 scripts/wrapped.py build ledger.json --out <output folder>
```

It copies the showcase kit into `<output folder>/kit` (it never builds inside the shared kit), writes the case, runs the kit's `build.py`, checks the kit fingerprint gate, and writes both files. `--kit PATH` points at a kit elsewhere. `python3 scripts/wrapped.py check` runs the self-check on the bundled sample.

### 5. Verify

Run from `<output folder>/kit`:

```bash
python3 shoot.py <slug>
```

Pass: overflow 0 at 1440 and 390, no small tap targets, no console errors. Then open the screenshots in `shots/` with the vision tool and critique them, at least two rounds: the 1440 first screen, then each section. Check on every build:

- the headline is three lines or fewer at 1440 and at 390;
- all three stat cards and their comparator chips sit on the first screen at 1440;
- the two panels in the month beat end on one baseline;
- the buying style card has its order strip beside it, not empty space;
- press two move buttons and read the send button's `href`: the picks are in the mail body.

Then the cold read from `executive-one-pager`: give only the first screen's text to a reader who has not seen the ledger and ask what the client bought and what stood out. Compare their words with `facts`, not with your headline.

### 6. Deliver

The member who owns the account reads the page before it leaves. Nothing in this skill sends. Hand over the client file by `MEDIA:` path, and the rep note separately, marked internal. Say which beats you hid and why. Google Fonts is the page's only external request; if the brief says the file must open offline, follow rule 16 in `showcase-page`.

## What is on the page

| Beat | Component | Shows | Dropped when |
|---|---|---|---|
| Opening | kit hero, three `.fcard` stat cards | headline, contacts, leads, creatives, each with a comparator | never |
| Top audiences | tracklist (`.trk`): rank numeral, bar, share | audiences ranked like a year's top songs, number one tagged "On repeat" | hidden |
| Month by month | equalizer (`.eq`) plus unit dots (`data-waffle`) | contacts per month with the biggest month lit. Lists with a campaign behind them, and the ones still on the shelf by name | hidden |
| Buying style | night callout with an order pulse (`.pulse`) | the style name, the sentence that earned it, the rule behind a disclosure | hidden |
| Campaign chart | kit sortable table | every campaign, click rate, leads. Sorts on click | no campaigns, or hidden |
| Also this year | kit `.band` | four more counts | fewer than four left, or hidden |
| Next year's shortlist | three cards with pick buttons, a mail draft button | the reader taps what interests them. The picks open as a draft to the rep in the reader's own mail app | no moves, or hidden |
| Close | kit closing line and CTA | one concrete fact, then the rep | never |

The pick buttons build a `mailto:` link in the page. Nothing is posted or tracked, and the page says so beside the button. That is the whole reply mechanism in this version.

The tracklist, equalizer and order pulse are hand-written on the kit's tokens in `assets/wrapped.css`. 21st.dev candidates were searched and not pulled: Rank Bars (29452) and Leaderboard Table (30672) for the tracklist, Animated Chart (29358) and Bar Chart (47646) for the equalizer. Port one of those if a component needs more than it does now, and credit the id in a CSS comment.

## Brand and naming rules

- A client sees one selling brand. LakeB2B or SPAN, never both.
- Creative work is "our creative team" on the page. Whether MetricFox is named to a data client is an open ruling of Deep's (standalone or tied to the group, raised 23 Oct 2026). Do not name it until he rules.
- Never name an outside delivery vendor. Vendors are "we".
- APAC accounts belong to Rupak. Do not build or plan them for Deep's team.

## Other brands

Only LakeB2B is built in, because the kit ships its tokens and logos. For SPAN or MetricFox: load that brand skill, add the brand to `BRANDS` in `wrapped.py`, and pass its logos, colour tokens and hero gradient through the case JSON as the kit README describes under "Another brand". Do not recolour the LakeB2B hero and call it another brand.

## Not built

- Tracking of taps. Picks reach the rep only when the client sends the draft.
- Batch runs over many accounts. One ledger, one build.
- A dark theme. The kit is one deliberate light look.
- A share image or short video of one card.
- A floor for "weak" results. No threshold has been set, so hiding is the member's call.
