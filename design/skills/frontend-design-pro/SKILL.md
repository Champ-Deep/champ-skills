---
name: frontend-design-pro
description: >-
  Pro layer on frontend-design for marketing pages; load both: landing pages that convert, outcome-first page refreshes keeping every word of the copy, AI-default UI polish, identity and developer handoff, premium proof pages. Every mode sources components from 21st.dev, adds MicroKit micro-interactions, locks the brand and passes a screenshot gate. MANDATORY TRIGGER for: landing page, marketing page, product page, homepage, hero section, pricing page, waitlist or coming-soon page, campaign or event page, sales page, 'page that converts', 'refresh this page', 'reskin this', 'glow up', 'showpiece design', 'looks AI-made', 'looks generic', 'looks basic', 'mediocre', 'vibe-coded', 'make it look professional', 'make it premium', 'add micro-interactions', 'looks dated', 'modernise this', 'feels soulless', 'visual identity', 'design handoff', 'design tokens', 'Figma handoff'. Replaces landing-page, page-refresh, ui-polish and design-trends.
---

# Frontend Design Pro

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Standard `frontend-design` builds the first version of an interface. This skill is the pro layer on top of it: pages that must convert, pages that must look premium, and the passes that remove the AI-default look. Brand locks from the relevant brand skill are absolute in every mode.

| Mode | Use when | Read |
|---|---|---|
| **landing-page** | Build or rewrite a page whose job is conversion: homepage, product, pricing, campaign, waitlist, hero rewrite | `modes/landing-page/MODE.md` |
| **page-refresh** | Reskin an existing page without changing its copy. Uses `modes/page-refresh/template.html` and `design-system.md` | `modes/page-refresh/MODE.md` |
| **ui-polish** | Second pass on a built UI, dashboard, SaaS app, admin or billing screen that looks generic or vibe-coded | `modes/ui-polish/MODE.md` |
| **design-trends** | Final pass: dated or soulless diagnosis, identity rebuild, motion signature, then the developer handoff | `modes/design-trends/MODE.md` |
| **showcase** | A scroll page that proves a result: case study, campaign win, event recap, data snapshot | the `showcase-page` skill |

Mode files live in the Celsus vault at `Other/Skills/frontend-design-pro/modes/`. When the vault is not mounted, use the account skills `landing-page`, `page-refresh`, `ui-polish` and `design-trends` for the same jobs.

Place or experience pages (Champions Club yachts, Champions Island, the Ranch, retreats, cruises, clinics) start from the `film-journey-page` skill and its template kit. Run the `landing-page` mode for the message order, then this skill's quality gate.


**House rules (Champ).** Before building, load `design-director` and apply its house rules: full width with no dead margins, rectangular CTAs with labels that are not bold, varied button effects (never one magnetic effect on every button), transparent logos with no white box, no short rule before an eyebrow, zero em or en dashes and no section signs, expandable or flippable cards, mobile first, 21st.dev components and MicroKit interactions, the live signature blocks (`executive-one-pager/references/systra-blocks.md`) where the page has sourced figures, and pages hosted on Cloudflare.

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked.

## Pipeline

For a new page: `landing-page` builds it (with `frontend-design` for the design system), then `ui-polish`, then `design-trends`, then the `visual-verify` skill as the closing gate. For an existing page: `page-refresh` or `ui-polish`, then `design-trends`, then `visual-verify`. Run only the modes the ask needs; say which ones you skipped and why.

Where a mode file says "after frontend-design" or names one of the other modes as a separate skill, read the matching mode file here instead.

## Shared steps for every mode

These run in every mode, in this order, before the mode's own build steps.

### 1. Brand

Infer the brand from the request or ask "which brand?" once. Load the brand skill (`lakeb2b-brand-guidelines`, `span-brand-guidelines`, `ampliz-brand-guidelines`, `metricfox-brand-guidelines`, `champions-group-brand`) and lock its colours, fonts and logo rules. No brand named means the neutral theme in `references/templates.md`. Brand rules override every palette, font and treatment in the mode files.

**Design reference before components.** Follow the `frontend-design` baseline in `reference/design-md-baseline.md`. Read the project's existing `DESIGN.md` first. For a genuinely missing direction or pattern, use one VoltAgent Awesome DESIGN.md reference as inspiration, not as the spec. Put `reference URL + pattern kept + what stays on-brand` in the brief before component selection, or record `reference: none` when nothing is missing. Keep the existing spec intact unless the brief explicitly changes the design system.

### 2. Template

For a new page, propose one template from `references/templates.md` (Case Study, Executive One-Pager, Campaign Report, Partner Pitch, Event Recap, Market or Data Snapshot) in a single AskUserQuestion, recommended first. Skip it when the request names the format.

### 3. Components: library picker, then 21st.dev

<!-- ui-library-picker -->
Load `ui-library-picker` and its `references/component-adoption.md` in every mode, including UI polish. Inspect the host manifest and existing kit, then run `python3 /Users/deep/champ-skills/design/skills/ui-library-picker/scripts/pick.py "<task>" --all`. Reuse compatible foundations and specialists; check Kokonut UI alongside 21st.dev for composition. Search 21st.dev for the structural regions even when a specialist wins. Main records preview-reviewed component ids, source/dependency/licence checks, host file, adaptation and verification in the brief before frontend implements. Preserve the host stack and brand. One expressive accent is a maximum, not a requirement.

