# SETUP: Victorine tier B, round 1 (B1-B9), setup agent (Sonnet), 2026-12-24

Local only: no commit, no push, no deploy, no paid API, no sub-agents, nothing translated. `data/volumes.json` md5 before and after chunking: `7507b16e98475490864d7f2f2ae7e671` (unchanged). `mark-sentences.mjs` NOT run (see section 6).

## 1. Scans and which printing our file follows

| vol | copies on disk (PDF) | printing | page map PDF p = (odd col + K)/2 |
|---|---|---|---|
| PL196 | g104 `patrologiaecurs104unkngoog` (600 pp), cur `patrologiaecursu...196` (IA), u0196 (IA, grey, cleanest), **s262** (Google, 989 pp, 1-bit) | g104, cur, u0196 = Garnier 1880; **s262 = Petit-Montrouge 1855, "Series Secunda"** | K = 41, 41, 45, 127 |
| PL175 | g135 `patrologiaecurs135migngoog` (669 pp), g37 `patrologiaecurs37unkngoog` (679 pp); two more downloaded, NOT rendered: `patrologiaecursu175mign.pdf`, `patrologiaecursuv175mign_s4z0.pdf` (title pages read: both Garnier 1879) | all Garnier 1879 | K = 167, 171 |
| PL176 | g05 `patrologiaecurs05migngoog` (647), u0176 (640), u176 (642) | all Garnier 1879/80 (g05 is probably the Google id rMQUAAAAQAAJ, so not independent of it) | K = 23, 13, 17 |

**Which printing our TEI follows.** PL196: the 1855 printing (s262): TEI line-start words match s262 83-90% and the 1880 copies only 15-33% (so a 1880-only reading is a printing variant, not a TEI error: *relinquit/reliquit*, *quonam/quoniam* in B1 1194C). **PL175 and PL176: the TEI matches NO copy on disk** (19-27%, the baseline for a different printing): the original 1854/55 printing of both volumes is not on disk and I found none (Gallica ark `bpt6k55331558` returned 403). **Consequence: every letter-level difference found on PL175/176 is "TEI vs a reprint"; none can be called Migne's or ours from those scans alone** (CLAUDE.md "a volume has more than one scan" applies in reverse: the second witness here is the same printing). All corners were read at both ends and the middle on rendered pages before the maps were trusted; clipped corners are marked in `PAGE-MAP.tsv` (g104 c1159 R, c1161 and c1169 L; g37 c405 L; u0176 c955 R; g05 and u176 c991 R, "99" read, 992 by the map).

**Files:** `PAGE-MAP.tsv` (175 page-copy rows: work, odd column, copy, file, PDF page, corners as read); renders `raw/scans/victorine-b1/<copy>/c<odd>.png` at 300 dpi (175 pages: 27 per PL196 copy, 5 per PL175, 19 per PL176 copy); scripts in `sweep/` (OCR, sweep, show, small-type detector, census; ranges and paths are for this run).

## 2. Layout facts at the seams (viewed)
- **B6/B8 at 1207/1208:** B6 ends in the TOP halves of both columns (1207A-B left, 1208A-B right); a rule and the full-width title TRACTATUS / DE QUATUOR GRADIBUS VIOLENTAE CHARITATIS follow; B8 starts in the lower halves (1207C-D, 1208C-D). The TEI anchors agree. B8 ends near the foot of 1224D.
- **B1** has its title at the foot of 1191/1192 (text from 1191D) and ends at the foot of 1194D on a rule; B6's title begins page 1195. **B7** starts mid-page at 1159C under its title; it ends in the top of 1178B.
- **B9** starts mid-page at 951/952. **B4** starts at the foot of 969/970 (969D, 970D) under the title DE LAUDE CHARITATIS and ends 976D "Amen.". **B3** starts mid-page 987/988 and ends 994A; **B2** starts mid-page 993/994 (title DE MEDITANDO SEU MEDITANDI ARTIFICIO / OPUSCULUM AUREUM) and ends 998A. **B5** starts 405B.
- Printer's signature lines ("PATROL. CXCVI. 39", "PATROL. CLXXVI 31") are not apparatus.

