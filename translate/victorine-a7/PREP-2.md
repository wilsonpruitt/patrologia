# PREP-2: A7 patches, chunk, inject, stamp (2026-12-15)

Prep part 2 (Opus agent), per `PREP-BRIEF-2.md`. No translation, commit, deploy, API call or sub-agent. Scratch, backups,
generators and checkers: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-prep2/` (`py/spec.py` = the text-patch
list, `py/build.py`, `py/check.py`, `py/mis.py`; `backup/` holds volumes.json, pl-verse.json, coverage.json and every
transcription file before it was touched).

The *Epitaphium* (11328) text and the s262 classification were not touched (brief §1). 11328 was only listed, chunked
and stamped as it stands.

## 1. Text patches: `data/tei-patches/11514.json` (118 text + 36 stanza = 154 patches, all applied by chunk-work)

**118 text patches**, in this order:
- **The banner (P1).** I read p732 at 300 dpi (u0 p734). The plate prints `ADAMI A SANCTO VICTORE` / rule / `SEQUENTIÆ.` /
  `(Clichtoveus, Elucidarium ecclesiasticum, Basileæ 1517. fol.)`, with the title in italic. The patch writes one
  book-title head, `ADAMI A SANCTO VICTORE SEQUENTIAE.`, then the source line as its own book-title head:
  `(Clichtoveus, <hi>Elucidarium ecclesiasticum</hi>, Basileae 1517. fol.)`. The raised *ti* sort is not carried.
- **Heads.** XI drops its final stop, as the plate prints it (T3). XXXI becomes `XXXI. DE SANCTO MICHAELE`, with no final
  stop (T7-6).
- **116 items the reports list as "TEI wrong, plate sound"** (R2 third class). They come from T1 B8–18; T2 A1–4 and
  T2's D list; T3 1–12 and XII 10; T4 1–17; T5's patch list and its punctuation list; T6 1–14; T7 1–14 (the numeral
  in row 11 is handled by the stanza patch); and T8 A1, A3–A11.
  - P2: *Halelu ia* (XII 4) and *halelu ia* (XIII 72).
  - RULING T8-3: XXXVI 64 *ungentum*.
  - T8 C19: XXXVI 66 *Nestra*, which all four copies carry, so it is Migne's type in both printings.
  - Every `why` names the report row, the copies read, and the R2 class.

Exceptions in the text patches:
- **Points separated from a misprint word.** Four lines carry a W2 misprint word and also a plate-clean point. I patched
  only the point and left the word to MISPRINTS.tsv:
  - VIII 27 *Fide duo* (no comma);
  - VIII 37 *liquore.*;
  - XIV 22 *retia.*;
  - and nothing on XVII 35, whose colon agrees already.
- **Two finds carry a bare `<l>` or `</l>` tag, unchanged.** These are IX 12 `Prodeat in publicum</l>` and XXI 37
  `<l>De ventris angustia.`. Both lines recur verbatim as refrains, and no in-line substring is unique. No attribute is
  touched, and the `why` says so.
- **Not patched:**
  - XIV 48 *nimia,*: T4 lists it, but the TEI already has the comma.
  - XX 10 *discordet·* and XXI 45 *æterna·* (T5): a raised point is a point, and the TEI has one.
  - XXV intro *ejus, Adam* (T6: a worn comma).
  - XVII 50, XXVI 55 and similar numeral slips, which are handled by the stanza patch.

**The stanza patches:** `node scripts/a7-stanza-patches.mjs … --base-patches <text patches>` over all eight stanzas
files, appended after the text patches (P1-3).
- **Counts:** 36 prosae, 2,373 lines, **744 stanza `<p>`**, 19 introductions split, 728 indent-1 lines, 30 indent-2
  lines (XII's 16 closes, XXXV's 12, and the *Amen.* lines of VII and X), and 460 numerals.
- **`n=` changed on 7 lines:**
  - I 20: dropped (T1-5);
  - XI 45: 43 → 45;
  - XVI 5: added;
  - XVII 50: 50 → 60 (T4-R4);
  - XXVI 55: 55 → 35 (T7-1);
  - XXX 40: 10 → 40;
  - XXXV 29: 30 added (T8-4).
- **Stray indents carried:** IX 2, XII 2, XVIII 50, XXVI 4 and XXVI 5. They are cruxes, not stanzas (T3-4).
- **Checks, all passed** (`py/check.py`):
  - All 2,373 lines are byte-identical between the text-patched TEI and the fully patched TEI.
  - The word sequence and the `<pb>` sequence are identical.
  - **The `<p>` count equals the plate stanza count in all 36 prosae**, with 0 mismatches (per-prose counts are in
    PROSE-TABLE.tsv `plate_stanza_check`).
- ⚑ **Script fix (`scripts/a7-stanza-patches.mjs`, +4 lines).** XXXV has no indent-1 line at all: each stanza is three
  flush lines and a level-2 close. The rule "a stanza starts at an indent-1 line" therefore made XXXV **one `<p>` of 48
  lines**. A flush line after an indent-2 line now also starts a stanza. This changes only XXXV, now 12 `<p>`; the other
  35 prosa patches are byte-identical to the first run.
- ⚑ **Transcription fix (`T1-stanzas.tsv`, 6 cells).** The first generation **dropped printed numerals** at I 15,
  II 15, II 20, II 25, III 25 and IV 15, because the stanzas file left them blank. T1's report says every TEI `n=` is
  printed except at I 20. I checked all six on u0 at 300 dpi: each numeral is printed. I filled them in, and the TEI's
  `n=` stands on those lines.

## 2. Commentary: `data/plate-notes/11514.tsv`

`a7-merge-transcription.mjs` over T1–T8 gives **268 rows** (267 keyed + XIII:end), 268 unique keys, 36 prosae and
29,381 words. French spacing was normalised in 16 cells, and the separator in 107 anchors.
- **Slips reported, all known:** III:45, XII:35, XV:60-61, and XVII:57 (not rising after 58).
- **Failures:** 0 in the final run. One intermediate run failed because my own remark carried brackets; nothing was
  written by it.

Anchor fixes in the T files, before the final merge (`anchor_words` only; `note_text` keeps every printed lemma):
- **The 11 CHECK rows** were checked by hand against the reports. Every one had been placed on the right line by its
  fallback. Each now carries our Latin's form of the lemma or tail, with a "(prep2: …)" remark in
  `anchor_in_our_latin`:
  - II:34 *seplucro*; IV:21 *imtepuit*; V:25 *noslri*; XII:37 *Jordana*;
  - XXIII:10 *Itidem*; XXIII:42 *prœit*; XXIV:9 *dictilibus*;
  - XXIX:24 *forma*/*figura*; XXXIV:6 *succurat*; XXXV:39-40 *cælos*; XXXVI:8-9 *femina*.
- **Five T7 range notes** sat after the FIRST line of their range, because T7's tails named only line 1:
  XXIX:40-41, XXX:22-23, XXX:37-38, XXXI:45-46 and XXXI:50-51. The other agents' range notes sit after the last line.
  Each tail now gives both lines.

**Placement check:** every one of the 268 markers sits on the line its reader named. The checker in step 6 walks all
2,373 lines in order. There is one deliberate exception: **XXX:3** sits on line 3, the keyed line, while its lemma runs
on into line 4. This follows the XV:16 / XXIX:24 precedent: a single key is placed at its keyed line.

**PAGE-CENSUS.tsv** (in place, each change marked "prep2"):
- p746: the top block is VIII:57's tail;
- p754: XIII:70 added;
- p755: the top tail is 70's;
- p766: XXII:1 and XXII:19;
- p770: key 15, not 13;
- p779: XXX:45;
- p782: XXXIII:13 added;
- p783: the tail is XXXIII:13's, and *suetus* is XXXIII:40's tail.

A new column, `keys_transcribed_prep2`, gives every page's keys from the merged TSV.

**PROSE-TABLE.tsv** (in place):
- **`vers_keys_seen`:** IX:1, XII:35 (slip, lemma on 33), XIII:70 and XIII:end, XXII:1 and XXII:19, XXX:45, and
  XXXIII:13.
- **`plate_stanza_check`:** the plate stanza count for every prosa.
- **New columns:** `keys_transcribed_prep2` and `comm_words_transcribed`.

## 3. `cl` in the three remaining scripts (P1-4)

- **`scripts/index-work.mjs`:**
  - `cl` joins the positional note sequence. `inSeq`/`latNoteSeq` are hoisted and shared, so the `[nt:]` twins no longer
    shift the `[n:]` ordinals.
  - **`[cl: …]` is masked from the citation walk** (`CL_RE`), so Clichtove's parentheses are never harvested.
  - In the headnote harvest, `[cl:]` is masked on the Latin side and its English `[nt:]` twin is masked by position
    (`maskClTwins`).
- **`scripts/align-sentences.mjs`:** `plain()` masks `cl`.
- **`scripts/lemma-inventory.mjs`:** `normalize` and `notePairs` know `cl`. Clichtove's « » quotations are still listed:
  LS9 wants his Scripture checked against the Clementine.

**Regression:** HEAD vs new over **8950, 11613 and 9185** (all three scripts). The outputs are byte-identical; the only
difference is the `generated` timestamp in `*-lemmata.counts.json`. Every output file was restored afterwards, and the
lemmata files that did not exist before were deleted.

**Functional test:** a stub English for 11514 (every `[cl:]` turned into an `[nt:]`), then removed.
- **New script:** 1 scripture (Migne's own TEI note, *Ephes.* V @1460a), 0 fontes, 2 headnotes, 0 unparsed.
- **HEAD script on the same stub:** it harvested Clichtove's references, for example the unparsed `*Apo.* I`,
  `*Mala.* XXXII` and `*I Corint.* III`.

## 4. Verse listing

Both entries from `pl-verse-entries.json` were merged into `data/pl-verse.json`. The diff adds those two entries and
nothing else. The `plate` texts were updated:
- 11514 now names the level-2 lines of XXXV, VII and X.
- 11328 now reads "PL 185 cols 568-569 … bim_early-english-books-1641-1700_1855_185, leaves 281-282 … ONE witness".

## 5. Chunk, inject, stamp

**`data/volumes.json`:** md5 `788a2ae8186d166d71fc58701af403e2` before and after.

**11514** (`chunk-work.mjs 11514 --target 900 --max 1600`):
- 18 chunks at prosa boundaries; validation OK: 253 column marks, 1 note, 12,570 words conserved.
- **268 injected, 0 skipped, 0 CHECK** in the final run.
- The chunking ran four times in all: first; after the T7 range-tail fix; an attempt whose merge had failed, so it ran
  on unchanged notes; and after the CHECK anchor fixes. The first run gave 268/268 placed with 11 CHECK, and those 11
  are now 0.

**11328:** 1 chunk, 77 words. Its "PLATE SPOT CHECK OWED" warning is now answered by coverage `spot` (section 6).

**Stamping** (`mark-sentences.mjs`):
- 11514: 2,423 ⟦p⟧ and 2,651 ⟦s⟧.
- 11328: 10 ⟦p⟧ and 10 ⟦s⟧.
- **0 stamps inside any of the 268 `[cl:]`.**

**English scaffolds:** `src/english/11514/0000–0017.md` and `src/english/11328/0000.md`. Each carries the Latin chunk's
frontmatter verbatim and a blank body; there is no English text.

## 6. Coverage (`data/plate-notes/coverage.json`)

The diff adds two entries and nothing else.
- **11514 = `full`:** 268 recovered and 268 placed, columns 1423A–1534A, with method text. The injector had already
  written a bare 11514 row; I gave it columns and method.
- **11328 = `spot`:** columns 568–569, one witness (W5).

## 7. Chunk → page map for the stints (`CHUNKS.tsv`, rewritten)

⚠ **The chunk numbers are now the real file names, 0000–0017.** Setup's CHUNKS.tsv counted 0001–0018. The old number is
in the last column. Stints are unchanged:
- **S1:** 0000–0003
- **S2:** 0004–0008
- **S3:** 0009–0013
- **S4:** 0014–0017

| stint | chunk | proses | pdf pp | cols | Latin w | intro w | lines | stanzas | `[cl:]` | comm. w | MISPRINTS rows |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S1 | 0000 | I + II | 732–735 | 1423A–1430A | 824 | 366 | 138 | 41 | 24 | 1,953 | 4 |
| S1 | 0001 | III + IV | 736–739 | 1430B–1437A | 821 | 497 | 100 | 30 | 15 | 2,003 | 3 |
| S1 | 0002 | V + VI | 739–741 | 1437B–1442A | 714 | 273 | 126 | 43 | 12 | 1,176 | 2 |
| S1 | 0003 | VII + VIII + IX | 741–747 | 1442B–1453B | 869 | 259 | 176 | 54 | 28 | 4,029 | 8 |
| S2 | 0004 | X + XI | 747–750 | 1454A–1459B | 769 | 300 | 136 | 45 | 12 | 1,313 | 2 |
| S2 | 0005 | XII + XIII | 750–755 | 1460A–1468A | 699 | 221 | 136 | 41 | 25 | 3,342 | 4 |
| S2 | 0006 | XIV + XV | 755–757 | 1469A–1473A | 540 | 140 | 124 | 39 | 9 | 734 | 3 |
| S2 | 0007 | XVI | 757–758 | 1473B–1475B | 502 | 267 | 76 | 22 | 6 | 477 | 2 |
| S2 | 0008 | XVII + XVIII | 758–761 | 1475C–1481B | 742 | 271 | 140 | 41 | 17 | 1,143 | 3 |
| S3 | 0009 | XIX + XX | 761–765 | 1482A–1489A | 672 | 144 | 152 | 44 | 21 | 2,455 | 5 |
| S3 | 0010 | XXI + XXII | 765–767 | 1489B–1494B | 706 | 207 | 146 | 49 | 13 | 1,365 | 6 |
| S3 | 0011 | XXIII + XXIV | 768–771 | 1495A–1501B | 748 | 186 | 174 | 51 | 17 | 1,648 | 1 |
| S3 | 0012 | XXV + XXVI | 771–774 | 1502A–1507A | 670 | 215 | 141 | 49 | 11 | 1,365 | 3 |
| S3 | 0013 | XXVII + XXVIII | 774–776 | 1507B–1512A | 687 | 284 | 114 | 41 | 9 | 1,458 | 3 |
| S4 | 0014 | XXIX + XXX | 777–779 | 1512B–1517C | 668 | 295 | 120 | 34 | 14 | 1,350 | 1 |
| S4 | 0015 | XXXI + XXXII | 779–782 | 1518A–1523B | 642 | 200 | 148 | 43 | 12 | 1,189 | 2 |
| S4 | 0016 | XXXIII + XXXIV | 782–785 | 1523C–1529A | 654 | 280 | 106 | 40 | 15 | 1,598 | 3 |
| S4 | 0017 | XXXV + XXXVI | 785–787 | 1529B–1534A | 678 | 258 | 120 | 37 | 8 | 783 | 5 |

Notes on the table:
- **pdf pp** uses the cur/ours map (odd col + 41)/2; u0 is +2. The range covers the verse pages and the pages carrying a
  key. A tail can run one page further, and every such tail is named in the T-reports.
- **Latin w** counts the chunk manifest's words, which include the heads, so the column sums to 12,605 against the
  12,570 conserved.

## 8. `MISPRINTS.tsv` (60 rows; columns as the brief, plus `chunk`)

Every plate misprint the reports list (the W2 lists), with the TEI reading, the copies read, the pdf page (cur/ours map)
and the ruling that governs it.
- **Moved here from "patch":** PENDING's *tuo*, *multo*, *Ab*, *rerum*, *Quam* and *Figit*, and T1-3 *quodam*.
- **Class still OPEN, to be decided by s262 at the stint's read (R2):** most rows.
- **Class SETTLED** (T8 read s262, or T5 read it):
  - crux only: XIX 36 *Germinaus*, XIX 62 *Nec si*, XXXIV 6 *succurat*, XXXIV 44 (point), and XXXV intro (eye-skip,
    *factum*, *edisserunt*);
  - patched: XXXVI 64 *ungentum* (no marker) and XXXVI 66 *Nestra* (marker by R5).
- **Stint decides:** XXXIII intro *terminatique* (T8-3).
- **Five commentary rows that carry rulings:** XI:16 *pœnitentia*, XI:29 *e-*, VIII:53 *sanctific…t* (OPEN),
  XXVI:25 *victute*/*iberatus*, and XXVIII:11 *facta*.

Rows per chunk:

| chunk | rows | chunk | rows |
|---|---|---|---|
| 0000 | 4 | 0009 | 5 |
| 0001 | 3 | 0010 | 6 |
| 0002 | 2 | 0011 | 1 |
| 0003 | 8 | 0012 | 3 |
| 0004 | 2 | 0013 | 3 |
| 0005 | 4 | 0014 | 1 |
| 0006 | 3 | 0015 | 2 |
| 0007 | 2 | 0016 | 3 |
| 0008 | 3 | 0017 | 5 |

## 9. For the coordinator

1. **Ratify the two machinery changes:** the XXXV stanza rule in `a7-stanza-patches.mjs`, and `cl` in `index-work` with
   its headnote masking.
2. **T1-stanzas.tsv** omitted six printed numerals. The plate shows them, and they are filled in. The other files'
   numerals were not independently re-read: the generator changed `n=` only on the 7 ruled lines.
3. **11328 is chunked as the TEI stands.** PENDING §D's head and byline (*S. BERNARDI EPITAPHIUM, Auctore Adamo de
   Sancto-Victore.*) were **not** patched, because the brief left 11328 out of my hands. The TEI also gives the whole
   epitaph col. 0569, while the plate sets lines 1–6 at the foot of col. 568. If the coordinator wants either fixed,
   that needs a `data/tei-patches/11328.json` and a re-chunk.
4. **Known quirk** (P1-5): chunk 0000's `incipit` begins with the banner text.
5. **The pdf pages in MISPRINTS.tsv** follow the cur/ours map. The stints render u0 at page + 2, and s262 per page
   (T4: p830 = 1473/74; T5: cur + 73 near 1481; T8: cur + 75 from 1517).

## Files touched

**New:**
- `data/tei-patches/11514.json`
- `data/plate-notes/11514.tsv`
- `src/latin/11514/`, `src/latin/11328/`
- `src/english/11514/`, `src/english/11328/` (scaffolds)
- `translate/victorine-a7/MISPRINTS.tsv`
- this file

**Changed:**
- `data/pl-verse.json` (+2 entries)
- `data/plate-notes/coverage.json` (+2 entries)
- `scripts/a7-stanza-patches.mjs`, `scripts/index-work.mjs`, `scripts/align-sentences.mjs`, `scripts/lemma-inventory.mjs`
- `translate/victorine-a7/CHUNKS.tsv`, `PAGE-CENSUS.tsv`, `PROSE-TABLE.tsv`
- `transcription/T1-stanzas.tsv` (6 numerals)
- `transcription/T1, T2, T3, T6, T7, T8.tsv` (`anchor_words` + remark on 16 rows)

**Not touched:** `data/volumes.json` (md5 unchanged), any TEI source, `plate-reads.json`, `works.json`, git.
