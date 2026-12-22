---
name: data-wrapped
description: "Use when a client needs a Wrapped year-in-review carousel."
version: 2.1.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [sales, client-report, wrapped, year-in-review, carousel, social, account-plan]
    related_skills: [lakeb2b-brand-guidelines, no-ai-slop, visual-verify, carousel-funnel, client-programme-review]
---

# Data Wrapped

A Spotify Wrapped for a client's year with us, as a deck of square slides. Triggers: "Wrapped", "data wrapped", "year in review for a client", "account year recap", "a carousel of what this account bought".

It is a carousel, never a web page. Deep rejected a scroll page for this job: a recap the client is meant to enjoy has to play like a story and travel like a post. If you catch yourself adding sections, a nav or a footer, stop.

One run gives the client deck in three forms, plus one internal file:

| File | Reader | What it is |
|---|---|---|
| `<account>-<year>-wrapped.html` | the client | the live player: square stage, autoplay with story bars, tap, swipe or arrow keys, every slide animated |
| `slides/slide-NN.png` | the client, anywhere | 1080 x 1080 stills, one per slide, for WhatsApp, email or a social post |
| `<account>-<year>-wrapped.pdf` | the client | the same stills as one PDF, the format LinkedIn takes for a document carousel |
| `<account>-<year>-wrapped.rep-signals.md` | the rep only | spend, the idle lists by name, the gaps, and every row with its source. The rep writes the plays |

The client files never carry a price. Keep the carousel a celebration, not a delivery reconciliation, growth plan or campaign pitch. When the brief requests those too, use `client-programme-review` (Route multi-output reviews before intake) and deliver them separately.

## The rule that makes it safe: code counts, you write

`scripts/wrapped.py` counts every number from the ledger and builds every chart. You write one human line per slide. The build fails if a line cites a number, or names an order month, that the count did not produce, or if it is too long for the slide. So a wrong figure cannot reach a client through a confident sentence, which is the failure a year-end recap is most likely to have.

The guard only knows the ledger. It cannot check a claim made in words ("finished first and second"), so read `facts` before you write one. Do not add outside comparisons (a stadium, an industry average): the number would fail the guard, and a comparison with no source is an invented fact.

## Steps

### 1. Get the ledger from the member

One JSON file per account, in the shape of `assets/sample-ledger.json`. You never write a row yourself. A number you typed from memory, from a chat message or from "about 40,000" is the hallucination this skill exists to stop.

1. Ask the member for the account, its domain, the year and the selling brand.
2. Give them `assets/extract-prompt.md` with those four values filled in. They paste it into their own assistant (Claude with their connectors, ChatGPT, a CRM agent) and bring back the JSON. A member with a system export can hand you that instead: map its columns to the shape and keep the export's file name and row as each `source`.
3. Run `python3 scripts/wrapped.py confirm ledger.json` and show the member the table it prints: every row, what the record says, and where it came from. They say yes to that table before you write a word.
4. A real ledger (no `sample: true`) is refused if any row has no `source`, and will not build while `missing` lists anything. When that happens, ask the member for the record. Do not repair the ledger yourself. The member settles each gap and clears the list.

The member's assistant can still be wrong about a record. The source on each row is what lets the member, or Deep, open that record and check it.

| Key | Required | Notes |
|---|---|---|
| `brand` | yes | `lakeb2b`, `span`, or `metricfox`. See Other brands |
| `year`, `account.name` | yes | every order date must fall in `year` |
| `rep.name`, `rep.email` | yes | the last slide hands the reader to a named person |
| `orders[]` | yes, 2 or more | `date`, `contacts` (whole number), `segment`, `source` (the system and record), optional `campaign_run` (true if we ran a campaign on that list; the Lists at work slide needs it on every order) |
| `campaigns[]` | no | `name`, `clicks_pct`, `leads`, `source`, optional `creative` (true if our creative team made it) |
| `creative` | no | `assets`, `landing_pages`, `fastest_hours`, `source` |
| `spend`, `spend_source` | no | rep note only, from invoices. The build fails if a spend figure reaches a slide |
| `missing`, `not_checked` | no | what the member's assistant could not find or open. The build refuses while `missing` has entries |
| `as_of` | no | date the count was taken, default 1 December of `year` |
| `hide` | no | slides to drop: `audience`, `rhythm`, `persona`, `campaigns`, `also`, `shelf`, `moves` |
| `sample` | no | true marks every slide footer as sample data and waives `source`. Never set it on a client's ledger |
| `copy` | no | your lines. See step 3 |

A year with fewer than two orders is refused: there is no story to tell, and a thin Wrapped reads as a reminder of how little they bought. Write that account's plan by hand.

