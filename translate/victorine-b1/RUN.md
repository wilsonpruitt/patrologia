# RUN — Victorine queue, tier B, first run (B1–B9): the nine short works of Hugh and Richard
Set up 2026-12-24 (Opus coordinator). **NOT STARTED. Nothing is chunked, downloaded or translated.** Wilson, 2026-12-24: "let's set them up for the next session".
Score: `translate/VICTORINE-QUEUE.md`. Pipeline: `translation-runbook.md`, CLAUDE.md. Precedents: `translate/victorine-a/RUN.md` (PL 196, rulings R1–R5, all bind), `translate/eriugena-e9-periphyseon/RUN.md` (method: stints, harmonise, blind reads).

## Owed by Wilson before anything starts
1. **"Which model, and go?"** Recommended: **Opus; about 4.6M tokens, up to 5.7M if the notes are heavy; ends at a local build.** (38,297 words at 119K per 1,000, the *Periphyseon* V rate.)
2. **The words for love.** Each of these books sets *amor*, *dilectio* and *charitas* side by side. The live Victorines say "love" for both *amor* and *dilectio* ("dilection" occurs 5 times in the 14 live works sampled); the live Eriugena says love / dilection / charity, and "cherish" for *diligere*.
   **Recommended for these nine: *amor, amare* "love" · *dilectio* "dilection" · *charitas* "charity" · *diligere* "cherish".** Rule E22 (one Latin word, one English) asks for it, and *De quatuor gradibus* uses all three words dozens of times. Cost: it will read less easily than the live Victorines, which stay as they are.
   Alternative: "love" for both, with a crux where the difference carries the argument.

## The works
| # | idno | work | PL cols | words (TEI) | amor/amare · dilectio/diligere · charitas | negatives | structure |
|---|---|---|---|---|---|---|---|
| B1 | 11533 | Richard, *De differentia peccati mortalis et venialis* | 196.1191D–1194D | 1,007 | 3 · 2 · 0 | 34 | one piece |
| B2 | 11074 | Hugh, *De artificio meditandi* | 176.993B–998A | 1,521 | 5 · 3 · 0 | 46 | one piece |
| B3 | 11071 | Hugh, *De amore sponsi ad sponsam* | 176.987B–994A | 2,413 | 13 · 1 · 2 | 51 | one piece; Cant. 4:6 |
| B4 | 11077 | Hugh, *De laude charitatis* | 176.969D–976D | 2,620 | 12 · 38 · 79 | 82 | prologue to Peter + text |
| B5 | 11060 | Hugh, *De quinque septenis* | 175.405B–414A | 3,443 | 11 · 7 · 2 | 100 | 5 chapters |
| B6 | 11538 | Richard (?), *De gradibus charitatis* | 196.1195A–1208B | 5,410 | 116 · 29 · 41 | 209 | 4 chapters, letter opening |
| B7 | 11540 | Richard, *De potestate ligandi et solvendi* | 196.1159C–1178B | 6,873 | 1 · 4 · 18 | 136 | numbered chapters |
| B8 | 11541 | Richard, *De quatuor gradibus violentae charitatis* | 196.1207C–1224D | 7,001 | 47 · 65 · 50 | 195 | one piece |
| B9 | 11090 | Hugh, *Soliloquium de arrha animae* | 176.951–970D | 8,009 | 92 · 148 · 16 | 278 | prologue; dialogue HOMO / ANIMA; CONFESSIO |

(Counts are regex counts on the TEI, 2026-12-24: a guide to weight, not a census.) TEI: `sources/pl/tei/<idno>.xml`; its `<note>`s are nearly all Scripture references. No Migne foot notes are in it: expect an apparatus on the plate.

