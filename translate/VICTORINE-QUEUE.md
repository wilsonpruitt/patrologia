# VICTORINE QUEUE — the rest of the school of St Victor in Migne (PL 175–177, 185, 196, 199)

Written 2026-12-06 (Opus). Wilson: "queue up the rest of maximus, eriugena, boethius, and the victorines." Source:
`data/works.json`; word counts are Migne's Latin from the Corpus Corporum TEI already on disk (no OCR step). Each work is
its own run with its own go (model + burn) and its own `translate/<slug>/RUN.md`. **No part of this file is a go.**

## Already live
All of Hugh's and Richard's works triaged `none`/`unclear` (≈ 40 works, 2026-07 onward): e.g. Hugh's *Quaestiones in
Epistolas Pauli*, *Expositio in Hierarchiam coelestem*, *Homiliae in Ecclesiasten*; Richard's *Explicatio in Cantica*,
*De eruditione hominis interioris*, *In visionem Ezechielis*. ⚠ 11545: only the prologue is Richard's, the body is Walter
of St Victor's (CLAUDE.md §8): bylines matter here.

## Rules for this queue
- **Order = tier, then size ascending.** A (the minor Victorines, probably no English) → B (Hugh's and Richard's short and
  middle works, English exists) → C (the giants) → D (works Migne prints as doubtful Hugh).
- **Badge:** everything below defaults to "New English translation". Do not hunt (rule 8).
- **Attribution notes are from memory and unverified** where marked (?); Migne's heading is what we print, and the about
  text says what is doubted.
- Cost: ≈ 110–150K tokens per 1,000 words (Boethius tier C measured ≈ 111K; short works with dense notes ≈ 150K).
- Calibrate each volume's page map at the printed corners; plate spot check at chunking; every page read by the stint.

✅ **Tier A LIVE and ours, 2026-12-15.** ✅ **Tier B, first run (B1–B9): LIVE and ours 2026-12-24 (3.66M): `translate/victorine-b1/RUN.md`.** ✅ **B10, B11: LIVE and ours 2026-12-25 (2.15M): `translate/victorine-b2/RUN.md`.** ▶ **B12: `translate/victorine-b3/RUN.md`.**

## Tier A — the minor Victorines (42,544 words, ≈ 5–6M)
| # | idno | work | PL col. | words | notes |
|---|---|---|---|---|---|
| A1 | 11513 | Achard, *Epistolae* | 196.1381B–1382D | 411 | A1–A6 = the abbots' letters at the end of PL 196: one run, one brief |
| A2 | 11517 | Gilduin, *Epistolae* | 196.1379A–1382A | 435 | |
| A3 | 10826 | Gausselmus (?), *Epistola* | 166.1335C–1338D | 960 | Migne: "Auctor incertus (Gausselmus S. Victoris?)" |
| A4 | 11516 | Ervisius, *Epistolae* | 196.1381D–1388D | 2,064 | seams with A1 and A5 |
| A5 | 11518 | Guarinus, *Epistolae* | 196.1387D–1398B | 3,031 | |
| A6 | 11525 | Odo, *Epistolae* | 196.1399A–1418B | 6,920 | |
| A7 | 11328 + 11514 | Adam of St Victor, *Epitaphium* (PL 185.569) + *Sequentiae* (196.1423A–1534A) | | 71 + 11,198 | ✅ **FULL RUN DONE + BUILT LOCALLY 2026-12-15 (Opus; 268 Clichtove notes transcribed and translated; preflight 13/13, fd35c495); awaits Wilson's reads and ship OKs with A1–A8.** Verse pilot (Fable): rules LS1–LS12 in `translation-style.md`, `translate/victorine-a7/` (ANCHOR, GLOSSARY, PILOT). ⚠ The plate has a third tier our TEI lacks, Clichtove's foot commentary (≈25–35K words); run with it ≈ 7–9.5M. A3 kept (Wilson 2026-12-15). Wrangham 1881 English exists (PD). |
| A8 | 11577 | Walter of St Victor, *Contra IV labyrinthos Franciae* (excerpta) | 199.1129A–1172A | 17,454 | polemic against Abelard, Lombard, Peter of Poitiers, Gilbert |

