# TRANSLATOR CARD — Maximus the Confessor, the *Additamenta* of Epifanovich (1917): items and surpluses Migne lacks

Written 2026-12-10 by the R5 setup agent. It is adapted from `../maximus-qd-declerck/CARD.md`, with the register and house
rules of `../maximus-opuscula/CARD.md`. Read `RUN.md` first: its rules bind you. Read `SETUP.md` §2 for the item table.

## What is different from every other Maximus run

- **There is a working Greek base.** It is `greek/add-NN.txt`, transcribed from the page images and read twice. Epifanovich
  is public domain (1917), so quoting Greek in notes is allowed, but keep any quotation to what the note needs.
- **Before writing each item, look at the page image.** Render it with
  `pdftoppm -f N -l N -r 251 -gray -jpeg ~/patrologia/raw/epifanovich-1917/epifanovich-1917.pdf <scratch>/p`; the pdf
  page is in `CHUNKS.tsv` and `SETUP.md` §1. The transcription keeps every misprint as printed.
- **`greek/QUERIES.md` is binding.** Where it gives a rendering, use it. Where it marks ⬜, use its proposal, add the T note it
  names, and list the spot in your report.
- **His text only.**
  - His Russian (introduction, titles, notes, the descriptions around the Add. 26 figure) is not translated. The `#loc` lines
    are locators.
  - His apparatus (`#app`) and his footnotes (`#fn`) are not translated or cited as authority. The exceptions are the
    QUERIES entries of kind *apparatus*, which may be reported in a T note as "Epifanovich's apparatus reports …, p. N".
  - Find scripture references yourself.
  - **Do not open any modern translation** (Clarke 2026 etc.). This is a rule, not a preference.
- **Only the Greek that is ours.** Add. 21, 23 and 29 overlap Migne. The overlap is already translated (mo-016, me-020,
  me-008) and is not yours. Translate only the spans marked SURPLUS in each file's header map (21: SURPLUS MAP; 23 and 29:
  the "SURPLUS (translate)" lines).

## His signs, and how to render them

| printed | meaning | English |
|---|---|---|
| `incipit——explicit` | Migne's text, abbreviated | not translated; see "Surplus layout" below |
| `[ … ]` | "to be omitted" (his own rule, p. 78 fn 2) | 26 (diagram): keep the words in square brackets + T note. Elsewhere follow the QUERIES entry (17: render the reading without the bracketed word; 34: render once) |
| `( … )` | his supplement or restoration | the supplied word in square brackets + T note ("supplied by Epifanovich", with the MS where QUERIES names it) |
| spaced type | scripture | « » + S note |
| `|` + margin numeral | MS folio change | ignore |
| `¹)` `²)` … | his note calls | ignore (never reproduce) |

## The house shape (volume IV reads like volumes II–III)

**Headings.**
- Each item opens with a heading line in capitals: `ADDITAMENTUM 18 — THIRTEEN CHAPTERS ON WILLS`.
- Then comes the printed Greek title, translated, in italics, on its own line.
- Then comes the **headnote line**, beginning `*Headnote.*`. It gives the MS (his sigla in English, e.g. "Vatican, gr. 507,
  ff. 127v–128"), where the piece stands in the MS (from `SETUP.md` §2), and the flag where there is one.
- **The flag is a T note anchored in the headnote, never in the translation.** The three flags:
  - **14**: "Authenticity doubtful: possible, but not certain."
  - **26**: "Contested: the attribution to Maximus is disputed, and the MS is a sixteenth-century copy (Constantine
    Palaeocappa, 1539–40)."
  - **34**: "Derivative: excerpts in the manner of the Alexandrian lectures on Porphyry and Aristotle (David). Maximus's
    authorship of the compilation is not claimed."

  Write each flag as one or two sentences. No scholarship survey, and no names of modern scholars except "J–B" if you must.

**Fragments: 16, 17, 31, and the surpluses of 21, 23 and 29.**
- The headnote names the work and the place it attaches to in our English, in the form "Belongs with Opusculum 13
  (PG 91.145A–149A; in this volume after …)". Take the place from `SETUP.md` §2.
- Do not write the fragment into the other work's chunk. It stays here.

**Surplus layout (21, 23, 29).**
- Each surplus span is a paragraph.
- It is introduced by the defined term or the sentence it continues, given in its glossary English, in square brackets and
  italics, and followed by a pointer. Example: `[*Enousial* … — Opusc. 14, as translated there]` then the new English.
