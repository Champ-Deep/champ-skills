---
name: interview-prep
description: "Build interview prep materials for a job candidate before you talk to them, a prep note (candidate snapshot, role-fit analysis, real risks/tensions to probe, must-ask questions, verdict framework) plus a companion live-scoring HTML scorecard you can click through during the call. Saves both into the vault's Atlas/Hiring/ folder in house style (dark theme, orange accent, click-to-score dots, auto-verdict). Use this whenever anyone on the team is about to interview a candidate for any role at any Champions Group company, for example 'prep me for my 10am with the candidate', 'help me get ready for this interview', 'I'm interviewing someone for the SDR role, can you help', 'screen this resume before we talk', 'build a scorecard for this candidate', or when a resume/CV is shared alongside any mention of a call, interview, or meeting with that person. Trigger even if they don't say the word skill, don't name a format, or just paste or attach a resume and say something like 'help me prep for this.'"
---

# Interview Prep

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Turns a resume plus whatever you already know about the role into two things a hiring manager can actually use in the room: a written prep note, and a live-scoring HTML sheet to click through during the call. The goal is not a generic question bank, it's a prep grounded in the specific tension between what this candidate actually is and what this specific seat, on this specific team, at this specific stage, actually needs.

## Why the two-document split

The prep note is for reading beforehand and re-reading afterward, it's the narrative: who is this person, why might they be a fit, where's the real risk. The scorecard is for during the call, when you don't have time to read paragraphs, you need a question, a "what a good answer sounds like," and a button. Keep them separate. Don't try to cram live-scoring UI into the markdown note or narrative analysis into the HTML.

## Step 1: Gather what you have

- If a resume or CV was attached (PDF, docx, or pasted text), read it fully. Don't skim, the details that matter most (a date overlap, a vague claim next to a specific one, a certification from a course mill versus a real credential) are easy to miss on a fast pass.
- Note the role and company/team if given. If it's ambiguous, check the vault: `Atlas/Companies/`, `Atlas/Products/`, any existing job description, and prior notes in `Atlas/Hiring/` for the same or an adjacent role. Reaching 95% confidence on WHO this is for and WHAT seat it is matters more here than in most tasks, because a prep built against the wrong seat is actively misleading in the room. If no job description exists anywhere, infer the seat from the team's actual products and say so explicitly in the note, naming which products the inference came from and telling the user to correct you if their version differs. An inferred seat that is flagged stays useful; an inferred seat that is stated as fact misleads the interviewer in the room.
- Reconcile scheduling against the coordinator's latest reply and the user's calendar. Report requested day, candidate availability, proposed slot, and confirmed invite as separate facts. An availability window without a date does not confirm the requested day, and a clear calendar does not mean a meeting was booked. Name the calendar checked; when no slot is confirmed, put the recommended time on a Kanban decision card rather than reporting it as booked.
- While you have the invite open, verify three things and report them: (a) does the invite title name the same role you were told this is, invites get reused across seats and a mismatch means nobody knows which seat this actually is; (b) does any attendee email match a contact on the resume, a mismatch is worth one line in the note; (c) does the entry actually carry a join link, calendar APIs often return a null online-meeting field even when the invite body has one, so check and tell the user where to find it instead of letting them discover a missing link at start time.
- Check the candidate's public footprint where the resume claims one: a linked npm package, a GitHub profile, a portfolio. Verify existence and read what is really there, then write what you found into the note as a `Checked online` block. A verified public artifact (package published, repos pinned or absent) is far stronger evidence in the room than any resume bullet, and "1 weekly download" style facts are exactly what turns a "production use" claim into a fair question to ask. If the resume arrives as a mail attachment (Outlook/Graph), pull the bytes with the authenticated download tool to a scratch path and read that file, don't guess the content from the mail body or from an older copy of the same-named resume.
- Look for prior candidate reviews or scorecards in `Atlas/Hiring/` to keep scoring dimensions and tone consistent across candidates. For a later round, start with the prior interview recap and the coordinator's latest thread. Match the full name and verified address to the resume, then match that person to the role, exercise, and delivery owner from the recap. Keep separate candidate tracks even when both names, projects, or referrals appear in one request.