## Setup, once the go is given (Sonnet; ends in `SETUP.md`)
1. **Scans.** PL 196 is on disk: `raw/scans/pl196/patrologiaecurs104unkngoog.pdf`, page = (odd column + 41)/2; read the corners again at 1159–1224. **PL 175 (405–414) and PL 176 (951–998) are NOT on disk**: find two copies of each, work from page images, never the PDF. PL 196's Google copy is a limited preview: look for a better second witness, because this volume drops and adds "not".
2. Page map with corners read; anchors in order; seams: 1194D/1195A (B1/B6), 1207C–1208B (B6/B8 share a page), 987B/994A/993B (B3/B2 share a page), 969D/970D (B9/B4 share a page).
3. Letter check of the TEI against the plate BEFORE chunking: patches to `data/tei-patches/<idno>.json`; above all a dropped *non*, line or small word. After stamping, the Latin is never re-chunked.
4. Notes of the foot: numbered editors' prose = `[fn:]` with a translated `[nt:]`; *Forte* conjectures as CLAUDE.md. Recover them before translation.
5. **B9: speaker turns** split into paragraphs as in the *Periphyseon*; labels "MAN." and "SOUL." (*homo* / *anima*), never added or moved.
6. Attribution, from sources and not from memory: **B6's author** (I recall that it is now given to one Ivo, not Richard; UNVERIFIED). Byline as Migne prints it; the About says what is doubted.
7. Chunk, stamp, plate spot check. `SETTLE` list per stint.

## Stints (Opus, at most three at once)
| Round | Stint | Works | Words |
|---|---|---|---|
| 1 | S1 | B4 *De laude charitatis* + B3 *De amore sponsi* | 5,033 |
| 1 | S2 | B9 *De arrha animae* | 8,009 |
| 1 | S3 | B8 *De quatuor gradibus* | 7,001 |
| — | harmonise R1: the love vocabulary settled across Hugh and Richard | | |
| 2 | S4 | B6 *De gradibus charitatis* + B1 *De differentia peccati* | 6,417 |
| 2 | S5 | B7 *De potestate ligandi* | 6,873 |
| 2 | S6 | B5 *De quinque septenis* + B2 *De artificio meditandi* | 4,964 |
| — | harmonise R2, then two blind readers over every sentence, then fixes, build, preflight, DRAFT Abouts | | |

The heaviest works on love go first, so that the glossary is made where the words do the most work. It then binds *Benjamin minor*, the Ark books, *Didascalicon* and *De Trinitate*.

## What binds every stint
- `translation-style.md` (E1–E28, Patterns 7, 8, 8b, 12–18); `translate/victorine-a/GLOSSARY.md`; for voice, live Hugh 11064 and live Richard 11535, 11536.
- **Thou for *tu*, you for *vos*, by number only.** No em dashes in the English. No comma before a defining relative.
- **Words to settle in round 1 (TERMS, ⚑):** *affectus / affectio*; *desiderium*; *concupiscentia*; *arrha*; *sponsus / sponsa*; *violenta, vulnerans, ligans, languens, deficiens* (Richard's degrees); *insuperabilis, inseparabilis, insatiabilis*; *mens / animus / anima / spiritus*; *meditatio / cogitatio / contemplatio*; *gustus, dulcedo*; *culpa / reatus / poena*; *ligare / solvere / absolvere / remittere*; *petitio, donum, vitium, virtus, beatitudo* (the five sevens).
- **Negatives:** count them in both languages per chunk; PL 196 has dropped or added a *non* in at least six live places (`next-session-resume.md`, 2026-07-28 polarity sweep). Propose a `[cj:]` where the print denies his own argument.
- **Scripture** collated on disk (`sources/vulgate/clementine-flat.txt`), never from memory; `[var:]` where it differs. The Song of Songs runs through B3, B6, B8 and B9.
- ⛔ **Modern English translations exist for most of these and are in copyright: never consult, quote or echo one**, nor a review that quotes one. The same for modern critical Latin texts. Badge: "New English translation".
- Each stint writes only its own files (`cruces-SN.md`, notes, reads, pending patches, `reports/SN.md`); no commits, no sub-agents, no paid API. Tokens used go in the report.

## Log
- 2026-12-24: brief written; TEI for all nine checked on disk. Nothing started.
