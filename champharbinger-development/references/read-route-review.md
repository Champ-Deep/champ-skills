# Read routes: links and predicate coverage

Use when building or reviewing a read-only aggregate route (attention, counts, badges).

## Every href must resolve to a page that exists

- The Inbox is `/inbox?campaign=<id>`. Only `src/app/(app)/inbox/page.tsx` exists, and the Inbox rebuild (t_769636a1) keeps the `?campaign=` contract. There is no `/inbox/<id>` route, so an href built that way 404s even when a card's contract spells it.
- Before returning any href, `ls "src/app/(app)/<path>"` (dynamic segments show as `[id]`) and grep `src` for how existing links reach that page. A contract href that has no page is a brief error: build the working URL and say so in the handoff, do not ship the 404.
- Known pages: `/campaigns/[id]`, `/aisdr/review`, `/inbox` (query param).

## Mutate every predicate, not only the ones the brief names

A brief lists the near misses it thought of. The PR 221 attention read passed both mandated mutations, yet stayed green with its "at least one person" `exists` deleted and with its reply `reviewStatus = 'pending'` deleted, because no seed row was an empty task or a rejected or approved-unsent answer draft. Before handing off, delete each `where` clause and each JS `.filter` once, and add a near-miss row for every survivor.
