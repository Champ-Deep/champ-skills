---
name: "champions-group-brand"
description: "Brand guidelines for Champions Group, the parent holding company across 12 ventures. Use when creating ANY Champions Group branded content including presentations, documents, proposals, MOUs, prospectuses, reports, one-pagers, social media, emails, investor materials, partnership materials, or any design requiring the Champions Group signature orange + white identity. Also trigger for anything involving Sreedeep, Deep, Champ, Chief, Champions Accelerator, Champions Infometrics, Champions Club, or any document that should carry the Champions Group parent brand (as opposed to a subsidiary brand like Ampliz or Lake B2B). MANDATORY TRIGGER for all Champions Group corporate and executive-level materials. If in doubt whether to use Champions Group branding or a subsidiary brand, use this skill and let the user decide."
---

# Champions Group Brand Guidelines

Brand guidelines for Champions Group, enabling creation of premium on-brand content and materials with the signature **orange + white** identity.

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references. The peach tints below stay on Champions Group pages only.

> **UPDATED 2026-04-10:** Primary palette migrated from charcoal + gold to orange + white to match the current Champions Group logo. All new materials must use orange + white. Re-skin older materials on touch.
>
> **UPDATED 2026-10-07:** Real logo files added (transparent and reversed). The old "crown/shield icon" description was wrong and is removed. Never draw or invent a logo mark; use the files. Logos sit directly on the page ground with no white box. LakeB2B figures updated to 800M+ contacts.

## Brand Overview

**Company:** Champions Group
**Tagline:** Empowering Innovation. Building Resilience.
**Identity:** Parent holding company overseeing 12 ventures across data intelligence, technology, wellness, and startup acceleration
**HQ:** Bangalore, India (with US presence via subsidiary Ampliz in Emeryville, CA)
**Founder & CEO:** Sreedeep Surapaneni (Group CMO across all 12 companies)

Champions Group is the umbrella entity that houses the Champions Ecosystem (Champions Accelerator, Champions Infometrics, Champions Club, Recruit Champ), the .fit Ecosystem (Champ.fit, Health.fit, Food.fit), Data & Services (Lake B2B, SPAN Global Services, IP Momentum, Cirralogix), and Technology (InfraTech).

## Portfolio

| Ecosystem | Companies |
|-----------|-----------|
| Champions Ecosystem | Champions Accelerator, Champions Infometrics, Champions Club, Recruit Champ |
| .fit Ecosystem | Champ.fit, Health.fit, Food.fit |
| Data & Services | Lake B2B, SPAN Global Services, IP Momentum, Cirralogix |
| Technology | InfraTech |

**Naming:** Always "Champions Group" (two words, both capitalized). Never "Champion Group", "The Champions Group", or "CG" in client-facing materials. Internal shorthand "CG" is acceptable in internal docs only.

## Quick Reference

### Primary Colors (80% of designs)

| Color | Name | Hex | RGB | Usage |
|-------|------|-----|-----|-------|
| Orange | Champions Orange | #F26722 | 242, 103, 34 | THE brand color. CTAs, headlines, highlights, icons, hero elements |
| White | White | #FFFFFF | 255, 255, 255 | Primary background. Dominant surface color. Breathing space |
| Ink | Ink | #1A1A1A | 26, 26, 26 | Body text, headings on white, high-contrast type |

### Secondary Colors

| Color | Name | Hex | RGB | Usage |
|-------|------|-----|-----|-------|
| Deep Orange | Deep Orange | #D94F0A | 217, 79, 10 | Hover states, pressed buttons, emphasis |
| Bright Orange | Bright Orange | #FF8544 | 255, 133, 68 | Lighter accents, highlights on dark surfaces |
| Soft Peach | Soft Peach | #FFF4EC | 255, 244, 236 | Subtle section backgrounds, card tints, alternating rows |
| Warm Tint | Warm Tint | #FFE8D6 | 255, 232, 214 | Badge backgrounds, selected states, soft emphasis |

