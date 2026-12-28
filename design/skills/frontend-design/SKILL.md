---
name: "frontend-design"
description: "Create distinctive, production-grade frontend interfaces with high design quality. Use when asked to build web components, pages, artifacts, posters, dashboards, data visualizations, or apps on any platform (web, mobile, desktop, foldable, screenless companion). Avoids generic AI aesthetics. Includes a Design System Generator, 50+ styles, 161 palettes, 57 font pairings, 25 chart types across 10 stacks, a gated Expressive Tier (3D carousels, endless and scattered galleries, shader distortion), liquid-glass navigation rules, and device-class guidance for wide foldables and screenless wearables. MANDATORY TRIGGER for any UI/UX work, frontend code, design system creation, component building, dashboard design, chart creation, or mobile, foldable, and wearable companion UI."
---

This skill creates distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. It combines two systems: the **Impeccable** design language (anti-patterns and principles by Paul Bakaus, Apache 2.0) with a **Design System Generator** (concrete styles, palettes, fonts, and product-type intelligence inspired by UI UX Pro Max).


**House rules (Champ).** Before building, load `design-director` and apply its house rules: full width with no dead margins, rectangular CTAs with labels that are not bold, varied button effects (never one magnetic effect on every button), transparent logos with no white box, no short rule before an eyebrow, zero em or en dashes and no section signs, expandable or flippable cards, mobile first, 21st.dev components and MicroKit interactions, the live signature blocks (`executive-one-pager/references/systra-blocks.md`) where the page has sourced figures, and pages hosted on Cloudflare.

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked.

## Standing gate: load before you build

**Public, indexable pages default to SSR or build-time SSG/prerendering** (Next.js App Router, Astro, static HTML, or Worker-rendered HTML), never a client-only CSR SPA (`<div id="root"></div>`). Reserve CSR SPAs for authenticated apps and internal tools (`noindex`). Every public page must avoid vibe-coded SEO pitfalls and pass the raw-HTML `curl` check in `seo-toolkit/references/ssr-seo-hygiene.md`.

**Human-readable HTML always starts with visual distillation.** For a brief, meeting page, run sheet, summary or readout, load `research-to-visual` and `executive-one-pager` before designing, even when the request sounds like a format conversion. For a genuinely longer report or proof showcase, also load the routed format skill; retain the executive first-screen answer/ask and progressive-disclosure principles. Then load the brand skill and `visual-verify`. Inspect a relevant prior branded artifact. Source 21st.dev components for the evidence, workflow or decision interaction, not only a contents rail. A navigation component around verbatim paragraphs does not satisfy this gate. Default-rest content must be visual and concise; full context lives in closed disclosures. This applies to human-facing documents, not indiscriminately to application screens.

Any HTML, page, form, checklist, dashboard or single-file artifact deliverable starts by loading this skill, the applicable brand skill (for Champions work, `champions-group-brand`), and `visual-verify`, before a line of markup is written. Building first and styling after, or shipping the first render without running visual-verify's audit and screenshot gate, is the failure this order exists to prevent: the deliverable arrives broken or generic-looking and the whole thing gets rebuilt. The design skills decide the look; visual-verify is the only proof the look survived contact with a browser.