## Step 2: Understand what "good" looks like for this seat

Don't write generic PM/engineer/sales questions. Read enough about the actual team, product, and stage to know what's really being tested. A two-person freelance build has completely different needs than a 50-person org, an early MVP has different needs than a mature product, a regulated domain has different needs than an unregulated one. This context usually lives in the vault (product dossiers, `CLAUDE.md` files in relevant repos, prior meeting notes) — read it before drafting questions, the same way you would before writing anything else for this user.

The single most valuable thing you can find is a genuine tension: a place where the candidate's strongest instinct might actually work against what this role needs. That tension, if it's real, should become the "must-ask" question that decides the meeting. Don't manufacture one if it doesn't exist, if the candidate is a clean fit, say so and focus the prep on confirming depth rather than inventing conflict.

For a technical seat (software developer, AI/ML), go one step past confirming the footprint exists: read what is actually in the repos and build the must-ask from it. The mechanism the candidate can be asked to trace line by line, a QA or fallback step written into the repo, a push dated the day before the interview, a short course certificate that explains why the scaffolding looks generated. Each beats a generic debugging question because the answer is checkable against the file. The tension that decides these seats is a polished repo against the candidate's ability to trace it, so ask for the one file the candidate chooses and listen for whether they wrote it or generated it.

For the clone-and-measure part of that check, use `references/code-footprint-audit.md`: the commands to pull every repo into scratch and get commit counts, first and last dates, authors (including bot and AI-builder authors), line counts per file, notebook cells, committed-secret and `.env`-in-history detection, README placeholders, and live-demo status, plus the table of how to phrase each finding as a question rather than a verdict. Never print a found credential anywhere, detect it, name its kind, drop the value.

## Step 3: Write the prep note

Save as `Atlas/Hiring/Interview Prep - <Candidate Name> (<Role / Team>).md`. Structure:

```markdown
---
type: interview-prep
candidate: <name>
role: <role and team/company>
interviewer: <who's taking the interview>
date: <today>
source-resume: <filename if applicable>
tags: [hiring, prep]
---

# Interview Prep: <Candidate>, <Role>

**Meeting:** <time/logistics: invite title (flag if it names a different role), attendee emails, whether a join link exists and where to find it>

## Candidate snapshot
<table: current role, tenure, prior roles, education, certifications, core domain, relevant technical/functional fluency>

**What I checked online:** <verified public footprint: package published or not, repo profile, portfolio, plus what was absent. One or two lines>

## Why they're in the room
<grounded fit analysis: what specifically about their background maps onto this seat's actual needs, referencing real project/product context, not generic "strong communicator" filler>

## Where the fit is genuinely uncertain
<real tensions and gaps, not manufactured ones. Distinguish "worth probing" from "should assume the worst." If something looks like a resume red flag (date overlap, unverified claim, tenure pattern), name it plainly and note it deserves a direct, non-accusatory question rather than a verdict>

## Must-ask (2-4 questions that decide the meeting)
<the highest-leverage questions, each with a one-line "why this matters">

## Secondary probes
<lower-priority questions, time permitting>

## Verdict framework
<what a genuine pass looks like vs a genuine fail, tied to the must-ask questions, not a vague "good vibes" bar>

## Related
<wikilinks to relevant vault notes: product dossiers, prior candidate reviews, role context>
```

Ground every claim in something you actually read, either the resume or the vault. If you're speculating (e.g., "he might expect enterprise-scale process"), say so as a hypothesis to test in the interview, not a fact.

## Step 4: Build the live-scoring scorecard

