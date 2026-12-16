# Code-drawn PDF decks

Use when a deck must ship as one self-contained PDF with precisely drawn diagrams (flows, timelines, dot grids, step ladders) and nobody will edit it afterwards. When the deck will be edited later, or the reader needs a browser link, route to `power-design` (HTML slides) or `powerpoint` (python-pptx) instead, and layer the brand skill either way.

## Before the script: one page of direction

Write a short prose direction note first: the layout grammar (kicker line, header rule, title block, footer with logo, page counter, progress nav), the colour roles (paper, ink, accent, one wash), the type roles (title, body, label, stat) and the shape language (hollow station, filled station, chevron, connector). The script then implements one system on every slide; without that note each slide improvises and the file stops reading as one deck.

## Build

- Fix one page size (16:9, e.g. 1440x810 pt) and draw in that coordinate space.
- Wrap `page.insert_text` in one helper that first measures the run with `fitz.Font(fontfile=...).text_length` and asserts it inside the margins, and inside any max width passed for its column, line by line for multi-line strings. That assert is the build gate: a copy edit that outgrows its box fails at the offending line instead of shipping clipped text for a screenshot to find.
- Give each embedded file its own `fontname` when calling `insert_text` (fonts register by name inside the document).
- One frame helper draws the shared chrome on every slide: kicker, header rule, footer logo and wordmark, page counter, and the progress nav (N bars, bar i in the accent colour on slide i). Collect each bar's rect as a link target while drawing it.
- Register navigation only after all pages exist: `page.insert_link({'kind': 'LINK_GOTO', ...})` for every bar on every page (N x N links), then `set_toc` and `set_metadata`.
- Pack the file: `doc.subset_fonts()` before `doc.save(path, deflate=True, garbage=4)`.
- Keep the generator script beside the delivered PDF. Copy edits go through the script and a rebuild, never through a PDF editor, or the next rebuild silently loses them.

Text helper skeleton:

```python
F = {k: fitz.Font(fontfile=str(DIR / v)) for k, v in FONTS.items()}   # FONTS = {'b': 'Calibrib.ttf', 'r': 'Calibri.ttf'}

def text(page, x, y, s, size=26, bold=False, align='l', maxw=None):
    for i, line in enumerate(s.split('\n')):
        w = F['b' if bold else 'r'].text_length(line, fontsize=size)
        a = x - {'l': 0, 'c': 0.5, 'r': 1}[align] * w
        base = y + i * size * 1.23
        assert 14 <= a and a + w <= page.rect.width - 14, f'overflow: {line!r}'
        assert base < page.rect.height - 7, f'overflow: {line!r}'
        if maxw:
            assert w <= maxw, f'too wide: {line!r}'
        page.insert_text((a, base), line, fontsize=size,
                         fontname='b' if bold else 'r',
                         fontfile=str(DIR / FONTS['b' if bold else 'r']), color=INK)
```

## Gate

Run `visual-verify` on the artifact. The deck's own script carries the deterministic half, asserted against the saved file rather than the in-memory document (font subsetting, link export and the TOC all happen at save):

- Reopen the written PDF, and normalize non-breaking spaces before any substring check: text drawn with an embedded font can extract with U+00A0 where the source typed plain spaces, so an unnormalized title assert fails on a correct file and sends the fix round after the wrong thing.
- Run the banned-dash and section-sign scan over that extracted text; on a drawn PDF the text layer is the only place the rule is checkable.
- Count what the data must have drawn: shape count and filled subset of a dot grid, links per page, TOC entries = slide count. Counts that come from the source data are what prove the data reached the slide.
- Render every page to a PNG and read each with a literal question about clipping, collision and contrast, then re-render and re-read after any copy edit. The bounds assert catches overflow; only the read catches hierarchy and awkwardness.

Deliver the PDF path plus a PNG of the opening slide, so the deck can be seen in chat without opening the file.