**21st.dev components are non-negotiable for all front-end work** (Deep's standing rule). Before hand-writing a filter bar, command palette, data table, date picker, or any component class 21st offers, check the registry and install through the shadcn CLI. Full procedure, the env-var setup, and the registry quirks (keyframes-only CSS, shadcn overwriting your edits, proving the address under test serves your build) are in [21st-registry reference](references/21st-registry.md). Only write custom components when 21st genuinely has no equivalent, and say so in the report. Hardcoded demo copy (a "from last month" trend line, sample names) is not a rejection reason: you own the source after install, so edit the string out. Reject on structure or dependencies, and name at least two searched candidates per component class you end up hand-writing. When the deliverable is static single-file HTML rather than a React app, the shadcn install path does not apply: port the component into vanilla CSS and JS against the page's own tokens, credit the id in a CSS comment, and say plainly in the report that a vanilla port was used. The full recipe (source capture, theme-variable remap, reduced-motion and static-export branches, and the probes that prove the ported behaviour) is in [21st vanilla port reference](references/21st-vanilla-port.md). **Kokonut UI is the companion library to check and try alongside 21st.dev for all frontend development**, especially buttons, cards and interaction patterns. Verify the existing API key through the live MCP/registry, install the chosen source with shadcn, adapt it to the project, and name the actual mounted or build-rendered components in the handoff. A catalog lookup or unused installation is not adoption. For static sites, build-time React rendering is valid for CSS-only components and avoids a client-framework migration.

<!-- ui-library-picker -->
**Pick the library before hand-building a component.** Load `ui-library-picker` and its `references/component-adoption.md`, including for a UI polish pass. Run `python3 /Users/deep/champ-skills/design/skills/ui-library-picker/scripts/pick.py "<task>" --all`. Order: brand and DESIGN.md, host framework and existing kit, then foundation/specialist/design candidates. Search 21st.dev for structural page regions even when an existing specialist wins. Main records actual preview-reviewed component ids in the brief before frontend implements. Check live entitlement, not a fixed retrieval cap. Preserve the host stack, avoid blanket CLI overwrites, retheme from the brand and prove mounted source plus working behaviour. At most one expressive accent, and none when the task does not need one.

## Companion skills (chain, do not pick one)

| Need | Load with this skill |
|---|---|
| Marketing page that must convert or look premium, outcome-first refresh keeping the copy, 21st.dev sourcing in every mode | `frontend-design-pro` |
| A part, page or site that must not read as generic AI output | `genjutsu` (the anti-generic checklist) |
| Critique, polish or audit of an existing UI rather than a new build | `impeccable` |
| A visual page built from text (report, one-pager, showcase) | start at `research-to-visual`, which routes to the format skill; this skill supplies the design system underneath |
| Revising one page across several rounds of the user's rulings while a build is still running | `celsus-client-call-prep`'s audience-facing resource page: queue a self-contained delta brief per round, rebuild the whole page once, re-run the gate, never patch the built file in parallel |

## Two-phase pipeline: build, then polish

This skill is **Phase 1**: structure, the design system, and the first cut of styling. It pairs with a **Phase 2** refinement skill, `ui-polish`, which hunts the residual "AI tells" (emoji icons, default palettes, decorative graphics where data belongs, overstuffed sidebars, static pricing) and replaces them with senior-designer choices.

Use the project DESIGN.md as the contract the polish pass reads. Create it only when missing and within the brief. For a fix or feature on an existing project, keep task-specific design and verification notes in the task workspace or PR body, not the project spec. After you finish Step 3, hand off to Step 4.

## Priority System

Rules ranked by impact. When time is limited, address higher priorities first.

| Priority | Domain | Why it matters |
|----------|--------|----------------|
| CRITICAL | Accessibility | Legal compliance, user inclusion. Non-negotiable. |
| CRITICAL | Touch & Interaction | Broken touch = unusable product on 60%+ of devices. |
| HIGH | Performance | Slow apps lose users. CLS, lazy loading, image optimization. |
| HIGH | Style Selection | Wrong style = wrong audience impression. Match product type. |
| HIGH | Layout & Responsive | Mobile-first is the default. Broken layouts kill trust. |
| HIGH | Surface & Device Class | Wide foldables and screenless companions break every assumption a phone breakpoint makes. |
| MEDIUM | Typography & Color | Polish layer. Bad fonts/colors feel "off" even if functional. |
| MEDIUM | Animation & Motion | Delight layer. Missing motion feels static; bad motion feels cheap. |
| MEDIUM | Forms & Feedback | UX friction. Bad forms lose conversions. |
| HIGH | Navigation | Lost users don't convert. Consistent patterns build confidence. |
| CONTEXT | Charts & Data | Critical when present, irrelevant when absent. |
| CONTEXT | Expressive Tier | Gated. Enormous differentiation upside, enormous slop and perf downside. |

---

## Default Baseline: DESIGN.md

Anchor every frontend output on the project's **DESIGN.md**. Our nine sections below are a house checklist, not the [Google DESIGN.md specification](https://github.com/google-labs-code/design.md). [VoltAgent Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) supplies design references, not project specs. Respect the file's existing format; use `design-md` when the project requires Google's token format or lint/export.

→ *Consult [design-md-baseline reference](reference/design-md-baseline.md) for the full schema, curated index, closest-analog table, authoring workflow, and Champions brand-skill integration rules.*

**The 9-section DESIGN.md schema:**

| # | Section | Purpose |
|---|---------|---------|
| 1 | Visual Theme & Atmosphere | Mood, density, design philosophy |
| 2 | Color Palette & Roles | Semantic color names, hex values, functional roles |
| 3 | Typography Rules | Font families, complete hierarchy tables |
| 4 | Component Stylings | Buttons, cards, inputs, navigation with all states |
| 5 | Layout Principles | Spacing scales, grid systems, whitespace philosophy |
| 6 | Depth & Elevation | Shadow systems, surface hierarchies |
| 7 | Do's and Don'ts | Design guardrails and anti-patterns |
| 8 | Responsive Behavior | Breakpoints, touch targets, collapsing strategies |
| 9 | Agent Prompt Guide | Quick color refs, ready-to-use prompts |

**Precedence chain** (highest wins):

```
Applicable brand skill > project DESIGN.md and existing tokens > original draft for unresolved choices
```

If a Champions Group or venture brand skill is loaded, its tokens override the DESIGN.md wherever they conflict. The DESIGN.md fills in everything the brand skill doesn't specify.

**Two additions to Section 8 (Responsive Behavior):** every DESIGN.md must now also declare a **device class** (pointer surface, wide-foldable, or screenless companion) and, if the expressive tier is used anywhere, a **motion budget** line stating the frame target and the reduced-motion fallback. See "Surface & Device Class" and "The Expressive Tier" below.

---

## Step 0: Design System Generator → DESIGN.md

Before writing code, resolve the project design system. Reuse its DESIGN.md if present; write one with the checklist above if it is missing and the brief calls for a new design system.

1. **Resolve DESIGN.md source** using the precedence chain:
   - Read the applicable brand skill and the project's `DESIGN.md`; keep working tokens and patterns in place.
   - If there is a real gap, use one [reference pattern](reference/design-md-baseline.md#2-upstream-reference-library) that serves the same user job. Write the adaptation in your own words. If nothing fits, generate an original direction using the steps below.

2. **Identify product type** and match to recommended styles.
   → Consult [styles database](reference/styles-database.md) for product-type-to-style mapping.

3. **Select style direction** from 50+ named styles or create a hybrid.
   → Consult [styles database](reference/styles-database.md) for the full library.

4. **Generate palette** from 161 curated palettes or derive from brand colors.
   → Consult [color reference](reference/color-and-contrast.md) for palette database + OKLCH system.

5. **Select font pairing** from 57 curated pairings matched to the style.
   → Consult [typography reference](reference/typography.md) for pairing database.

6. **Define spacing/layout tokens**: 4pt base grid, semantic names.
   → Consult [spatial reference](reference/spatial-design.md) for token systems.

7. **Declare device class and motion budget.** Which surfaces does this ship to, and what is the frame and payload ceiling.

8. **Record the decisions** in a new project's DESIGN.md using the house checklist or its required token format. For work on an existing spec, keep any task notes in the brief; do not replace the root spec. Reuse its CSS custom properties / tokens.

**Design System Persistence**: Create a Master set of tokens. For specific pages or components, create Override layers that extend the master. This prevents drift.

```
Master tokens → Page overrides → Component overrides
(base truth)    (contextual)      (exceptional)
```

---

## Step 1: Design Context

Before building, clarify who it's for. Great design is impossible without context:

- **Target audience**: Who uses this product and in what context?
- **Use cases**: What jobs are they trying to get done?
- **Brand personality/tone**: How should the interface feel?
- **Platform**: Web, iOS, Android, desktop, wide-foldable, screenless companion, cross-platform?

If the user has brand guidelines or a brand skill, load and apply those. If ambiguous, ask. Code tells you what was built, not who it's for.

**Polish is not the whole test.** Visual polish alone does not exit the AI-slop category if the content itself is generic. A flawless layout wrapped around hollow, could-apply-to-any-brand copy is still slop, arguably worse, because the polish makes it more persuasive-looking while saying nothing. The content must earn its place same as the pixels do.

---

## Step 2: Design Direction

Commit to a BOLD aesthetic direction. "Clean and modern" is not a direction. It's a non-decision.

- **Purpose**: What problem does this solve? Who uses it?
- **Tone**: Pick from the [styles database](reference/styles-database.md) or go custom. Starting points: brutally minimal, maximalist, retro-futuristic, organic, luxury, playful, editorial, brutalist, art deco, soft/pastel, industrial, neo-grotesque, Swiss, Memphis, Scandinavian, cyberpunk, neo-brutalist, glass, neumorphic, editorial grid, monochrome, duotone, gradient mesh, paper/analog, terminal/hacker, vaporwave, hand-drawn, corporate sharp, warm tech, cold precision.
- **Constraints**: Framework, performance budget, accessibility level (AA minimum, AAA preferred).
- **Differentiation**: What makes this UNFORGETTABLE? The one thing someone remembers.

**CRITICAL**: Bold maximalism and refined minimalism both work. The key is intentionality, not intensity.

**A rejected first build is an architecture complaint, not a styling one.** When Deep comes back with "the template is really bad" or worse, stop patching colors, spacing and radii: that repairs the surface of a composition already judged worthless, and the next reply will reject it too. Restart the page architecture instead, around one concrete structural metaphor, then re-derive palette and type from it. Name the metaphor in one line before writing markup.

**Diagnose which round was rejected before choosing a response.** Three different failures get the same complaint:

| What he says | What failed | Response |
|---|---|---|
| The whole thing sucks, do it yourself | The lane's judgment | The work returns to the main lane (see `model-routing`); never re-spec the same brief to the lane that just failed. |
| It looks generic / "could be any brand" | Architecture or content | Restart the page architecture. Restyling a composition already judged worthless produces a second rejection. |
| "The pages here are so badly done" | Design skill skipped | The page was hand-assembled to hit a deadline without loading this skill, the brand skill or `visual-verify`. The composition cannot be rescued: rebuild from the loaded chain, and do not defend the hand-built version's craft. |
| One element is off | Polish | Go back as a change request with the specific element named. |

The same rejection a *second* time always means the first diagnosis was wrong: re-diagnose before patching again.

For prose-heavy editorial, service or data pages the strongest anti-generic metaphor is the **document**, not the landing page: title block, numbered clauses, a sticky margin index with scroll spy, hairline-ruled dense tables, line-drawn figures labelled Fig. N, one accent color reserved for links and callouts and a second reserved only for defects or warnings, no cards, no shadows, no fade-up entrances. Editorial or technical *object* beats editorial *skin*: a page that reads as a spec sheet, ledger, dossier or field guide passes the swap test where a recolored card grid never does.

**A working page with dead space is not finished.** A build can pass every functional check (zero console errors, correct behaviour, no page scroll) and still read as unfinished: an empty rail, a stretched native input, an orphaned card in an odd-column grid, a start screen anchored to one corner. Judge the screenshot against the direction before reporting done, and treat those layout defects as a required pass, not as notes for later. Functional proof and design proof are separate claims, and only one of them was measured. Measure the gap in the state the user works in, not only the load state: a form that opens on an action (clock in, edit) can leave 400px of air under the other column at every desktop width while the idle shot looks balanced. Writing that gap into the handoff's `limits` does not finish the pass; fix it or the review returns it.

**Prove the direction on one section before building the site.** An open-ended "what direction do you want" costs a full rejected build; a screenshot of one representative section, headline through tables, costs one turn. Build that single section end to end, screenshot it, and only then extend the grammar to the remaining pages (the homepage as the index sheet of the same document system). Derive every later page from the proved section rather than re-inventing per page, and carry the same tokens, rules and figure style across all of them.

---

## Step 3: Build with the Priority System

### CRITICAL: Accessibility

Non-negotiable. Check BEFORE shipping.

- Contrast: 4.5:1 body text, 3:1 large text and UI components
- Focus states: visible ring on all interactive elements. Never `outline: none` without replacement. Use `:focus-visible` for keyboard-only rings.
- Keyboard: tab order, skip links, roving tabindex for composite widgets
- ARIA: labels on icon buttons, descriptive alt text, live regions for dynamic content
- Touch targets: 44x44px minimum (use padding/pseudo-elements for visual compactness)
- Reduced motion: `@media (prefers-reduced-motion: reduce)` is not optional
- Canvas and WebGL surfaces need a DOM equivalent. If content only exists inside a shader or a 3D scene, it does not exist for a screen reader or for search.

### CRITICAL: Touch & Interaction
→ *Consult [interaction reference](reference/interaction-design.md)*

- 44x44px minimum touch targets, 8px spacing between
- Immediate loading feedback (optimistic UI, skeleton screens over spinners)
- Progressive disclosure: simple first, advanced behind expandable sections
- Empty states that teach, not just "nothing here"
- Not every button is primary. Use ghost, text links, secondary styles.

### HIGH: Style Selection
→ *Consult [styles database](reference/styles-database.md)*

- Match style to product type and audience
- Once you choose a style, commit fully. Mixing metaphors kills cohesion.
- Use SVG icons. Never emoji as structural UI elements.
- No sparklines as decoration
- No modals unless truly no better alternative
- **No colored `border-left`/`border-right` side-tab stripes** on cards, list items, callouts, or alerts. Per Impeccable (github.com/pbakaus/impeccable), this is "the single most recognizable AI-dashboard tell." Use fill, weight, or a leading icon to signal status instead.
- **No rounded-square icon tile sitting above every section heading.** That generic-SaaS pattern (icon in a soft rounded box, centered above a heading, repeated per section) reads as templated. Vary the treatment or drop the tile.
- **No dark glows** (soft colored box-shadow blooms behind cards or text on dark surfaces) as a default decoration. If used at all, it must be load-bearing for one hero moment, not sprinkled across the UI.
- **No shimmer skeletons.** The pulsing grey bars across a loading card are the loading-state tell for every generated dashboard. Prefer content placeholders with real copy, a spinner naming the operation, or rendering the shell and filling data in. Skeletons only where the user explicitly asked for them.
- **No filter and sort chips.** Removable pill-shaped tags for active filters, close icons on selections, and pill-button filter bars are the default data-product UI. Use a labelled select, a segmented control, or a plain list of checkboxes, and show the active state on the control itself. Reserve chips for user-generated token input.
- **No tabbed auth.** The Sign in / Sign up tabs sharing one card are a stock pattern. Prefer a single form with the alternate path as a text link below the primary action.
- **No hover label swaps on buttons.** A label that changes on hover hides the action text at the moment of intent. Keep the label static and animate a secondary element (arrow, underline) unless the brand signature calls for the swap.

**Glass: the ban stands, with one sanctioned exception.**

Decorative glassmorphism, meaning frosted panels sprinkled across cards, sections, and hero backgrounds because they look futuristic, remains banned. It is one of the loudest AI-slop tells and it wrecks contrast.

The exception is **liquid glass as a navigation material**. Platform design systems have converged here, and it now reads as native rather than as decoration. Use it ONLY on surfaces that float above scrolling content:

| Sanctioned | Banned |
|---|---|
| Floating bottom tab bars and pill navs | Content cards |
| Sticky top bars that overlay scrolled content | Page or hero backgrounds |
| Search fields and command bars that hover | Form containers, tables, dashboards |
| Toolbars, sheet handles, transient overlays | Anything static that never overlays anything |

Rules when you do use it:

- Glass is a **material for things that float**, never a texture for things that sit still. If nothing scrolls beneath it, it is decoration and it is banned.
- Contrast is measured against the **worst-case backdrop**, not a friendly screenshot. Test the nav over a white image and over a black one. If either fails 4.5:1, add a scrim or a tint layer until both pass.
- Always ship a **solid fallback**: `@supports not (backdrop-filter: blur(1px))` gets an opaque surface at the same token color.
- Respect `prefers-reduced-transparency` alongside `prefers-reduced-motion`.
- Blur is expensive. Cap it to one or two glass layers per screen and never nest them.
- Do not stack glass on a gradient mesh. That combination is the single fastest route to looking generated.

### HIGH: Layout & Responsive
→ *Consult [spatial reference](reference/spatial-design.md), [responsive reference](reference/responsive-design.md), [platform reference](reference/platform-guidelines.md)*

- Mobile-first: base styles for small screens, `min-width` queries to enhance
- Visual rhythm through varied spacing. Tight groupings, generous separations.
- `clamp()` for fluid spacing
- Asymmetry. Break the grid intentionally for emphasis.
- Don't wrap everything in cards. Never nest cards.
- In a two-column section (stepper plus detail panel, list plus summary), let both columns end on one baseline: `align-items: stretch` on the grid, not `start`, or the shorter column stops mid-air and reads as unfinished space.
- A two-column section where each side carries its own data set must keep both sides clear of the seam at mobile width. Below about 700px a 50/50 split leaves each side under 180px, so a row that lays its label and value out on one line runs under the divider or out of the viewport: stack the label over the value and shrink the label, then probe both panes (`every t => t.getBoundingClientRect().right < mid - 4` on the left, `.left > mid + 4` on the right, plus row `top` equality across panes). Grid `align-items: stretch` alone cannot rescue it, because wrapped text overflows nothing and audits clean.
- When one hero column runs much taller than the other and the short one ends in dead air, fill it by moving an existing panel from the tall column into the short one, not by trimming margins or centring: centring just relocates the air symmetrically and still reads as empty. Measure the gaps with bounding boxes before and after, and name the reorder at the mobile breakpoint in the report.
- Dead space inside a single column closes the same way: a gap under a hero's copy block is fixed by moving the next interactive element (the search field, the CTA) up to sit directly beneath the copy, not by shaving margins above and below or centring the block. Re-measure the gap with bounding boxes after the move and report the new element order in the handoff.
- Left-aligned text with asymmetric layouts > centering everything
- Container queries (`@container`) for component-level responsiveness
- Safe areas: `env(safe-area-inset-*)` for notches, home indicators

### HIGH: Surface & Device Class
→ *Consult [responsive reference](reference/responsive-design.md), [platform reference](reference/platform-guidelines.md)*

Breakpoints were built on an assumption that is now breaking: that bigger means taller. The current generation of foldables opens to a display that is **wider and shorter**, and a whole product category has arrived with **no display at all**. Decide the device class in Step 0 and design to it.

**Class A: wide foldables**

The current fold generation (Galaxy Z Fold 8 and the Apple foldable widely expected to follow) closes to a narrow squarish cover screen and opens to a short, wide panel closer to a small tablet in landscape than to a large phone.

- Never key layout off width alone. Query **aspect ratio**. A 1.5 ratio at 800px wide is a different product than a 0.6 ratio at 800px wide.
- The dangerous state is short-and-wide. Vertical space is the scarce resource. Sticky headers plus sticky footers plus a keyboard can leave almost no content window.
- Prefer **two-pane list/detail** on unfold rather than one stretched column. A 900px measure of body text is a reading failure regardless of device.
- The cover screen is a real design target, not a degraded phone. Treat it as a glanceable surface: one primary action, no multi-step forms.
- Handle **continuity**: state must survive fold and unfold, mid-scroll and mid-input. Test the transition, not just the two end states.
- Respect hinge and posture APIs where the platform exposes them. Do not place a primary control under the fold.
- Test matrix additions: cover screen, unfolded, unfolded with keyboard raised, and the fold transition itself.

**Class B: screenless companions**

Rings, screenless fitness bands, and camera or audio glasses have no canvas. The interface moved off the device and into three places: the companion app, haptics, and a status light.

- **The companion app becomes the entire product surface.** All design effort concentrates there.
- **Density inverts.** Screenless wearables produce continuous data and no place to read it, so the companion app must show far more at one glance than a normal mobile app would. Think one dense summary surface with expandable detail, not a stack of generous cards each holding one number. Google Fit's Fitbit-era redesign is the reference: everything in one place, tap to expand.
- Read the [charts reference](reference/charts-and-data.md) before building this. Glanceable density lives or dies on micro-charts, not on stat cards with icons.
- **Haptics are the only output channel on-device.** Design a vibration vocabulary the way you would design a sound palette: distinct, few, learnable, documented in the DESIGN.md. Three patterns people can distinguish beats eight they cannot.
- **A status light is a communication system.** Camera-on indication on glasses is a privacy contract, not a decoration. It must be unambiguous, non-defeatable, and legible to bystanders as well as the wearer.
- **Input is gone.** No tap targets, no gestures, no confirmation dialogs. Anything requiring a decision has to be deferred to the phone or resolved by a sensible default. Design the default, then design how the user later discovers and corrects it.
- Notification discipline is the core UX problem. A device that can only buzz must earn every buzz.
- For glasses specifically: audio and location become primary output. Directions, context, and confirmations are spoken or spatial. Write those strings with the same care as UI copy. → [ux-writing reference](reference/ux-writing.md)

### MEDIUM: Typography & Color
→ *Consult [typography reference](reference/typography.md) for 57 pairings, [color reference](reference/color-and-contrast.md) for 161 palettes*

**Typography:**
- NEVER default to Inter, Roboto, Arial, Open Sans, Lato, Montserrat
- Modular type scale with fluid sizing (`clamp` for display, `rem` for body)
- Body: 16px minimum, 1.5+ line-height, max 65ch measure
- No orphan words: set `text-wrap: balance` on headings and display titles so lines wrap evenly, and `text-wrap: pretty` on body paragraphs and leads so no block ends on a single word
- No monospace as lazy "technical" shorthand

**Color:**
- OKLCH for perceptually uniform palettes
- Tint neutrals toward brand hue (0.01 chroma)
- Never pure black (#000) or pure white (#fff)
- 60-30-10 rule: 60% neutral, 30% secondary, 10% accent
- Avoid the AI palette: cyan-on-dark, purple-to-blue gradients, neon accents
- **Gradient text via `background-clip: text` is banned outright.** Do not clip a gradient to text for "impact." Use weight and size to create emphasis instead.
- Dark mode is NOT inverted light mode

**Optional verification.** For anything shipping as live HTML, `npx impeccable detect <path or URL>` runs a zero-LLM scan against Impeccable's 59 deterministic anti-pattern rules. Useful as a final check alongside the AI Slop Test below, not a replacement for it.

### MEDIUM: Animation & Motion
→ *Consult [motion reference](reference/motion-design.md)*

- 100/300/500 rule: 100ms feedback, 300ms state changes, 500ms layout
- Animate ONLY `transform` and `opacity`. Height: `grid-template-rows: 0fr → 1fr`
- Exponential easing: `cubic-bezier(0.16, 1, 0.3, 1)` for entries
- Never bounce or elastic
- Stagger: `animation-delay: calc(var(--i) * 50ms)`

These rules govern **product UI without exception**. The narrow set of cases where compositor-only animation is not enough is handled by the expressive tier below, under explicit gates.

### MEDIUM: Forms & Feedback
→ *Consult [interaction reference](reference/interaction-design.md), [ux-writing reference](reference/ux-writing.md)*

- Visible labels always. Placeholders are NOT labels.
- Validate on blur, not every keystroke
- Error formula: What happened? Why? How to fix?
- Undo > confirmation dialogs for destructive actions
- A write-only secret field (token, password) shown blank on a form pre-filled from a saved record must not let the primary submit silently clear the saved secret or reset state that hangs off it (approved tools, modes, webhooks). Keep the saved secret when the field is blank, or say plainly before the post what saving will remove and require an explicit second press. The test drives the re-save from the reloaded state and reads the saved record back, because the first-save path never exercises it.

### HIGH: Navigation
→ *Consult [platform reference](reference/platform-guidelines.md)*

- Bottom nav: 5 items max (mobile)
- Consistent back behavior
- Deep linking support
- Skip links for keyboard users
- If the nav floats, it may use liquid glass under the rules in Style Selection above. It still needs a solid fallback and a worst-case contrast check.

### Charts & Data Visualization

For an intelligence workspace, make the acceptance unit a changed analytical state, not a rendered chart. Require useful drill-downs, cohort definitions and denominators, missing-evidence states, and controls that change the answer without inventing values. A polished gallery of the customer's existing chart types is not new analytical capability.

A stat or footer fed by a second request has three states, not two: loading, loaded-empty, failed. Collapsing loading into the loaded-empty branch (`data ? find(...) ?? null : null`) prints a fabricated 0 or "nothing recorded" until the request lands. Render a loading marker until it settles, and prove it by delaying that endpoint in the browser test and reading the value mid-flight.

A polling loop survives a bad poll. A status page that polls a long job (a run, an export) must keep its timer alive through a non-ok or failed response: show the notice, schedule the next poll, clear the notice when a good poll lands. Returning early on `!res.ok` freezes the page on "running" forever while it tells the user to try again. Prove it with a stub that answers running, then 503, then done, and assert the done state arrives without a reload. A failed poll after a good one keeps the last good data on screen with the retry line beside it; swapping the region for its first-load error state blanks content over one transient 503.

A "since you last looked" cursor written when the user opens a feed must not feed the next poll of the same session: the poll then asks for nothing new and the open list empties under the reader. Read the cursor once at mount and poll with that value. A fixture stub that ignores the cursor parameter cannot catch this, so make the stub honour it (return empty at or after the written cursor) and assert the open rows survive one clock-advanced poll.

When an asynchronous response contains scene-specific data, render it only if its scene and source match the current selection. Clearing stale state in an effect alone leaves one render where the new component can receive the old data shape and crash.

Keep home-page search and comparison choices aligned with backend capabilities. Regional aggregate data cannot support company-level filters or inferred country totals. Compare links must preserve the requested cohorts and respect the same feature gate as the destination.
→ *Consult [charts reference](reference/charts-and-data.md) for 25 chart types*

When the interface includes data:
- Chart type based on the QUESTION (comparison, trend, distribution, composition, relationship)
- Accessible: don't rely on color alone. Use patterns, labels, or both.
- Tooltips for detail-on-demand
- Responsive: simplify on mobile
- Always label axes. Always include units.
- Never pick text colour inside a palette tile by ramp index. Compute it per theme from relative luminance (target 4.5:1) and store one ink variable per swatch step per theme, because the same step index lands at different lightnesses in a light and a dark ramp; the audit in `visual-verify` is where the measurement is enforced.
- For screenless-companion apps, invert the usual restraint. Dense multi-metric summaries with drill-down beat sparse one-number cards, because this app is the only place the data can be read.

---

## Step 3.5: The Expressive Tier (gated)

A set of high-craft techniques now separates memorable sites from competent ones: cinematic 3D carousels, endless and scattered gallery canvases, and shader-driven image distortion. Used well, they are the differentiation Step 2 asks for. Used by default, they are the next generation of slop and they will tank the performance budget.

**These are opt-in, not baseline. Every gate below must pass before you reach for them.**

### The gates

1. **Surface gate.** Permitted on hero sections, portfolios, marketing pages, launch and campaign pages, and case studies. **Banned on core navigation, dashboards, forms, settings, checkout, and any task-completion flow.** If a user has a job to finish, get out of the way.
2. **Fallback gate.** A complete, good-looking non-WebGL, non-animated version must exist and must be what ships to `prefers-reduced-motion: reduce`, unsupported contexts, and low-power conditions. Build the fallback first.
3. **Performance gate.** Declare the budget in the DESIGN.md before building. Hold 60fps on mid-tier hardware, not on your laptop. Lazy-init below the fold, tear down off-screen scenes, cap texture sizes, and never block first paint on a shader compile.
4. **Semantics gate.** Real DOM content underneath. Canvas is a presentation layer, never the only copy of the information.
5. **Narrative gate.** It has to mean something. The strongest examples of these techniques are storytelling devices where the motion carries the content forward. Motion with nothing to say is decoration.

### The techniques

**Cinematic 3D carousels.** On load, cards expand outward from center toward the edges rather than sliding in a flat row. The value is sequencing: the reveal orders the story. Keep the depth subtle enough that text stays legible, keep the sequence under roughly 800ms total, and make sure the carousel is fully operable by keyboard and swipe once the entrance completes.

**Endless and scattered galleries.** Two variants. The *endless* one loops a finite set of images (ten is plenty) into an apparently infinite scroll or drag with a sense of depth. The *scattered* one abandons the grid and places elements freely on a pannable canvas, closer to a Figma board than a page, with hover and click interactions per element. Both need: a visible affordance that the canvas is draggable, an escape route back to a linear list, virtualized rendering so offscreen items cost nothing, and a genuinely usable keyboard path. The best-in-class version of this is a zoomable spatial gallery where you pull back to an overview and dive into a single piece. That is also the most expensive thing in this document. Do not attempt it without the performance gate signed.

**Shader-driven image distortion.** Displacement, ripple, grain, and refraction applied to imagery, buttons, or type. Now within reach through mainstream tooling: shader support is arriving in mainstream design tools, and Unicorn Studio exports shader and distortion effects into HTML, Framer, or Webflow. Restraint is the whole game. One distorted hero image reads as art direction. Distortion on every image reads as a filter someone discovered. Distortion works when it is tied to brand meaning, and it fails when it is a texture applied uniformly. Never distort anything a user must read, and never distort a control's hit area away from its visual area.

### The expressive-tier slop test

The 2024 to 2025 tell was a purple gradient and a glass card. The next tell is a WebGL scene that could be dropped onto any brand without changing meaning. Ask: **if I swapped this effect onto a competitor's site, would anyone notice it was wrong?** If not, it is decoration. Cut it or tie it to the story.

---

## Step 4: Polish Pass (Phase 2 handoff to ui-polish)

A first build is rarely the shippable build. Once Step 3 is functionally complete, run a polish pass before delivery.

1. **Hand the DESIGN.md to `ui-polish`.** It reads the same tokens you produced, so refinement enforces the system rather than reinventing it. If the `ui-polish` skill is installed, invoke it now as the second pass.
2. **If `ui-polish` is not available**, apply its checklist inline. The high-impact moves, cheapest first:
   - Replace any emoji with one icon family (Lucide or Phosphor) at a consistent size and weight.
   - Re-anchor the palette on one considered hue, kill cyan-on-dark and purple-to-blue gradients, tint neutrals, and avoid pure black or white surfaces.
   - Swap decorative stat-card icons for functional micro-charts (sparkline, trend delta, mini bar).
   - Consolidate the sidebar to 5 to 7 items, and move settings-type routes into an account-card popover.
   - Collapse per-row buttons into a kebab menu, and use icons with tooltips over text chips.
   - Move creation flows into a modal with advanced options collapsed by default.
   - Rebuild billing as two columns with usage donuts and a recommended, differentiated plan set.
   - On landing pages, lead with stylized screenshots of the real product over generic icons.
   - Audit glass: every frosted surface must be a floating one. Anything static goes solid.
   - Audit the expressive tier: throttle the CPU to 4x in DevTools and re-check. If it stutters, it ships as the fallback.

The goal of Phase 2 is the AI-slop test below: it should be impossible to tell an AI made this.

## The AI Slop Test

If you showed this interface and said "AI made this," would they believe you immediately? If yes, redesign.

The DON'T guidelines above are the fingerprints of AI-generated work. The classic set is 2024 to 2025 vintage: purple-to-blue gradients, cyan on dark, emoji as icons, glass everywhere, Inter for everything. The emerging set is 2026 vintage: untethered WebGL scenes, uniform image distortion, liquid glass applied as texture rather than as material, and infinite galleries with no way out. Actively avoid both.

---

## Implementation Principles

- Match code complexity to aesthetic vision
- Every design should be different. Vary themes, fonts, aesthetics. NEVER converge on common choices.
- Customize component libraries aggressively. Default components are the enemy of distinctiveness.
- Test on real devices, not just DevTools
- Check contrast on dark/colored backgrounds. Text must be explicitly light-colored.
- Creativity and performance are not a trade-off to split. The reference-quality expressive work loads fast and runs smooth. If it is jittery, it is not finished.

## Multi-Stack Support
→ *Consult [platform reference](reference/platform-guidelines.md) for detailed guidance*

| Stack | Key patterns |
|-------|-------------|
| **React / Next.js** | CSS Modules, Tailwind, CSS-in-JS. Server components for perf. |
| **Vue / Nuxt** | Scoped styles, CSS variables, Nuxt UI. |
| **Svelte / SvelteKit** | Scoped CSS, transitions API, stores for theme. |
| **Tailwind / shadcn/ui** | Customize aggressively. Override default tokens: radius, grey and font are the AI calling card. Specialists (Sonner, Vaul, cmdk, NumberFlow) come from `ui-library-picker`. |
| **HTML/CSS** | Vanilla with custom properties. Progressive enhancement. |
| **Plugin inside a host app (Hermes dashboard tab, widget)** | Use only CSS variables the host actually serves: grep the host's built CSS for each `--color-*` you reference and require a definition. A harness that defines its own copies of host variables hides the gap (the Hermes dashboard's `@theme inline` serves no `--color-foreground` or `--color-background`). Make the harness set exactly the host's variable names, and shoot one set under the host's live theme values. |
| **React Native** | StyleSheet, Animated API, platform-specific files. |
| **Flutter** | ThemeData, Material 3, custom painters. |
| **SwiftUI** | Environment values, ViewModifiers, custom shapes. |

**Design-tool interchange.** Figma is not the only source of truth to expect any more. Penpot is open source, keeps design and team features free, and its files are the likely input when a client or partner is not on Figma. Shader and distortion assets increasingly arrive from Unicorn Studio as embeddable web output rather than as a static export. When a design source is named, ask what it exports before assuming a Figma pipeline.

## Pre-Delivery Checklist

1. **DESIGN.md applied**: Existing contract respected, or a new spec written when in scope; device class and applicable motion budget declared
2. Accessibility: contrast passes, keyboard works, screen reader tested
3. Responsive: tested at 320px, 768px, 1024px, 1440px+, plus aspect-ratio checks if the target includes foldables
4. Performance: images optimized (WebP/AVIF), CLS < 0.1
5. Light/dark mode: both work, contrast parity verified
6. AI Slop Test: would someone immediately say "AI made this"? If yes, iterate.
7. Touch targets: 44px minimum on all interactive elements
8. Empty states, loading states, error states: all designed
9. **DESIGN.md consistency**: final output matches DESIGN.md tokens (spot-check 3+ components against spec)
10. **Polish pass complete (ui-polish Phase 2)**: emoji removed, palette de-defaulted, micro-charts in place, sidebar consolidated, account card present, creation in a modal, billing humanized, landing uses real screenshots
11. **Glass audit**: every frosted surface floats over scrolling content, worst-case backdrop contrast passes, solid fallback present, reduced-transparency respected
12. **Expressive tier gates**: surface, fallback, performance, semantics, and narrative gates all signed, or the tier is not used
13. **Device class verified**: for foldables, cover screen and unfolded and the fold transition tested; for screenless companions, haptic vocabulary documented and glanceable density reviewed