Start from `assets/scorecard-template.html` in this skill's directory. It has the full dark-theme CSS and the scoring JavaScript already built and tested, don't regenerate this from scratch, that's exactly the kind of boilerplate that's easy to get subtly wrong (broken score math, mismatched question IDs between the buttons and the JS array) if rewritten each time. Read the template, then fill in the placeholders and duplicate the `<section class="q">...</section>` block once per question:

- Title, hero copy, and candidate snapshot card: replace directly with content from the prep note.
- One `<section class="section">` per dimension you're testing (3 to 6 sections is usually right, more than that and interviewers stop using it live).
- One `<div class="q">` per question inside each section, each with:
  - `qtext`: the actual question to ask
  - `why`: one italic line on what it's testing
  - `good` / `bad` / `probe` boxes: what a strong answer, a red-flag answer, and a "push here" moment look like
  - a `scorerow` with 1 to 5 score buttons, `data-q` attribute matching a unique question ID
- Update the JavaScript `allQ` array at the bottom to list every question ID you used, in the same order they appear. This array drives the running total, the progress bar, and the auto-verdict, if it's out of sync with the buttons on the page the scoring will silently break. Build the sections, questions, snapshot, flags and `allQ` in one pass of a script or one edit, not by hand-editing eight near-identical question blocks, hand-editing is where a `data-q` id drifts out of sync with its array entry. That pass can be `scripts/build_scorecard.py`: it takes a JSON spec of the same shape as this step (snap, flags, must, secs with qs) and writes the filled file, then self-checks for leftover placeholders, a `data-q`/`allQ` count mismatch and any dash character, exiting non-zero on any of them. Write the spec in one go with `json.dump` rather than typing JSON by hand; a fill written from scratch still needs the same static checks, they are what catches a fill that silently missed a row.
- If one or more questions are decisive (the "must-ask"s that gate the whole hire), wire their IDs into the verdict logic the same way the template does, so a low score on any of them overrides an otherwise-good total. The template carries a `gates` array; with one gate, use a one-element array. Not every scorecard needs this, only add it if a question genuinely gates. Gate and percentage verdicts only evaluate once every question has a score, so a partially scored card reads "In progress" no matter how good the scored answers are, don't read that as a verdict.
- Save as `Atlas/Hiring/<Candidate Name> - <Role short> Interview Scorecard.html`.

**Verify the scorecard before you hand it over.** Filling a multi-question template by hand is the failure-prone part: two independent breakages are invisible to the eye and to a static screenshot. (a) Grep the saved file for `{{` and `}}`, both must print 0, an unfilled placeholder ships as literal text. (b) Count `data-q` attributes and compare against `allQ.length`, a mismatch silently drops scores from the total. (c) Run the em dash check: the page must contain zero em dashes and zero en dashes in any form, the literal UTF-8 characters (grep for the bytes directly, `grep -c $'\xe2\x80\x94'`), the HTML entities (`mdash`, `ndash`), and any other dash entity. A byte-level grep for `mdash` alone is not sufficient, it counts the entity form and misses a literal `—` that the same fill step may have introduced, and both render a dash on screen. (d) Prove the verdict logic runs, not just that the page looks right: the buttons and the gate are JavaScript, and no screenshot exercises them. Headless Chrome in one shell loop, swapping an injected `<script>` before `</body>` per scenario, is enough and needs no browser tooling:

```bash
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"  # probe your own path
mk(){ sed "s#</body>#<script>$1</script></body>#$F" > t.html;
  "$C" --headless=new --disable-gpu --virtual-time-budget=2000 --dump-dom file://$PWD/t.html 2>/dev/null \
    | grep -o 'id="dockVerdict">[^<]*'; }
mk "document.querySelectorAll('.dots').forEach(d=>d.querySelector('[data-v=\"5\"]').click())"   # expect Strong yes
mk "...click all 5s, then click a gate's data-v=2 button"                                        # expect No hire (gate fail)
```

