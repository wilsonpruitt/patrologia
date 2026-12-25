# RUN — Victorine queue, tier B, first run (B1–B9): the nine short works of Hugh and Richard
Set up 2026-12-24 (Opus coordinator). **GO given 2026-12-24.** Wilson, 2026-12-24: "let's set them up for the next session".
Score: `translate/VICTORINE-QUEUE.md`. Pipeline: `translation-runbook.md`, CLAUDE.md. Precedents: `translate/victorine-a/RUN.md` (PL 196, rulings R1–R5, all bind), `translate/eriugena-e9-periphyseon/RUN.md` (method: stints, harmonise, blind reads).

## Ruled by Wilson, 2026-12-24
1. **GO, Opus** (Sonnet for setup). About 4.6M tokens, up to 5.7M; ends at a local build. Deploy, push and the "ours" flag each need their own OK.
2. **The words for love: *amor, amare* "love" · *dilectio* "dilection" · *charitas* "charity" · *diligere* "cherish".** Binds these nine and the later Victorines (*Benjamin minor*, the Ark books, *Didascalicon*, *De Trinitate*). The live Victorine pages stay as they are.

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
- 2026-12-24: Wilson gave the go and ruled the love words. Setup opened.
- 2026-12-24: `SETUP-BRIEF.md` written; setup agent (Sonnet) launched.
- 2026-12-24: **SETUP DONE** (Sonnet, 0.19M; `SETUP.md`). 34 chunks, 38,118 words. Our PL 196 follows the 1855 printing (`s262` on disk); for PL 175/176 only the 1879/80 reprints are on disk. One foot note in all nine (B5, 405B). One text patch (B1 1194D *dici*). B9: 34 turns, already split.
  ⚠ The letter check was partial: 500 flagged places, about half never looked at. Coordinator put all of them into `FLAGS-S1..S6.tsv`; the stints settle each on the page. Seen in the word-loss rows: no lost negative; real leads 11090 0954A *Ille* / *Hic* (three copies), 11538 1204B *unum* / *illum*.
- **Coordinator on the RULINGS:** S-1 changed: where our file construes, keep it; where it does not and the reprint does, patch toward the reprint (R2 of tier A). S-2, S-3 YES. S-4: byline stays Migne's; the About says that Dumeige (1955) edited it as Ives's and that this is contested.
- Stamping after the stints' patches, at integration. Round 1 = S1, S2, S3 (Opus): RUNNING.
- **S1 DONE** (0.33M; B4 + B3, 4 chunks; 53 flags settled, 10 real; 4 `[var:]`, `[sic:]` 11071 0990D, `[cj:]` 0991B *Seir* / *Savir*; 3 pending patches). Coordinator read all of B4 and B3 0987B-0989B, 0992D: right, every negative kept; it reads well. Rulings for R1:
  (a) 11071 0992D *[de motibus pardorum]*: leave as printed; crux says that *montibus* is meant and that both printings err. (b) *suavis* "pleasant", *jucundus* "joyous", *dulcis* "sweet": three words, three Englishes, Ps 33:9 included; the live pages stay. (c) Cant. 8:6 *aemulatio* "jealousy" in B8 too. (d) B3's bracketed Vulgate readings stay Latin (register rule); each gets its English in the crux.
  (e) B3 0988B and B9 0967B (the earnest of rich and poor): one wording, S1's.
- **S3 DONE** (0.34M; B8, 6 chunks; 116 flags settled, 15 real, all 20 negatives on the plate; 12 `[var:]`, 4 `[sic:]`, 4 `[cj:]`; patches 1218B *pereantque*, 1219B). Coordinator read 1207C-1211B, 1212C-D, 1213C-D, 1217B, 1218B, 1220D-1221A, 1221C, 1222C-D, 1224A-C against the Latin: right, no negative lost. All four `[cj:]` CONFIRMED (*cedit, Regem, exteriorum, voluntatis*). Rulings for R1:
  (f) *aemulatio*: "jealousy" where Cant 8:6 is quoted or expounded; "zeal" for Richard's *perfecta aemulatio* and *sua aemulatione* (1224A); one crux line joins them. (g) *jucunditas*: with S1 (joyous / joyousness or joy), never "gladness" (= *laetitia*). (h) 1208C *quibus interim toti intendere*: a finite verb is lost; make the English readable, `[cj:]` with the likely verb (*debetis*?) if the harmoniser finds the form in him. (i) 1221C *lectionis* stands: the Scriptures were just opened; crux only. (j) the two fallen-sort `[sic:]` stay.
