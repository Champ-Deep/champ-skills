# Live signature blocks (ported from Systra Tools)

Three blocks Champ asked for on meeting preps, executive one-pagers and landing pages (Dec 2026): animated highlight text, the floating cluster stat and photo metric cards. They are ported to plain HTML, CSS and vanilla JS. No React, no framer-motion, no images or links from systra.tools.

Used by `executive-one-pager`, `client-call-prep`, `meeting-prep` (counterparty pages), `landing-page` and `design-director`. Worked example: the GBG kick-off one-pager of 14 Dec 2026 (kept in the Celsus vault and the Claude project files, not in this public repo, because it carries client figures).

## When to use each block

| Block | Use it for | Leave it out when |
|---|---|---|
| Animated highlight text | One summary paragraph near the top with 3 or 4 key phrases: the target, the rule or bar, the ask with its date, the go-live. Each phrase draws its icon on hover or focus, shows a one-line fact, and jumps to the section behind it on Enter or click. | A phrase has no fact behind it. More than one paragraph. More than 4 highlights, or a highlight over 28 characters. |
| Floating cluster stat | The page's one headline number, with a claim line under it and its source in small type. Four clusters (a picture plus a small card) spread from the centre and drift as you scroll. Cards show real state only: a tick for done, a hollow ring for next, the word "Waiting" with a name for waiting on someone. | The headline number is only a projection. There is no real progress to show on the cards. |
| Photo metric cards | Three numbers that each have a series behind them. Number and unit top left, tag top right, a self-drawing curve, one plain sentence at the foot. | A metric has no series. A plan curve is fine only when the sentence says it is the plan; swap in actuals once results exist. |

## Rules for all three

- **Sourcing.** Every number has a source you can name (deck slide, work order, dated mail, CRM). Simple sums on stated figures are allowed; projections are not. No real figure, no block. Counts made stale by later news stay off the page.
- **Client pages.** No vendor names, internal issues, unagreed pricing or figures the counterparty has not already seen. On a counterparty page the highlight line speaks to them ("your questions by Tue 15 Dec").
- **Images.** The counterparty's own photos only when we are cleared to use them. Otherwise drawn SVG in brand colours, or generated images in brand style (quote the credit cost and get Champ's yes first). Never a dreamy AI photo passed off as a real place or person. Inline everything: Artifacts block remote images.
- **Never fake progress.** A card never changes state on a timer.
- **Readable at rest.** Hidden or offset starting states apply only once the script has run, motion is allowed and `?static=1` is absent. Count-ups end on the number already in the HTML.
- **Reduced motion.** All animation off under `prefers-reduced-motion: reduce`.
- **Print and PDF.** Every block shows its finished state, every `<details>` opens, tooltips hide, and the highlight facts print as a short numbered list under the paragraph.
- **Vary button effects** across roles; never one magnetic effect on every button. CTAs rectangular, label not bold.
- **Check** each block at 1440 and 390, motion on and off, before delivery. If no browser is available, say the look was not checked.

## 1. Animated highlight text

Markup (one per key phrase; the facts sit in the HTML so they show on hover and keyboard focus without JavaScript):

```html
<p class="sum">We are calling the target segment for
  <span class="hl" tabindex="0" data-go="#result" aria-describedby="tip-t">
    <svg class="hl-ic" viewBox="0 0 24 24" aria-hidden="true">
      <circle pathLength="1" style="--d:0s" cx="12" cy="12" r="10"/>
      <circle pathLength="1" style="--d:.25s" cx="12" cy="12" r="6"/>
      <circle pathLength="1" style="--d:.45s" cx="12" cy="12" r="2"/>
    </svg>10 qualified leads<span class="hl-tip" role="tooltip" id="tip-t"><span class="hl-fact">The target in the signed work order.</span></span></span>,
  each one clearing ...</p>
<ol class="sum-notes"><li><b>10 qualified leads:</b> The target in the signed work order.</li></ol>
```

Icons are stroke paths with `pathLength="1"` and a `--d` delay each, so they draw in order.

```css
.hl{position:relative;display:inline-block;white-space:nowrap;margin:0 -.12em;padding:0 .12em;border-radius:.3em;color:var(--accent-ink);font-weight:600;cursor:pointer;outline:none;transition:background-color .25s}
.hl:hover,.hl:focus-visible,.hl.on{background:color-mix(in srgb,var(--accent) 12%,transparent)}
.hl:focus-visible{box-shadow:0 0 0 2px var(--accent)}
.hl-ic{display:inline-block;width:1em;height:1em;margin-right:.22em;vertical-align:-.13em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;overflow:visible}
.hl-ic path,.hl-ic circle{stroke-dasharray:1;stroke-dashoffset:0}
.hl:hover .hl-ic>*,.hl:focus-visible .hl-ic>*,.hl.on .hl-ic>*{animation:hldraw .55s ease-in-out var(--d,0s) both}
@keyframes hldraw{0%{stroke-dashoffset:1;opacity:0}12%{opacity:1}100%{stroke-dashoffset:0;opacity:1}}
.hl-tip{position:absolute;bottom:calc(100% + 10px);left:var(--tx,50%);z-index:40;width:min(240px,78vw);transform:translateX(-50%) scale(.92);transform-origin:50% 100%;opacity:0;visibility:hidden;pointer-events:none;background:#fff;border-radius:10px;padding:6px;box-shadow:0 12px 30px -12px rgba(0,0,0,.35);font-weight:400;white-space:normal}
.hl:hover .hl-tip,.hl:focus-visible .hl-tip,.hl.on .hl-tip{opacity:1;visibility:visible;transform:translateX(-50%) scale(1);transition:opacity .2s,transform .3s cubic-bezier(.3,1.4,.5,1),visibility 0s}
.sum-notes{display:none}
@media print{.hl-tip{display:none}.sum-notes{display:block}.hl{background:none!important}}
```

