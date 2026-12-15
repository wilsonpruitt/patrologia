# T1 REPORT: Clichtove commentary, PDF pp. 732–738 (PL 196 cols 1423–1436), proses I–IV

Agent T1, 2026-12-15. I wrote only the files `T1.tsv` (38 notes), `T1-stanzas.tsv` (227 verse lines) and this report. The scratch
work is in `/private/tmp/claude-501/s/143311969742/scratchpad/a7-T1/` (renders, `draft.txt`, and the helper scripts `find.py`/`chk.py`,
which crop a word at 600 dpi from both u0 and cur using the PDF text-layer bbox).

## Method and copies
- I rendered every page at 300 dpi and 600 dpi in all three complete copies: u0 (`w-u0196`, pdf p+2), cur (`w-cur196mign`) and ours (Google).
- **Commentary:** I read it on u0 at 300 dpi in overlapping full-column strips, then collated every line against a second copy at 300 dpi.
  Any doubtful letter or stop I settled at 600 dpi on u0 + cur. The second copy for each page:

| page | read | collated against | notes |
|---|---|---|---|
| 732 | u0 | ours (col 1423), cur (col 1424) | ours clips the right edge (no 1424 corner) |
| 733 | u0 | ours (both cols) | |
| 734 | u0 | ours (both cols) | |
| 735 | u0 | ours (both cols); cur for the damaged sorts | |
| 736 | u0 | cur (both cols) + ours (col 1431) | ours clips the right edge |
| 737 | u0 | ours (both cols); cur at 600 for cruces | |
| 738 | u0 | ours (col 1435), cur (col 1436) | ours clips 1436; cur fades on 3 lines of 1436 (the IV:21 and IV:22 lemmas, and the line "dispendio posita … pleno se lu-"), so those lines rest on u0 + ours partial + cur faint |
| 739 top | u0 | ours | tail of IV:22 only |

- **Verse and introductions:** I compared u0 with the TEI line by line, by eye. I also ran a script that diffs the u0 and cur OCR text layers
  against the TEI (punctuation and words), and I checked every candidate it raised visually at 600 dpi on two copies.
- Time: one session. My token use was roughly at the plan's per-agent estimate.

## Corners (read first, every page)
| pdf p (cur/ours) | u0 p | u0 | cur | ours | map |
|---|---|---|---|---|---|
| 732 | 734 | 1423 / 1424 | 1423 / 1424 | 1423 / (clipped) | ok |
| 733 | 735 | 1425 / 1426 | 1425 / 1426 | 1425 / 1426 | ok |
| 734 | 736 | 1427 / 1428 | 1427 / 1428 | 1427 / 1428 | ok |
| 735 | 737 | 1429 / 1430 | 1429 / 1430 | 1429 / 1430 | ok |
| 736 | 738 | 1431 / **"1832"** | 1431 / **"1832"** | 1431 / (clipped) | ok: the running head misprints 1432 as 1832 in u0 and cur (600 dpi). Running head only, not text |
| 737 | 739 | 1433 / 1434 | 1433 / 1434 | 1433 / 1434 | ok |
| 738 | 740 | 1435 / 1436 | 1435 / 1436 | 1435 / (clipped) | ok |
| 739 | 741 | 1437 / 1438 | | 1437 / 1438 | read for the IV:22 tail |

## Key sequence per prose
- **I:** 11-12, 13, 16, 19, 24, 28, 34, 54, 62, 65, 68, 71. The keys rise with no gaps, matching PROSE-TABLE.
- **II:** 1, 5, 16, 19, 25, 29, 31, 34, 37, 42, 49, 50. The keys rise and match PROSE-TABLE. (Key 34 is clear in u0 and ours.)
- **III:** 1, 5, 13, 25, 28, 34, 41, 45, 56, 59. The keys rise. **Suspected slip:** key **45** prints the lemma *Trinam gerens unionem*, which is
  TEI line **44**. Line 45 is *Tria confert : unctionem*, and the plate numeral 45 stands beside *Tria confert*. I carried the key as
  printed (`III:45`) and named line 44 in `anchor_in_our_latin`. RULING wanted: how the key anchors.