Cover at least: all-high (advance), a gate scored 2 or low (gate fail), a middling total (borderline), and a low total with the gate cleared (capability gaps). That is four verdict paths, each a separate scenario, and they are the whole point of the file: a scorecard whose math you did not exercise is an unverified deliverable regardless of how it renders. In the scenario scripts, apply the bulk fill first and the gate override last: a `forEach` that clicks a score on every dot also overwrites the gate you set a moment earlier, so the ordering bug reads as "the gate does not work" when the gate is fine. Also cover one partially scored card (expect "In progress") and one untouched card (expect "No recommendation yet"). Then shoot the page once and open the image (see Step 5 and the visual-verify gate) for layout, contrast and clipping. Screenshot from a scratch copy whose path has no spaces, `cp "$OUT" shot.html && "$C" ... file://$PWD/shot.html`; an unquoted or unescaped space in the file path splits the URL argument and Chrome exits without writing an image, and the only symptom is a missing output file.

If the call is imminent (under an hour) and the user already has the chat prep, the scorecard is the whole remaining job: skip the markdown prep note, go straight to the filled template, and say in the handoff that the note is not written. A live-scoring sheet beats a note the interviewer cannot click while the candidate is talking.

## Step 5: Wrap up

Present both private prep files to Deep. Keep the chat summary short and lead with the next decision or a calendar mismatch. Keep the prep note and scorecard off candidate threads and out of screen shares.

If the user also asks to share a take-home exercise, handle it separately from the private prep:

1. Recover the agreed exercise and delivery owner from the prior interview recap. Verify the intended recipient and whether the same brief already went out before handing it over. Use a read-only inbox request to check the available mailbox and relevant thread, including Sent Items and Drafts. Name whose mailbox was checked. If a coordinator owns delivery and their mailbox was not checked, treat prior delivery as unknown and have Deep confirm with that owner before sharing a second copy.
2. Main owns the assessment. Prepare only the outward-facing brief, with the task, constraints, and what to submit. Do not attach the resume, scorecard, or private notes. Keep the due date separate from any other candidate's review date and omit it unless agreed.
3. Check the handoff policy before requesting Outlook work. Inbox's HR restriction covers creating a candidate-facing draft even when Main supplies final copy. Use a private Kanban decision card for manual handoff instead: exact recipient, subject, paste-ready note, and the verified outward-facing file. Read back the attachment on the card and compare its hash to the reviewed file. Report that the packet is ready, not that a draft exists or that the brief was sent.

## Two or more candidates in one day

Back-to-back interviews (same day, same organizer, one shared meeting room) are one batch, not N independent preps:

1. Reconcile every invite against the calendar before building: the stated day is a claim, and slots sharing a room have zero buffer between them. Report at the TOP of the reply, before any candidate content: the real date, each candidate's slot, the RSVP state, the room's admission rule (waiting room, admit one at a time), and any collision with another call in the same hour. That is the part that decides whether the interviews can actually run in sequence, and no single candidate's document shows it.
2. Build one artifact per candidate as usual, each with its own sourcing.
3. End the reply with ONE side-by-side table across the candidates: slot, the single decision to make, verified signals with their source, the conditions for advancing, the unknowns to probe, and the guardrails. The interviewer reads that table in the minute before the call; the per-candidate files carry the depth. Close with what was not checked and the one live risk.

## Notes for future interviews

- This skill is deliberately not tied to one role or company. The pattern (snapshot, grounded fit analysis, real tensions, must-ask questions, live scorecard) works for an SDR, an engineer, a PM, a designer, anywhere in the Champions Group. What changes each time is the research in Step 2.
- If the user already has a job description or a set of must-have criteria, use those directly instead of inferring role needs from vault context alone, an explicit JD always beats an inferred one.
- For a later round, carry forward unresolved questions from the earlier interview instead of repeating the opening screen.
