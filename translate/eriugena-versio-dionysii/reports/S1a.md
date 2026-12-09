# Report, stint S1a: chunks 0000–0003 (PL 122.1025–1039B)

Stint S1a (round 1, the pilot), 2026-12-09. Coverage:
- Title, sigla, Testimonia I–III, the dedicatory verses, the Praefatio to Charles.
- CH front matter (banner, capitula, title), the epigram, and CH 1.

No sub-agents, commits or API calls. Nothing under `data/*`, `htr/queue/*` or shared scripts was touched.

## Files written

| Path | What |
|---|---|
| `src/english/9184/0000.md` | English, chunk 0000 |
| `src/english/9184/0001.md` | English, chunk 0001 |
| `src/english/9184/0002.md` | English, chunk 0002 |
| `src/english/9184/0003.md` | English, chunk 0003 |
| `src/english/9184/cruces-S1a.md` | the cruces |
| `translate/eriugena-versio-dionysii/reports/S1a-PLATE-NOTES.tsv` | 260 rows in the `data/plate-notes` format: 253 `vl`/`vl-prose`, 7 `fn`; every anchor resolved against our Latin |
| `translate/eriugena-versio-dionysii/reports/S1a-PENDING-TEI-PATCHES.md` | 8 patches in `tei-patches` JSON form, each `find` unique in the TEI |
| `translate/eriugena-versio-dionysii/reports/S1a-PLATE-READS.json` | the plate reads, in the `data/plate-reads.json` shape |

Other checks:
- Frontmatter was copied verbatim from the Latin twins.
- The column-anchor sequence is identical in Latin and English in all four chunks, including 0003's non-monotone run.
- `verify-english 9184` gives the expected warnings for these chunks:
  - "note markers Latin 0, English 2/3/8" for 0001/0002/0003. The Latin `[vl:]`/`[fn:]` arrive only when the TSV is merged and the work re-chunked.
  - a high ratio on 0002 and 0003, which counts the `[nt:]` text before injection.
  - a guillemet warning on 0002, from D's quotation in NOTA n555 a.

## Leaves read (corners first, every one)

| Leaf | Cols | Depth | Second witness |
|---|---|---|---|
| n550 | 1023/1024 | read (sigla question) | none |
| n551 | 1025/1026 | full | PA1025 |
| n552 | 1027/1028 | full | PA1027 |
| n553 | 1029/1030 | full | none |
| n554 | 1031/1032 | full | none |
| n555 | 1033/1034 | full | none |
| n556 | 1035/1036 | full | PA1035 |
| n557 | 1037/1038 | full; the archive's left edge is clipped, so Princeton was used for the whole page | PA1037 |
| n558 | 1039/1040 | full for 1039A–1039B (to *summitates*); the rest is S1b's | PA1039 |

## VL and NOTAE per leaf, against `FOOT-INVENTORY.tsv`

| Leaf | VL found | Inventory | NOTAE | Inventory | Difference |
|---|---|---|---|---|---|
| n551 | 14 | 14 | 0 | 0 | none |
| n552 | 46 | 46 | 1 (a) | 1 | none |
| n553 | **46** (22 + 24) | **24** | 0 | 0 | **The inventory missed block 1.** The VL numbering restarts under the verses, and the leaf has two VL blocks. |
| n554 | 43 (42 + 27\*) | 43 | 0 | 0 | none |
| n555 | 30 | 30 | 1 (a, prose) | 1 | none |
| n556 | 22 | 22 | 1 (a, prose) | 1 | none |
| n557 | **42** | **41** | 4 (a–d) | 4 | **+1.** The inventory read 41 from the clipped copy, and its own doubt column foresaw 42. Key 42 is *A dispositio*, at *positio*. |
| n558 | 10 of 29 | 29 | 0 of 2 | 2 | Keys 1–10 are CH 1 (mine). Keys 11–29 and NOTAE a–b are CH 2, for S1b. The apparatus prints **no numeral 5**, so key 5 was placed by its text key and the sequence. |

Totals for S1a: **253 VL** (6 `vl-prose` with an English `[nt:]`, 247 `vl` in Latin only) and **7 NOTAE**: 5 Scripture locators with short English `[nt:]`, and 2 prose notes translated in full.

