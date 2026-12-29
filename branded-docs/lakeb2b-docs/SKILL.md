---
name: lakeb2b-docs
description: Create polished, on-brand LakeB2B documents as print-ready PDFs in the LakeB2B flat purple enterprise style, with the LakeB2B visual identity and "B2B growth stack" voice baked in. Use this skill whenever the user wants a LakeB2B proposal, capability overview, one-pager, pitch document, case study, data or sample sheet, rate card, sales or marketing collateral, or any LakeB2B branded document or PDF. Also trigger on "LakeB2B proposal", "Lake B2B doc", "make this look like LakeB2B", "growth stack document", "LakeB2B capabilities deck", "LakeB2B one-pager", "brand this for LakeB2B", or any request to build, rebrand, or make LakeB2B documents more visual. Use it even when the user only says "a LakeB2B document" or pastes raw content to turn into branded collateral. Pairs with the LakeB2B visual style guide and voice guide included here.
---

# [[Lake B2B|LakeB2B]] Documents

Build confident, modern, print-ready [[Lake B2B|LakeB2B]] documents: proposals, capability
overviews, one-pagers, pitch documents, case studies, data sheets, and rate
cards. The output is a multi-page A4 PDF in the [[Lake B2B|LakeB2B]] style: a flat
purple cover with a drawn lake (three solid depths under a gold waterline), clean white body pages
with flat purple accents, color-coded vertical cards, and the ENABLING GROWTH
promise. The voice is enterprise credible and partnership led.

[[Lake B2B|LakeB2B]] is the B2B growth stack: one integrated platform across data
intelligence, marketing technology, sales enablement, and talent, built on four
verticals (SalesTech, MarTech, RecruitTech, GrowthTech) on deep data reservoirs.

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

## What this skill produces

A self-contained HTML document rendered to a polished PDF via WeasyPrint. The
default `assets/document_template.html` is a complete capabilities and engagement
overview with no fill-in-the-blanks. Adapt it, or compose a new document from the
components, for the task at hand.

## Workflow

1. **Understand the ask.** Identify the document type, the audience (usually CXOs
   and revenue leaders), the message, and any figures. If raw pricing is given,
   verify the math before building.

2. **Anchor to the positioning.** Lead with the category, "the B2B growth stack",
   above the promise, ENABLING GROWTH. Pull blurbs, lexicon, and tone from
   `references/brand-voice.md`. Read it before writing copy.

3. **Start from the template.** Copy `assets/document_template.html`. It carries
   the full stylesheet, the flat purple cover with its drawn lake, and the mono
   footer. Keep, edit, drop, or duplicate body sections. For a different document
   type, assemble from the blocks in `references/components.md`. Pull palette,
   flat fills, type, and the do/don't list from `references/visual-style-guide.md`.

4. **Fill only what you know.** The cover snapshot defaults to Document,
   Verticals, and Prepared by. Add client, contact, and date only when provided.
   Never leave a visible `[bracket]` or empty `{{TOKEN}}`.

5. **Render.**
   `python scripts/build_pdf.py yourdoc.html "Your Document Name.pdf"`
   Optional token fill: add `--vars vars.json`.

6. **Verify before delivering.** Render pages to images and check branding,
   contrast (white text on purple and navy panels, never gold body text on
   white), page breaks, and that no placeholder survived. Then deliver the PDF.

## Brand quick reference

Colors: Purple `#6D08BE` (anchor, 60%), Gold `#FFB703` (highlight, 20%), Red
`#E8033A` (emphasis, 20%); secondary Magenta `#DD1286`, Teal `#0095A0`, Orange
`#FF6903`, Navy `#011A6B`. Derived Purple Deep `#46067E`, Purple Ink `#2C0A4A`.
Wash `#F4ECFD`, Line `#E7E2F0`, Ink `#1C1430`. Purple leads, gold and red accent.

Fills: hero, CTA, rules, badges and the grand-total row are flat purple `#6D08BE`. No
gradients: the only gradient is the one inside the logo file. Vertical color-coding: SalesTech purple, MarTech
magenta, RecruitTech teal, GrowthTech red with an orange top line.