### Extended Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Warm Gray | #6B6B6B | Secondary body text, captions, meta information |
| Light Gray | #F5F5F5 | Section backgrounds, disabled states |
| Border Gray | #E5E7EB | Table borders, dividers, card borders |
| Off White | #FAFAFA | Alternative surface for layered cards |
| Ink Soft | #2E2E2E | Subheadings, medium-weight text |
| Success Green | #15803D | Confirmation states (sparingly) |
| Alert Red | #B91C1C | Error states (sparingly) |

**Neutrals philosophy:** White dominates. Orange accents. Ink for text. No black, no gray as brand colors. Keep warm.

### Gradients

| Name | Values | Usage |
|------|--------|-------|
| Champions Gradient | #F26722 to #D94F0A | CTAs, hero buttons, premium badges |
| Warm Sunset | #FF8544 to #F26722 | Hero sections, cover art, headline bars |
| Peach Wash | #FFF4EC to #FFFFFF | Subtle section transitions, card backdrops |
| Orange Fade | #F26722 to #FFE8D6 | Data viz, progress bars, divider accents |

### Typography

- **Primary:** Inter (web), Calibri (documents). Both modern, geometric, high legibility.
- **Fallback:** -apple-system, BlinkMacSystemFont, Segoe UI, Arial, sans-serif
- **Headlines:** Inter/Calibri Bold, 24-48pt, Champions Orange #F26722 or Ink #1A1A1A
- **Subheadings:** Inter/Calibri SemiBold, 14-18pt, Ink #1A1A1A
- **Body:** Inter/Calibri Regular, 14-16px (web), 10.5-11pt (docs), Ink #1A1A1A
- **Captions/Meta:** Inter/Calibri Regular, 11-12px, Warm Gray #6B6B6B
- **CTAs/Buttons:** Inter/Calibri SemiBold, sentence case (not ALL CAPS), letter-spacing 0.01em

## Logo & Identity Rules

