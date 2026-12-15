# SETUP — A7 Adam of St Victor, *Sequentiae* (11514, PL 196.1423A–1534A) and *Epitaphium* (11328, PL 185.567–569)

Setup agent (Sonnet), 2026-12-15. Brief: `SETUP-BRIEF.md`. **Nothing translated, committed, deployed or called through an API; no sub-agents; no shared
script, `data/tei-patches/`, `plate-reads.json`, `coverage.json` or `src/` touched.** Companion files in this directory: `PAGE-CENSUS.tsv`,
`PROSE-TABLE.tsv`, `CHUNKS.tsv`, `BUILDER-SPEC.md`, `PENDING-TEI-PATCHES.md`, `TRANSCRIPTION-PLAN.md`, and a "SETUP PROPOSED" section appended to `GLOSSARY.md`.

## 1. Witnesses and maps (every map calibrated on the printed corner numbers)

All copies of PL 196 I found print the **same printing** (same line breaks, same misprints, on pp 733, 735, 744 compared at 200 dpi across the three complete copies).
They are three photographs, not two editions.

| copy | location | map (pdf page) | calibration | condition |
|---|---|---|---|---|
| ours (Google) | `raw/scans/pl196/patrologiaecurs104unkngoog.pdf` | (odd col + 41)/2 | p732 = 1423/1424 ... p787 = 1533/1534 | bold; **clips the right (and sometimes left) edge** of the columns on many pages (p744 cut at "Quem unxit D"; corner numbers trimmed on p735) |
| **cur** (archive `patrologiaecur196mign`) | `raw/scans/pl196/w-cur196mign/` (880 pp; text layer) | (odd col + 41)/2 | corners at p732, 733, 760, 786, 787 | complete width mostly; pale and worn patches; right edge clipped on pp 746, 750, 756, 762, 776, 778, 780 |
| **u0** (archive `patrologiaecursu0196mign`) | `raw/scans/pl196/w-u0196/` (884 pp; text layer) | **(odd col + 45)/2** | corners at p734, 761, 788, 789 | **complete to the right edge, usually the clearest where cur is faded**; the best second witness |
| s262 (archive `patrologiaecurs262unkngoog`) | `raw/scans/pl196/w-s262/` (989 pp, no text) | NOT linear (duplicate retaken pages: p803 = 1423/24, p804 = 1425/26, p805 repeats 1423) | per page | reserve only |

Other candidates seen in the search and not downloaded: `bim_early-english-books-1641-1700_1855_196` (873 pp, 565 MB). Google `PcYUAAAAQAAJ` is a limited preview (useless for this range).
Page maps are per copy: **never carry (odd col + 41)/2 to u0.**

**PL 185 (Epitaphium).** Our registered scan `patrologiaecurs161unkngoog` (527 pp) covers only the SECOND half of tome 185 (cols from ≈995; p295 = 1561/1562, map pdf page = (col - 971)/2 there): **col. 568/569 is not in it.**
The epitaph is read from `bim_early-english-books-1641-1700_1855_185` (1009 leaves), whose full PDF is 826 MB: I fetched only its OCR text (`..._djvu.txt`, `..._page_numbers.json`) and three single leaves from its JP2 zip (leaf 225, 281, 282)
into `raw/scans/pl185/jp2/`. **Map: leaf = (odd col - 5)/2** (leaf 225 = 455/456, leaf 282 = 569/570; corners read on both). The epitaph sits at the foot of the spread 567/568 (leaf 281) and ends at the top of col 569 (leaf 282); details and the Aquicinctensis note in PENDING-TEI-PATCHES.md §D.
Searches for a second PL 185 copy found only `patrologiaecurs161unkngoog` (second half) and the `bim` item (archive.org search; Gallica SRU returned nothing; HathiTrust not searched).
**RULING W5 (second witness for 11328):** the Epitaphium rests on ONE copy. It is eight lines; options: (i) the coordinator fetches a second copy (Google `RvYUAAAAQAAJ` is the registered ID but may be the same second half; Gallica ark unknown), (ii) accept one witness with no `[sic:]`/`[var:]` on it (the rule bites only on markers), the About text saying so. I recommend (ii).