### 2. Read the count

```bash
python3 scripts/wrapped.py facts ledger.json
```

This prints every number you may cite, plus the buying style. The style comes from fixed rules so the label can be defended to the client: Sprinter (4 or more orders, 60% or more of them in two months), Specialist (one audience is 60% or more), Explorer (4 or more audiences, none over 40%), Regular (orders in 6 or more months), Builder (none of those). The slide prints the rule under the label.

### 3. Write one line per slide

Put your lines in `copy`. Any key you leave out falls back to a plain line built from the count, which is correct and flat. Your job is the voice.

| Key | Slide | Budget |
|---|---|---|
| `cover` | cover | 80 characters |
| `total` | the giant contact count | 80 |
| `audience` | number one audience | 80 |
| `rhythm` | biggest month | 80 |
| `campaigns` | chart-topper | 80 |
| `also` | also this year (optional, no default) | 80 |
| `shelf` | lists at work | 80 |
| `moves[]` | next year's shortlist, three of them | `title` 30 characters, starts with a verb. `why` 52 characters, names the evidence |

The budgets are what a square holds at a size a phone can read. The build fails over them. Cut words, never type size.

Voice rules. These are what make it read as written by a person who looked at their year:

1. **Talk to them about them.** "You bought", "you kept coming back to", never "LakeB2B delivered". The year is theirs.
2. **Add the meaning, not the number.** The slide already shows the number at full size. Your line says what it means: "Two months did most of the talking."
3. **Name the behaviour, do not grade it.** "You buy in bursts" is an observation. "Inconsistent purchasing" is a report card.
4. **The playfulness lives in the frame.** A chart-topper, a buying style, a badge that says "On repeat". Not in exclamation marks, emoji or hype words.
5. **One idea per line, short words.**
6. **A weak number is hidden, never spun.** If the best click rate is poor, add `campaigns` to `hide`. The rep decides, and says so in the handoff.
7. Run `no-ai-slop` in Gate mode on every line before you build. No em or en dashes: the build fails on one.

### 4. Build

```bash
python3 scripts/wrapped.py build ledger.json --out <output folder> --export
```

Add `--copy copy.json` to keep your lines out of the ledger: the file may hold only `copy` and `hide`. Use it whenever the ledger came from the member, so the file they confirmed is never edited. The build writes the ledger file's SHA-256 into the page (`<meta name="ledger-sha256">`) and the rep note, which is how anyone can prove which rows a deck was counted from.

Without `--export` you get the player and the rep note. With it you also get the PNGs and the PDF (needs Playwright and Pillow). `python3 scripts/wrapped.py check` runs the self-check on the bundled sample. The theme names the official logo. If its source skill is not installed, pass the same approved PNG with `--logo PATH`. A substitute mark is never drawn.

### 5. Verify

A deck that builds is not a deck that reads. Check all of these on every build:

1. Open every PNG in `slides/` with the vision tool and ask for concrete defects only: text over a shape, glyphs colliding between two lines, clipped text, dead space. Fix and rebuild until a round finds nothing. Expect at least two rounds. The vision pass does not measure contrast: on the static page (`?static=1`) composite every text element's colour, the footer at its opacity included, against the ground behind it and require 4.5:1 (3:1 at 24px, or 18.66px bold) on every slide of every brand. A theme's build gate only checks the pairs it lists, and one new brand shipped 3.53:1 footers on its white slides past both the gate and the vision round.
2. Open the player at `?dur=1` in a browser test and confirm it advances by itself, pauses on the pause button, moves on a tap on the right, goes back on a tap on the left third, and answers the arrow keys.
3. On the last slide, press two picks and read the send button's `href`: the picks are in the mail body. Then read the computed `border-color` and `background-color` of a pressed and an unpressed pick against that slide's ground. The stills replace the buttons with the rep's address, so the vision pass never sees them. A theme value written as `var(--x)` resolves at `:root`, where ground variables such as `--line` do not exist, so it silently falls back to the template default.
4. Load the player in a 390 pixel wide viewport and measure that no text on any slide crosses the footer line or the slide edge. Type has pixel floors for phones, so a slide that fits at 1080 can overflow at 390.
5. A long account, audience or campaign name: lines marked `data-fit` shrink to fit, but a name that wraps to three lines will push the slide over. Look at that slide twice.
6. Every fix starts this list over. A check that ran before your last edit says nothing about the file you are about to hand over: re-run `build --export` and the whole list after the final write, and never report an earlier pass as covering the current deck. The measurement discipline behind items 2 to 4 is `interactive-data-app-verification`: assert state and geometry in the DOM first, then open every PNG, and let the measurement settle any disagreement between the eye and the audit.
7. A pixel compare between two builds (a theme change against main, a brand against its last approved stills) is only valid when both exports are warm: the first `--export` in a fresh session has rendered every slide with 12,000 to 22,000 changed pixels against the same code exported again, while repeat exports matched at 0. Export each side twice and compare the second runs, and rerun before calling any nonzero count a regression.