- **IV (my pages):** 1, 14, 21, 22. Keys 35 onward are on p739 (T2).
- Key format oddity: **IV:14** prints `VERS. 14. Renovantur omnia.` with no dash (u0 and ours).
- First page: p732 opens the work, so no inherited tail.
- Last page: IV:22 begins at the foot of col 1436 and continues 99 words at the top of col 1437 (p739), from *pore. Ita per calorem…*
  to *…(Joan., XIV). »*. Those words are in IV:22's `note_text`. T2 should skip them; they end just before `VERS. 35. — Amovendo gladium.`
- Notes crossing pages within my range, each merged into its key's row: I:19 (→ p733), I:71 (→ p734), III:28 (→ p737),
  III:59 (→ p738; the hyphenated *Non di-|citur* is joined).

## Notes per page vs census
| page | census keys | found | words on page (mine) | census est. | Δ |
|---|---|---|---|---|---|
| 732 | 11-12, 13, 16, 19 | 4 | 346 | 380 | −9% |
| 733 | 19c, 24, 28, 34, 54, 62, 65, 68, 71 | 8 + tail | 533 | 564 | −5% |
| 734 | 71t, II 1, 5, 16, 19, 25, 29 | 6 + tail | 558 | 540 | +3% |
| 735 | 31, 34, 37, 42, 49, 50 | 6 | 583 | 595 | −2% |
| 736 | 1, 5, 13, 25, 28 | 5 | 515 | 533 | −3% |
| 737 | 28t, 34, 41, 45, 56, 59 | 5 + tail | 743 | 754 | −1% |
| 738 | 59t, IV 1, 14, 21, 22 | 4 + tail | 593 | 602 | −1% |
| **total** | | **38 notes** | **3,871 on pp. 732–738** (+99 on p739) | 3,968 | −2% |

Every page is within ±15% of its estimate. The counts include each printed key (`VERS. N. —`) as two words. The `note_text` column alone has
3,893 words, because it includes the p739 tail.

## Transcription conventions applied (for the harmoniser)
- `col` = the column and band of the key, from the A/B/C/D letters as I read them against the key's line. Where a band letter sits on the
  line just after a key, the key takes the band above.
- Ligatures æ œ are kept as printed. Roman numerals in locators are upper-case: (*Psal.* CXLVIII). « » are kept.
- Verse quotations set off from the prose end with ` / ` at the line end: Horace in II:1, and the two hymn couplets in III:5.
- `anchor_words` = the lemma as printed, ` / `, then the last two words of the verse line it stands on, in plate spelling and punctuation.
- **Hyphen rejoining:** in IV:14 the plate prints `va` at a line end with **no hyphen** (u0 and cur at 600) before `rio suorum`. I joined
  it as *vario*.

### Misprints carried as printed in `note_text` (every one seen on ≥2 copies; flag for the stints, no correction made)
| note | printed | presumably | copies |
|---|---|---|---|
| II:16 lemma | *Ut ab æstucriminali* (fused) | æstu criminali | u0, ours |
| II:16 | *evangilii* | evangelii | u0, ours |
| II:34 lemma | *De seplucro* | sepulcro | u0, ours (cur faded, consistent); census agrees |
| II:42 | *ambutant* (*ambu-\|tant*) | ambulant | u0, ours, cur 600 |
| II:42 | *generalionem* (*genera-\|lionem*) | generationem | u0 600, ours |
| II:42 | *faeta* | facta | u0 600, ours |
| II:42 | *Apocalysi* (cap. IV) | Apocalypsi | u0, cur 600 |
| II:42 | *Sipritu* | Spiritu | u0, ours, cur 600 |
| II:42 | *(quæ … est ostensa )* (space before the paren) | | carried as `ostensa)` |
| III:5 | *misere subjectum Nunc vero* (no stop) | | u0, cur 600 |
| III:1 | *(Colos. I) At vero* (no stop) | | u0, ours, cur |
| III:28 | *in arca* (Judg. 6:37 reads *area*) | area? | u0 600, cur 600 |
| III:45 | *in altera carum* | earum | u0, ours, cur 600 |
| III:45 | *sapor admodum suavis. et perquam* | | u0, ours, cur OCR |
| IV:22 | *gelu hiberum* | hibernum | u0 600, ours |
| IV:22 | *amissise* | amisisse | u0, ours |
| I:19 | *cum Psalmis dicit* | | u0, cur 600 |
| II:37 | *manna continue scaturire* | | u0, ours, cur 600 |

