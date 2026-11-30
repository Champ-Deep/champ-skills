# Prompt: pull one account's year for a Data Wrapped

Hand this to the member with the four values in capitals filled in. They paste everything below the line into their own assistant: Claude with their connectors, ChatGPT, or any agent that can open the order system, the campaign reports and their mail. They bring back the JSON it returns. If they have no assistant, they fill the same shape by hand from the records.

The prompt asks for a source on every row because the deck is built only from rows that name a record. It is the one defence against a number an assistant made up.

---

I need the YEAR purchase record for one client, so a year-in-review can be built from it. Account: ACCOUNT NAME (DOMAIN). Selling brand: BRAND.

Follow these rules. They matter more than a complete answer.

1. Use only records you can open right now: the order system or CRM, invoices, delivery confirmations, campaign reports, mail. Do not use memory, estimates, averages or anything from another client.
2. Every row carries a `source`: the system and the record. An order or invoice number, a file name and row, or the date and subject of a mail. A row you cannot source does not go in.
3. Copy each number exactly as the record shows it. Do not round, convert or add records together.
4. If something is missing, or two records disagree, do not choose. Put it in `missing` and say what you found and where.
5. Put every system you could not open in `not_checked`.
6. Only this account. Nothing about any other client.

Return one JSON block and nothing else, in exactly this shape. Leave out an optional part you have no record for. Never fill it with a guess.

```json
{
  "brand": "lakeb2b",
  "year": 2026,
  "as_of": "the date you pulled this, as YYYY-MM-DD",
  "account": { "name": "the client's name as we write it" },
  "rep": { "name": "the account owner", "email": "their work address" },
  "orders": [
    {
      "date": "the date the order was placed, as YYYY-MM-DD",
      "contacts": 0,
      "segment": "the audience as the order names it",
      "campaign_run": true,
      "source": "system and record, for example: Salesforce order 00012345"
    }
  ],
  "campaigns": [
    {
      "name": "the campaign name as the report shows it",
      "clicks_pct": 0.0,
      "leads": 0,
      "creative": false,
      "source": "the report and its date"
    }
  ],
  "creative": {
    "assets": 0,
    "landing_pages": 0,
    "fastest_hours": 0,
    "source": "where these three counts come from"
  },
  "spend": { "data": 0, "campaigns": 0, "creative": 0 },
  "spend_source": "the invoices these totals come from",
  "missing": [],
  "not_checked": []
}
```

Field notes:

- `orders`: one row for each data order delivered in the year. `contacts` is the number of records delivered, a whole number. `campaign_run` is true if we ran a campaign on that list, false if we did not. Leave it out if no record says either way.
- `campaigns`: optional. `clicks_pct` is the click rate as the report states it, in percent. `creative` is true only if our creative team made the creative for it.
- `creative`: optional. Counts of creative pieces and landing pages made for this client, and the fastest turnaround in hours.
- `spend`: optional, in US dollars, from invoices only. It goes to the account owner's private note and never onto a slide.
