# Maximus the Confessor, *Computus ecclesiasticus* (PG 19, cols 1217–1280): blind read brief (2026-12-06)

Adapted from `MAXIMUS-CAPITA-THEOLOGICA-BLIND-READ-BRIEF.md`. You are one of two blind readers: **R1 = chunks 0001–0004 (title, address to Peter, Part One chs 1 → about 30)**, **R2 = 0005–0008 (Part One to 34 + the closing address, Part Two, Part Three, the lists of rulers and millennia, the dated events)**.
Work key `maximus-confessor-computus`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a poor witness, ESPECIALLY for numerals): `src/pg-latin/<key>/NNNN.md` · English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken on the alt scan of PG 19, a rule pass, 691 doubtful readings looked up on the plate; the lists read cell by cell at the plate; Migne's numbered foot notes 51–99 transcribed). Three Opus translators, a sweep, then a fixer who brought the English back to the plate and to Migne's notes. The English passes every mechanical check.
**Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement, **a number changed**.

What the text is: Maximus's treatise on the reckoning of Easter for the patrician Peter (dated by itself to Heraclius's 31st year, AD 640/41): the 19-year lunar and 28-year solar cycles, the epacts and the «regulars», bissextile years, how to find the 14th of the moon, Easter Sunday, the moveable feasts (the Apokreos feast, the entry into the fasts), the era from Adam (5500 years to Christ), the indiction; Part Two the second table; Part Three the third wheel; then the chronological list of rulers from Adam to the tenth century (it runs on past Maximus's day: T-noted), the millennia and the 532-year periods, and dated events.
**Traps:** «not before / not after», «add / subtract», «exceed / fall short», «the one … the other» (sun / moon; Hebrews / Christians), «if … not», conditionals of the rule («if it falls on a Sunday, then …»), and every NUMBER: a figure changed or a step of an operation reversed is the main risk in this text.

## The Latin is NOT the text
The facing Latin is a paraphrase and our OCR of it garbles numerals. A Greek/Latin disagreement is not a finding on its own: the English follows the Greek (or Migne's own note, where the T note says so).

## Known and settled — do NOT report
- Migne's misprints are KEPT in the Greek; the English follows the sense or Migne's foot-note conjecture, and its T note says «Migne prints X; his note proposes Y». The 22 M rows are on the cruces page.
- Numerals in the English are arabic; a numeral that rests on Migne's note or on sequence has a T note. `{3909}` (Chusarsathem) and `{5900}` (Arcadius) are braced: Migne's misprints. `[…]` in Part Two ch. 2 = gaps in Migne's exemplar (his note 87).
- Settled readings: I.6 heading «the cause» (Migne's note «Deest αἰτία»); I.19 «of the sun» (Migne's note «Cor. ἡλίου»); p0619.52 «ὡς μήτε … διαμαρτεῖν» translated as printed (no second negative is printed: T); I.26 «the 7» with Migne's «read 6»; I.28 the lines restored from the plate; Part Two ch. 2 unnumbered on the plate; p0635.103 «4th» against the Latin *in secundo*; p0646.90 ἥ τ᾿ «both … and»; the list arithmetic and the figures' internal arithmetic (logged in LIST-FINDINGS / FIGURE-READINGS: not findings for you).
- Terms: στίχος row; σελίς column; παρείσβασις entry (εἴσοδος entrance where the Greek has it); the Apokreos feast; κανονίζω regulate; ἐπινέμησις indiction; ἑβδομαδικός weekday; σηρικόν «in red»; ληκτικαί terminal; φέγγος the light; thou for σύ, you for ὑμεῖς.
- `[fig: …]` lines; `[b: X]`, `[NNNN]`, ⟦p⟧/⟦s⟧; `[n: …]` (Migne's foot notes placed in the Greek): not findings.
- To check the plate: pages in `src/greek/<key>/manifest.json`; images `raw/kraken/maximus-computus/pages/p-NNNN.png` (pages 616–647; find which column is Greek). Crop with PIL into `/private/tmp/claude-501/s/917484470022/scratchpad/cpb-<R#>.png` and Read it. One crop at a time; open plates only to settle a finding about the Greek.

## Rules
- Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your findings are written (cruces AFTER, to say whether logged).
- Edit nothing except your report. Read `translation-style.md`: «Register (PG / Greek)», Patterns 7/7a, 8, 12, 16, 17.

## Hunt, in order
1. **Polarity**: every οὐ / μή / οὐδέ / μηδέ / οὐδείς / οὔτε / μήτε / χωρίς / εἰ μή / πλήν against the English; privatives.
2. **Numbers and operations**: every numeral in the Greek prose against the English (value AND what is done with it: add / subtract / divide / multiply; which month, which day; «before / after»). In the lists (R2): spot-check 30 rows, name and figures, Greek against English.
3. **Who does what**: Hebrews vs Christians; sun vs moon; which cycle; which year.
4. **Grammar**: conditionals, ὥστε / ἵνα / ὅτι / εἰ inverted; questions vs statements.
5. **Missing or added text**: count sentences per paragraph.

## Report: `data/briefs/MAXIMUS-COMPUTUS-BLIND-READ-<R#>.md`
Each finding: part.chapter, column (band); class (1–5); the Greek exact (plate-read / file only); the Latin if it bears; the English as it stands (exact, unique); the proposed English (exact); why (1–2 lines); confidence (certain / probable); already in the cruces? (checked AFTER).
Then: chunks clean; plate pages opened; candidates considered and rejected, with reasons. Read every chapter. Write the report progressively.
