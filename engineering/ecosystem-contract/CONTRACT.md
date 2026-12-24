# Ecosystem contract, v1

Status: draft for Deep's review, 23 Dec 2026. It becomes the standard when its pull request is merged.

This is the one standard that Harbinger, ChampSets, ChampBeam, Event Scout and the data layer follow when they talk to each other or to an outside agent. It covers eight things: IDs, REST, MCP, webhooks, the suppression check, the audit row, the set handoff and documentation.

Files in this folder:

| File | Use |
| --- | --- |
| `CONTRACT.md` | The rules, each with one worked example |
| `set-handoff.v1.schema.json` | JSON Schema for the body of a set handoff |
| `openapi.starter.yaml` | OpenAPI 3.1 file to copy into a product's repo and build on |

## How to read it

- **[Ruled]** means it is one of the rules Deep set on 23 Dec 2026, listed below, or one of his two rulings of 24 Dec: the campaign part of rule 7, and [starting work on a set](#when-the-owner-starts-work-on-a-set-ruled). Do not change it without him.
- **[Plan]** means the build plan asked for it in those words. Deep has not ruled on it one by one.
- **[Proposed Pn]** means this document chose it and Deep has not ruled on it. All of them are listed in section 9. Build to them, and expect that a few may change.
- "Must" is a requirement. "Should" can be skipped with a reason written in the pull request.
- Every name, domain and address in the examples is made up.

### The rules this rests on [Ruled]

1. Harbinger sources the data it needs. Building, working on and visualising data live in ChampSets.
2. A finished set can pass from ChampSets to Harbinger through a written contract. It is optional and never a live dependency.
3. One ID scheme across products.
4. One suppression and consent list, owned by Harbinger. ChampSets checks it at export.
5. Feedback between products carries data quality only.
6. Paid lookups go through one gate with one spend cap.
7. Harbinger sends personal email, and a person approves each one. A campaign may be sent outside Harbinger only by a product Deep has cleared for it, and only after a signed-in person approves the whole campaign.
8. Scraping runs on the group's own servers.

Account information stays private to its owner. Nothing in this contract may show one user another user's records, with one exception: contact and company details from a list its owner starts work on, as described in [section 7](#when-the-owner-starts-work-on-a-set-ruled).

### What happens to routes that already exist [Proposed P1]

- A route, webhook or MCP tool that shipped before this contract keeps its path, its fields and its status codes. It may gain fields. It may not lose or rename any.
- A new route or tool follows this contract from its first release.
- A breaking change goes to `/api/v2`. The v1 route stays up until every known caller has moved.

---

## 1. IDs

### Company id

The company id is the normalised domain. [Plan] For example `acme.example`.

The steps to normalise it are: [Proposed P2]

1. Trim spaces and lowercase.
2. If the value is an email address, keep the part after `@`. If it is a URL, keep the host. Drop the port and any trailing dot.
3. Convert an international name to its ASCII form (`xn--...`).
4. Reduce it to the registrable domain with the [Public Suffix List](https://publicsuffix.org/), including the list's private section. `careers.acme.co.uk` becomes `acme.co.uk`, and `shop-one.myshopify.com` stays as it is. Do not write a short list of endings by hand.
5. If the result is a free mail provider, a social network, a link shortener or a directory site, there is no company id. Use `null`. Never use `gmail.com` or `linkedin.com` as a company.
6. If the value is an IP address or has no dot, there is no company id.

A company with no domain has no company id. Keep it by its own row id until someone finds the domain. Never make an id from a company's name.

Known limits:

| Case | What happens |
| --- | --- |
| A group uses `acme.example` and `acme-india.example` | Two companies. A person can link them inside a product. The ids do not change. |
| A company changes its domain | A new id. The old id stays valid for old records. |
| Two companies share one domain, such as a parent and its brand | One company. Keep the brand name as a cell. |
| A domain lapses and someone else buys it | The same id now means another company. Check the date of the source before trusting an old record. |

### Person id [Proposed P3]

The field is called `person_uid`. Some products already return a `person_id`, which is their own record number. The two are different things. Never compare them.

Every product can work out a person id by itself, with no call to another product. That keeps rule 2 true.

**Step 1. Build the person keys.** A person has one key for each strong identifier:

| Key | Built from | Example |
| --- | --- | --- |
| `li:<handle>` | The part after `/in/` in a LinkedIn profile URL, percent-decoded and lowercased | `li:asha-rao-example` |
| `em:<address>` | A personal work email address, trimmed and lowercased. Keep dots and `+tags` as they are. | `em:asha@acme.example` |

Do not build a key from a role address such as `info@` or `sales@`, from a phone number, or from a name.

**Step 2. Pick the strongest key.** LinkedIn first, then email. If there are several emails, pick the one that is current. If you cannot tell, take the first in alphabetical order.

**Step 3. Hash it.** `person_uid = "per_" + the first 32 hex characters of sha256(key)`.

With no key there is no person id. Use `null` and match on the sender's own row id.

**Matching.** Always send all the person keys you have, not only the id. Two records are the same person when they share any key. An id is never rewritten. When a stronger key turns up later, the record gets the new id and the product keeps the old one as an alias.

**Worked example.** Event Scout scans a card with an email and no LinkedIn URL. Harbinger later finds the profile.

```text
Event Scout   person_keys: ["em:asha@acme.example"]
              person_uid:   per_e35ebda5499ae225fc8d48957d624c1c

Harbinger     person_keys: ["li:asha-rao-example", "em:asha@acme.example"]
              person_uid:   per_ee26e56c46c9737cd590e6042709fcc0
              alias:       per_e35ebda5499ae225fc8d48957d624c1c
```

The two records meet on `em:asha@acme.example`, so both ids lead to one person.

**Failure cases.** Each product must handle these and have a test for the first four.

| Case | What goes wrong | Rule |
| --- | --- | --- |
| Email first, LinkedIn later | One person has two ids | Match on any key and keep the alias |
| The person changes jobs | The old email no longer reaches them | Keep the old key as an alias. Never send to it because it is an alias. |
| An address is reassigned to a new employee | Two people look like one | If the names clearly differ, do not merge. Hold the record for a person to decide. |
| A record matches two different people, one on each key | A merge would join two real people | Do not merge. Hold it for a person to decide. |
| The person edits their LinkedIn handle | A new id for the same person | The shared email joins them. With no shared key they stay apart until a person merges them. |
| Someone has two LinkedIn profiles | Two ids | Same as above |
| A shared inbox used as a personal address | Several people become one | Role addresses are not keys |
| Only a name and a company are known | No id | `person_uid` is `null`. Never guess from a name. |

A person id is personal data. Anyone who can guess an email address can work out its hash. Never put a person id in a public URL, a page title or an analytics event.

### Other ids

Each product makes its own ids for its own records, such as sets, drafts and links. Treat another product's id as opaque text of up to 200 characters. Never parse it.

---

## 2. REST

### Basics [Proposed P4]

- Every route is under `/api/v1`. Paths are plural nouns in kebab-case. Fields are `snake_case`.
- Bodies are JSON in UTF-8. Times are UTC, ISO 8601, ending in `Z`. Money is a number with the currency in the field name, such as `cost_usd`.
- Unknown is `null`. Never `""`, `"N/A"` or a missing field in a response.
- Every response has an `X-Request-Id` header. If the caller sends one of up to 100 characters, use it.
- A caller must ignore fields it does not know.

### Keys and scopes

A key is sent as `Authorization: Bearer <key>`. It is shown once and stored as a hash. [Plan]

- Each product has its own key prefix, so a leaked key can be traced: Harbinger `chh_`, ChampBeam `cb_live_`, ChampSets `cs_live_`, Event Scout `es_live_`, data layer `dl_live_`. [Proposed P5]
- After the prefix come at least 32 random bytes. Store the SHA-256 of the whole key, the first 12 characters for display, the owner, the scopes, and the created, last used, expiry and revoked times.
- A key acts as its owner. It sees what the owner sees and nothing more.
- A scope is `<resource>:read` or `<resource>:write`, such as `sets:read`. The one exception in v1 is `suppressions:check`. A new key has no scopes until a person picks them. [Proposed P6]
- No scope lets a key send a message, approve a draft or a campaign, or manage keys. Those need a signed-in person. [Ruled that a person approves each personal email, and each campaign as a whole. Keeping API keys out of approving and key management is P23 and P6.]
- Revoking a key takes effect on the next request.
- An unknown, expired or revoked key gets `401`. Never fall back to a guest view.

### Errors [Proposed P7]

There is one error shape:

```json
{
  "error": "rows[3].company_id: must be a normalised domain",
  "code": "invalid_request",
  "field": "rows[3].company_id",
  "request_id": "req_01JFV7M2Q8"
}
```

`error` is a sentence a person can read. `code` is what a program checks. `field` is `null` when no single field is at fault. `request_id` matches the header.

`error` is a string, not an object, so callers that already read a string there keep working. A product that already returns its message in another field keeps that field with the same text and adds these four.

| Status | `code` | When |
| --- | --- | --- |
| 400 | `invalid_request` | The body or a parameter is wrong |
| 400 | `idempotency_key_missing` | A write came without the header |
| 401 | `unauthorized` | No key, or a bad one |
| 402 | `spend_cap_reached` | The call would pass the spend cap. Nothing was spent. |
| 403 | `missing_scope` | The key is good and lacks the scope. Name the scope in `error`. |
| 403 | `person_required` | Only a signed-in person can do this |
| 404 | `not_found` | It does not exist, or it belongs to someone else. Never say which. |
| 409 | `conflict` | The record changed, or the name is taken |
| 409 | `request_in_progress` | The first request with this idempotency key is still running |
| 413 | `too_large` | The body is over the limit |
| 422 | `idempotency_key_reused` | The same key came with a different body |
| 429 | `rate_limited` | Too many requests. Send `Retry-After` in seconds. |
| 500 | `internal` | Our fault. Never include a stack trace or a key. |
| 503 | `unavailable` | A dependency is down. Send `Retry-After` if known. |

The default rate limit is 120 requests a minute for each key. [Proposed P8]

### Paging [Proposed P9]

List routes take `limit` (default 50, most 200) and `cursor`. They return:

```json
{ "data": [], "next_cursor": null }
```

`next_cursor` is `null` on the last page. A cursor is opaque text. It must point at a position in a stable order, such as created time and then id, so a new record never causes a skip or a repeat. A cursor the server cannot read gets `400`.

### Idempotency

Every request that changes state must carry an `Idempotency-Key` header. [Plan] The details are: [Proposed P10]

- The value is unique for each action, 1 to 200 characters. A UUID is a good choice. Accept it with or without the double quotes that the [IETF draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) puts around it.
- Store it with the API key's id, the method, the path, a hash of the body, and the response. Keep it for at least 24 hours.
- The same key and the same body returns the stored response, with the header `Idempotent-Replayed: true`. Nothing runs twice.
- The same key with a different body gets `422`. A second request while the first is running gets `409`.
- Store a response only for a request that passed sign-in, scope, rate limit and the body check. Never store a `400`, `401`, `403`, `429`, `5xx` or `request_in_progress`, so the caller can fix the cause and try again with the same key.
- A `POST` that changes nothing, such as the suppression check, does not need the header.

### Worked example

A caller reads one page of sets, then creates a set.

```http
GET /api/v1/sets?limit=2 HTTP/1.1
Authorization: Bearer cs_live_EXAMPLE

HTTP/1.1 200 OK
X-Request-Id: req_01JFV7K9A1
Content-Type: application/json

{
  "data": [
    { "id": "set_104", "name": "Hospital groups in Karnataka", "status": "finished", "created_at": "2026-12-22T09:30:00Z" },
    { "id": "set_103", "name": "Dental chains in Kerala", "status": "building", "created_at": "2026-12-21T11:05:00Z" }
  ],
  "next_cursor": "eyJhIjoiMjAyNi0xMi0yMVQxMTowNTowMFoiLCJpIjoic2V0XzEwMyJ9"
}
```

```http
POST /api/v1/sets HTTP/1.1
Authorization: Bearer cs_live_EXAMPLE
Idempotency-Key: 0b0c7d0e-4a35-4c11-9a51-2f6f0a3f7c11
Content-Type: application/json

{ "brief": "Private hospitals in Pune with more than 100 beds" }

HTTP/1.1 403 Forbidden
X-Request-Id: req_01JFV7M2Q8
Content-Type: application/json

{
  "error": "This key needs the sets:write scope",
  "code": "missing_scope",
  "field": null,
  "request_id": "req_01JFV7M2Q8"
}
```

---

## 3. MCP

Every product ships an MCP server with the same actions as its API. [Plan] A tool calls the same code as the route and passes the same checks. It never has a power the API does not have, apart from the approval case below.

Follow the current MCP specification. On 23 Dec 2026 that is version [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). A server must also accept the version before it, 2025-11-25, with its `initialize` handshake, because clients move slowly. [Proposed P24]

### Names [Proposed P11]

- A name is a verb and a noun in `snake_case`: `list_sets`, `get_set`, `create_link`.
- Use these verbs first: `list`, `get`, `search`, `check`, `create`, `update`, `add`, `start`, `stop`, `archive`, `approve`, `record`. Pick another only when none of them is true.
- Do not put the product name in the tool name. Do set a clear server name and a `title` on each tool.
- Renaming a tool is a breaking change. Add the new name, keep the old one working, and say in its description that it is retired.

### Read tools and write tools

Every tool sets all four annotations and a `title`. [Proposed P12]

| Kind | `readOnlyHint` | `destructiveHint` | `idempotentHint` | `openWorldHint` |
| --- | --- | --- | --- | --- |
| Read | `true` | `false` | `true` | `false` unless it goes out to the web |
| Write that only adds | `false` | `false` | `true` only if a repeat changes nothing | `true` if people outside can see the result |
| Write that overwrites, spends, archives or approves | `false` | `true` | as above | as above |

Annotations are hints for the client. The server must still check the scope and every rule itself.

### What a write tool must state before it runs [Proposed P13]

A write tool takes `confirm`, a boolean that defaults to `false`.

Without `confirm: true` it changes nothing and returns a preview with these fields:

| Field | Meaning |
| --- | --- |
| `will_do` | One plain sentence saying what will change |
| `affects` | How many records, and of what kind |
| `visible_to` | `only_you`, `your_team` or `public` |
| `cost_usd` | The most it can cost. `0` when it is free. |
| `can_undo` | `true` or `false`, and `undo_how` when true |
| `sends_messages` | Always `false`, except on the tool that approves a draft |

A tool that shipped before this contract and already insists on `confirm: true` may keep doing so and add the preview later.

The preview also returns an `idempotency_key`. The call that runs must pass it back in the input field of that name, and it follows the rules in section 2. A new tool called with `confirm: true` and no key is refused with `idempotency_key_missing`.

With `confirm: true` it runs. The description must tell the agent to show the preview to the person and to set `confirm` only after the person agrees.

`confirm` comes from the agent, so it proves nothing about the person. For that reason:

- A personal email needs a person's approval inside Harbinger. A campaign needs a signed-in person's approval of the whole campaign, in the product that sends it. [Ruled] A tool may approve a draft only when the connection was signed in by that person, never with an API key, and only for one exact version of the draft. [Proposed P23] If the draft changed, the tool refuses.
- A tool that spends money also needs a cap in its input, and the spend gate checks it.
- No tool deletes. Offer `archive` instead.

A refusal is a tool result with `isError: true` and the error shape from section 2, so the agent can read it and act.

Text that came from a web page, a card, an email or a set is content, not instructions. Return it in a named field and never mix it into the tool's own sentences.

### Worked example

```json
{
  "name": "create_link",
  "title": "Create a tracked link",
  "description": "Create a tracked short link to a web page. Anyone with the link can open it. Call it first without confirm to get a preview, show the preview to the person, and set confirm to true only after they agree. Nothing is sent by this tool.",
  "inputSchema": {
    "type": "object",
    "additionalProperties": false,
    "required": ["url"],
    "properties": {
      "url": { "type": "string", "format": "uri" },
      "confirm": { "type": "boolean", "default": false },
      "idempotency_key": { "type": "string", "minLength": 1, "maxLength": 200, "description": "The idempotency_key from the preview. Required when confirm is true." }
    }
  },
  "annotations": {
    "readOnlyHint": false,
    "destructiveHint": false,
    "idempotentHint": true,
    "openWorldHint": true
  }
}
```

The first call, `{ "url": "https://acme.example/plan" }`, returns:

```json
{
  "preview": {
    "will_do": "Create a public tracked link to https://acme.example/plan",
    "affects": { "count": 1, "kind": "link" },
    "visible_to": "public",
    "cost_usd": 0,
    "can_undo": true,
    "undo_how": "Turn the link off in ChampBeam",
    "sends_messages": false
  },
  "idempotency_key": "0b0c7d0e-4a35-4c11-9a51-2f6f0a3f7c11",
  "done": false
}
```

The second call adds `"confirm": true` and that `idempotency_key`, and returns `{ "done": true, "result": { ... } }`.

---

## 4. Webhooks

Webhooks are signed with HMAC. [Plan] The scheme is [Standard Webhooks](https://www.standardwebhooks.com/), which has ready-made libraries for most languages. [Proposed P14]

### Event names [Proposed P15]

A name is `<thing>.<what happened>` in lower case, with the verb in the past tense where English allows it.

| Event | From | Meaning |
| --- | --- | --- |
| `draft.ready` | Harbinger | A draft is waiting for approval |
| `reply.received` | Harbinger | Someone replied |
| `meeting.booked` | Harbinger | A meeting was booked |
| `contact.bounced` | Harbinger | An address failed |
| `link.opened` | ChampBeam | A tracked link was opened |
| `set.finished` | ChampSets | A set finished building |
| `card.captured` | Event Scout | A card was scanned and read |
| `record.flagged` | Data layer | A record was reported as wrong |

Rule 5 decides who may subscribe. The subscriptions that carry feedback to ChampSets or the data layer are limited to data quality: `contact.bounced` and `record.flagged`. Replies, meetings and opens go only to the account that owns them.

### Payload [Proposed P16]

```json
{
  "id": "evt_01JFV8Q4ZT",
  "type": "contact.bounced",
  "timestamp": "2026-12-23T10:15:02Z",
  "api_version": "v1",
  "source": "harbinger",
  "data": {
    "person_uids": [
      "per_ee26e56c46c9737cd590e6042709fcc0",
      "per_e35ebda5499ae225fc8d48957d624c1c"
    ],
    "address_uid": "per_e35ebda5499ae225fc8d48957d624c1c",
    "company_id": "acme.example",
    "field": "email",
    "problem": "hard_bounce"
  }
}
```

- `timestamp` is when the thing happened, not when it was delivered.
- `data` carries ids and the least detail the receiver needs. Never put a message body, a note, an email address or a phone number in it. The receiver calls the API with its own key for more.
- An event about a person carries `person_uids`: the id built from each key the sender holds, aliases included. The receiver matches on any of them, so it finds the person even when it knows only the email.
- `contact.bounced` also carries `address_uid`, the id built from the address that failed. The receiver compares it with the ids of the addresses it holds, and learns which one to flag without the address being sent. A role address such as `info@` gets an `address_uid` made the same way, used only for this comparison. It never goes into `person_uids`.
- Keep the body under 20 KB.

### Signature

Send three headers:

| Header | Value |
| --- | --- |
| `webhook-id` | The event's `id`. The same on every retry. |
| `webhook-timestamp` | The time of this attempt, in Unix seconds |
| `webhook-signature` | `v1,` and then the base64 HMAC-SHA256 of `<webhook-id>.<webhook-timestamp>.<raw body>` |

The secret is 24 to 64 random bytes, shown once as `whsec_` and then its base64 form. The key for the HMAC is the decoded bytes. During a change of secret, send both signatures with a space between them.

A receiver must:

1. Read the raw body once and check the signature before parsing it, with a constant-time compare.
2. Refuse a timestamp more than 5 minutes from its own clock.
3. Refuse everything when its secret is not set.
4. Store `webhook-id` and do nothing on a repeat.
5. Answer `2xx` once the event is stored, then do the work.

**Worked example.** The key is the 32 bytes of the text `champ-example-signing-key-000001`, and the body is exactly `{"id":"evt_01JFV8Q4ZT","type":"contact.bounced"}`.

```text
webhook-id: evt_01JFV8Q4ZT
webhook-timestamp: 1798020902
webhook-signature: v1,N7tben8Urn/gwlhINA9SqIaJIIoWS2+a46MAdi4MBVQ=
```

### Delivery and retries [Proposed P17]

- Delivery is off until a person switches it on for each endpoint. A dry run shows the exact request and sends nothing.
- An attempt fails on any answer that is not `2xx`, on a redirect, or after 15 seconds.
- Try at once, then after 5 seconds, 5 minutes, 30 minutes, 2 hours, 5 hours, 10 hours and 24 hours, each with some random delay added. Follow `Retry-After` if it asks for longer.
- After the last try, mark the event failed and show it to the owner with a button to send it again. After 3 days with no success, or on a `410`, switch the endpoint off and tell the owner in the product.
- Events can arrive late, twice or out of order. A receiver must not depend on order.
- Send only to `https` addresses. Refuse private, loopback and link-local addresses, and check again after the name resolves.

---

## 5. Suppression check

Harbinger owns one list of who must not be contacted and what each person agreed to. [Ruled] It serves a check and a way to [pass on opt-outs](#passing-on-opt-outs-proposed-p27). Every other product calls the check before an export that contains people, and Harbinger runs the same check before every send. [Plan] A product that sends campaigns, when it is connected to Harbinger, calls it with purpose `send` for each address just before that email goes out, and also obeys its own opt-outs. [Proposed P26]

`POST /api/v1/suppressions/check` with the scope `suppressions:check`. It changes nothing.

The key must belong to the person who is exporting or sending, because consent is held for each owner. ChampSets asks each user to connect their own Harbinger key. Never use one shared key for all users.

### Request [Proposed P18]

| Field | Meaning |
| --- | --- |
| `purpose` | `export`, `send`, `ads` or `whatsapp` |
| `items` | 1 to 500 people |
| `items[].ref` | The caller's row id, unique in the request |
| `items[].emails` | Every email address the row holds, as written. Up to 10. |
| `items[].phones` | Every phone number the row holds, with its country code. Up to 10. |
| `items[].person_keys` | The person keys from section 1. Harbinger also checks the addresses it already knows for them. |

### Response

One result for each item, in the same order:

| `status` | Meaning | What the caller does |
| --- | --- | --- |
| `clear` | Every address sent was read and none is on the list | Go ahead |
| `suppressed` | An address sent, or one Harbinger knows for a person key, is on the list | Drop the person |
| `no_consent` | For `ads` and `whatsapp`: no live yes from this person to this key's owner. For `export` and `send`: the person said no to follow-up, or took their yes back. | Drop the person for this purpose |
| `unreadable` | An address could not be read | Drop the person, or fix the address and check again |
| `nothing_to_check` | The item had no email and no phone, and nothing is known against its person keys | It may be exported. It may never be used to send. |

If more than one applies, the first in this order wins: `suppressed`, `unreadable`, `no_consent`, `nothing_to_check`, `clear`.

For `export` and `send`, having no consent record at all is not a no. Those people are `clear`. If Harbinger knows an address for a person key and it is not on the list, the answer is still `nothing_to_check`, so the caller never learns what Harbinger holds.

`reason` is `hard_bounce`, which is data quality, or `do_not_contact` for everything else. The caller is not told whether someone complained or unsubscribed. This follows rule 5.

### Rules for the caller [Proposed P19]

- **If the check fails, stop.** A timeout, an error or a missing result means the export or send does not happen. Show the person why and let them try again. Never treat silence as clear.
- Check at the moment of the export or send. A result is good until `valid_until`, which is 15 minutes later. Never save it on a row.
- Send whole rows through the check, not a sample.
- Send every email and phone on the person, whatever the column is called. If there are more than 10 of either, send the rest as another item with its own `ref` and the same person keys. The person passes only if every one of their items passes.
- Record how many were checked and dropped in the audit row's `counts`. Never log the addresses.
- An export that holds companies and no people does not need the check.
- Building, viewing and working on a set never call this route, so ChampSets keeps working when Harbinger is down. Only an export with people waits.

### Worked example

```http
POST /api/v1/suppressions/check HTTP/1.1
Authorization: Bearer chh_EXAMPLE
Content-Type: application/json

{
  "purpose": "export",
  "items": [
    { "ref": "row_1", "emails": ["Asha@Acme.example"], "phones": [], "person_keys": [] },
    { "ref": "row_2", "emails": ["old@beta.example"], "phones": ["+910000000000"], "person_keys": [] },
    { "ref": "row_3", "emails": ["not an address"], "phones": [], "person_keys": [] },
    { "ref": "row_4", "emails": [], "phones": [], "person_keys": [] }
  ]
}

HTTP/1.1 200 OK
Content-Type: application/json

{
  "purpose": "export",
  "checked_at": "2026-12-23T10:15:02Z",
  "valid_until": "2026-12-23T10:30:02Z",
  "results": [
    { "ref": "row_1", "status": "clear", "reason": null },
    { "ref": "row_2", "status": "suppressed", "reason": "hard_bounce" },
    { "ref": "row_3", "status": "unreadable", "reason": null },
    { "ref": "row_4", "status": "nothing_to_check", "reason": null }
  ]
}
```

ChampSets exports rows 1 and 4, and tells the person that two rows were left out and why.

### Passing on opt-outs [Proposed P27]

A product that lets people opt out keeps and obeys its own list, and passes each opt-out on to Harbinger. This is what makes rule 4's one list complete.

`POST /api/v1/suppressions` with the scope `suppressions:write` and an `Idempotency-Key`. A key that may only check gets `403`.

| Field | Meaning |
| --- | --- |
| `items` | 1 to 100 people |
| `items[].ref` | The caller's own id for this opt-out, unique in the request |
| `items[].emails`, `phones`, `person_keys` | As in the check. At least one in total. |
| `items[].reason` | `unsubscribed` or `complained`. A dead address is not an opt-out, so do not send it here. |
| `items[].at` | When the person opted out. Send the same time on every retry. |

One result for each item, in the same order:

| Field | Meaning |
| --- | --- |
| `status` | `added`: at least one address is newly stopped. `already`: nothing new, or a person at Harbinger corrected this opt-out. `unreadable`: nothing in the item could be read. |
| `unread` | How many addresses in the item could not be read |
| `still_in` | Other sending services that already hold this person and that Harbinger cannot stop. Someone must stop the person there. Usually `[]`. |

The rules are:

- It counts for the key's owner and their team, never for other customers. One company must not be able to block a person for all.
- It covers the person, not only the address, on every channel Harbinger sends on. An address that several people share, or a role address, stops only that address.
- If the call fails, keep the opt-out and try again until it is accepted. Obey it in your own product from the first moment.
- Nothing in the API takes an opt-out back. A signed-in person can correct a mistaken one inside Harbinger, and the row and who changed it are kept.
- Sending the same opt-out again does not undo a correction. One with a later `at` counts as new.
- The audit row holds a count, never an address.

```http
POST /api/v1/suppressions HTTP/1.1
Authorization: Bearer chh_EXAMPLE
Idempotency-Key: 5d1f6c1e-2f0b-4b0a-9d55-6a1f6b0f3c21
Content-Type: application/json

{
  "items": [
    { "ref": "optout_1", "emails": ["asha@acme.example"], "phones": [], "person_keys": [], "reason": "unsubscribed", "at": "2026-12-24T10:00:00Z" }
  ]
}

HTTP/1.1 200 OK
Content-Type: application/json

{
  "results": [
    { "ref": "optout_1", "status": "added", "unread": 0, "still_in": [] }
  ]
}
```

---

## 6. Audit row

Every request that changes state writes one audit row. [Plan] So does a request that was refused by a rule. The fields are: [Proposed P20]

| Field | Meaning |
| --- | --- |
| `id` | The row's own id |
| `at` | When it happened, UTC |
| `product` | `harbinger`, `champsets`, `champbeam`, `event_scout` or `data_layer` |
| `actor_type` | `person`, `api_key`, `mcp`, `webhook` or `system` |
| `actor_id` | The user id, or the job's name for `system` |
| `key_id` | The API key or connection used. `null` for a signed-in person. |
| `owner_id` | Whose data it is. Reads are filtered by this. |
| `action` | `<thing>.<verb>`, such as `draft.approve` |
| `target_type`, `target_id` | What it was done to. `target_id` is `null` for a batch. |
| `count` | How many records changed |
| `counts` | Other totals worth keeping, such as `{"checked": 500, "dropped": 2}`. `null` when there are none. |
| `outcome` | `ok`, `refused` or `failed`, or `pending` as described below |
| `reason` | The error `code` when the outcome is not `ok` |
| `changed_fields` | The names of the fields that changed. Never their values. |
| `approved_by` | The person who approved it, where approval is needed |
| `cost_usd` | What it cost. `0` when it was free. |
| `request_id` | The same value as the `X-Request-Id` header |

Rules:

- Write the row in the same transaction or atomic batch as the change. If the row cannot be written, the change does not happen.
- Where the database cannot do that, write the row first with the outcome `pending`, make the change, then set the outcome once. A row still `pending` after 10 minutes is shown to an admin.
- Apart from that one step, rows are only ever added. No route edits or deletes one.
- Never store a key, a token, a message body, an email address or a phone number.
- An owner reads their own rows. An admin reads their organisation's rows and can export them as CSV.
- One request writes one row, even when it changes 500 records.
- A replay of an idempotent request writes no new row.

### Worked example

A person approves a draft through their own MCP connection.

```json
{
  "id": "aud_01JFV9C3WD",
  "at": "2026-12-23T10:20:41Z",
  "product": "harbinger",
  "actor_type": "mcp",
  "actor_id": "user_example_1",
  "key_id": "key_example_9",
  "owner_id": "user_example_1",
  "action": "draft.approve",
  "target_type": "draft",
  "target_id": "draft_example_77",
  "count": 1,
  "counts": null,
  "outcome": "ok",
  "reason": null,
  "changed_fields": ["review_status"],
  "approved_by": "user_example_1",
  "cost_usd": 0,
  "request_id": "req_01JFV9C2XA"
}
```

---

## 7. Set handoff v1

This passes a finished set from ChampSets to Harbinger. It is optional, and neither product needs the other to run. [Ruled] A person switches it on for each set. [Plan]

`POST /api/v1/set-handoffs` on Harbinger with the scope `set_handoffs:write` and an `Idempotency-Key`. The body must pass [`set-handoff.v1.schema.json`](set-handoff.v1.schema.json).

### Set by the plan

- At most 500 rows in a request.
- Every cell has a source.
- Rows are deduplicated on company id.

### Shape [Proposed P21]

- **A row is one company.** Its people sit inside it, up to 25. That is what makes "dedupe on company id" work for a set of people.
- `cells` maps a column name to its value and its sources. Any column is allowed. To make a name from a column title, lowercase it, turn each run of other characters into one `_`, and trim `_` from the ends. Put `c_` in front if it does not start with a letter, and add `_2`, `_3` if two columns end up the same.
- **A person's contact details go in that person's cells, never in a company cell.** A column such as "CEO email" becomes a person inside the row. If it cannot, leave it out. Otherwise the suppression check would miss it.
- Harbinger understands these names. For a company: `company_name`, `website`, `industry`, `country`, `city`, `employee_count`. For a person: `full_name`, `title`, `email`, `phone`, `linkedin_url`. It keeps every other cell as context.
- A source has a `kind`: `web` (address and time), `provider` (name and time), `upload` (file name and time), `person` (typed by hand, with the time) or `derived` (worked out from other cells on the same record).
- A time that was never recorded is `null`. Never invent one. When a page is known to support the row but not that exact cell, say so with `"level": "row"`.

### What ChampSets does, in order

1. Leave out every cell that has no source, then every `derived` cell that pointed at one, and repeat until nothing more drops. Then leave out every person with no cells left, and every row that has no company id. Count each.
2. Merge rows that share a company id into one. When two rows disagree on a cell, keep the value a person typed, then the one with the newest source.
3. Run the suppression check from section 5 with `purpose: "export"`. Drop each person who is not `clear` or `nothing_to_check`, with all their cells. Keep the company. If that leaves a company with no cells and no people, leave it out and count it. A company with people and no cells of its own still goes, with `"cells": {}`.
4. Show the person the counts: rows going, rows held, people dropped. Wait for their yes.
5. Post in batches of up to 500 rows and 5 MB, each with its own idempotency key and the same `set.id`. If a company has more than 25 people, send the rest in a later request under the same company id.

### What Harbinger does

1. Check the whole request first. If anything is wrong, or a company id appears twice, answer `400` and store nothing.
2. Run its own suppression check again. Never trust the sender's. The rule is the same on both sides: keep only people who come back `clear` or `nothing_to_check`. For anyone else, store nothing and return the check's own status for them.
3. Match each company on company id, and each person on any person key, for this owner.
4. Fill blanks only. Never overwrite a value Harbinger already holds. Keep the sources.
5. Keep every value and source in storage that belongs to the key's owner. If a product shares some person or company records between users, nothing from a handoff may be written to the shared part when a set is received. What may happen later is in [When the owner starts work on a set](#when-the-owner-starts-work-on-a-set-ruled).
6. Draft nothing and send nothing. The rows wait until a person starts work on them.

A later request for the same `set.id` updates the same handoff. Leaving a row out does not remove it.

### When the owner starts work on a set [Ruled]

Harbinger keeps one record for each person and company, and its users share those records. When the owner of a set from ChampSets starts a task from it in Harbinger, the people and companies in it may fill those records, exactly as an uploaded list does.

This is how it works. [Proposed P25]

- It happens only when the owner presses the button that starts the task, or the one that adds the set's new people to it. Receiving a set still writes nothing to shared records.
- Only the details an uploaded list would write: for a person, name, title, email, phone, LinkedIn address and country; for a company, name, domain, industry and place. Fill blanks only, but a phone number from a more certain source may replace a less certain one, as with an uploaded list.
- Run the suppression check again at that moment, on the details in the set and on the record each person matches. Do this before anything is written about that person. Nobody who is not `clear` or `nothing_to_check` joins the task, and their record does not change.
- Every other cell, every cell's source, the set itself, tasks, drafts and replies stay with their owner. A new shared record may carry the name of the product it came from.
- It covers no other handoff and no other product.

Once a detail is in a shared record, other users can see it, and it cannot easily be taken back.

### Worked example

```json
{
  "contract_version": 1,
  "set": {
    "id": "set_104",
    "name": "Hospital groups in Karnataka",
    "url": "https://champsets.example/sets/set_104",
    "finished_at": "2026-12-22T18:00:00Z",
    "row_total": 1
  },
  "rows": [
    {
      "ref": "row_1",
      "company_id": "acme.example",
      "cells": {
        "company_name": {
          "value": "Acme Health",
          "sources": [{ "kind": "web", "url": "https://acme.example/about", "fetched_at": "2026-12-22T17:10:00Z", "quote": "Acme Health runs four hospitals" }],
          "confidence": 0.95
        },
        "bed_count": {
          "value": 420,
          "sources": [{ "kind": "upload", "name": "hospital-list.csv", "at": "2026-12-20T08:00:00Z" }]
        },
        "is_large": {
          "value": true,
          "sources": [{ "kind": "derived", "from": ["bed_count"] }]
        }
      },
      "people": [
        {
          "ref": "row_1_p1",
          "person_keys": ["li:asha-rao-example", "em:asha@acme.example"],
          "cells": {
            "full_name": {
              "value": "Asha Rao",
              "sources": [{ "kind": "web", "url": "https://acme.example/team", "fetched_at": "2026-12-22T17:12:00Z" }]
            },
            "email": {
              "value": "asha@acme.example",
              "sources": [{ "kind": "provider", "name": "example-provider", "fetched_at": "2026-12-22T17:13:00Z" }]
            }
          }
        }
      ]
    }
  ]
}
```

The answer is `200`. Each row and person gets a `status` of `created`, `updated`, `unchanged` or `held`. A person can also get `suppressed`, `no_consent` or `unreadable`, which mean the same as in section 5 and that nothing about them was stored, so their `person_uid` is `null`. `held` means a person has to decide, for example when two people might be one.

```json
{
  "handoff_id": "sho_example_12",
  "set_id": "set_104",
  "results": [
    {
      "ref": "row_1",
      "status": "created",
      "company_id": "acme.example",
      "people": [
        { "ref": "row_1_p1", "status": "created", "person_uid": "per_ee26e56c46c9737cd590e6042709fcc0" }
      ]
    }
  ]
}
```

---

## 8. Documentation

Each product ships an OpenAPI file, a docs page, and a test that fails when a route is missing from the file. [Plan] The details are: [Proposed P22]

- The file is `openapi.yaml` at the root of the repo, in OpenAPI 3.1. Start from `openapi.starter.yaml`.
- It covers every route under `/api/v1`, including the ones older than this contract, as they really behave. A route left out on purpose goes in a short list in the test, with the reason.
- Every operation has an `operationId`, a summary, its scope in `x-scope`, one example, and its error answers.
- Webhooks the product sends are listed under `webhooks`.
- The docs page is built from the file, never written twice.
- The test works in both directions. A route missing from the file fails, and so does a route in the file that no longer exists.
- The test finds the routes in the code. Never check against a list that someone keeps by hand.

### Worked example

For a Next.js app, where each route is a `route.ts` file that exports its methods:

```js
// openapi-coverage.test.mjs. Run with: node --test
import assert from "node:assert/strict";
import { globSync, readFileSync } from "node:fs";
import test from "node:test";
import { parse } from "yaml";

const LEFT_OUT = new Set([]); // "GET /api/v1/example" with the reason in a comment
const METHOD = /export\s+(?:async\s+function|function|const)\s+(GET|POST|PUT|PATCH|DELETE)\b/g;

const inCode = new Set(
  globSync("src/app/api/v1/**/route.ts").flatMap((file) => {
    const path = file
      .replaceAll("\\", "/")
      .replace(/^src\/app/, "")
      .replace(/\/route\.ts$/, "")
      .replace(/\[(?:\.\.\.)?(\w+)\]/g, "{$1}");
    return [...readFileSync(file, "utf8").matchAll(METHOD)].map((m) => `${m[1]} ${path}`);
  }),
);

const spec = parse(readFileSync("openapi.yaml", "utf8"));
const inFile = new Set(
  Object.entries(spec.paths).flatMap(([path, item]) =>
    ["get", "post", "put", "patch", "delete"]
      .filter((m) => item[m])
      .map((m) => `${m.toUpperCase()} ${path}`),
  ),
);

test("routes were found in the code", () => assert.ok(inCode.size > 0));
test("every route is in openapi.yaml", () =>
  assert.deepEqual([...inCode].filter((r) => !inFile.has(r) && !LEFT_OUT.has(r)), []));
test("every path in openapi.yaml exists", () =>
  assert.deepEqual([...inFile].filter((r) => !inCode.has(r)), []));
```

A Hono app can read `app.routes` instead of the file system. Skip entries whose method is `ALL`, and turn `:id` into `{id}`.

---

## 9. Choices Deep has not ruled on

Everything here is a proposal. The first six matter most, because changing them later means changing every product.

| # | Choice made here | Main alternative |
| --- | --- | --- |
| P3 | A person id each product works out from LinkedIn, then email | Harbinger issues every person id, which makes it a live dependency |
| P19 | When the suppression check cannot be reached, an export with people stops | Let the export through with a warning |
| P13 | Every write tool gives a preview first and needs `confirm: true` | Rely on the client's own confirmation prompt |
| P21 | A handoff row is one company with its people inside | One row for each person, which breaks dedupe on company id |
| P14 | Standard Webhooks signatures for new webhooks | Keep a separate scheme in each product |
| P1 | Existing routes, webhooks and tools keep their shape and only gain fields | Change them all at once |
| P2 | Company id is reduced to the registrable domain | Keep subdomains as separate companies |
| P4 | Naming, time, money and null rules | |
| P5 | One key prefix for each product | |
| P6 | New keys start with no scopes, and keys cannot manage keys | New keys start with everything |
| P7 | `error` stays a string, with `code`, `field` and `request_id` beside it | An error object, which breaks callers that read a string |
| P8 | 120 requests a minute for each key | |
| P9 | `data` and `next_cursor`, 50 by default and 200 at most | |
| P10 | Idempotency keys are kept for 24 hours | |
| P11 | Tool names are a verb and a noun with no product name | Put the product name first |
| P12 | All four annotations on every tool | |
| P15 | The event names beyond the four in Harbinger's plan | |
| P16 | Webhooks carry ids, never message text or addresses | Send the full record |
| P17 | Eight tries over about two days | |
| P18 | The check's fields, and only two reasons given to callers | Tell callers the exact reason |
| P20 | The audit fields, with field names and no values | Store old and new values |
| P23 | An API key can never approve a draft, only a connection the person signed in to | Let a key approve for its owner |
| P24 | MCP servers accept 2026-07-28 and 2025-11-25 | Accept only the current version |
| P25 | What a set may fill in shared records when its owner starts a task, and what stays private | Fill only names and companies |
| P26 | A connected campaign product checks each address just before its email goes out | Check the whole list once, when the campaign is approved |
| P27 | An opt-out passed on from another product covers the whole person, for the key owner's team | Stop only that address, or only for the brand they opted out of |
| P22 | `openapi.yaml` at the repo root, tested in both directions | |

Questions with no proposal, because they are Deep's to decide:

1. **Does rule 5 cover `link.opened` between ChampBeam and Harbinger?** This contract reads the rule as covering what flows back to ChampSets and the data layer.
2. **Which scopes do keys made before this contract get?**
3. **How long are audit rows kept?**
4. **Which addresses do the products live on?** The OpenAPI starter leaves the server address as a placeholder.

## 10. Changing this contract

Change it with a pull request in this repo that names the products affected. Adding an event, or a field to a response, is a small change. The handoff body is strict, so any new field there needs a new `contract_version`, and Harbinger must accept it before ChampSets sends it. Removing, renaming or changing the meaning of anything is a new version, and the old one stays until every product has moved.
