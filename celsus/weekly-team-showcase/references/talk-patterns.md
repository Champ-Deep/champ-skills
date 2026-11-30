# Talk patterns

What the best performing talks in marketing, data and digital products do on stage, and what Deep's scripts take from them. Read this before writing any SAY script. A weekly job appends new speakers under the procedure at the bottom.

## How to use

1. Build the script on the house shape below.
2. In the private script, tag each beat with the move it borrows and add a short table: his move, where in his talk, what we did with it (kept, changed, dropped).
3. Swap every example the speaker uses for one of ours with a measured number. A speaker's figures are claims made on a stage, never facts for Deep to repeat.
4. State what was consumed. Captions read is not video watched: slides, delivery and the room's reaction stay unassessed unless someone watched.

Evidence rules for this file: an entry exists only when the captions were read end to end. Views are a count on a date, not proof the method works. Tools a speaker names are evidence of his method only.

## House shape

The current synthesis. Change it only under step 6 of the procedure.

| # | Move | Why it works in Deep's rooms |
|---|---|---|
| 1 | Open on a question the room answers (chat or hands) before the thesis | A team that typed something in the first minute keeps answering |
| 2 | Say the way everyone learned it, then the break | Shared ground first makes the change feel earned, not imposed |
| 3 | One visual per beat, and say who the visual is for | The room reads faster than he speaks, so the line adds the purpose |
| 4 | A named example or measured number inside 30 seconds of each claim | Claims without a name sound like a deck |
| 5 | Raise the objection in the audience's own words before they do | Removes the heckle and shows he knows the floor |
| 6 | Exercises with a clear start and end, and close on one | The close produces answers he can score next time |
| 7 | A formula that ends in a number | Gives the room something to repeat and count |
| 8 | One short line they can repeat | The line survives the meeting when the slides do not |
| 9 | End on asks with owners and dates, then invite corrections | Deep's own rule. The model speaker ends on "that is the end of my slides" |

Not copied from any speaker: a pace above about 150 words a minute, political or generation jokes, vendor mentions, a close with no ask.

Length: budget spoken words at about half the slot. A 15 minute showcase is about 800 spoken words, the rest belongs to the room.

## Speaker entries

Append only, newest last. One entry per talk.

### Oren John: The New Era of Social Media Marketing

- Source: YouTube `M4Pre4GRX7Y`, channel orenmeetsworld with Motion (Creative Analytics). Uploaded 2026-11-22. 108,577 views when fetched on 2026-11-30. 22 min 47 s.
- Field: marketing (brand and social).
- Consumed: full machine captions. Video not watched.
- Pace: about 252 words a minute (5,741 caption words).
- Moves, with timestamps:
  - 0:01 show of hands and a joke, then the thesis and the format in one sentence ("we are going to walk through how to do it and do some exercises along the way").
  - 0:01 to 0:46 "the way I learned marketing, the way many of you did", then the break ("now we are in this noise era").
  - 0:46 proof from his own screen: a screenshot of his own feed, not a stock chart.
  - 1:31 one chart he reuses (normie to fringe), introduced by who it is for: "a big part of my job is explaining modern marketing to C-suite people".
  - 2:16 names the overwhelm, then "so where do you start?" and the framework.
  - 3:02 onward: a named brand after every claim, each inside about 30 seconds.
  - 4:32 the objection in the audience's voice: "my brand is not interesting enough, no one is going to care about my B2B app".
  - 5:18, 9:04, 18:53 exercises, the second closed with the words "end of exercise".
  - 9:04 room polls on tools ("how early are we?") that make the room feel ahead.
  - 6:49 to 7:34 the calendar told as a walked timeline, week by week.
  - 16:38 a mantra: "if it is working, gas pedal", then one-word repeats ("more").
  - 18:08 a small version of a scary idea: "go 10% down the rabbit hole".
  - 21:54 a formula with a number at the end: messages times concepts times hooks, "30 or 40 pieces".
- Flaws: ends on "I believe that is the end of my slides" with no recap and no ask. Jokes lean on politics and generation stereotypes. Examples are consumer brands. Several vendor tools named.
- Used in: `Celsus/Efforts/Active/Year End Strategy 2027/2026-11-30 Brand Worlds 2027 for Sales Script (private).html`.

## Watchlist

Candidates seen but not logged as entries. Views as listed on 2026-11-30.

| id | Title | Views | State |
|---|---|---|---|
| `6r82EmpIb7s` | The world building playbook for brands (orenmeetsworld) | 103,876 | Captions read. An interview, not a talk, so no entry. One reusable exercise: the hotel test (37:39) |
| `daCB1kVOtMA` | The Most Valuable Marketing Training You'll Ever Watch (orenmeetsworld) | 338,444 | Not read. 2 h 47 min, outside the length filter |
| `pKeZ5XK2vp4` | How to start brand social media from scratch in 2026 (orenmeetsworld) | 164,442 | Captions fetched, not read |
| `rakwss6uQWs` | Brand Strategy Has Completely Changed in 2026 (orenmeetsworld and Darkroom) | 33,975 | Captions fetched, not read |
| `1YVi3iFk3V0` | How to Make a Marketing Plan, 2026 Playbook (orenmeetsworld and Air) | 37,028 | Captions fetched, not read |

## Weekly update procedure

The scheduled job follows these steps exactly. It edits this file only.

1. Read this file. Collect every id already under Speaker entries and Watchlist.
2. Search three fields with `/opt/homebrew/bin/yt-dlp "ytsearch15:<query>" --flat-playlist --print "%(id)s | %(duration)s | %(view_count)s | %(channel)s | %(title)s"`:
   - Marketing: `marketing keynote 2026`, `brand strategy talk`, `B2B marketing conference talk`.
   - Data and go to market: `B2B data go to market talk`, `sales intelligence keynote`, `revenue operations conference talk`.
   - Digital products: `product management keynote`, `SaaS product launch talk`, `AI product keynote`.
3. Keep a candidate only if it runs 8 to 60 minutes, is one speaker presenting (a keynote, a stage talk or a solo breakdown, not an interview or podcast) and its id is not already in this file. For the ten with the most views, get the upload date with `/opt/homebrew/bin/yt-dlp --skip-download --print "%(upload_date)s | %(view_count)s" <url>` and rank by views per day since upload. Take the top two, from two different fields when possible.
4. Fetch captions: `/Users/deep/.hermes/hermes-agent/venv/bin/python /Users/deep/.hermes/skills/media/youtube-content/scripts/fetch_transcript.py <id> --text-only --timestamps`. Empty output means no entry: add the id to the Watchlist with state "no captions" and take the next candidate.
5. Read the captions end to end. Append one entry in the format of the Oren John entry: source line, field, consumed, pace (caption words divided by minutes), moves with timestamps, flaws. Quote the speaker only where the words are the move. At most two entries per run.
6. Edit the house shape only when a move appears in three or more entries, or when an entry contradicts a row with evidence. Name the entries that support the change in the row.
7. When the file passes 400 lines, cut the oldest entries to source line, three best moves and flaws.
8. Never edit `SKILL.md` or any other skill from the scheduled run. A pattern that matters for short video scripts or voiceover goes into the final message under "Proposed for other skills", naming the skill.
9. Commit this file alone: `cd /Users/deep/champ-skills && git add celsus/weekly-team-showcase/references/talk-patterns.md && git commit -m "talk-patterns: add <speakers>" && git push`. If the push fails, say the commit is local.
10. Final message, no em dashes or en dashes: what was added (speaker, talk, views, the one move worth using next), what was skipped and why, any proposals. If nothing qualified, one line saying so.