Type: Montserrat (headings and body), JetBrains Mono (labels, eyebrows, stats,
footer), with Poppins and DejaVu Mono fallbacks. Mono labels are uppercase with
wide tracking.

Voice: confident, enterprise credible, partnership led, no hype. Intelligent
without jargon, direct without blunt, ambitious without arrogant, warm without
casual.

Hard rules:
- No em-dashes anywhere. Use periods, commas, colons, or restructure.
- Logo: the cover uses the real file, `LakeB2B_Logo_White_720.png` from lakeb2b-brand-guidelines, already embedded in the template as base64 (44mm wide, print minimum 30mm). Never redraw it as an SVG mark plus typed "Lake B2B" text; a v0.1 guidelines PDF shipped that way.
- A section eyebrow and its headline stay on the same page as the first lines below them (`break-after:avoid` on the heading, `break-inside:avoid` on the heading group). Check the last block of every page with PyMuPDF: a headline that ends a page, or wraps across two, is a defect.
- Category lowercase: "the B2B growth stack". Promise uppercase: ENABLING GROWTH.
- White text on every purple or navy panel. Gold never carries body text on white.
- Verticals are small-caps no space: SalesTech, MarTech, RecruitTech, GrowthTech.
- Write "[[Lake B2B|LakeB2B]]" with no space, except in prose ("[[Lake B2B]]") or all-caps lockups.
- Avoid disrupt, revolutionary, game changer, synergy, point solution, vendor.
- Print type floor, measured on the PDF not the CSS: A4 body 9.5pt or more, mono labels 7pt or more, footer 6.5pt or more. Check with PyMuPDF span sizes. A page that ends with 100pt or more of blank space has room to grow the type, so grow it. Never print a build term ("status pill", "tile") as a visible label.

## Files

- `assets/document_template.html` : complete capabilities overview, the default
  starting point. Contains the full CSS, flat purple cover, drawn lake, footer.
- `scripts/build_pdf.py` : renders any document HTML to PDF, with optional
  `--vars` JSON token fill.
- `references/visual-style-guide.md` : palette, fills, type, layout, do/don't.
- `references/brand-voice.md` : positioning ladder, lexicon, blurbs, verticals.
- `references/components.md` : copy-paste HTML for every block, plus the cover SVG.
- `examples/` : a finished example document for reference.

## Dependency

`pip install weasyprint --break-system-packages`. The CSS includes font
fallbacks, so it renders even without Montserrat and JetBrains Mono installed.

Logo version on the cover: the template embeds the all-white file, the version lakeb2b-brand-guidelines gives for purple grounds. The reversed file is for navy and night grounds.

In Chromium, stop forcing every `.sheet` onto a new page. Each one spills and leaves a nearly empty page. Keep the forced break on the first sheet, then let the rest flow with a top margin, and force a break only where a short table would otherwise strand one row. Wrap each table's header row in `<thead>` so it repeats. Add `.hgroup + *{break-before:avoid}` to keep each heading with its first block.

Two old defects are fixed in the template, so check older copies for them: the ENABLING GROWTH pill needs `align-self:flex-start`, and the At a glance box needs an opaque background and `z-index:4`. On this Mac `uv run --with playwright` pulls a Playwright newer than the cached browsers and refuses to launch; pass `executable_path` to the newest `~/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-arm64/chrome-headless-shell` instead of running `playwright install`.

If WeasyPrint fails on macOS ("cannot load library libpango" under anaconda, or exit 139 once DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib gets it to import), do not keep retrying; on Deep's Mac both happen, so go straight to Chromium. Render the same HTML with Playwright Chromium: add the Google Fonts link for Montserrat and JetBrains Mono, then `page.pdf(prefer_css_page_size=True, print_background=True)`. Chromium reflows wider than WeasyPrint, so a section that fit one page may spill. Check each page's content bottom with PyMuPDF, force `break-before:page` on sections, and use `tr{break-inside:avoid}` so a table row never strands alone on a new page.
