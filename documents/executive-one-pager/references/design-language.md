# Editorial Design Language (embedded reference)

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references. On 30 December 2026 the parts of this language that were on the list came out: warm paper grounds, the italic pivot word, drifting specks, the aurora wash, pulsing dots and numbered sections.

Self-contained implementation reference for the executive-one-pager skill. Extracted from independenceos.ai (2026-07-08) and refined through first-proof review. If a fuller local standard exists in the workspace, prefer it.

## The five moves

1. **A plain white ground.** Canvas `#FFFFFF`, with `#F4F4F5` for a second section tone. No washes, no specks. Ink is a warm near-black.
2. **Serif voice, sans body, mono data.** Spectral speaks the big ideas (upright; a key phrase may take the accent colour), Hanken Grotesk carries reading, letterspaced uppercase mono labels every datum.
3. **Hairlines, not boxes.** 1px dividers at 7-12% ink alpha structure the page.
4. **The page responds.** Micro-UI vignettes, steppers, typewriters and row hovers, each tied to real content.
5. **One accent, generous space.** Accent at 100% and ~10% alpha does 90% of color work. Prose measure 620-680px.

## Tokens (copy verbatim, swap only --accent per brand)

```css
:root {
  --paper:#FFFFFF; --cream:#F4F4F5; --cream-2:#FFFFFF;   /* old names, plain white and grey values */
  --ink:#1C1D16; --muted:#66655A;
  --hairline:rgba(20,21,15,.12); --hairline-soft:rgba(20,21,15,.07);
  --accent:#2C8175;                      /* SWAP per brand; deepen if needed for paper contrast */
  --accent-soft:rgba(44,129,117,.10);    /* accent at ~10% alpha */
  --green:#2C8A5C; --green-soft:rgba(44,138,92,.11);
  --amber:#B08C46; --amber-soft:rgba(176,140,70,.13);
  --shadow-card:0 18px 40px -24px rgba(20,21,15,.28);
  --r-chip:2px; --r-ui:6px; --r-card:14px; --r-pill:999px;
  --serif:'Spectral',Georgia,serif;
  --sans:'Hanken Grotesk',-apple-system,'Segoe UI',sans-serif;
  --mono:ui-monospace,'SF Mono',Menlo,monospace;
}
```

Fonts: `Spectral:wght@400;500` + `Hanken+Grotesk:wght@400;500;600;700`.