## 3. Foot notes and other apparatus (every page read whole-width, once; `FOOT-INVENTORY.tsv`, 51 pages)
**One foot note in all nine works**, PL175 col 405 (B5, Cap. I): the key "(50*)" stands before *Primo loco ponuntur septem vitia* and the note at the foot reads *"Quae sequuntur usque ad Septima petitio, etc., paucis mutatis, legere est supra col. 400, lin. 37."* Read at native resolution on g135 and confirmed on g37. It is an editorial cross-reference sentence, so it is on the **asterisk layer**: `data/plate-notes/11060.tsv` (key `*`, layer `cn`); the printed "(50*)" number belongs to the printer's running series of the earlier tome (not ours). Injected: `[cn: * | Quae sequuntur ...]` in `src/latin/11060/0000.md`; **an English `[nt: ...]` twin is owed at translation**. No numbered or *Forte* notes, no other keys, no Admonitio/Monitum, no marginal variants anywhere; only the band letters A-D in the gutters. `coverage.json`: all nine set to `full` (one copy viewed per page plus the small-type detector; the method text says so). Limit: pages were viewed at reduced size, with native-resolution reads only where something stood.

## 4. Letter check (step 4): PARTIAL, state plainly
Done: OCR (tesseract `lat`) of all 175 pages, TEI-vs-OCR alignment on every page of every copy, consensus rule (2+ copies), 449 flags after noise filters, about 200 items looked at on crops, plus the s262-vs-TEI list. Result: **one patch**, and everything else flagged was OCR noise (ae/e, c/e, hyphen and gutter artefacts) or a printing difference. NOT done: the unviewed tail of the flag list (about 250 items, mostly PL196 on the old copy set), a word-by-word read of the whole text against the plate (that is the translating stints' page pass), and any original-printing check for PL175/176. Words no OCR copy confirmed (OCR failure, not disagreement): B1 34, B2 119, B3 134, B4 61, B5 125, B6 243, B7 329, B8 325, B9 346.

| verdict | where | TEI | plate | action |
|---|---|---|---|---|
| **P** (sense-changing: a non-word to a word) | B1 11533 1194D | `poterat diei de peccato patris` | s262 and the 1880 copies: `dici` | patched in `data/tei-patches/11533.json` (find `poterat diei de`, matches once, tested by chunking) |
| printing difference, not patched | B1 1194C | `relinquit`, `quonam` | 1855: same; 1880: `reliquit`, `quoniam` | SETTLE-S4 |
| D | B9 0958B | `ista concedi debuerunt` | three Garnier copies: `concedit` | SETTLE-S2 |
| D | B9 0958C | `amore sponsi tui gloriari` | three Garnier copies: `sponse` | SETTLE-S2 (look at the sort at 400 dpi) |
| D | B2 0993B | `quae sunt in praecepto et voto` | three Garnier copies: `praecepta` | SETTLE-S6 |
| `?` | B7 1160D | `Beatus vir` | s262 OCR `Beati`, crop inconclusive | SETTLE-S5 |

**No negative (*non, nec, ne, nisi*) was lost or added by any patch.** (B9 `imminuat`/`minuat` was a hyphen break, no difference.) Eight patch files exist; seven of them are title blocks (see 5).

## 5. Title-block patches (head type="book-title", RULING 4 of victorine-a) and the B9 turns
Patch files `data/tei-patches/` for 11074, 11077, 11060, 11538, 11540, 11541, 11090 supply the plate's own full-width titles (verified on the images); 11071 needed none (its head is already the plate title; 11513 is the model). Exact plate forms: B2 DE MEDITANDO SEU MEDITANDI ARTIFICIO / OPUSCULUM AUREUM.; B4 DE LAUDE CHARITATIS (above PROLOGUS.); B5 DE QUINQUE SEPTENIS SEU SEPTENARIIS / OPUSCULUM; B6 TRACTATUS DE GRADIBUS CHARITATIS.; B7 TRACTATUS / DE POTESTATE LIGANDI ET SOLVENDI.; B8 TRACTATUS / DE QUATUOR GRADIBUS VIOLENTAE CHARITATIS.; B9 SOLILOQUIUM DE ARRHA ANIMAE. The Corpus Corporum heads for B2 and B8 are replaced.

**B9 turns (`TURNS-11090.tsv`).** The TEI already gives every HOMO./ANIMA. turn its own `<p>` (17 HOMO + 17 ANIMA = 34, all paragraph-initial), and all 34 are their own paragraph in the chunks: **no layout patch and no speakers switch was needed.** Plate count not re-tallied label by label (OCR agreement per page only). The **prologue** (a letter, "Dilecto fratri G. ... Valete.") ends in 0951; the dialogue starts at 0951C after the head *SOLILOQUIUM DE ARRHA ANIMAE. Interlocutores sunt homo et anima.* (that italic line is on the plate). **CONFESSIO** begins at 0967C/0968 (centered heading in the right column of page 967/968, about 62% down; in the TEI it follows the last band mark `0967C`, and the chunk boundary 0005/0006 falls there).

## 6. Chunking and stamping (step 6; `CHUNKS.tsv`, `STINTS.tsv`)
| work | idno | chunks | words | columns | validator | notes placed |
|---|---|---|---|---|---|---|
| B1 | 11533 | 1 | 1,017 | 1191D-1194D | OK | 0 |
| B2 | 11074 | 1 | 1,532 | 0993B-0998A | OK | 0 |
| B3 | 11071 | 2 | 2,450 | 0987B-0994A | OK | 0 |
| B4 | 11077 | 2 | 2,674 | 0969D-0976D | OK | 0 |
| B5 | 11060 | 3 | 3,487 | 0405B-0414A | OK | 1 of 1 (asterisk) |
| B6 | 11538 | 5 | 5,622 | 1195A-1208B | OK | 0 |
| B7 | 11540 | 7 | 7,026 | 1159C-1178B | OK | 0 |
| B8 | 11541 | 6 | 7,238 | 1207C-1224D | OK | 0 |
| B9 | 11090 | 7 | 8,072 | 0951-0970D | OK | 0 |

(The `[n:]` counts the validator prints are Migne's inline parenthetical citations, not foot notes.) **Stamping: NOT done, and a re-chunk is NOT owed by any note**, but the letter check is partial and SETTLE items (S2, S4, S5, S6) are open, so a stint's pending patches must be applied and the work re-chunked BEFORE `mark-sentences.mjs`. B5 must be re-chunked if its TEI patch is edited (the asterisk note is re-injected by the chunker).

## 7. Stints
S1 B4+B3 (4 chunks, 5,124 w) · S2 B9 (7, 8,072) · S3 B8 (6, 7,238) in round 1; S4 B6+B1 (6, 6,639) · S5 B7 (7, 7,026) · S6 B5+B2 (4, 5,019) in round 2. Per-stint SETTLE files `SETTLE-S1..S6.tsv`.

## 8. CENSUS.md and ATTRIBUTION.md
`CENSUS.md` (a) negatives per chunk (1,240 in the nine; *non* 724, *nec* 167, *nisi* 102); (b) love words by column (A/D/C: B4 11/33/80, B6 112/33/42, B8 45/65/50, B9 89/137/16; the spread matters for the "love/dilection/charity" ruling); (c) 222 Scripture locators collated with the Clementine Vulgate (108 ok, 51 weak, 53 low, 10 chapter-mismatch leads; weak/low are leads, not errors); (d) 727 shared runs of 6+ words with 70 other Victorine TEI (largest: B5 with 11063, 100 words; `CENSUS-SHARED.tsv`). `ATTRIBUTION.md`: B6 is the question: Dumeige (1955) gave the letter to Ives, contested; the other eight not doubted in the sources found, but no primary study read.

## RULINGS (for the coordinator; each marked, none binds until confirmed)
- **RULING S-1:** the TEI is the 1855 printing for PL196; for PL175/176 its printing is unknown and no on-disk scan matches. A reading found only in a Garnier reprint is never patched; it goes to the stint's crux file as a printing variant.
- **RULING S-2:** title blocks come from the plate as `book-title` heads (RULING 4 of victorine-a), including the two that replace Corpus Corporum heads (B2, B8).
- **RULING S-3:** B5's one note is asterisk-layer (key `*`, `cn`, English `[nt:]` required), not the numbered series; the printed "(50*)" is not an our-series number.
- **RULING S-4:** B6's byline: "attributed to Richard in Migne; edited by Dumeige (1955) as Ives's", not "by Richard".