## Tier B — Hugh and Richard, short and middle works, English exists (269,483 words, ≈ 30–40M)
| # | idno | work | PL col. | words |
|---|---|---|---|---|
| B1 | 11533 | Richard, *De differentia peccati mortalis et venialis* | 196.1191D–1194D | 1,007 |
| B2 | 11074 | Hugh, *De artificio meditandi* | 176.993B–998A | 1,521 |
| B3 | 11071 | Hugh, *De amore sponsi ad sponsam* | 176.987B–994A | 2,413 |
| B4 | 11077 | Hugh, *De laude charitatis* | 176.969D–976D | 2,620 |
| B5 | 11060 | Hugh, *De V septenis* | 175.405B–414A | 3,443 |
| B6 | 11538 | Richard, *De gradibus charitatis* | 196.1195A–1208B | 5,410 |
| B7 | 11540 | Richard, *De potestate ligandi et solvendi* | 196.1159C–1178B | 6,873 |
| B8 | 11541 | Richard, *De quatuor gradibus violentae charitatis* | 196.1207C–1224D | 7,001 |
| B9 | 11090 | Hugh, *Soliloquium de arrha animae* | 176.951–970D | 8,009 |
| B10 | 11073 | Hugh, *De arca Noe mystica* | 176.681A–704A | 9,115 |
| B11 | 11076 | Hugh, *De institutione novitiorum* | 176.925A–952B | 10,661 |
| B12 | 11084 | Hugh, *De vanitate mundi* | 176.703B–740C | 14,925 |
| B13 | 11544 | Richard, *De statu interioris hominis* | 196.1115C–1160B | 17,094 |
| B14 | 11054 | Hugh, *Adnotationes in Pentateuchon* | 175.29A–86D | 23,521 |
| B15 | 11528 | Richard, *Benjamin minor* | 196.1A–64A | 24,242 |
| B16 | 11072 | Hugh, *De arca Noe morali* | 176.617–680D | 25,596 |
| B17 | 11529 | Richard, *De Emmanuele* | 196.601–666A | 25,802 |
| B18 | 11087 | Hugh, *Didascalicon* (*Eruditio didascalica*) | 176.741–838D | 38,703 |
| B19 | 11530 | Richard, *De Trinitate* | 196.887C–992B | 41,527 |

B10 and B16 (the Ark) may carry Hugh's diagram; the A8 figure machinery is ready if the plate prints one.

## Tier C — the giants (430,577 words, ≈ 47–65M)
| # | idno | work | PL col. | words | notes |
|---|---|---|---|---|---|
| C1 | 11527 | Richard, *Benjamin major* | 196.63B–202B | 54,135 | |
| C2 | 11091 | *Summa sententiarum* | 176.43–174A | 55,163 | Migne prints under Hugh; usually not his (?) |
| C3 | 11526 | Richard, *Adnotationes mysticae in Psalmos* | 196.265D–404D | 55,686 | |
| C4 | 11552 | Richard, *In Apocalypsim* | 196.683B–888B | 82,169 | |
| C5 | 11082 | Hugh, *De sacramentis christianae fidei* | 176.173–618B | 183,424 | plan written 2026-12-26: `translate/victorine-c5/PLAN.md` ; ✅ LIVE, ours 2026-12-26 (about 21M): `translate/victorine-c5/RUN.md` |

## Tier D — printed as doubtful Hugh (289,395 words, ≈ 25–32M)
**PLAN: `translate/victorine-d/PLAN.md` (2026-12-26). It divides the tier by author and adds 11101 (Richard, 32K).**
| # | idno | work | PL col. | words |
|---|---|---|---|---|
| D1 | 11068 | *De modo dicendi et meditandi* | 176.877–880D | 1,361 |
| D2 | 11052 | *Posteriores excerptiones* | 175.635–924A | 114,964 |
| D3 | 11093 | *Miscellanea* | 177.469C–900C | 173,070 |

## Not in this queue (Wilson's call if wanted)
- PL 176–177 works by Hugh of Fouilloy (*De claustro animae* 66K, *De bestiis* 60K, *De medicina animae* 7.5K) and the
  PL 177 "Auctor incertus" pieces Migne prints after Hugh (≈ 120K): in Hugh's volumes, not Victorine.
- PL 211 *Sermones* of "Absalon Sprinckirsbacensis" (113,447; triaged `none`): sometimes identified with Absalon of St
  Victor (?, unverified). If that holds, it is the largest Victorine gap with no English.

## Decisions owed by Wilson
1. Tier order as above, or Hugh's spiritual works (B) before the minor Victorines (A)?
2. A7 Adam's sequences: verse pilot (Fable) first? Recommended: yes.
3. Absalon's *Sermones*: check the attribution and add as Tier A9?

**Whole queue ≈ 1.03M words ≈ 115–155M tokens** (A–C ≈ 743K words; D ≈ 289K).
