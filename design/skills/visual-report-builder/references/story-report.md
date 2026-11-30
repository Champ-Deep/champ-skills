# Tap-through story report (Wrapped format)

A report the reader advances one card at a time instead of scrolling. Use when the ask is a
year-in-review, Wrapped, recap or progress story for one client that should take about a
minute to finish. Use a normal report (the SKILL.md patterns) when the reader must scan and
jump, and a dashboard when the reader must filter. The story format trades scannability for
sequence: one idea per card, and no card the reader can miss.

## Build order

```
count the facts in code -> order the cards by which facts are large -> one card per fact
-> wire advance (tap, button, arrow keys) -> decide what the cards ask the reader
-> probe it headlessly -> LOOK at screenshots -> fix -> repeat
```

Counting comes before design: the card order is chosen from the data, not from a fixed
outline, so an account with a thin year still builds a coherent set of cards.

## Card set

Cover (account, year, how many cards), the headline total, the mix (top category with a
share bar), the peak period, the output the reader bought, the pattern or style, then the
shortlist of next moves. Six to nine cards. Cover and closer are cards like any other: no
separate header, no footer nav.

- Progress segments across the top, one per card, filled up to the current card.
- One stat per card as the largest element, one sentence of label below it, a small chart
  on most cards (CSS bars keyed off the payload array, single-letter month labels, the
  highlighted bars at full opacity against muted ones).
- The final value is written in the HTML. The count-up animates to it but is never the only
  place it exists, so print, exports and no-JS readers see the right number.
- Arm a `setTimeout` that writes the final value when the count-up starts. A throttled frame
  loop otherwise leaves an intermediate number on screen, and that number is a false fact.
- Prev and Next buttons at least 44px tall, arrow keys on the card container, an `n / total`
  position readout, and a disabled button at each end rather than silent clamping.

## The interaction has to produce something

A card that asks the reader a question writes an event for the person on the other side:
which audience still fits, which of next year's moves interests them. Show that person's
live view in the same viewport, a panel listing what landed, because the value of the
interaction is invisible otherwise. Tell the reader plainly that their taps reach their
rep. Two or three questions is the ceiling: a story that interrogates stops being a story.

## Numbers and gates

Code counts every figure from the source rows and the model writes the words around them;
the rubric fails any figure that is not in the counted set. Client-facing cards carry no
prices, no internal ids and no individual performance data. An account under the floor
(too few orders, a result below the threshold) gets no client card while its rep plan still
ships. One source line per card so a challenged number answers itself.

## Theme inside the chat frame

A page previewed in the Hermes chat frame inherits `var(--foreground)`,
`var(--muted-foreground)`, `var(--border)`, `var(--card)` and `var(--accent)` from the frame.
Write CSS against those custom properties with literal hex fallbacks for a bare browser. A
standalone palette reads wrong beside the frame's own theme, and setting a background, font
or margin on the root fights the injected styles.

## Verify

Drive it per `interactive-data-app-verification`: append the probe to a scratch copy, advance
every card, assert the position readout, that each answer toggles `aria-pressed` and appears
in the counterpart's log, that arrow keys move, and that no child overflows its card at about
900px and 500px. Measure animated bars by layout size and assert the count-up's exact final
string after its fallback timer. Then look at screenshots: hierarchy, contrast and motion are
invisible to every measurement above.