List the 3 to 5 components the page depends on most. When the 21st.dev MCP is connected (tools `search`, `get_inspiration`, `get_component`, `search_logo`):

1. `search` each one with the query from `references/components.md` (`type:"component"`, limit 6); use `get_inspiration` when the project has a `.21st/design.json`.
2. Read names, descriptions and previews; choose.
3. Check `get_usage` live, then retrieve selected source with `get_component`; do not impose a fixed two-pull cap. Deep's paid component retrieval was unlimited on 11 Nov 2026 while hosted AI generation was off. Confirm source is unlocked and found, inspect dependencies and licence, then adapt to the existing stack and tokens. For vanilla HTML explicitly credit the source id and port status. Metadata or an unused install is not adoption.
4. `search_logo` for brand and partner logos (svgl.app SVGs).

When the MCP is not connected, say so in one line and build from the tested fallbacks in `references/components.md`. Never write an API key into a file, page or the vault; it lives in the connector settings or the `API_KEY_21ST` environment variable.

### 4. Micro-interactions from MicroKit

Every interactive element gets a clear hover, focus and touch response. Reuse its library's accessible baseline first; use `references/micro-interactions.md` only when extra motion improves feedback (MicroKit UI patterns, MIT, already ported to vanilla in the showcase kit): arrow slide-through on buttons (keep the label static; a hover label swap is opt-in, not baseline, since it hides the action text at the moment of intent), flat colour wipe on the primary CTA, border colour change on ghost buttons, solid spotlight rail on step lists, solid top rail on pills, tilt and sheen on stat cards, animated row reorder on sortable tables. One interaction per element, 200 to 500ms, brand colours, reduced motion respected. In a React project, install originals with `npx shadcn@latest add @microkit/<name>`.

### 5. Charts, tables and motion

Charts and tables follow `references/charts-tables.md` (pick by data shape, values on marks, separate scales when units differ, hairline tables with computed columns). Motion follows `references/motion.md` (one load sequence, reveals on scroll, count-ups ending on stated values, `prefers-reduced-motion`, `?static=1` for PDF and PNG export).

### 5b. Art style (only when the brief names a mood or look)

When the request asks for a style (pop art, synthwave, stained glass, claymation, glitch and so on) or a campaign, event or social look without a brand lock on the visuals, pick one of the 20 in `references/art-styles.md`. Each has a short image prompt with a `{subject}` slot, a web recipe, taste dials and an Avoid line. One style per page. The brand skill still wins on colour, type and logo; the style supplies texture, light and composition. Skip this step for product UI and data pages.

### 6. Quality gate (before delivery, every mode)

1. Render at 390 and 1440 (and dark if the page supports it). Open the screenshots with the Read tool and critique them.
2. Zero em dashes and en dashes in the HTML and any export (`grep -cP '\xe2\x80[\x93\x94]'` prints 0).
3. Run `no-ai-slop` in Gate mode on every line of copy.
4. Mobile: no horizontal overflow, 44px tap targets, cards and grids stack cleanly.
5. Zero console errors.
6. Full width on wide screens: no narrow centered column with dead space either side.
7. The Paddle bar. Would Paddle ship this? Editorial numbers on hairlines, real visuals in every section, responsive details under the pointer. If not, fix before delivery.
8. Deep's design corrections pass as a check: `visual-verify`'s `scripts/proof.py check <file>` prints 0 findings (rectangular CTAs, regular-weight CTA text, no logos on white boxes, full width, no short line before an eyebrow, varied button motion, no section signs or dashes, no slop words).
9. Public/indexable pages ship SSR or build-time SSG/prerendered HTML (never a bare CSR SPA) and pass the raw-HTML `curl` SSR/SEO gate in `seo-toolkit/references/ssr-seo-hygiene.md` (first-byte copy, single `<h1>`, unique title/description/canonical, valid JSON-LD, real 404 on unknown slugs, real `<a href>` nav, no accidental `noindex`).
10. No-restyle briefs: a new control that sits beside or replaces an existing one copies that control's full class list and its inline `style` too, not only the classes the brief names. Before handoff, put the old and new screens side by side at one width and check label alignment, width and height, then say "labels centered, same width" (or the difference) in the handoff. A sign-in swap reused `.btn btn-accent` but dropped the legacy button's inline `width: 100%; justifyContent: center`, so the new labels sat left-aligned at every width, the lane's own comparison montage showed it, and it reached Deep as a visual sign-off item.
11. Brand-world bar (`references/brand-world-2027.md`): art-directed product/offer visuals as branded UI, 4-col desktop / 2-col mobile grids with factual bullet specs where comparing items, and zero door-ambush page-load pop-ups (earned behavioral triggers and context-matched offers only).

## References

- `ui-library-picker` (skill): task-to-library lookup, three-layer rule, install findings. Run it before step 3 and again inside the UI polish mode.

`references/components.md`, `references/charts-tables.md`, `references/motion.md`, `references/micro-interactions.md`, `references/templates.md`, `references/art-styles.md`, `references/brand-world-2027.md` (editorial brand-world levers, 4/2 spec grids, earned behavior-triggered prompts). When they are not in the account copy, read them from the vault at `Other/Skills/frontend-design-pro/references/`.
