---
name: "film-journey-page"
description: "Builds a landing page for a place or experience (yachts, an island, a ranch, a retreat, a cruise, a clinic) where the visitor feels the place first: a scroll-driven film hero, a die-cut postcard, a painted postcard board, a ticket that is the enquiry form and a sticker footer. Use it for any Champions Club, hospitality or experience page Champ wants to look polished."
---

# Film journey page

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked.

A place sells on how it feels before anyone reads a word. This template opens with one continuous camera move that the visitor scrolls through, then hands them a postcard, a board of postcards to turn over, a ticket to fill in and a footer of stickers to play with. Champ approved it on the Champions Island page (11 Dec 2026): "this is great now and feels/looks polished". The Champions Club yacht page is the first build of the same pattern.

Build it as one self-contained HTML file with no framework. It works as a private artifact page with its assets beside it, and as a single downloadable .html with every image inlined.

## Reference builds and kit

- Champions Island page: artifact `B7KZQnR2uXrzWeEFKnEq1d`. This is the approved template.
- Champions Club yacht page: artifact `WwrD9RkBd8PvunaWayTA8W`.
- Kit, beside this file in the skills repo, and in the champions-club channel's project files under `film-journey-page/`:
  - `template/a-head.html` (head and all CSS), `template/b-body.html` (markup), `template/c-script.html` (scene loop, film, postcards, ticket, notes, footer).
  - `scripts/film.py` (writes `film.js`: timing, drive curve, beats, silhouette, cuts, sound mix), `scripts/sil.py` (measures the silhouette), `scripts/sheets.sh` (cuts frame sheets), `scripts/assemble.py` (joins the parts, injects the film data, writes the page and the standalone file).
- Copy the kit and change it. Do not retype it from this file.

## Before you build

