# One-page branded sheets (HTML + single-page PDF)

For a person-level contract sheet (bonus plan, KRA one-pager) Deep will talk through with the employee: build one self-contained HTML per person, then print it to one A4 page. Both formats ship, because the HTML is what he reads and the PDF is what he carries into the meeting.

## 1. Build both people from one generator, not two hand-written files

Write one script in the scratch dir that holds the shared chrome (header, logo, section styles, band table, signature block) as a template and a per-person data dict (name, role, KRA rows with weight, note text). Emit every person's HTML in one run.

```python
# one run writes every person's sheet from shared chrome + per-person rows
for who, data in PEOPLE.items():
    Path(out).write_text(SHEET_HTML.render(**data))
```

Why: two hand-written files drift on the second edit, and the shared parts (payout bands, ground rules, weights) are exactly the parts that must read identically for both people so nobody can claim a different deal.

Weights must sum to 100 per sheet, asserted in the generator before the file is written.

## 2. Fill-ins, not estimates

Numbers that were never sourced (salary, current variable pay, agreed INR target) render as `INR _______` with a `To agree in this meeting` section listing exactly which blanks must be closed. Never compute a target from an unsourced figure. A sheet with a confident fabricated number is a document an employee will hold you to.

## 3. Print fit: iterate with `@media print` and re-count pages

```bash
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$OUT.pdf" "file://$HTML"
```

The first render will usually spill to a second page holding only the footer line. Tighten inside `@media print` only, never in the screen styles:

```css
@media print{ body{font-size:11px;line-height:1.4} .page{margin:0;padding:7mm 13mm}
  h1{font-size:24px} h2{margin:12px 0 5px;font-size:14px} table{font-size:10.5px}
  th,td{padding:3px 7px} .sign{margin-top:10px} .draft{margin-top:4px} }
```

Shrink margins and the signature/footer spacing before shrinking type: the footer block is what usually spills, and dropping body text below ~10.5px makes a printed sheet unreadable in hand.

## 4. Page count: read `/Count`, and never count `/Type /Page` naively

```python
import re
re.findall(rb'/Count \d+', open(pdf,'rb').read())   # [b'/Count 1'] == fits
```

`len(re.findall(rb'/Type\s*/Page[^s]', bytes))` is off by one: the pattern still matches `/Type /Page` inside `/Type /Pages`, so a true one-page PDF reports 2. Naive counting sends you shrinking fonts on a document that already fits.

If `pypdf` is importable, `len(PdfReader(pdf).pages)` is clearer than either.

## 5. Verify the printed page, not just the screen page

Render the PDF to PNG (`sips -s format png x.pdf --out x.png`, or `pdftoppm` / `pymupdf` where installed) and look at it. The screen screenshot can be perfect while the print path clips the last section, because the `@media print` rules are a second layout the screen shot never exercised. Confirm the footer disclaimer and signature block are both on page 1.

Then run the `visual-verify` gate on the HTML as usual.

## 6. Scope discipline before delivery

- Name-check every other person in the file: a sheet about one employee must mention nobody else's situation, exit, or complaints.
- No em or en dashes anywhere (python sweep, per `celsus-vault`).
- Label unsourced rules as proposals in the cover note to Deep, so he does not present them as decided policy.
- Deliver with `MEDIA:` for every file verified to exist; never send, tick the task, or tell HR anything is approved.