### 6. Deliver

The member who owns the account watches the deck before it leaves. Nothing in this skill sends. Hand over the player by `MEDIA:` path with two or three of the PNGs so the look is visible in the reply, and the rep note separately, marked internal. Say which slides you hid and why. The player loads its brand fonts from Google Fonts.

## The slides

| Slide | Ground | What moves | Shows | Dropped when |
|---|---|---|---|---|
| Cover | night | ripple rings in the brand colours swell from the corner | logo, account, "Your 2026, wrapped." | never |
| Your year in contacts | purple | the count slides in from both sides | the total, split over two lines to fill the square | never |
| Number one audience | paper | a gold "On repeat" badge floats, bars draw | top audience share, then the next three | hidden |
| Biggest month | navy | an equalizer that keeps breathing | twelve months of contacts, the biggest in gold | hidden |
| Buying style | night | a brand-gradient ring turns, the busy months beat | the style, the sentence that earned it, the rule | hidden |
| Chart-topper | gold | a record turns | best campaign, its click rate, ranks two and three | no campaigns, or hidden |
| Also this year | night | three colour bands slide in from alternate sides | creatives, landing pages, fastest turnaround | no creative data, or hidden |
| Lists at work | purple | dots pop in, the idle ones bob | lists with a campaign behind them, out of all lists | `campaign_run` not recorded, or hidden |
| Next year's shortlist | night | none, it is the one slide the reader works | three moves to pick, and a button that drafts a mail to the rep | no moves, or hidden |

The player stops on the last slide. The pick buttons build a `mailto:` link. Nothing is posted or tracked, and the slide tells the reader that nothing is sent until they press send in their own mail app. In the PNG and PDF that slide shows the rep's name and address in place of the buttons.

The player and every shape are hand-written in `assets/carousel.html`: type from the selling brand's theme, sizes in container units so the square scales as one piece. 21st.dev was searched and nothing was pulled: Stories Carousel (4773) for the player, Count Up (20068) for the numbers, Rank Bars (29452) and Animated Chart (29358) for the charts. Port one if a part needs more than it does now, and credit the id in a CSS comment.

## Brand and naming rules

- LakeB2B grounds are night, purple, navy, gold and paper. Gold carries dark ink only. White text never sits on an orange or gold shape. Red is the risk colour, so "not yet" is never red.
- The LakeB2B logo appears once, reversed, on the night cover. It is not approved on gold.
- Show only the selling brand. MetricFox Wrapped is for its own clients.
- Creative work is "our creative team" on a slide. Whether MetricFox is named to a data client is an open ruling of Deep's (standalone or tied to the group, raised 23 Oct 2026). Do not name it until he rules.
- Never name an outside delivery vendor. Vendors are "we".
- APAC accounts belong to Rupak. Do not build or plan them for Deep's team.

## Other brands

1. Read the selling brand’s guidelines for approved logo artwork and grounds, heading and body fonts, export fonts, colour roles, and a signature shape. If a reversed lockup is not approved, use its official full-colour lockup on a light cover.
2. Copy one JSON in `assets/brands/` to `<brand>.json`. Its filename is the ledger key. Set the display name, logo, alt text, approved cover colour, five grounds with their inks, light grounds, risk and idle colours, band pairs, fonts and shape colours. Keep `css` to layout and typography. Set `footerOpacity` per ground and `monthInk` on cover or rhythm if highlighted labels need different ink. Badge, pick and send colours belong in the palette. Keys are discovered automatically. Do not edit Python or the player.
3. Add the approved PNG beside the theme or point to an existing logo under the brand-guidelines directory. Run `python3 scripts/wrapped.py check`. It builds the sample for every theme and rejects unreadable ground and band pairs, risk-coloured idle marks and the wrong cover ground.
4. Change only `brand` in a copy of the sample, build with `--export`, then run the player, phone, still and mail-draft checks in step 5. Show the cover, total and top audience first. Keep all sample marks.

## Not built

- Tracking of taps. Picks reach the rep only when the client sends the draft.
- Batch runs over many accounts. One ledger, one build.
- A 9:16 story size or a video export. The deck is square only.
- A floor for "weak" results. No threshold has been set, so hiding is the member's call.