Known brand accents: Champions Group `#B8420A` for text and `#F26722` for fills with ink text, Lake B2B `#6D08BE` flat purple (gold #FFB703 as a second flat colour), Ampliz per its guidelines. Always re-derive `--accent-soft`.

## Typography

h1: Spectral 500, 40-58px, lh 1.06, ls -0.018em, one type style, ends with period. h2: sans 600, 26-31px, ls -0.015em, ends with period. Serif tagline: Spectral 400 20-22px, upright. Body: sans 400 17px lh 1.62. Micro-label: mono 10.5-11px uppercase ls .08-.14em muted. Prose max-width 620-680px.

## Hero ground

The hero is flat. Pick one of these, drawn for the page: a solid accent band across the foot of the hero, a real photo, or one drawn SVG that explains the subject.

```css
.hero { position:relative; background:var(--paper); padding-bottom:clamp(90px,10vw,150px); }
.hero::after { content:""; position:absolute; left:0; right:0; bottom:0; height:clamp(28px,3vw,48px); background:var(--accent); }
```

No canvas specks, no blurred colour washes, no noise.

## Reveal + progress

```css
.rise { opacity:0; }
.rise.in { animation:rise .8s cubic-bezier(.2,.6,.2,1) forwards; animation-delay:calc(var(--i,0)*80ms); }
@keyframes rise { from{opacity:0; transform:translateY(16px)} to{opacity:1; transform:none} }
```
IntersectionObserver (threshold .12, rootMargin '0px 0px -6% 0px') adds `.in`. Fixed 2px scroll progress bar in accent at top.

## The alive keyframe library

```css
@keyframes wavebob {from{transform:scaleY(.5)} to{transform:scaleY(1)}}                            /* waveform bars, alternate, fixed .5-1s */
@keyframes mstep   {0%,100%{opacity:.35} 5%,20%{opacity:1}}                                        /* pipeline nodes, shared duration, staggered delays */
@keyframes mcaret  {0%,100%{opacity:1} 50%{opacity:0}}                                             /* typewriter caret */
@keyframes mblink  {0%,100%{opacity:1} 50%{opacity:.3}}                                            /* syncing */
@keyframes mreorder{0%,16%{opacity:0} 24%,72%{opacity:1} 82%,100%{opacity:0}}                      /* looping notification */
@keyframes mbump   {0%,100%{transform:scale(1)} 40%{transform:scale(1.14)}}                        /* number update */
@keyframes mrise   {from{opacity:0;transform:translateY(7px)} to{opacity:1;transform:none}}        /* row entrance */
@keyframes cmapflow{to{stroke-dashoffset:-17}}                                                     /* SVG dashed connector flow */
@keyframes mqscroll{to{transform:translateX(-50%)}}                                                /* marquee */
```

Discipline: waveforms and steppers may be dense and must stand for something real; no pulsing dots; loops slow and low-contrast.

## Component recipes

**Eyebrow**: 6px accent square + 13px semibold label, opens every section.
**Section headings**: a plain sentence that says what the section is about. No numbers, never "§".
**Card**: cream-2, 1px hairline, r-card 14px, tinted shadow, padding ~20px; hover translateY(-2px) + deeper shadow, transitions `box-shadow .3s, transform .3s`.
**mock-head**: mono 11px uppercase ls .11em + right context label (status in words).
**Code rows**: cream bg, r-ui, mono 11.5px, accent keyword + value + right-aligned status; enter with mrise staggered.
**Chips**: mono 10.5px, 2px radius, tinted bg. **Pills**: 999px, tinted bg + matching text.
**Key-value rows**: label left, value right, hairline-soft dividers. INTERACTIVE: hover tints bg accent-soft, pads left 9px, reveals mono `✓ verified` glyph (opacity 0→1).
**Stepper**: 11px circle nodes + hairline bars, mono labels, nodes animate mstep with staggered delays.
**Vertical cadence timeline**: nodes on a hairline spine, mono date kicker in accent, title + muted line.
**Horizontal numbered timeline** (real steps in order only): outlined mono-number circles joined by a hairline, kicker + title + body.
**Marquee**: duplicate children once, flex track, `mqscroll 52s linear infinite`, hairline top/bottom, serif 19-20px muted names, pause on hover.
**Statement band**: Spectral 400 24-31px lh 1.42 with one key phrase in the accent colour.
**Keyword highlight (.hl)**:
```css
.hl { font-weight:600; padding:0 3px; border-radius:3px; position:relative;
  background-image:linear-gradient(120deg,var(--accent-soft),var(--accent-soft));
  background-repeat:no-repeat; background-size:0% 82%; background-position:0 62%;
  transition:background-size .9s cubic-bezier(.2,.6,.2,1) .3s; }
.in .hl { background-size:100% 82%; }
```

## Micro-visual vocabulary (for insight cards and stats)

- **Channel/mix bars**: mono label (78px) + 5px track + fill (`display:block`!) animating to `var(--w)` on `.in`; dim fills `rgba(20,21,15,.20)` for the "missing" channels.
- **Region/entity rows**: name + right-aligned status in words, hairline-soft dividers.
- **Rising spark**: flexed `<i>` bars (max-width ~300px), scaleY(0)→1 staggered via inline transition-delay, last bar full opacity.
- **Before/after bars**: two labeled rows, dim fill for "before", accent for "after", widths derived from stated numbers only.
- **Delta pill**: mono `↑ 25%` on green-soft.
- **Dot grid**: 20-col grid of tiny circles, N filled in accent for a rate (4.2% → 4 of 100 filled), still.
- **Compact stat grid**: 2x2 hairline grid nested into a column's dead space; num 25px + mono label. Full-width stat strips: one per page maximum.

## Binding rules (non-negotiable)

1. No em-dashes anywhere.
2. No text-only cards: every card carries a content-derived micro-visual.
3. Stats nest into dead space; audit every section for dead space before shipping.
4. Highlight only VALUE phrases, 2-4 per section.
5. Rows respond to hover individually; CSS-only, no layout shift.
6. Stat visuals derive from stated numbers only; never invent benchmarks.
7. Icons: inline stroke SVG (18/12px, stroke 1.5, currentColor). Never emoji, never icon fonts.
8. No pure #000 text. Check contrast on every tinted surface. Text color always explicit.
9. Headlines end with a period.
10. Bar/spark fills must be `display:block` (inline spans silently ignore width/height).
11. `prefers-reduced-motion`: disable all animation, `.rise { opacity:1 }`.

## JS snippets

```js
// reveal
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), {threshold:.12, rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('.rise').forEach(el => io.observe(el));

// marquee
const mq = document.getElementById('mq'); mq.innerHTML += mq.innerHTML;

// typewriter: type 34-80ms/char, hold 2100ms, delete 13ms/char, loop lines

// waveform: 14 bars whose heights come from the real recording, or no waveform
```