The Champions Group logo is a red serif "Champions" wordmark (logo red about #E90008) with an orange figure (logo orange about #F26E00) holding a red "@" above the "m", and "Group" in an orange script under the right side. The logo's own red and orange stay exactly as drawn; they are not recoloured to Champions Orange.

### Files (use these, never draw a mark)

| File | Use |
|------|-----|
| `ChampionsGroup_Logo_Transparent.png` (1694 x 1064, transparent) | master for decks, documents and print on light grounds |
| `ChampionsGroup_Logo_Transparent_720.png` (720 x 452) | web pages, Artifacts and single-file HTML on white or light grounds, embedded as a base64 data URI |
| `ChampionsGroup_Logo_Reversed.png` and `_720.png` | dark grounds (dusk heroes, ink panels, dark mode): wordmark and "@" in white, figure and "Group" stay orange |

Files live in the Celsus vault at `Other/Skills/champions-group-brand/assets/`. When they are not in the account copy of this skill, read them from there. For a web page, resize to about 2x the display width before embedding (300px wide for a 60px-tall nav logo) to keep the page light. Do the whole thing from the shell and never paste encoded bytes through a tool call: `sips -Z 300 <asset> --out <scratch>/logo.png && base64 -i <scratch>/logo.png | tr -d '\n' > <scratch>/logo.b64`, write the page with a `__LOGO__` token in the `src`, then substitute the file contents in a script so the payload never enters context. Read the resized pixel size with `sips -g pixelWidth -g pixelHeight` and set those values as the img's `width`/`height` attributes: CSS sizing alone still trips the audit's intrinsic-dimensions warn.

### Placement rules

- **No boxes.** The logo sits straight on the page ground: no white pill, card, tile or rounded box behind it, on any brand. If the only file available has a background, find or make a transparent version before using it; prefer transparent files every time.
- **A logo swap rule must out-specify the base image rule.** `.brand img{display:block}` beats a bare `.logo-d{display:none}`, so light and dark logos both rendered and a ghost wordmark sat behind the real one. Scope the swap as `.brand .logo-d` and `:root:not([data-theme="light"]) .brand .logo-l`, then probe `getComputedStyle(img).display` for both under each `color_scheme` before shooting.
- **Swap by ground, not by box.** Full-colour on light grounds, reversed on dark grounds. In a nav that starts over a dark hero and turns light on scroll, carry both files and switch them with the nav state and with dark mode.
- **Size:** at least 54px tall in a desktop nav (50px on phones) so "Group" stays readable; minimum digital width 160px elsewhere. Minimum print width: 30mm.
- **Clear space:** height of the "C" on all sides.
- **Approved grounds:** white, off white, peach, and dark warm grounds (#1C1210 to #2B1810) with the reversed file. Avoid placing it on Champions Orange fills, where the logo orange disappears.

**Never:** stretch, rotate, recolor outside the supplied files, add drop shadows or glows, place on busy or patterned backgrounds, put it in a box, draw a substitute icon (no crowns, shields or letter tiles), or combine it with subsidiary logos in the same lockup. A subsidiary logo (LakeB2B, Ampliz) can appear elsewhere on the same page, on its own ground and with its own transparent file.

## Brand Voice

| Attribute | Description |
|-----------|-------------|
| **Authoritative** | We command the room. Confident, decisive language backed by outcomes. |
| **Warm** | Orange identity reflects energy and approachability. We lead with warmth. |
| **Visionary** | We think in ecosystems, not silos. Innovation, resilience, scale. |
| **Empowering** | Partners and founders are the heroes. We build the platform. |
| **Precise** | Numbers speak. 12 companies, 800M+ LakeB2B contacts, 4M+ physicians, concrete ROI. |

**Frame Champions Group as:** "A multi-venture innovation group". Never "holding company", "conglomerate", or "investment firm."

## Document Design Patterns

### Cover Pages
- White background with full-width flat orange hero band, OR full orange with white text
- Title in Orange #F26722 on white, or White on orange, 28-36pt Bold
- Orange divider line (2pt, #F26722) separating title from metadata
- Generous whitespace

### Section Headings
- H1: 16pt Bold, Ink #1A1A1A, with orange underline accent (2pt, #F26722)
- H2: 13pt Bold, Ink Soft #2E2E2E
- Headings say what the section is about and carry no numbers (no 01, 02, 03). Only real steps in order are numbered, in #A8400C at small sizes

### Tables
- Header row: Champions Orange #F26722 background, White text, Bold
- Alternating rows: White / Soft Peach #FFF4EC
- Borders: Border Gray #E5E7EB (1pt)
- Highlight rows: Warm Tint #FFE8D6

### Buttons & CTAs (web)
- **Primary:** #F26722 background, white text, 12-16px padding, 8-10px radius, hover #D94F0A
- **Secondary:** White background, #F26722 border (1.5px) and text, hover fills Soft Peach #FFF4EC
- **Tertiary:** Ghost button, Ink text, hover adds Soft Peach background

## docx-js Implementation Reference

### Color Constants
```javascript
const ORANGE = "F26722";
const DEEP_ORANGE = "D94F0A";
const BRIGHT_ORANGE = "FF8544";
const SOFT_PEACH = "FFF4EC";
const WARM_TINT = "FFE8D6";
const INK = "1A1A1A";
const INK_SOFT = "2E2E2E";
const WHITE = "FFFFFF";
const WARM_GRAY = "6B6B6B";
const BORDER_COLOR = "E5E7EB";
const LIGHT_GRAY = "F5F5F5";
```

### Standard Page Setup (A4)
```javascript
const PAGE_W = 11906;
const PAGE_H = 16838;
const MARGIN = 1440;
const CONTENT_W = PAGE_W - (2 * MARGIN);
```

### Style Definitions
```javascript
styles: {
  paragraphStyles: [
    {
      id: "Heading1",
      name: "Heading 1",
      run: { bold: true, size: 32, color: INK, font: "Calibri" },
      paragraph: { spacing: { before: 360, after: 120 } },
    },
    {
      id: "Heading2",
      name: "Heading 2",
      run: { bold: true, size: 26, color: INK_SOFT, font: "Calibri" },
      paragraph: { spacing: { before: 240, after: 80 } },
    },
  ],
},
```

### Header Cell Helper
```javascript
function headerCell(text, width) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    shading: { type: ShadingType.CLEAR, fill: ORANGE },
    children: [new Paragraph({
      children: [new TextRun({ text, bold: true, color: WHITE, size: 20, font: "Calibri" })],
      spacing: { before: 60, after: 60 },
    })],
    verticalAlign: VerticalAlign.CENTER,
  });
}
```

### Cover Page Pattern
```javascript
{
  properties: {
    page: {
      size: { width: PAGE_W, height: PAGE_H },
      margin: { top: MARGIN, right: MARGIN, bottom: MARGIN, left: MARGIN },
    },
  },
  children: [
    new Paragraph({ spacing: { before: 3000 } }),
    new Paragraph({
      alignment: AlignmentType.CENTER,
      children: [new TextRun({
        text: "DOCUMENT TITLE",
        bold: true, size: 56, color: ORANGE, font: "Calibri",
      })],
    }),
    new Paragraph({
      alignment: AlignmentType.CENTER,
      border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: ORANGE } },
      spacing: { before: 200, after: 200 },
      children: [],
    }),
  ],
}
```

### Critical docx-js Rules (Champions Group Context)
1. **ShadingType.CLEAR**, never SOLID
2. **WidthType.DXA**, never PERCENTAGE for table widths
3. **Tables need dual widths**
4. **Never use `\n`** in TextRun
5. **Never use unicode bullets**, use numbering config with LevelFormat.BULLET
6. **PageBreak** must be inside a Paragraph child
7. **ImageRun** requires explicit `type` property
8. **Font: "Calibri"** on every TextRun
9. **Validation:** Always run `python validate.py <file>.docx` after generation

## Web/HTML Implementation Reference

### CSS Custom Properties
```css
:root {
  --cg-orange: #F26722;
  --cg-deep-orange: #D94F0A;
  --cg-bright-orange: #FF8544;
  --cg-soft-peach: #FFF4EC;
  --cg-warm-tint: #FFE8D6;
  --cg-ink: #1A1A1A;
  --cg-ink-soft: #2E2E2E;
  --cg-white: #FFFFFF;
  --cg-warm-gray: #6B6B6B;
  --cg-border: #E5E7EB;
  --cg-light-gray: #F5F5F5;
  --cg-off-white: #FAFAFA;

  --cg-gradient-hero: linear-gradient(135deg, #F26722 0%, #D94F0A 100%);
  --cg-gradient-sunset: linear-gradient(135deg, #FF8544 0%, #F26722 100%);
  --cg-gradient-peach: linear-gradient(180deg, #FFF4EC 0%, #FFFFFF 100%);

  --cg-radius-sm: 6px;
  --cg-radius-md: 10px;
  --cg-radius-lg: 16px;
  --cg-radius-xl: 24px;

  --cg-shadow-sm: 0 1px 2px rgba(26, 26, 26, 0.04);
  --cg-shadow-md: 0 4px 12px rgba(242, 103, 34, 0.08);
  --cg-shadow-lg: 0 12px 32px rgba(242, 103, 34, 0.12);
}
```

### Contrast Rules (A7 in CLAUDE.md, strict enforcement)
- Orange #F26722 background: use White #FFFFFF text. Never Ink.
- White background: use Ink #1A1A1A for body, Orange #F26722 for accents and headlines.
- Soft Peach #FFF4EC background: use Ink #1A1A1A text. Orange OK for accent only.
- Never: light gray text on white, orange text on peach, orange text on warm tint.
- **White on Champions Orange measures 3.1:1.** It clears WCAG AA only for large text (24px+, or 18.66px+ bold) and for UI-component boundaries at 3:1, and fails for body-size text, so the visual-verify audit will FAIL it. "Never Ink on orange" still stands for the brand look, so the fix is structural, not a new text colour: keep white-on-orange to large headlines and button-sized labels, and put small text on white, peach, or a dark button surface (ink ground, orange or white text) instead. For a table header row that must hold body-size labels, use the Ink ground with white text (about 16:1) rather than an orange fill.
- **Orange as small TEXT on light grounds fails too, and neither orange token clears it.** Champions Orange #F26722 on white measures about 2.4:1 and on peach about 2.2:1; Deep Orange #D94F0A measures about 3.9:1 on off white and 4.1:1 on peach, so eyebrow labels, step numbers, small-caps badges and kicker text in either token get FAILed at 12 to 15px. Fix both ways: raise the size to the large-text threshold (24px+, or 18.66px+ bold) where Deep Orange's 3.3:1 on white clears it, or darken the label token to `#A8400C` (about 5.2:1 on white, 4.5:1 on peach) when the text must stay small. Same structural move as above: change the token for that role, never hand-override a single element's colour inline, so the palette and the rendered pixels stay the same thing.
- **The audit's `default-font` WARN on Inter is a justified ignore here.** The brand mandates Inter (web) and Calibri (documents) as primary, so that WARN gets one line in the report saying the brand pins the font, not a font swap and not a silent skip.

### Web basics (check on every page)
- **Logo:** real file, no box, swapped by ground (see Logo & Identity Rules).
- **Selected states must read in both themes.** Selected tabs, toggles and segmented buttons use a dedicated token pair, never the theme ink: light theme Ink #1A1A1A fill with white text; dark theme Champions Orange #F26722 fill with Ink #1A1A1A text, plus an orange underline or ring. Check the selected state in a dark-mode screenshot before publishing; white text on a light pill is the known failure.
- **No invented marks or icons standing in for a brand.** Text alone is better than a fake logo.

## Image & Photography Guidelines

- Clean, professional, aspirational imagery
- Warm-toned color grading (slight orange/amber warmth)
- Orange duotone overlays for hero images
- Avoid cold blue tones. Champions Group is warm.
- Rounded corners (12-16px) for card images and screenshots
- Illustrations: flat/semi-flat with orange accent elements

## Meeting backdrops (Zoom, Teams, Meet)

Deep's rulings on Champions Group backdrops, from a full reject round:

- One scene in one art style, dark or dusk with warm orange light. Deep's benchmarks for quality are an aurora night photo and a 16-bit pixel landscape. Reversed logo on these grounds.
- Rejected as shabby: clay or paper dioramas, flat icon tiles, a names-only text column, pennant walls, an illustrated tree, and photoreal prop shelves ("fake and hyperrealistic").
- All 12 companies appear, each with a picture that shows what it does, not a pun on its name. Lake B2B is a network of contacts feeding a funnel, never a lake. Champions Club is people around a table, never a framed photo or a clubhouse.
- The person sits in the centre: six companies in the left 30 percent, six in the right 30 percent, nothing that matters in the middle 36 percent. A solar system with the sun behind the head is the layout Deep pointed to.
- Reserve the top-left 26 by 27 percent for the logo in the prompt, then measure the plate under the logo box plus 40px: brightness spread should stay near flat. Place the logo above the first scene element found, and shrink it (never below 160px) before letting anything sit within 40px.
- Names only, large. Adding a descriptor line halves the lettering and reads as clutter.
- No public example was found of a group putting every company in one backdrop; groups publish one scene per brand. Offer a per-ecosystem set when a single image keeps reading as twelve stickers.
- The logo PNGs are cropped flush to the ink with no padding. That is not clipping, but leave real margin around them.

### Per-brand backdrops (the 12 companies)

The system Deep approved, one set per brand: a dusk or night photo (SPAN Aurora), a 16-bit pixel scene (LakeB2B Pixel Lake) and a minimal textured wall with brand-colour lines (SPAN Contour). Scripts, prompts and every subsidiary logo file are in the vault at `Atlas/Context Docs/Design/Zoom Backdrops/_source/round2-brands/`; reuse them before hunting again.

- **Check the live site, not only the vault note, for what a brand does.** Vault notes were stale: Champions Club is yacht charters and luxury stays (champions.club), IP Momentum sells enterprise VoIP devices, the cloud company is spelled Cirrologix (cirrologix.com, a Salesforce partner), InfraTech trades as Champion Infratech (beach lagoons), Health.fit runs the Longevity Club.
- **Fetch brand sites with `curl -4`.** Several brand hosts fail over IPv6 from Deep's Mac and return nothing, which looks like a block.
- **Pick the plate ground from the logo files that exist.** Club, recruitChamp and Cirrologix have only a white-ground logo, so their scenes must be dark top-left; Infometrics and Champ.fit have only a dark logo, so theirs must be light (dawn or daylight). Never recolour a logo to fit a scene.
- **The IP Momentum logo file carries a Govt of India authorisation block** to the right of the mark. Crop at the first transparent gap before using it.
- **Small logos set the canvas.** Club, recruitChamp, Infometrics (121px), Champ.fit and Health.fit only exist below 380px wide, so they ship at 1280x720 like SPAN; ask for larger files before a public download.

## Key Stats (for content)

| Metric | Value | Source |
|--------|-------|--------|
| Companies in Portfolio | 12 | group |
| Ecosystems | 4 | group |
| LakeB2B B2B contacts | 800M+ | Deep, Oct 2026 |
| LakeB2B track record | 25+ years supplying verified data | Deep, Oct 2026 |
| LakeB2B coverage | 189 countries, APAC regional data a specialty | LakeB2B Quick Reference |
| LakeB2B contact accuracy | 90%+ | LakeB2B Quick Reference |
| LakeB2B verification team | about 200 data staff in Bangalore | Deep, Oct 2026 |
| Physicians (Healthcare, Ampliz) | 4M+ | group |
| Hospitals (Ampliz) | 9,000+ | group |
| Clinics (Ampliz) | 200K+ | group |

Use LakeB2B figures for data claims. The older "120M+ contacts, 7M+ companies, 99% accuracy" figures are retired; do not use them. Do not name LakeB2B's data customers on shared pages without Deep's say-so.

## When to Use Champions Group vs. Subsidiary Branding

| Scenario | Brand to Use |
|----------|-------------|
| Group-level investor materials | Champions Group |
| Partnership MOUs & agreements | Champions Group |
| Executive reports & one-pagers | Champions Group |
| CEO/founder communications | Champions Group |
| Cross-company presentations | Champions Group |
| Internal employee surveys & HR docs | Champions Group |
| Product-specific marketing | Subsidiary (Ampliz, Lake B2B, etc.) |
| Client-facing sales assets | Subsidiary |
| Technical documentation | Subsidiary |
| Event materials (group-hosted) | Champions Group |

## Detailed References

- **Subsidiary brand guidelines:** See `ampliz-brand-guidelines` and `lakeb2b-brand-guidelines` skills
- **Logo files:** `Other/Skills/champions-group-brand/assets/` in the Celsus vault
- **Company profiles:** See `Atlas/Companies/` in Celsus vault
- **Context documents:** See `Atlas/Context Docs/` in Celsus vault

---

*Last updated: 2026-10-07. Real logo files and placement rules added; LakeB2B figures updated. Palette migrated from charcoal+gold to orange+white on 2026-04-10.*

## Voice gate: no AI slop

All copy written under this brand (decks, emails, posts, one-pagers, web pages, captions) passes the `no-ai-slop` skill in Gate mode before delivery. Brand voice is the voice it preserves. Minimum if that skill cannot be loaded: zero em dashes or en dashes; no "It's not X, it's Y" contrasts, "Here's the thing" openers, colon reveals, dramatic fragments, kicker lines, or recap endings; none of delve, leverage, utilize, empower, streamline, robust, cutting-edge, seamless, unlock, synergy, transformative, elevate, game changer; every claim carries a real name, number, or mechanism, or it goes. Official taglines, vertical names, and product names stay exactly as written.