1. **Load the house layers.** `design-director` for the house rules, the brand skill for the place (`champions-group-brand`, `champions-ranch-docs` or the brand's own), `vinh-copywriting` for any script, and `no-ai-slop` over every line of copy at the end.
2. **Collect the real facts.** What the place has, how people get there, who replies to enquiries. Read the earlier plans, photos and notes for the place. Write down what is placeholder (contacts, inbox, prices).
3. **Pick the palette from the place.** Yachts: deep sea and brass. Island: thatch, mangrove green and river gold. Each page gets its own colours and the same structure.
4. **Plan the film.** Write two or three camera concepts, one line each, and say which you picked and why. The island used "machan to river" over "ferry in" and "aerial descent through cloud", because it showed the shot the team did not have yet.

## The five sections, in order

### 1. Film hero

One continuous camera move, driven frame by frame by the scroll.
- **Start from real footage.** Ask for a drone or phone clip of the place first. Champ's list bans dreamy AI photos (sign 19), so a photoreal generated film needs his clear yes for that page. Without real footage, make the film as a moving painting in the same gouache style as the postcard, in Higgsfield, with plain daylight and no haze, glow or floating specks.
- **How to make it.** First make a still of the first frame and one of the last frame, then a video between them. Generated footage often has hard cuts and glitches. Bridge a bad stretch with a short second clip from a frame before it to a frame after it. Hide the remaining joins with the canvas transitions in the kit: a leaf pass (blur plus a green dip) and a whip pan (horizontal shift plus blur).
- **Cut it into frame sheets.** Use 896 by 504 frames, six stacked per sheet, JPEG quality around 52, under 500 KB a sheet. Take about every fourth frame, more near cuts and slow moments. `scripts/sheets.sh` has the steps.
- **Drive it.** A monotone drive curve maps scroll to film time. A focus curve keeps the subject in frame on narrow screens. A poster still fades out at the start, and the final still fades in at the end.
- **Text rises from behind a real edge** in the footage, such as a treeline, a hull or a ridge. Measure that edge from the frames with `scripts/sil.py`, smooth it over time and clip the text to it. Check the measured line over one frame before trusting it. Never guess the silhouette.
- **Four beats of copy:** a cold open title, an "inside" label, the rising line, and a final line with a short note.
- **Sound** is optional (filtered noise layers in WebAudio) and off until the visitor turns it on.
- **Reduced motion** gets two stills, with no scrubbing.
- **On phones** the same film plays, tuned for a small screen and a slow connection:
  - Load the frame sheets in order, two at a time on touch screens and four on desktop. The opening frames then arrive first, and the page never asks for every sheet at once.
  - Cap the canvas pixel ratio at 1.5 on touch screens (2 on desktop). The frames are 896 px wide, so a sharper canvas only costs battery.
  - Skip the canvas blur in the cut transitions on touch screens. Keep the cross-fade, the green dip and the whip shift.
  - Size the stage in `lvh` and the scroll track in `svh`, so the address bar showing and hiding never jolts the film.
  - Use a shorter scroll track on phones and portrait screens (about 440 svh instead of 620), larger type for each beat, and beat positions set from the top of the screen rather than from the picture.
- **Honest footage.** If the generated place does not look like the real one, say so in the report. The island film shows a small islet, not Divar.

**Second hero option: the depth glide.** In place of a video, one tall real aerial photo that the camera glides up as the visitor scrolls. A depth map drawn in WebGL makes the tree crowns slide against the ground, the copy rolls through line masks, and a small trail line counts the distance. The source is the 21st.dev forest passage hero that Champ shared for the Ranch (11 Dec 2026). It is cheaper than a film: one still and one depth map, with no video credits and no frame sheets. Port it to plain HTML, then give it rectangular buttons with text that is not bold, in place of its round pill button. Use it when the place reads best from above, such as a path, a ranch or a coastline. The Ranch page will try it first.

### 2. Die-cut postcard

- A full-bleed gouache or watercolour painting of the place, with a slow zoom and a little pointer parallax.
- One die-cut postcard (a wavy clip path) that flips to a handwritten back with a postmark and an address. Two or three colour chips restyle the card.
- Beside it: a heading, one line, and a button to ask about dates.

### 3. Postcard board

- Five or so postcards pinned on one board, a mix of portrait and landscape. Each flips to a short handwritten list. Add one pin note with a button to the form.
- The board sits on its own painting in the same watercolour style as section 2. Make it in Higgsfield with the section 2 painting as the style reference, wide (about 21:9) with a plain middle.
- Keep the painting visible. Use a soft tint for text contrast, with no heavy blur and no darkening to black. Champ's words on the first try: the background "needs to be improved just like the art in the 1st scroll".
- Under 1180 px the board becomes a grid of two columns, and under 640 px one column. Cards still flip on a tap.

### 4. Ticket form

The enquiry form is a themed ticket the visitor fills in: a boarding pass for yachts, a boat ticket for the island, an entry pass or a stable ticket for the ranch.
- **Fill in on the ticket.** Type on dashed underline fields. The kind of visit is picked on the ticket itself, and the stub is the send button. What they type inks onto the stub and the back.
- **On send,** a round stamp lands (for example "Island bound") and the ticket turns over to an "On the day" list. A "Turn it over" button flips it by hand.
- **Movement.** It tilts a little and lifts on hover only. It never wiggles.
- **The back face must sit behind the front.** Write `.pass.bp-back{position:absolute;inset:0}`. A plain `.bp-back` rule loses to `.pass{position:relative}` and leaves a ticket-sized empty block under the form. This happened on both reference builds.
- **Four handwritten notes** (Caveat) with drawn arrows. Place them from the real field positions when the page runs:
  - one note above the ticket;
  - the notes for the middle fields in the free space to the left of the ticket, under the section copy, never below the ticket's bottom edge;
  - the send note right under the stub.
  - If a note would overlap another, hide it. Hide all notes under 860 px, where there is no free space beside the ticket.
  - Champ's words: "fit the text and arrows ... in the existing free space", and "the 'then send it off' part needs to be moved right next to/under the card".
- **Its own painting.** The section has a painting of the place at dusk, calm on the copy side and detailed on the ticket side, with a light parallax.
- **Tight padding.** Leave no dead space above or below the ticket.
- **On phones** (under 640 px) the ticket is one column, with the stub as a strip at the bottom and the send button full width. It sits straight, with no tilt. Its back stays: the stamp lands and the ticket still turns over to the "On the day" list. Never hide the back on phones: a hidden back turns a sent ticket into a blank card. Every field is at least 16 px, so iOS does not zoom in when the visitor taps it. The section clips sideways overflow (`overflow-x:clip`), so a tilted ticket on a tablet never makes the page scroll sideways.

### 5. Sticker footer

- A white frame around a flat panel in the place's darkest colour. No grain and no ring pattern.
- Three columns with tape labels (for example "the island", "come over", "say hello").
- A large wordmark that writes itself in.
- Six or seven die-cut stickers the visitor can drag. They slap down with a thwack, and a double click sends one home. Make the stickers about the place. Island set: a sun with the Konkani word "suryo", a palm, the machan, a paddle board, a mangrove leaf, an "island time" bubble and a kayak.
- A back-to-top button with its own animation, and a hint line about dragging.
- **On phones** the wordmark breaks onto two lines at about 19 vw instead of running off the panel. Stickers use `touch-action:pan-y`, so a finger that lands on a sticker can still scroll the page, and a sideways drag moves the sticker. A double tap sends a sticker home, and the hint line says "double tap" on touch screens.

## Header

A fixed header with the mark, the section links, a sound button and one button to the form. Hide the section links under 960 px. Under 520 px also hide the mark's small place label and the word "Sound", keep the sound icon as a 44 px tap target, and tighten the form button, so the header fits a 375 px screen with no overlap.

## Joins between sections

Every join between two painted sections gets a soft colour band: `.seam`, a 112 to 160 px strip where the next section's own colour fades in and out (set `--seam` on each one). Skip it at the top of the footer. It replaces the backdrop blur of the first builds, which is frosted glass on Champ's no-no list, and it costs nothing while a phone scrolls. The reason for a soft join stays, in Champ's words: the seams "need to be blurred a bit so things dont look jarring from one scroll to another".

## Facts

- Invent no prices, capacities, permits, timings or claims. Contact details, the form inbox and prices are placeholders, labelled once.
- An activity that depends on permits or conditions says so (the island's water sports depend on tide, weather and permits).
- The page says once that its images and film were made for the preview.
- Do not write copy that implies the pictures are real photos of guests or past events.

## House rules that apply here

Full width. No em dashes, en dashes or section signs anywhere. No short rule before an eyebrow. Rectangular CTA buttons with text that is not bold, with a different animation for each role (sweep, draw, nudge, glint, tide). Cards flip. When the page changes, update the same artifact and keep its link. Deliver the link and the standalone .html file. Ask before anything goes live on a public host or a domain.

## Budget

Most of the cost is Higgsfield credits. The island page used about 170 credits: the film, a bridge clip and the stills, plus about 2.5 credits for the two section paintings. Say the cost in the report.

## On phones and tablets

Champ's words (14 Dec 2026): "we really need to work on mobile opptimising these sites and the template skills as well". Every page built from this template gets this pass before delivery.

1. **No sideways scroll** at 375, 390 and 768 px. Check the header, the footer wordmark, a tilted ticket and anything with `white-space:nowrap`.
2. **Tap targets** are at least 44 px: the sound button, the colour chips (40 px is the floor), the "Turn it over" buttons, the send button and the form button in the header. Buttons get `touch-action:manipulation` and no grey tap flash.
3. **Film:** the first frames show within a few seconds on a phone connection. The film scrubs smoothly at 390 px. The beat copy fits the screen and never sits under the header.
4. **Postcards:** the postcard and every board card flip on a tap and flip back.
5. **Ticket:** one column, fields at least 16 px, the stub at the bottom, and a send that stamps and turns the ticket over to its back.
6. **Footer:** the wordmark fits on two lines. The page scrolls when a finger starts on a sticker. A sideways drag moves a sticker, and a double tap sends it home.
7. **Weight:** say in the report how much the page downloads before the film plays, and the total for the film sheets.

## Checks before delivery

1. Render at 1440, 1180, 768, 390 and 375, plus reduced motion, and run the phone and tablet pass above. Open the screenshots and critique them. If no browser is available, say plainly that the page was not checked visually.
2. Scroll the film at 0, 25, 50, 75 and 100 percent, including both cut transitions. The rising text should start hidden behind the edge.
3. Flip the postcard and every board card and back.
4. Turn the ticket over and back. Nothing sits under the ticket when it is face up. Send it once with a name and contact to see the stamp.
5. At 1440 and 1180, check that no handwritten note overlaps the copy, another note or the buttons, and none runs past the ticket.
6. Drag a sticker, drop it and double click it home. On a touch screen, drag it sideways and double tap it home.
7. Count dashes and section signs: zero. Syntax-check the scripts. Every referenced asset exists.
8. Keep the standalone .html under about 12 MB.

## Good next places to try it

Each one is a place or a trip people decide on by feel. Confirm the facts with the owning team first.
- **Champions Ranch.** Champ has his own ideas for this one, and it has its own task. Wait for his brief before building.
- **bake.fit.** Champ named it as a candidate. There are no notes yet on what bake.fit is, so ask him before planning a film.
- **100X Longevity centres.** The film could walk from the street into a calm treatment room, with an appointment card as the form.
- **Champions Yacht Club Goa and Royal Champion Yachts Dubai.** The yacht page can move onto this approved version: same structure, tighter ticket notes, painted board.
- **A wellness cruise with a cruise partner.** It needs a waitlist page. The film could run from the ship's deck out to sea, with a boarding pass for the waitlist form.
- **Champion Lagoons**, the group's flagship. Only if the team wants an experience page rather than a project page.