```js
// keeps the tooltip inside the screen; Enter or click jumps to the section; tap shows the fact on touch
document.querySelectorAll('.hl').forEach(function(h){
  function place(x){var r=h.getBoundingClientRect(),t=h.querySelector('.hl-tip'),w=t.offsetWidth||240,p=12;
    var lx=Math.max(p-r.left+w/2,Math.min(innerWidth-p-r.left-w/2,x-r.left));h.style.setProperty('--tx',lx+'px')}
  h.addEventListener('mousemove',function(e){place(e.clientX)});
  h.addEventListener('focus',function(){var r=h.getBoundingClientRect();place(r.left+r.width/2)});
  function go(){var t=document.querySelector(h.dataset.go);if(t)t.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}
  h.addEventListener('keydown',function(e){if(e.key==='Enter')go()});
  h.addEventListener('click',function(){if(matchMedia('(hover: none)').matches){h.focus();return}go()});
});
```

## 2. Floating cluster stat

Structure: a stage with the statement in the centre (eyebrow-free claim line, the big number with `data-count`, the source line) and four `.cl` clusters, each a picture (`.ph`) and a small card (`.cd`). Each cluster carries `data-drift`, `data-nudge`, `data-sx` and `data-sy` (start offsets toward the centre).

- Below 1024px, or without a fine pointer, the clusters are a still two-column grid under the number.
- At 1024px and up with a fine pointer, the statement is centred absolutely and the clusters sit at the four corners. On scroll they move from their start offsets out to their corners and drift; the pointer nudges them a few pixels.
- Card rows use real state marks: `.mk.done` (filled tick), `.mk.next` (hollow ring), `.wait` (a still word label, "Waiting on Priya").

```js
var stage=document.querySelector('.fcs'),cls=[].slice.call(stage.querySelectorAll('.cl'));
var mq=matchMedia('(min-width: 1024px) and (pointer: fine)'),motion=document.documentElement.classList.contains('motion');
var px=0,py=0,st=cls.map(function(){return{x:0,y:0,s:1}}),run=false;
function on(){return motion&&mq.matches}
stage.addEventListener('pointermove',function(e){var r=stage.getBoundingClientRect();px=(e.clientX-r.left)/r.width*2-1;py=(e.clientY-r.top)/r.height*2-1;kick()});
stage.addEventListener('pointerleave',function(){px=py=0;kick()});
function frame(){
  if(!on()){cls.forEach(function(c){c.style.transform=''});run=false;return}
  var r=stage.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight-r.top)/(innerHeight+r.height))),t=Math.min(1,Math.max(0,(p-.04)/.42)),moving=false;
  cls.forEach(function(c,i){var d=+c.dataset.drift,n=+c.dataset.nudge,s=st[i];
    var tx=+c.dataset.sx*(1-t)+px*n,ty=+c.dataset.sy*(1-t)+d*(1-2*p)+py*n,ts=.76+.24*t;
    s.x+=(tx-s.x)*.09;s.y+=(ty-s.y)*.09;s.s+=(ts-s.s)*.09;if(Math.abs(tx-s.x)>.1||Math.abs(ty-s.y)>.1)moving=true;
    c.style.transform='translate3d('+s.x.toFixed(2)+'px,'+s.y.toFixed(2)+'px,0) scale('+s.s.toFixed(4)+')'});
  if(moving)requestAnimationFrame(frame);else run=false}
function kick(){if(!run&&on()){run=true;requestAnimationFrame(frame)}}
addEventListener('scroll',kick,{passive:true});kick();
```

Print: `.cl{transform:none!important}` and every card at full opacity.

## 3. Photo metric cards

```html
<article class="pmc rv" style="--i:0">
  <div class="pmc-img"><!-- inline SVG or base64 image --></div>
  <div class="pmc-shade" aria-hidden="true"></div><!-- solid dark panel behind the text -->
  <div class="pmc-frame" aria-hidden="true"></div>
  <div class="pmc-body">
    <div class="pmc-top">
      <div class="pmc-num"><span class="pmc-v" data-count="33">33</span><span class="pmc-u">days</span></div>
      <span class="pmc-tag"><i></i>Plan</span>
    </div>
    <p class="pmc-label">Calling days across eight weeks</p>
    <div class="pmc-fill"></div>
    <svg class="wk" viewBox="0 0 300 90" role="img" aria-label="Calling days per week"><path class="wk-line" pathLength="1" d="..."/></svg>
    <p class="pmc-sent">One plain sentence on what the curve shows.</p>
  </div>
</article>
```

- Three cards per row from 860px, one per row on a phone. `aspect-ratio:4/5`, a solid dark panel behind the text over the lower part of the picture, a thin inset frame that turns white on hover, the picture lifts 8px on hover.
- The curve is a clamped smooth path (Catmull-Rom to Bezier, control points clamped inside the chart box so the line never overshoots) with `pathLength="1"`; it draws once from `stroke-dashoffset:1` to `0` when the card enters view.
- Count-ups end on the value already in the HTML (`data-count`), staggered by `--i`.
