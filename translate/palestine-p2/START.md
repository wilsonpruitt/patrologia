# START HERE: Palestine P2, the *Pandect* of Antiochus of Mar Saba (PG 89, 1416-1856)
**GO for PREPARATION ONLY: Wilson 2026-12-27 ("Let's do it in a new session"): Sonnet, about 0.5M tokens, STOP 0.8M.** The translation is NOT approved: preparation ends with a firm price, and Wilson decides.
The text: 130 short chapters (81.7K words) + *Exomologesis* (1.7K). Our live letter to Eustathius (`/pg/89/the-letter-of-antiochus-the-monk-to-eustathius/`) is its preface. No complete English found (one search). Queue: `translate/PALESTINE-QUEUE.md`.
## What the preparation must settle
1. Scan of PG 89: complete, no leaf repeated or missing, corner numbers read, column map; is there a Kraken run (`raw/kraken/pg-089`)? Is there a djvu XML for the Latin?
2. What Migne prints: chapters and titles, Greek and Latin, source edition, notes, where the *Exomologesis* begins and ends; what the live letter already covers.
3. Lost lines, rules, scaffolds by chapter, foot notes, Scripture locators (the book is largely Scripture: how is it marked?). Error rate on at least four full columns spread over the book.
4. Repeated matter: chapters that quote Ignatius, Hermas and others at length without naming them; leads only, no hunting.
5. The price: stints, tokens, stop line.
## Model and lessons from P1 (`translate/palestine-p1/RUN.md`, `SETUP-H.md`, `CARD-H.md`, `BUILD-H.md`)
- One Opus stint reads the plate line by line AND translates: P1 cost, for 9.2K Greek words: setup .36M, translation with plate read .47M, blind read .20M, build .24M. That is about 50K tokens per 1,000 Greek words for the translation; small-job overheads do not scale, so price from a pilot chapter group, not from this.
- `kt-rules.py` does harm to εἰς and Ἱερουσαλήμ and loses title breathings: look before applying.
- A note printed at the top of a page may belong to the piece before it (P1: Migne's note on sermon III stood above IV).
- A lost line is inserted AFTER `kt-apply`, never before.
- Give the blind reader clean copies without the translator's notes; require the second pass on negatives, and check that it was done.
- Place Greek paragraph breaks and band letters while reading the plate, not at the build.
- Page layout: the flower grid is set in `sketch/next/next.css` (the build overwrites `site/schools.css`).