- **S2 DONE** (0.44M; B9, 7 chunks; 94 flags settled, 29 real; 34 speaker labels checked one by one; 13 `[cj:]`, 5 `[sic:]`, 1 `[var:]`; 8 patches). **Stints of round 1: 1.11M for 20.4K words.** Coordinator read 0951C-0955A, 0963B, 0967B-0968A, 0968C-0970D against the Latin: right, no negative lost, speakers right. New witness: ps.-Augustine, *De diligendo Deo* (PL 40.851-855, TEI 7367) copies long pieces of B9. Rulings for R1:
  (k) 0968A: patch 8 ACCEPTED (*Et saepe cum*, reprint + PL 40); the crux gives our file's *fecisti promo omnia* and its likely older form *fecisti pro me omnia*, "thou hast done all things for me". (l) `[cj:]` 0954D *teque*, 0954A *desinit, si*, 0952C *fruendum*, 0963B *nisi*, 0967C *quia*, 0969C *tunc* CONFIRMED. (m) *quidam* 0959D, *suppletu* 0964C, *ab mensam* 0966B: test each by R5 (a real word that misleads = `[cj:]`; carried type = `[sic:]`; one doubtful letter = crux only).
- **For all nine (n):** American spelling (honor, savor, ardor, endeavor), as Hugh here and most live Victorines; S3 is to be conformed. (o) No *hath, doth, saith, -eth*: "has", "does", in Scripture too; "thou" with its own verb forms stays. (p) *jucundus*: S1 "joyous", S2 "delightful", S3 "glad": one word for all, not one that already serves *laetus, gaudium, delectatio*.
- **Harmonise R1** (Opus): RUNNING.
- **R1 HARMONISED** (0.31M; `HARMONISE-R1.md`, GLOSSARY § R1; 224 changes, 9 errors of sense). Coordinator: 1208C *intendite* CONFIRMED; B9 0953C and B8 1221A accepted; 0968A row 8 is accepted (k). (f) amended: B8 1214A "supereminence of jealousy", since 1215A proves it by Cant 8:6; "zeal" only at 1208C and 1224A.
- **Round 2 = S4, S5, S6 (Opus): RUNNING.** Spent before it: 1.61M.
- **S6 DONE** (0.34M; B5 + B2, 4 chunks; 39 flags settled, 14 real; 3 `[cj:]`; 4 patches, all accepted; the foot note translated). Coordinator read all of B2 and B5 0405B-0406B, 0408B, 0411C-0412B: right, every negative kept. All three `[cj:]` CONFIRMED (*seductum, elationem, quae in ignorantia est, secundum scientiam zelum*). Rulings for R2:
  (q) *poena* in B5: "pain" in the figure of the eye (0411D-0412A), "punishment" where it answers *culpa* (0412B on); one crux says it is one word. (r) *salus* in the same figure: "salvation" beside "health" (*sanitas*) puzzles the reader: try a word that serves both the body and the soul, else a crux line. (s) B5 chapters I-IV are the text of 11063 cols 400C-404D reworked: 11063 stays as it is live; note the kinship in the About.
  (t) 0408A two wrong locators (Ps VI = 68; Ps XXXXI = 39): printed as they stand; into `data/citation-corrections.json` at the index step.
- **S5 DONE** (0.35M; B7, 7 chunks; 86 flags settled, 7 real; no patch; 4 `[cj:]`, `[sic:]` 1176C, `[var:]` 1162D). Coordinator read 1160D-1161B, 1163C, 1167C-D, 1171B-C, 1173B, 1176B-C, 1178A-B: right, who looses what is kept apart throughout. `[cj:]` 1171B *solvitur* CONFIRMED (the print has him say that punishment FOLLOWS on absolution), 1161A *attenditur*, 1173B *criminosus*, 1178B *transit* (a conjecture) CONFIRMED. Rulings for R2:
  (u) S5's set binds B1 and B6: bind / loose / absolve / remit / forgive (*dimittere*) / pardon (*indulgere*) / release (*relaxare*); fault / guilt / punishment / debt / satisfaction; *poenitentia* "penitence" in all nine. (v) 1163C, 1171C: crux only.
