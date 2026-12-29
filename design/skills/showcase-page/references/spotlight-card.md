# Spotlight card

Standard card treatment for this skill. The stretch of the card's border next to the pointer turns one solid colour, and it does the same on neighbouring cards as the pointer approaches. After the 21st.dev `spotlight-card` (GlowCard, React and Tailwind), redrawn flat in December 2026: no glow, no soft spot on the surface, no colour fade. The page ships as one static HTML file, so the shadcn install path does not apply. Credit the component in a CSS comment.

## What changed from the React original (and why)

| Original | This port | Why |
|---|---|---|
| `background-attachment: fixed` plus viewport coordinates | `--gc-x`, `--gc-y` measured inside each card | Fixed backgrounds stop tracking inside any transformed ancestor, and reveal animations use transforms |
| Unprefixed `--border`, `--size`, `--radius`, `--base`, `--hue` | everything prefixed `--gc-` | Those names collide with page tokens |
| Pointer defaults to 0,0 | defaults to -9999 | Otherwise every card shows a lit corner before the pointer moves |
| Fixed 14px radius, 3px ring, blue, saturated | inherits the card's radius, 2px solid line over a 1px hairline | Hairline house style |
| Outer blurred bloom, soft spot on the surface, white inner edge | dropped | Soft coloured light reads as AI slop; one solid line says the same thing |
| Always on | fine pointers only, off in `?static=1` | Touch has no hover; static exports need the plain card |

## Rules

1. The card's own `background-color` and `border-radius` stay as they are; `.gc` adds only a hairline border and the lit line. The card must not set `overflow:hidden` with a negative-inset child it needs, and must not set its own `::before`.
2. The border width equals `--gc-b` (the class sets both). `--gc-r` is the width of the lit line.
3. One micro-interaction per element: do not put `.gc` on a card that already tilts (`.fcard`) or carries another pointer effect.
4. Reads on both themes: the dark values are wired to `prefers-color-scheme` and `[data-theme="dark"]`; on a dark section of a light page add `.gc-dark`.
5. Colour: one flat colour per page. The class ships in LakeB2B purple. Set `--gc-base` (hue 0 to 360), `--gc-sat` and `--gc-l` per page from the brand skill's primary; `--gc-sat:0%` with `--gc-l:30%` is a neutral ink line. Reference hues: blue 220, purple 276, green 150, red 350, orange 20. No sweep across hues.

## CSS

```css
/* Spotlight card. After 21st.dev "spotlight-card" (GlowCard), redrawn flat: a solid stretch of the card's border turns brand colour next to the pointer.
   Needs the page token --line (hairline) and the card's own background and border-radius. JS sets --gc-x and --gc-y (px inside the card). */
.gc{
  --gc-base:276; --gc-sat:92%; --gc-l:39%;              /* LakeB2B purple; set the hue, saturation and lightness per brand */
  --gc-b:1px; --gc-r:2px; --gc-size:200px;              /* card border width, lit line width, how far the lit stretch reaches */
  position:relative; border:var(--gc-b) solid var(--line);
}
.gc::before{
  content:""; position:absolute; inset:calc(var(--gc-b) * -1); border:var(--gc-r) solid transparent; border-radius:inherit; pointer-events:none;
  background-origin:border-box; background-repeat:no-repeat;
  background-image:radial-gradient(circle var(--gc-size) at calc(var(--gc-x,-9999) * 1px) calc(var(--gc-y,-9999) * 1px),hsl(var(--gc-base) var(--gc-sat) var(--gc-l)) 99.5%,transparent 100%); /* hard stop: one flat colour, no fade */
  -webkit-mask:linear-gradient(#000 0 0) padding-box,linear-gradient(#000 0 0); -webkit-mask-composite:xor;
  mask:linear-gradient(#000 0 0) padding-box,linear-gradient(#000 0 0); mask-composite:exclude;
}
/* on a dark section: a white line instead of the brand hue */
.gc-dark{--gc-sat:0%; --gc-l:88%}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .gc{--gc-sat:0%; --gc-l:88%}}
:root[data-theme="dark"] .gc{--gc-sat:0%; --gc-l:88%}
```

## JS (one listener, one frame)

```js
/* spotlight cards: pointer position in each .gc, once per frame. Fine pointers only; touch gets the plain card. */
(function(){
  if(!matchMedia('(hover:hover) and (pointer:fine)').matches||/[?&]static=1/.test(location.search)) return;
  var cards=[].slice.call(document.querySelectorAll('.gc')), p=null, raf=0;
  if(!cards.length) return;
  addEventListener('pointermove',function(e){ p=e; raf=raf||requestAnimationFrame(paint); },{passive:true});
  function paint(){ raf=0;
    var rs=cards.map(function(c){return c.getBoundingClientRect();});          // read all, then write all
    cards.forEach(function(c,i){ c.style.setProperty('--gc-x',(p.clientX-rs[i].left).toFixed(1));
      c.style.setProperty('--gc-y',(p.clientY-rs[i].top).toFixed(1)); }); }
})();
```

## Check

Dispatch a pointer move and assert the variables landed, then screenshot a lit card in light and dark and open it. A real mouse move in Playwright (`page.mouse.move`) is enough; `getComputedStyle(card).getPropertyValue('--gc-x')` is non-empty after it. Zero console errors.

## Where it goes in the showcase page

The kit (`kit/core.css`, `kit/core.js`) already carries this port and applies it to every `.panel`, plus any element with class `gc`. Stat cards (`.fcard`) keep their tilt instead. The kit default is the LakeB2B purple (`--gc-base:276`); for another brand set `--gc-base`, `--gc-sat` and `--gc-l` from the brand skill's primary in the case `css` key. Panels on a dark ground take `.gc-dark`.