- 29: give the short form's opening as `[*The longing according to the flesh* … *crowns* — Letter 8, as translated there]`,
  then the new ending.
- ⬜ The exact layout is a coordinator call. Use this one consistently; it can be re-set at print without retranslating.

**Numbering.** Numbered chapters and definitions (α΄ β΄ …, 1) 2) …) are rendered as arabic numerals with a period, each its
own paragraph. Add. 21's second series restarts at 1 under its sub-title.

**Add. 26.**
1. Translate the circle legend (E78.1–8) as prose.
2. Translate each diagram legend as its own line, prefixed by its position in plain English, e.g. "*Under the upper circle:*".
   The positions are taken from the `#loc` glosses; those are our English locators, not a translation of Epifanovich.
3. Then translate the *Theorema* (E80.2–12).
4. Add one T note pointing to the figure `greek/add-26-figure.png` (to be reproduced in print).

**Tags.**
- Every paragraph begins with the page and line where its Greek starts: `[E64.4]`. Use `[E79.~9]` on p. 79 and `[E92.18a]`
  where the transcription has them.
- The heading line takes the tag of the Greek title's first line.
- These tags stand where the PG column stands in our other volumes, so they must be exact.

## Voice and terms

- **Register.** The dogmatic register of the Opuscula: read `../maximus-opuscula/CARD.md` §"One voice, the dogmatic
  register" (lines 69–90) and keep its house rules.
  - Second person marks number: *thou* for a singular addressee, *you* for a plural. Add. 18 addresses opponents in the
    plural, so it takes *you*. Add. 16 has a singular imperative (ἀρίθμου, ὁμολόγει), so it takes *thou*.
  - Particles go by weight. Dilemmas and reductios keep their edge. A definition stays a definition.
- **Add. 34** is school logic, not dogmatics. Render its terms as the Porphyrian tradition does. Keep the examples ("man is a
  rational, mortal animal, receptive of mind and knowledge") identical every time they recur.
- **Add. 29** is a letter: use the Epistulae's epistolary register (`../maximus-epistulae/me-008.en.md` is its sister). Its
  addressees are plural ("honoured fathers"), so *you*.
- **Terms.** `GLOSSARY.md` here binds. It inherits `../maximus-opuscula/GLOSSARY.md` whole (ἐνέργεια = **operation**,
  θέλημα will / θέλησις volition, ἐνούσιος enousial, θελητικός volitive, ἰδίωμα idiom / ἰδιότης property, …) and adds the
  terms new to these items. A term in neither: choose a rendering, keep it the same through all chunks, and list it in your
  report.

## Notes (⭐ numbered and anchored, in the same Write)

- Markdown footnotes `[^1]`, numbered per chunk file. The marker goes in the sentence the note is about, and the definition
  goes at the end of the file.
- Each definition begins with its kind:
  - **S**: scripture or a Father located. Use "cf." where you cannot be sure.
  - **T**: translator. Choices, signs, QUERIES readings, flags, attachments.
  - **P**: person or place, one line, only where a reader would be lost. Examples: Sophronius Eukratas; the eparch of Add.
    29; Sabellius; Arius; Porphyry; David's lectures, if needed.
- No note keyed by catchword. No note that is not ours. Epifanovich's notes are never reproduced as notes.

## Polarity

Carry every printed negative and add none.
- οὐ μόνον … ἀλλὰ καί stays as it is.
- Add. 23 E72.7 is the known case (QUERIES): keep the polarity and add a T note.
- Before writing each item, count the negatives on the page against your English.

## Output (per chunk)

Write `~/patrologia/translate/maximus-additamenta/print/<chunk>.en.md`, one Write per chunk, with this frontmatter:

```
---
chunk: ad-00N
title: Additamenta (Epifanovich), N
source: Epifanovich, Materialy (Kiev 1917), pp. A–B
items: <comma list, as CHUNKS.tsv>
---
```

Then the items in `CHUNKS.tsv` order, then the footnote definitions.

## Report (exact, short)

Per chunk:
- the items done, all present and in order;
- English words and notes;
- every sign met and how it was rendered;
- every QUERIES ⬜ applied;
- every place you are least sure of (tag, why, ≤ 2 lines each);
- terms not in the glossary;
- the result of the negatives check.

Then any page you could not read: stop at the first unreadable page and say so.