## `[gr:]` per chunk

- **0000: 0, 0001: 0, 0002: 0.** These chunks have no Greek counterpart (Testimonia and Praefatio).
- **0003: 3**, all in CH 1:
  - 1037D *Patre traditas*, against πατροπαραδότους;
  - 1037D/1038C *quantum potentates sumus*, against ὡς οἷόν τέ ἐσμεν;
  - 1039B *deiformis suae sanctificationis*, against τῆς θεοειδοῦς αὐτῶν ἱερώσεως.
- Glosses are in our CH English's wording; each has a crux line.
- **The Greek is from `src/greek` (ours-kraken) and has not been checked at the PG 3 plate. That check is owed before ship.**

## TERMS: words chosen that are not in the GLOSSARY

| Latin | English | Greek behind (CH 1) or note |
|---|---|---|
| *Dictator* (Anastasius's address to Charles) | Dictator | Latin only |
| *paratheses / scholia / scholion* | paratheses / scholia / scholion | Latin only |
| *interpres · interpretatio · interpretari* | translator · translation · translate | Latin only; "expositor" is kept for *expositor* (1032C) |
| *Scotigena* | Scot-born | Latin only |
| *pelasgi* · *Graius* · *helladicus* · *hesperius* · *latialis* · *Ausonius* · *Romuleus* · *Cecropidae* | Pelasgians · Greeks · Helladic · Hesperian · Latial · Ausonian · Romulean · Cecropids | Latin only; the classicising names are kept |
| *libam* (= *libum*) · *votifer* · *donula* | cake · vow-bearer · little gifts | verses |
| *Attica tela* | Attic webs | *tela* = webs or weapons; harmoniser |
| *sophia* (verses, salutation, epigram) | wisdom | Latin-letter Greek, established in Latin. E24 considered (it would be italic *sophia*); harmoniser |
| *selena · Pneuma · symmachus · uraniis* | *selena* · *Pneuma* · *symmachus* · *uranian* (italics) | E24, epigram |
| *Ierugena* (banner) | Ierugena | as printed; Floss's VL 6 gives *Eriugena* |
| *Principes* (cap. IX) | Princes | E3 GLOSSARY row 145. The card's order list says "Principalities", which is for *Principatus* |
| *Potentes* (epigram) | the Mighty | Latin only; Floss's VL 22 gives the glosses *potentatus*, *potestates* |
| *praevisa* (capitula) / *provisa* (CH 1) | foreseen / provided for | τὰ προνοούμενα; two Latin words, two English |
| *Patre moto* | the Father being moved | Πατροκινήτου |
| *manifestatio luminum* | manifestation of lights | φωτοφανείας |
| *congregans Pater* | the gathering Father | συναγωγοῦ |
| *restituens / restituimur* | restoring / are restored | ἀνατατικῶς / ἀναταθῶμεν; not a `[gr:]` |
| *respicere* | look back (to, into) | ἀνανεύειν |
| *animus* (*caelestium animorum*) | minds | νόων; E14–E28 ruling, *animus*/*mens* both "mind" |
| *munite* | in a fortified way | ἀραρότως |
| *varificare* | variegate | διαποικίλασα |
| *suavitates* | sweetnesses | εὐωδίας |
| *distributio* | distribution | διαδόσεως |
| *pervius* | pervious | διεξοδικάς |
| *assumptio* (*eucharistiae*) | taking | μετάληψιν |
| *theosis* (*theosin*, Latin letters) | *theosis* (italic, E24) | θέωσιν. ⚑ **The E3 GLOSSARY says θέωσις → "deification, never theosis"**, but that row is for the Greek script, which E3 keeps as Greek. Here the word is in Latin letters. Ruling needed. |
| *comminister, -tra* | fellow minister | συλλειτουργόν |
| *sacroscriptus* | sacredly written | ἱερογραφικαῖς |
| *sacre figuratus* | sacredly figured | ἱεροπλάστων |
| *reducere* | lead back | ἀναγάγοι |
| *summitates* | summits | ἀκρότητας |
| *potentates* | potentates | ὡς οἷόν τέ ἐσμεν; `[gr:]` |
| *capital* (Nicholas, of Eriugena at the Paris *Studium*) | head | Latin only |
| *coadunans* | co-unifying | E3 row 189 applied |

## TEI and plate differences

The 8 patches proposed, all confirmed on both copies:
1. The E13 title banner, under CC's head, at 1023.
2. *Operam* → *Operum* (head III).
3. *udicio* → *sudicio* (to the plate; coordinator may decline).
4. *qul* → *qui*.
5. *apposni* → *apposui*.
6. *sni siguum* → *sui signum*.
7. *lerarchiarum* → *Ierarchiarum*.
8. The comma after *materiali* removed.

Not filed, because they are the plate's own readings:
- *quailtate*, *ab nominibus*: E12, with cruces;
- cap. XV *o a* (TEI *ora*);
- cap. III printed *II.*;
- *potentates* (`[gr:]`).

The capitula block is scrambled in the TEI, and the decision on it is the coordinator's (see the misfits below).

## What did not fit the card

1. **The sigla page is outside the stated span.**
   - The A–H sigla table and the first title banner are on **n550, cols 1023/1024**, under the end of the preceding work. The card and CHUNKS put the work at 1025.
   - The banner prints twice: 1023/1024 with the sigla, and 1029/1030 over the PRAEFATIO.
   - The work's real first column is 1023/1024. The `works.json`/citation range and any `[1023]` anchor are the coordinator's call.
2. **The capitula rule and the anchor rule pull against each other.**
   - The card says the capitula tables are read at the plate, because the TEI scrambles them. It also says column anchors go "exactly as in the Latin, same order".
   - I did both. The English is in plate order, and the 13 capitula anchors (including the 11 residual `[1035]`) sit in the Latin's sequence at the fragment joins.
   - A real repair is a TEI patch of the whole block. I did not file it, because it would remove anchors.
3. **The ban on `data/*`.** Setup expects the stints to create the per-stint plate-notes TSVs, and E3 wrote its pending patches to `data/briefs`. Everything that would go to `data/` is in `reports/S1a-*` for the coordinator to merge.
4. **Unstamped Latin.** The 9184 Latin has no ⟦p⟧⟦s⟧, so the English carries none, as the runbook says. Until the merge and re-chunk, `verify-english` fails note-marker parity on every chunk with an `[nt:]`.
5. **The inventory method ("highest key") miscounts in both directions.**
   - It missed a whole second VL block (n553, 24 → 46).
   - It took 41 for 42 on a clipped copy (n557).
   - It would not see a missing printed numeral (n558, no 5).
   - Counts need the block structure, not the maximum key.
6. **The boundary leaf is split.** n558 is S1a's for keys 1–10 and S1b's for keys 11–29 and NOTAE a–b. S1b should start at key 11.
7. **The `[gr:]` plate check.** The card asks that the Greek be checked at the PG 3 plate. I had no PG 3 plate in hand, so the three `[gr:]` quote `src/greek` (ours-kraken) and the check is owed.
8. **`maqno`** was flagged to S1a, but it is not in S1a's range. It is in chunk 0038 (DN 9, cols 1160B–1163B, n618–n620, stint S7). The CH capitula on n556 have no *magno* head; cap. IX is *De Principibus …*.
9. **A Floss key at a place the gloss does not fit (n557 VL 2).** It prints after *de caelesti Ierarchia*, but it glosses σοφός, which has no key. It is placed where printed, with a crux. The card has no rule for this.
10. **Line structure of verse with prose heads.** The TEI puts the epigram's italic line, the Compresbytero address and verse 1 on one line. "One English line per Latin line" was kept against the TEI's lines, not the plate's.
11. **A note inside a head.** n556 VL 6 (IERUGENA, `vl-prose`) is keyed inside the `## ` banner head, so its `[nt:]` sits in the head. The builder's rendering of a note inside a head needs checking.
12. **Floss's *Male* (n555 VL 9).** The E3 preamble does not class a bare reading with an evaluative adverb. I kept it `vl` and flagged it.
