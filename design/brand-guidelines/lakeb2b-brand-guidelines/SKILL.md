---
name: lakeb2b-brand-guidelines
description: "Brand guidelines for Lake B2B: colours, fonts, transparent full-colour, reversed and all-white logo files with rules for which goes on which ground, web and case study tokens."
---

# Lake B2B Brand Guidelines

Brand guidelines for Lake B2B, enabling creation of on-brand content and materials.

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

## Brand Overview

**Company:** LakeB2B  
**Tagline:** ENABLING GROWTH  
**Industry:** B2B Data Services & Marketing Technology

The name "LakeB2B" symbolizes depth (data reservoirs) and collaborative B2B partnerships.

## Company Facts (use in copy)

- Database size: 800M+ B2B contact database (Deep, 2026-10-23). Earlier calls quoted 660M to 737M decision makers; contacts and decision makers are different counts, so label which one you mean.
- About 100+ logos onboarded a month. Strong in tech and healthcare. US about 75%, then Europe and APAC.

## Solution Verticals

| Name | Tagline |
|------|---------|
| SalesTech | Unleashing Data-Driven Lead Generation |
| MarTech | Elevating Marketing Strategies with Data-Driven Insights |
| RecruitTech | Revolutionizing Recruitment Processes |
| GrowthTech | Bespoke Solutions for CXOs |

**Naming:** Small caps = no space (SalesTech). All caps = single space (SALES TECH).

## Quick Reference

### Primary Colors (80% of designs)

| Color | Hex | RGB | Share |
|-------|-----|-----|------------|
| Gold | #FFB703 | 255, 183, 3 | 20% |
| Red | #E8033A | 232, 3, 58 | 20% |
| Purple | #6D08BE | 109, 8, 190 | 60% |

### Secondary Colors (20% of designs)

| Color | Hex | RGB |
|-------|-----|-----|
| Magenta | #DD1286 | 221, 18, 134 |
| Teal | #0095A0 | 0, 149, 160 |
| Lavender | #7A76DA | 122, 118, 218 |
| Deep Red | #C1003C | 193, 0, 60 |
| Bright Orange | #FF6903 | 255, 105, 3 |
| Navy | #011A6B | 1, 26, 107 |

### Typography

**Flat colour on every page.** The gold to red to purple gradient lives inside the logo file and nowhere else. Heroes, bands, buttons, rules, chart fills and table rows use flat Purple #6D08BE, flat Navy #011A6B or flat Gold #FFB703.

- **Primary:** Montserrat (Light, Regular, Bold, Extra Bold)
- **Secondary:** Alata
- **Fallback:** Arial
- **Web showcase pages:** a soft serif (Fraunces) is approved for display headlines only, with Montserrat for everything else and IBM Plex Mono for data labels. See `references/web-and-digital.md`.

## Logo

### Files (use these, in this order)

| File | Use |
|---|---|
| `assets/LakeB2B_Logo_Transparent.png` (2042 x 579, transparent) | master for decks, documents and print-ready PDFs on light grounds |
| `assets/LakeB2B_Logo_Transparent_720.png` (720 x 204, transparent, about 60KB) | web pages, Artifacts and single-file HTML on white or light grounds, embedded as a base64 data URI |
| `assets/LakeB2B_Logo_Reversed.png` and `_720.png` | dark grounds (navy, night heroes, dark photos): white wordmark, full-colour mark and B2B, as on brand book page 5 |
| `assets/LakeB2B_Logo_White.png` and `_720.png` | purple grounds: all-white logo, as on brand book page 5 |

Vault copies sit in `Atlas/Context Docs/Lake B2B/Brand Assets/` in the Celsus vault. The old `LakeB2B_Logo_Square.png` has a white box baked in and is low resolution; do not use it for new work.

### Rules

- Minimum digital: 180px width, on every breakpoint including phones
- Minimum print: 30mm width
- Clear space: width of the letter 'B' on all sides (16px or more around a 180px logo)
- Approved backgrounds: white, light gray, purple (#6D08BE), navy (#011A6B)
- Match the version to the ground: full colour on white or light grey; reversed (white wordmark) on navy and dark heroes; all-white on purple. Never put the full-colour version, with its navy wordmark, on a dark ground, and never box it in a white panel to force it onto one
- On a web page whose nav moves from a dark hero onto a light page, swap reversed to full colour as the nav changes ground
- `alt="LakeB2B, Enabling Growth"`; keep the 3.53 to 1 proportion

**Never:** alter colors or fonts, skew or rotate, add effects (shadow, glow, outline), recolor or invert with CSS filters, animate the logo, place on busy backgrounds, merge with other brands.

## Image Guidelines

Use real photos of real people and places at work with data, real product screens, charts of real data, or a drawn picture made for the page. No dreamy AI photos, neon, glow or glowing line networks.

Brand colour tints (purple, magenta, orange) are flat, and curved line graphics are solid lines.

## Before writing any CSS for a LakeB2B page

- Reload this skill if it was pruned by compaction; a summary saying it was loaded is not the same as having the palette in context. A page built without it drifted to improvised purple bands, gold tags with white text and a traffic-light rating scheme, and was rejected.
- Write the design direction as a comment at the top of the stylesheet first (grounds, where each brand colour may appear, type roles, one section rhythm), then write rules against it. Patching a page section by section with no direction produces a different visual decision in every section.
- Never inherit CSS from an internal page to build a client page; internal pages read as reports.
- Deep's standing basics, enforced on every section: eyebrow, number, headline and lede share one top offset across all sections; purple is the accent, not a ground, unless the brand book shows that use; gold carries dark ink only; red flag for High, gold for Medium, neutral for Low (no green, no amber); every child on a dark ground gets explicit white.
- A vision check on screenshots verifies legibility and overlap only. It will pass an off-brand or lackluster page. Judge brand fit against this file, not against the vision model's verdict.

## Client-facing rules

- A client works with LakeB2B or SPAN, never both; never show both brands to one client.
- Never name an outside delivery vendor in LakeB2B material; vendors are "we" or "our team".
- Zero em dashes and en dashes in any LakeB2B output.

## Detailed References

- **Logo specifications and files:** See [references/logo-usage.md](references/logo-usage.md)
- **Color values (CMYK/RGB) and flat fills:** See [references/colors.md](references/colors.md)
- **Web, case study and Artifact tokens:** See [references/web-and-digital.md](references/web-and-digital.md)
- **Brand book:** See [assets/Lake_B2B_Brand_Book.pdf](assets/Lake_B2B_Brand_Book.pdf)
- **Ready-made premium page kit on this brand:** the `showcase-page` skill

When the logo files or the web reference are not in the account copy of this skill, read them from the Celsus vault at `Other/Skills/lakeb2b-brand-guidelines/`.