**RULING W1:** copy order for the transcription and the stint reads: **u0 first, cur second, ours third; s262 reserve.** A reading stands on two agreeing copies (C3).
**RULING W2:** whatever the pilot/anchor files say about PL 196 having "two printings" (the PL 114 situation) does not apply here: one printing in all three copies; the only differences are wear and clipping.
**RULING W3:** the work ends at **1534A on p787** (verse 72 *Nos illi in gloria. Amen.*, with Clichtove's last two keyed notes); the lower two thirds of p787 begin **Joscelinus Turonensis, *Notitia*** (French; not ours). Our chunk ends there; transcription of p787 stops at the rule.

## 2. Census (PAGE-CENSUS.tsv, 56 pages, 732-787)

Every page of the range was viewed at 125 dpi on cur with corners first, and compared with ours/u0 where cur is faded or clipped. Per page: cols, sequences, verse lines by marginal numeral, introductions, keys in order, other, plate condition,
which lines need a second witness, estimated commentary lines/words, and (new column) what was resolved at a zoom.

- 36 introductions, all on the plate, all in the TEI (17 as a separate prose `<p>`, **19 folded into the first verse `<p>`**); intro word counts match the plate's visible length (e.g. XXX 90, XXXI 83, XXXII 117 words in TEI).
- 2,373 verse lines per TEI; all 36 proses present; Amen closes each (XXIX line 48, XXX 72, XXXI 76, XXXII 72, XXXIII 54, XXXIV 52, XXXV 48, XXXVI 72).
- Layout: each pdf page = two printed columns; verse on top (left col then right col, band letters A-D, numerals every 5th line); the foot is a two-column commentary block; an introduction often breaks across a column or page (VIII, XI, XV, XVII, XXIX, XXXI-XXXIV).
- **Running head "ADAMI A S. VICTORE"** plus "SEQUENTIAE" alternate. Printers' signatures `PATROL. CXCVI. N` at the foot of pp 741, 757, 773 are not text.
- Pages whose cur copy is faded or clipped and need u0/ours at the transcription: 732, 734, 736, 738, 740, 742 (whole left commentary), 743, 744, 746, 749, 750, 751, 752, 754, 755-758, 759-763, 766, 767, 770, 774, 776, 778, 780, 782 (faded left commentary), 786.
- **Plate-vs-TEI differences** (seen at 200 dpi, all three copies): see PENDING-TEI-PATCHES.md §C (≈ 20 lines). The most important: **XXIII 84-85 `potestatis`/`pravitatis` exchanged in the TEI**; VIII `tuo`/`duo`, `multo`/`musto`; X `Te`/`Tu`; XI `Insolenter`; XV `Ab`/`Ad`; XVIII `Triumphante`; XIX `virorum`; XX `rerum`, `sacramento`; XXV `dulcedinem`; XXX `Quam`.
  **Printing misprints in all three copies (crux, no `[sic:]` without the 600 dpi read):** I 38 *Penetra*, I 69 *pluvit*, IV 21 *imtepuit*, XII 37 *Jordana*, XII 38 *Haec qui venit*, III 31 *Fondis*, V *pachalem*, XX 83 *Eac*, XXI *triomphale*, XXII *Figit*, XXVIII *trangressores*, and the commentary lemma *De seplucro* (II 34).
- **Marginal-numeral slips** (they are Migne's; printed as printed): IV 30/31st line and 35/36th; V one ahead from line 34; XIV one ahead from 29; XVII 60 beside the 50th line and **key 57 printed for the 67th line**; and TEI-vs-plate divergences to settle at the plate (PROSE-TABLE.tsv).
  Commentary keys follow the printed numerals (e.g. IV `VERS. 35 Amovendo gladium` is the 36th line).
- **Stanza structure, plate vs TEI: NOT completed in setup.** My computational indent detector (bbox x positions on cur) was too noisy to trust and I did not claim a count. The TEI's units are in PROSE-TABLE.tsv. Seen directly: XII and XXXV have a short close set deeper (second indent level); IV is 4 x 7 + 2 x 4 on the plate but ONE `<p>` of 28 in the TEI; VI is one `<p>` of 40; XXVI, XXIX, XXXIV have few `<p>` breaks.
  **RULING S1/S2:** the stanza and indent structure of 2,373 lines should be read by the **transcribers in the same visit** (the pages are open; one visit, all layers) and returned as `stanzas.tsv` (prose, line, level 0/1/2); I add this to their duty and ≈ 10% to their burn.

## 3. Apparatus sized

One apparatus layer, **absent from the TEI**: Clichtove's foot commentary. **56 pages, ≈ 4,711 lines, ≈ 30,500 words (±8%), ≈ 260 keyed notes** (about 117 words per note; several run past 300 words),
+ one unkeyed closing paragraph (XIII, p755). Method: commentary-block start read on every page (y fraction per column); lines = (page foot - block start) / line pitch (median pitch measured per page, 8.3-8.8 pt); words/line measured on five full pages by the OCR token count in the block:
p732 6.08, p735 6.11, p742 6.65, p744 7.11, p764 6.38, mean 6.47; total 4,711 x 6.47 = 30,474. A second estimate (OCR tokens over the same blocks) gives 27,948, an undercount (the OCR drops worn lines). Per page and per prose in the TSVs.
For scale: the Latin of the 36 proses is 12,382 TEI words (verse 7,721, introductions 4,661; CHUNKS.tsv), so the commentary is 2.5 times the text. No other foot apparatus (no numbered Forte notes) was seen on any of the 56 pages. **The plate spot check is replaced by the full read of every page** (CLAUDE.md "bias to exhaustiveness"): coverage should be recorded `full` for 11514 once transcribed.

## 4. Mechanism (BUILDER-SPEC.md, summary)

(a) list 11514/11328 in `pl-verse.json`; (b) a `cl` layer: no TEI marker, lemma anchor + prose number, and above all **`verify-english.mjs` must strip the `[cl:]`/`[nt:]` pair from the ratio** or every chunk fails at ≈ 3.4; (c) a second indent level (`IND2`, `verseIndent2`);
(d) `lineNumbers` option and `verseNum` in the manifest; (e) stanza normalisation by patch with a plate-stanza validator. `chunk-work.mjs 11514 --target 900 --max 1600` should reproduce CHUNKS.tsv (dry-run to a scratch `--out` first).
**RULING C1a** key syntax `<prose>:<key>` (`XVII:57`); **C1b** new layer `cl` (recommended) vs reuse of `fn`; **C1c** the unkeyed XIII closing paragraph as `XIII:end`; **C2** how many indent levels; **C3** English shows the numerals too.

## 5. Patches (PENDING-TEI-PATCHES.md, summary)

Banner/heads (1423A banner, XXXI head), stanza and indent normalisation per prose, ≈ 20 letter-level plate-vs-TEI lines (every row marked "needs 600 dpi + second witness"), numerals, XII 4 *Haleluia*, IV 9 comma, and the Epitaphium head/byline. None applied.
**RULING P1** banner as one head or two; **P2** *Halelu ia* (XII 4, XIII 72) carried as printed; **P3** where TEI `n=` and plate differ, the plate wins.

## 6. Chunking and stints (CHUNKS.tsv)

18 chunks at prose boundaries, 530-851 Latin words each (the two under 600, chunks 7 (XIV+XV, 530) and 8 (XVI, 497), are where adding the next prose would pass 900), each with its commentary (≈ 600-4,000 words; chunk 4, VII-IX, has the most, ≈ 4,000).
Stints of 4-5 chunks, max 3 concurrent: **S1** chunks 1-4 (I-IX: pages 732-747, 3,162 Latin, ≈ 9,470 commentary words), **S2** chunks 5-9 (X-XVIII: 747-761, 3,200 / 7,480), **S3** chunks 10-14 (XIX-XXVIII: 761-776, 3,421 / 8,450), **S4** chunks 15-18 (XXIX-XXXVI: 776-787, 2,599 / 5,090).
The commentary is injected as `[cl:]` BEFORE `mark-sentences`; each stint then translates verse and notes together (C1: translated `[nt:]` at the same point).
**RULING K1:** chunk 7/8 below 600; accept, or merge XIV-XVI (1,027 words) and split elsewhere. I recommend accept.

## 7. Transcription (TRANSCRIPTION-PLAN.md)

8 Opus agents of 7 pages, max 3 at a time (3 rounds), 300 dpi renders of u0 and cur (and ours), 600 dpi to settle a letter, TSV as 9185 plus `layer=cl`; keys as printed with the prose prefix; illegible = `[…]` never a guess. **RULING T1:** Opus agents (≈ 2.4M) or the direct API route (≈ 4x cheaper, needs Wilson's per-action OK).

## 8. Burn estimate (measured rates: runbook 58K/chunk translation only, 73K/chunk with inline plate reads, 3-agent throttle; `translate/victorine-a/RUN.md` 110-150K tokens per 1,000 words all-in)

| phase | estimate | basis |
|---|---|---|
| this setup (Sonnet) | ≈ 1.2M (already spent) | three scans downloaded, 56 pages viewed, comparisons |
| transcription, 8 agents | **≈ 2.4M (1.8-3.2M)** | ≈ 300K per agent: 7 pages x two copies x ≈ 8 crops x 1.8K tokens, + 600 dpi settles, + TSV, + verification; no measured transcription rate exists |
| prep (patches, merge TSVs, inject, re-chunk, stamp, stanzas) | ≈ 0.3M | A-run PREP |
| 4 stints (18 chunks) | **≈ 1.6M (1.3-2.0M)** | 58K/chunk translation + ≈ 30K/chunk for the notes' translation; plates already read |
| harmoniser + fixers | ≈ 0.3M | A-run shape |
| blind reads | ≈ 0.5M | three readers over 18 chunks (runbook: six per 48 chunks), ≈ 150K each |
| build/preflight | ≈ 0.1M | |
| **A7 total after setup** | **≈ 5.2M (4.2-6.8M)** | cross-check: 12.4K Latin + 30.5K commentary = 43K words x 110-150K/1,000 = 4.7-6.5M |

**Hard stop:** the run is a 100K+ token job; this file asks "which model, and go?" and nothing is launched. Model note: the work is Fable-shaped only at the pilot (done: PILOT.md); the transcription and stints are Opus-shaped; I recommend Haiku-class work for none of it (the plate reads are the risk).

## 9. What I touched

Created under `translate/victorine-a7/`: `SETUP.md`, `PAGE-CENSUS.tsv`, `PROSE-TABLE.tsv`, `CHUNKS.tsv`, `BUILDER-SPEC.md`, `PENDING-TEI-PATCHES.md`, `TRANSCRIPTION-PLAN.md`; appended a "SETUP PROPOSED" section to `GLOSSARY.md` (existing rows unchanged).
Downloaded (gitignored `raw/scans/`): `pl196/w-cur196mign/`, `pl196/w-u0196/`, `pl196/w-s262/`, `pl185/patrologiaecurs161unkngoog.pdf` (second half of tome 185, not containing col. 569), `pl185/bim_...-djvu.txt`, `bim_...-page_numbers.json`, `pl185/jp2/0225, 0281, 0282.jp2`.
`data/volumes.json` backed up to the scratchpad (md5 788a2ae8186d166d71fc58701af403e2, unchanged, not edited). Two wrong downloads (PL 173 and Zeno, ids 160 and 185 of the `unkngoog` series) were deleted. Scratchpad working files: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-setup/`.

## 10. Not done, so nothing rests on it

Per-prose **plate stanza counts** (only the TEI units are tabulated); **IV 9 comma** and every 200 dpi letter reading (all need 600 dpi + a second witness); a Gallica/HathiTrust search for a second PL 185 copy; the key lists of PROSE-TABLE.tsv were read from the census at 125 dpi and a handful at zoom (XVI 59/65/74 and XVII 10, 57/67), and the faded keys marked `?` are to be settled at the transcription.