- **S4 DONE** (0.48M; B6 + B1, 6 chunks; 112 flags settled, 16 real; 18 `[cj:]`, 2 `[sic:]`, 6 `[var:]`; 6 patches, all accepted). **ALL 34 CHUNKS TRANSLATED. Stints 2.29M in all** (setup 0.19, R1 0.31 beside).
  New witness, found by S4: **PL 184.583-597, the anonymous *De charitate* (TEI 11281), copies nearly all of B6** (its Migne editor already collates "Richard." in brackets). Coordinator opened the TEI and saw *educuntur*, *addere est quod*, *impatientem*, *non debito*, *non visa* there. Coordinator read B6 1196D-1197A, 1200A-B, 1200D-1201B, 1204B, 1206C, 1208A-B and all of B1: right; the print has a lost or added *non* at five places in B6 and each is marked. Rulings for R2:
  (w) all 18 `[cj:]` stand; 1200A *nonnisi* is ours, and the crux gives PL 184's *non visa* beside it. (x) 1201B *et debito* / *non debito*, 1206C *noscat* / *nesciat*: the print construes: crux only. (y) 1203B stop read as a comma: accepted, with its crux. (z) *poenitentia* "penitence" in B1 too (u); the verb "repent" may stay if B7's "is penitent" and it are settled as one rule. *virtus* in B6: "virtue" where he plays on the word, else § R1.
  (aa) PL 184 is named in the About of B6; no plate read of it. B1's About: *veniale* is from *venia*, "pardon".
- **Harmonise R2** (Opus; the five works, then all nine): RUNNING.
- 2026-12-24, beside R2: 18 TEI patches merged into `data/tei-patches/` (each find string matches once; NOT yet re-chunked); plate reads of all nine spliced into `data/plate-reads.json`; nine DRAFT Abouts in `ABOUT-DRAFTS.json` (not yet in `data/work-about.json`).
  ⬜ Found: Hugh's live bio ends "The present piece is a short exposition of the Magnificat", wrong on every other page of his; to drop with Wilson's OK.
- **NEXT after R2:** coordinator reads the changes → re-chunk the seven patched works, stamp all nine, align → verify, plate-gate → blind reads A (Hugh) and B (Richard) → fixes → build.
- **R2 HARMONISED** (0.38M; `HARMONISE-R2.md`, GLOSSARY § R2; 75 changes, 16 of sense). Coordinator went through all of them: accepted, 1202D *nil poenae* "no pain" included.
- **INTEGRATED (coordinator):** 18 patches in, 7 works re-chunked (boundaries unchanged), all nine stamped (128 paragraphs, 2,080 sentences; 125 align by sentence, 3 of 11541 as paragraphs); verify OK, plate-gate OK ×9 (0951 *Hameris levae* seen by the coordinator on two copies). ⛔ **THE LATIN IS STAMPED: do not re-chunk these nine.**
- **Blind reads A (Hugh) and B (Richard)** (Opus): RUNNING. Spent before them: 0.19 setup + 2.29 stints + 0.69 harmonise = **3.17M**.
- **Blind reads DONE** (0.24M + 0.25M). A (Hugh): 20 findings, 16 taken (0406C-D and 0992B crux only; double stamps harmless; 0998A in other words). B (Richard): 21 findings, 17 taken. **No lost, added or reversed negation of ours; one scope phrase (11090 0957C).** The find of the read: **11538 1200C *Non audeo*, PL 184 *Ideo audeo***, a denial the print has turned round.
  New `[cj:]`: 11538 1199D, 1200C, 1201B, 1203D · 11541 1207D, 1217A, 1217B, 1224B · 11540 1163C · 11533 1192D. Withdrawn: 11090 0964C. Ruling (f) amended again: *aemulatio* "jealousy" everywhere in B8 (both the reader and the argument ask for one word).
- ⚠ **For the next run:** a work whose only heads are `book-title` gets NO text on its page (the builder drops what stands before the first `## `). `build-landing` caught it on 11541 and 11074; their main title is a section head now. Setup briefs must say so.

## BUILT LOCALLY 2026-12-24: nine pages under `site/pl/175`, `176`, `196`; preflight 13/13; DRAFT Abouts (`ABOUT-DRAFTS.md`); polarity records; RECENT lines; two entries in `citation-corrections.json`. Coordinator viewed 11090, 11541, 11060.
**MEASURED COST: 3.66M** (setup Sonnet 0.19 · stints 2.29 · harmonise 0.69 · blind reads 0.49; coordinator not counted) against 4.6M estimated. Opus = 91K per 1,000 words. Use that rate for the note-free Victorines.
- ⬜ Wilson: nine DRAFT Abouts; Hugh's bio sentence on the Magnificat (drop?) → strip DRAFT → rebuild → ONE deploy → push → `englishState: "ours"` ×9 (each its own OK).

## ✅ B1–B9 LIVE 2026-12-24 (Wilson: "Yes to all") — dpl_2Lu5hVhFrdjT773sQzRa72mUtVw9; ours ×9; Abouts as drafted; Hugh's bio without the Magnificat sentence. Pushed.
- NEXT: B10 on (`translate/VICTORINE-QUEUE.md`), own go; price at about 95K per 1,000 words.
