# TRANSLATOR CARD — Maximus the Confessor, *Quaestiones et dubia*: the questions Migne lacks, from Declerck

Written 2026-12-05 (Opus coordinator), adapted from `../maximus-quaestiones-dubia/CARD.md` (the card for Migne's 79). Read
`RUN.md` first: its rules bind you.

## What is different from every other migne.app run

- **There is no OCR base. You read the page images of Declerck's critical edition yourself** (CCSG 10, 1982:
  `~/patrologia/raw/maximus-qd-declerck/declerck-ccsg10.pdf`, ed. page = pdf page − 254). The scan is a Google copy, 575×911 px,
  no text layer. Extract each page at native size: `pdfimages -f N -l N -png <pdf> <scratch>/p` (NOT pdftoppm, which upsamples
  and blurs). Crop and enlarge ×2 with PIL LANCZOS when a breathing, accent or a small word matters. Scratch dir: given in your brief.
- **⛔ Never transcribe Declerck's Greek into any file.** No Greek base, no scaffold, no running Greek in notes. You may cite a
  single Greek word or a short phrase (≤ 5 words) in a translator's note or a crux where the rendering depends on it. This is a
  rights rule (Wilson, 2026-12-05), not a style rule.
- **His text only.** His apparatus (foot of page), his source notes, his introduction: out of scope. Do not translate them,
  quote them, or cite his apparatus as authority. Where his printed text itself shows a sign — `***` (lacuna), `[ ]` (his
  brackets), `< >` (his supplement), `† †` (cruces) — render as the sign requires (below) and say so in a T note.
- **Only the units in your brief.** Declerck's main series (Qu. 1–195) and his selections I–III interleave units that ARE in
  Migne (they have a PG column in the right margin, e.g. «817AB»); those are translated already and are NOT yours, skip them
  even when they stand between two of yours. Stub headings like «Qu. I,13 (19)» with no text are never yours.

## The house shape (same as Migne's 79, so volume II reads as one work)

- Each unit: heading line `QUESTION <Declerck number>` — main series `QUESTION 18`; selections `QUESTION I,81`, `QUESTION II,6`.
  Then the question as its own paragraph; then the answer as a paragraph beginning `*Answer.*`. Further answers / «ἄλλως»:
  a new paragraph beginning *Answer.* / *Otherwise.* A unit printed with no question or no answer: render what is printed;
  a lacuna is a paragraph «[…]» and a T note.
- **Tags.** Every paragraph begins with Declerck's page and line where it starts: `[D46.10]` (his printed page 46, line 10 of
  the unit's own line numbering, as his margin prints it). The heading line takes the tag of the heading's page and line 1.
  These tags play the part the PG column plays on migne.app; they must be exact.
- Scripture quoted verbatim: italics inside « » + an S note; LXX numbering for the Psalms: `Ps 79:14 LXX (80:13 Heb.)`; an
  allusion: «cf. …». You find the references yourself; do NOT copy Declerck's apparatus of sources.
- Notes are numbered per chunk file and anchored at the word: Markdown footnotes `[^1]`, defined at the end of the file, each
  beginning with its kind: `S` scripture, `T` translator (choices, lacunae, signs, doubts), `P` person/place. No note keyed by
  catchword.
- Thou/you, italics, «guillemets» for quoted words: as in `../maximus-quaestiones-dubia/qd-003.en.md` (read its first 40 lines
  for voice and shape before you start).

## Terms

`../maximus-quaestiones-dubia/GLOSSARY.md` binds, with its sweep rulings (`../maximus-quaestiones-dubia/SWEEP.md`): read both.
In particular οὐσία essence, φύσις nature, ὑπόστασις hypostasis, ἐνέργεια activity, θέλημα will, οἰκονομία economy, λόγος
principle/reason/word by sense (Λόγος the Word), τρόπος mode, αἰώνιος everlasting / ἀΐδιος eternal, πρακτική practice, θεωρία
contemplation, γνῶσις knowledge, ἀναγωγή anagogy, σωφροσύνη temperance (chastity where the sense is sexual, T note),
μεταμέλεια regret / μετάνοια repentance, ἐπιβολή and συναρπαγή as the sweep unified them, νοήματα concepts. A term the
glossary lacks: choose, keep it the same through your chunks, and list it in your report.

## Polarity (the class the blind read hunts)
Every printed negative carried, none added; οὐ μόνον … ἀλλὰ καί kept as such; a doubled negative kept literal with a T note
where the English would flip. Before you write each chunk, count the negatives in each unit on the page against your English.

## Output (per chunk)
`~/patrologia/translate/maximus-qd-declerck/<chunk>.en.md`, one Write per chunk, frontmatter:
```
---
chunk: dq-00N
title: Questions and Doubts (not in Migne), N
source: Declerck, CCSG 10 (1982), pp. A–B
units: <comma list, as CHUNKS.tsv>
---
```
then the units in Declerck's order, then the footnote definitions.

## Report (exact, short)
Per chunk: units done (all present, in order; any sequence surprise), English words, notes, every lacuna/sign met and how
rendered, every place you are least sure of (page.line, why, ≤ 2 lines each), terms not in the glossary, and the negatives
check result. Then the pages you could not read, if any: stop at the first unreadable page and say so.
