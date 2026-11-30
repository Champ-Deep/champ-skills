# Persuasion and response

A page can pass every visual gate and still fail the reader three ways: they cannot answer it, they cannot check a number, or they are pushed by pressure the source never contained. This file holds the mechanisms behind hard rules 15 and 17, the guard on each, and the snippets.

## Source and trust

The mechanisms below are standard findings from decision research (defaults, loss framing, effort, two-sided messages, fluency, serial position). None has been measured on Deep's readers. Treat them as design defaults. A measured result from a real page of ours outranks anything here.

## The line

Persuasion on these pages makes the evidence easy to check and the next step easy to take. The judgment stays with the reader. Use a mechanism only if it still works after the reader notices it: a chairman who spots invented urgency discounts the next page too.

- Urgency argues for deciding, never for one answer. "42 days overdue" is a reason to decide, not a reason to say yes.
- No invented deadlines, scarcity, social proof, defaults or costs (hard rule 13). When the source is silent, the line is left out.
- Describe the work at its real size. "Two decisions sit with you" over one decision and one handoff makes the page sound heavier than it is. Name the actions: "Give the Ranch go/no-go. Send the InfraTech deck."

## Mechanisms

| Mechanism | What goes on the page | Guard |
|---|---|---|
| Default | The ask says what happens with no reply: "No reply by Thu: we go with B", or "No reply: this stays open". | A fallback only when the source or Deep set one. Otherwise state the status quo. |
| Loss framing | One line under the ask gives the cost of waiting. | Stated figures and simple arithmetic only. |
| Lower effort | Reply controls with the answer already written. | One control per real option, including the one we do not recommend. |
| Verifiability | Each verdict number is one tap from its source line. | "As reported" labels stay. |
| Inoculation | The strongest objection, with its answer, sits beside the ask. | A real objection from the source. |
| Choice architecture | Two or three options on identical rows, the recommended one first and marked. | No decoy options. Every option is one we would accept. |
| Fluency | Natural frequencies ("2 of 30"), one unit per page, round numbers in the verdict and exact ones in detail. | The exact value is in the HTML. |
| Caveat adjacency | A caveat that changes how a number reads sits beside it: "2 of 30 delivered, neither has a confirmed time". | Never behind a disclosure. |
| Peak and end | The page ends on the ask. Phones get a sticky ask bar. | No footer of caveats after it. |
| Open loop | "1 of 3 decided" updates as the reader answers. | The count passes the claim audit. |
| Public commitment (room pages) | Each thing the room must leave with is a field typed in live, with a counter in the fixed bar. | The fields are the real commitments, not a quiz. |

## The ask contract

Every ask block carries `data-ask` and holds, in this order:

1. The action as a verb phrase ("Give the Ranch go/no-go.").
2. One line of context, then the micro-visual.
3. Owner and due date ("No date set" when there is none).
4. Reply controls, each marked `data-reply`.
5. The default line.
6. Optional, only when the source states them: the cost of waiting, and the objection with its answer.

```html
<li class="ask" data-ask>
  <h3>Give the Ranch go/no-go.</h3>
  <p>One line of context.</p>
  <div class="reply">
    <a class="rb" data-reply href="mailto:?subject=Ranch%20go%2Fno-go&body=Go.%20Proceed%20with%20the%20Ranch.">Reply: Go</a>
    <a class="rb alt" data-reply href="mailto:?subject=Ranch%20go%2Fno-go&body=No-go.%20Close%20the%20Ranch%20item.">Reply: No-go</a>
  </div>
  <p class="default">No reply: this stays open.</p>
</li>
<script>
// one tap opens a draft and also copies the reply, so a reader with no mail app can paste it into chat
document.querySelectorAll('a[data-reply]').forEach(a=>a.addEventListener('click',()=>{
  const body=decodeURIComponent((a.getAttribute('href').split('body=')[1]||''));
  if(navigator.clipboard)navigator.clipboard.writeText(body).then(()=>{a.dataset.note='Copied too';},()=>{});
}));
</script>
```

- A `mailto:` link is not a network request, so it is allowed in the offline file build (Phase 7, 1a) and it survives in a PDF.
- Recipient: the sender named on the page, from a verified source (the thread the page answers). No verified address means `mailto:` with an empty recipient, which opens a draft the reader addresses. Never guess an address.
- On a send copy (Phase 7, 2a) the reply goes to the named sender, and the control text carries no internal vocabulary.
- Reply controls are 44px tall and sit on the accent panel as ink buttons, since the accent already marks the reader's items (rule 7).

## Number to source

```html
<details class="src"><summary><span class="n" data-fold>42<small>days</small></span><span class="q">How was the delay calculated?</span></summary>
<p>Open 91 days against a 49 day deadline. Source: {file and line the figure came from}.</p></details>
```

The number stays visible at rest. The summary names the question the click answers.

## Interactions that carry meaning

Build these before any hover polish. Each one degrades to a readable page at rest, with scripts off, and in `?static=1`.

| Interaction | Hook | Rule it serves |
|---|---|---|
| Reply controls on each ask | `data-ask`, `data-reply` | 17 |
| Tap a verdict number for its source | `details.src` | 5, 13 |
| Choosing an option rewrites the consequence line | radio inputs plus one text node, stated figures only | 13 |
| Status mix bar filters the rows | buttons on the bar cells, `hidden` on rows | 4 |
| Sticky ask bar on phones | `position:sticky; bottom:0` on a one-line ask | 1 |

## Cold-read prompt

Give a fresh subagent only the text of the 390px first screen, with no brief and no source:

> You are the reader this page was written for. You have ninety seconds and only this screen. Answer in one line each: 1. What is the answer? 2. What is waiting on whom? 3. By when? 4. What happens if nobody replies? Write "not stated" where the screen does not say.

Compare the four answers with the verdict brief. A mismatch or a "not stated" on 1 or 2 fails the page. A "not stated" on 3 or 4 is fine only when the source is silent too. If no outside reader ran it, report a self-check, not a reader pass.

## Headline chain

`scripts/measure.py` prints the h1 and every h2 in order. Read them alone. They must make the argument: answer, why, what is blocked, what happens next. A heading that only names a topic breaks the chain.

## Room pages

A page shared on a screen during a meeting follows the same rules with one change: the ask is what the room leaves with. State it as the h1, give each commitment a field typed in live, show the open count in the fixed bar, and export the commitments with the notes. The question-deck pattern is in `celsus-client-call-prep`, `references/run-of-show-and-live-loop.md`.