**Damaged sorts, read from the residue (RULING wanted).** All three copies show the same broken letter, so these are type damage, not
scan damage. In II:49, *quoad n·merum*: the u is broken to its lower stroke. In II:50, *post ·æteros*: the c is broken (and the s?). I wrote
*numerum* and *cæteros*. I did not enter them as `[…]` because the residue and the sense leave no alternative. If the coordinator wants
`[…]` here, these are the only two places.

## OPEN items (illegible in both copies)
**None.** The nearest are the two damaged sorts above.

## Plate vs TEI: verse, introductions, heads (17 items)
Every item was read at 600 dpi on u0 + cur unless marked otherwise. All three copies are one printing (W2).

**A. Misprints in all copies (Migne's type; per W2, patch the TEI to the plate, and the English takes `[sic:]` or `[cj:]`):**
1. **I 38** `Penetra intuitu`; TEI `Penetrat`. u0 600, cur 600, ours. Non-word in its slot → `[sic:]`.
2. **I 69** `Mundo datur pluvit`; TEI `pluvia`. u0 600, cur 600, ours. → `[sic:]`.
3. **III 31** `Fondis, floris, nucis, roris,`; TEI `Frondis`. u0 600, cur 600. Non-word → `[sic:]`.
4. **IV 21** `Post quæ ver imtepuit.`; TEI `intepuit`. u0 600, cur 600, ours. The lemma of IV:21 prints *intepuit*. Non-word → `[sic:]`.
5. **I intro (1423B)** `in quatuor postrenis versibus`; TEI `postremis`. u0 600, cur 600. Non-word → `[sic:]`. **New, not in PENDING.**
6. **II intro (1427A)** `in modulantis prosis ecclesiasticis`; TEI `modulandis`. u0 600, cur 600 (cur OCR "modnlantis"). A real form
   with no grammatical slot → `[sic:]`. **New.**
7. **III intro (1431B)** `ad præsignificandum hoc miraculum a Deo quodam exhibitis`; TEI `quondam`. u0 600, cur 600. A real word
   (*quodam*) that misleads: the sense wants *quondam* → `[cj:]` by R5. RULING: confirm the TEI's *quondam* is a silent correction. **New.**

**B. TEI departs from a sound plate (digitisation; patch the TEI):**
8. **II intro (1427A)** `Heri mundus exultavit,` (italic); TEI `<hi>Heri mundus exsultavit,</hi>`. u0 600, cur 600. Spelling as printed,
   though the verse itself (I 1) prints *exsultavit*. **New.**
9. **I intro (1423B)** `est creberrima. et omnium maxime usitata`; TEI `creberrima, et`. u0 600, ours 300. The plate's stop is a period,
   followed by lower-case *et*. RULING: patch a stop that looks like Migne's own slip, or leave it? **New.**
10. **I 36** `Dat vitæ primordia,`; TEI `primordia.`. **New.**
11. **II 39** `Quod ad ejus tumulum.`; TEI has no stop. **New.**
12. **II 49** `Gens totius Asiæ.`; TEI `Asiae:`. **New.**
13. **II 50** `Hujus scriptis illustratur.`; TEI `illustratur,`. **New.**
14. **III 5** `Adam vetus tandem lætus` (no stop); TEI `laetus:`. **New.**
15. **III 19** `Super tali genitura.`; TEI has no stop. **New.**
16. **III 28** `Fert cœlestem vellus rorem` (no stop); TEI `rorem:`. **New.**
17. **III 47** `Nux est Christus, cortex nucis.`; TEI has no stop. **New.**
18. **IV 20** `Recalescunt frigida.`; TEI `frigida,`. **New.**

**C. Numerals (TEI `n=`):**
- **I 20:** the plate prints **no numeral** beside *Certa certus de mercede* (line 20, top of col 1425: u0 600 and ours, empty margin).
  The TEI has `n="20"`. Under P3 the plate wins (drop `n=20`). RULING: confirm.
- **I 44/45 (PENDING C4, settled):** the plate prints **45 beside line 44** (*Jesum, pro te dimicantem*), and nothing beside line 45.
  The TEI's `n="45"` on line 44 is the plate's own slip faithfully carried. **No patch.**
- Every other numeral in I 1–78, II 1–60, III 1–64 and IV 1–25 is printed exactly where the TEI has `n=` (checked visually page by page).

**D. Items from PENDING-TEI-PATCHES.md in my range, settled:**
- **A banner:** the plate reads `ADAMI A SANCTO VICTORE` / `SEQUENTIÆ.` / `(Clichtoveus, *Elucidarium ecclesiasticum*, Basileæ 1517. fol.)`.
  *Basileæ* is spelled out (the census's "Basilea" is wrong). The stop after 1517 is a period. In *ecclesiasticum* the letters *ti* are
  raised, a displaced sort; the word reads ecclesiasticum (u0 600, cur 600). The TEI has no banner: the P1 patch stands as ruled.
- **Heads I–IV:** the plate prints the numeral line (`I.`) and then the small-caps head, `DE SANCTO STEPHANO.`,
  `DE SANCTO JOANNE EVANGELISTA.`, `DOMINICA INTRA OCTAVAS NATIVITATIS DOMINI.`, `DE RESURRECTIONE DOMINI.`. These match the TEI heads.
- **C3 IV 9:** the plate prints `Et aer volubilis.` with a **period**, not a comma (u0 600, cur 600). It matches the TEI. **No patch**, and
  the PENDING lead was wrong.
- **C2 seplucro (II:34 lemma):** confirmed in the commentary on u0 and ours. Cur is faded but consistent.
- **B (stanza structure), IV:** on p738 the indented lines (level 1) are **1, 8, 15, 22**, i.e. 7-line groups.
  IV 26 onward is on p739, T2's page.
- **Plate indent agrees with the TEI's indent attributes on all 227 lines in my range.** I checked every line by script against the
  `<l>` attributes. Lines the TEI marks as indented print at level 1, all others print flush, with no exceptions (69 at level 1,
  158 at level 0).

## Indent thresholds (T1-stanzas.tsv)
- I measured on the u0 300 dpi render: the left edge of the first ink run of each verse line, numerals skipped. Per page-column,
  F = the flush edge (the minimum over lines without a numeral). d = the line's edge − F.
- **level 0: d < 25 px; level 1: 25 ≤ d < 60 px; level 2: d ≥ 60 px.**
- Observed: level 0 at d = −5 to +22. The +13 to +22 values are all lines carrying a numeral: Migne's numeral lines sit a few points right.
  Level 1 at d = 30 to 49.
- **No level 2 occurs in I–IV.**
- `marginal_numeral` is filled only where the plate prints one; the value was read visually. (The OCR misreads 5→58, 25→28, 50→90,
  55→359.)
- `first_words` = the first three words in plate spelling and punctuation.

## Needs a coordinator RULING
1. **III:45:** a key slip (key 45, lemma on line 44). How to anchor it.
2. **The damaged sorts** in II:49 *n·merum* and II:50 *·æteros*: transcribed from the residue as *numerum* and *cæteros*, or `[…]`?
3. **Item 7 (*quodam*/*quondam*):** `[cj:]` and patch to the plate, as W2 and R5 read?
4. **Item 9 (*creberrima.*):** patch to the plate's period, or treat it as Migne's slip and leave the TEI's comma?
5. **I 20:** drop the TEI's `n="20"`, since the plate prints none (P3)?
