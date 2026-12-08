# SETUP — Eriugena E6, *Versio Ambiguorum S. Maximi* (idno 9183), PL 122.1193–1222B

Done 2026-12-08 (Sonnet setup). No translation, no commit, no deploy. `data/volumes.json` was not touched (byte-identical before/after the chunk run).
Companion: `CROSSWALK.tsv` (same folder), `CONTEXT.md`, `RUN.md`.

---

## 1. Chunking

`node scripts/chunk-work.mjs 9183` (default target 1200 / max 1600, which is what the live PL 122 works used; the run brief names no other size).
Validation OK: **111 column marks, 0 inline notes, 10,284 words conserved** (the queue says 10,280, the run brief 10,336: both are catalogue figures; 10,284 is what the TEI body holds).

| chunk | words | PL cols | opens with |
|---|---|---|---|
| 0000 | 1041 | 1193–1197C | Praefatio to Charles; title; Maximus's letter to John (from 1195D) |
| 0001 | 967 | 1197D–1200B | Cap. I (Amb 6); Cap. II begins at 1199B |
| 0002 | 1373 | 1200C–1203C | Cap. II (cont.) |
| 0003 | 1598 | 1203D–1207B | Cap. II (cont.) |
| 0004 | 1169 | 1207C–1210B | Cap. II (cont.) |
| 0005 | 906 | 1210C–1212B | Cap. II (cont.) |
| 0006 | 1098 | 1212C–1214D | Cap. II (cont.) |
| 0007 | 607 | 1215A–1216C | Cap. III (Amb 8); Cap. IV (Amb 9) |
| 0008 | 1017 | 1216D–1219B | Cap. V (Amb 10 opening); Caps. VI, VII |
| 0009 | 793 | 1219C–1222B | Cap. VIII |

**Column continuity:** every column 1193…1222 is present, no gap (1193 bare + 1193C; 1194C; 1195–1220 all four bands; 1221 A,B; 1222 A,B). **One non-monotone anchor:** `[1196C]` is followed by `[1195D]` then `[1196D]` (chunk 0000). It is real, not a chunker fault: the page-1195/1196 D band is the gutter letter beside the work's second title and Maximus's letter, which the TEI attaches after the two upper columns have run through C. The chunker validates it (source pb sequence = chunk sequence). Anything that sorts anchors numerically will misplace 1195D; the stints should expect it.
Chunk 0000 carries two `##` heads (PRAEFATIO; JOANNIS SCOTI VERSIO AMBIGUORUM S. MAXIMI) and Greek words in the Latin (13 Greek tokens, from `<foreign>`; the chunker logs "unrecognized tags stripped (text kept)": fine, text kept).
Capitula as heads: I–V by lemma; VI, VII, VIII are bare sub-heading heads (Amb 10's first three sub-headings, see CROSSWALK).
The chunk heads of 0001–0006 repeat Cap. II's full lemma with "(cont.)": the stints should not read that as nine capitula.

### The two seams (work extent = exactly 9183's)

Both read on the archive plate AND the Google plate.

**1193–1194 (E8 9184 ends, E6 begins), leaf n635 = cols 1193/1194.** The page is shared: the upper two thirds (left col 1193 and right col 1194) are Dionysius, *Epistola X* and the epigram verses *Nobilibus quondam fueras constructa patronis … Roma misella fores* (E8's last text, 9184 ends 1194C); then Floss's full-width VARIAE LECTIONES + NOTAE for that text; then a rule; then the black-letter title block **JOANNIS SCOTI / VERSIO / AMBIGUORUM S. MAXIMI**, the line *A Mabillonio acceptam edidit Thomas Gale in Appendice ad Joannis Scoti opus de divisione Naturae p. 1-45*, **PRAEFATIO.**, and the preface in two columns to the foot, with its own NOTAE below. 9183's text starts at *Domino gloriosissimo*, below the rule. 9184's last words (*fores*) are not in 9183: the extent is clean at the text level.
Things the seam breaks:
- ⚠ **Anchor labels collide.** 9183 uses `[1193C]` and `[1194C]` (inside the preface), and 9184's TEI ends with `1193A, 1193B, 1193C, 1194A, 1194B, 1194C`. Two works claim the same band addresses (`pl/122/1193c`, `…/1194c`). The band letters here are positional gutter letters, so neither is wrong; the builder/index needs a rule. Raise with Wilson before the E6 ship (it will also bite E8).
- ⬜ **The title block is not in our TEI**: the *Gale/Mabillon* line, the first title. Per E13 it belongs as `<head type="book-title">` banner lines (TEI patch; 9176/9181 did this). It says something that matters: **Floss's copy-text for E6 is Gale's printing of Mabillon's copy, not a codex.** That is why there are no *Variae lectiones* (below).
- The n635 foot carries **E8's** apparatus (five VL keys, NOTAE a, b: *B spatio trium lineārum relicto haec habet …*, *Codice E hoc carmen integrum desideratur*) beside **E6's own** NOTAE a (*Is est hujus libri titulus. Nam « Scholia » aliud opus est hujus Maximi. Horum Ambiguorum ipse meminit Maximus operum editorum T. II, p. 15, meminit Photius, meminit Baronius, et in codicibus Vaticanis servari testatur*), key after *Ambiguorum* in *Gregorii Theologi Ambiguorum ᵃ, hoc est*. **Letters restart under the second NOTAE header, so a and b appear twice on this page: the E6 stint takes only the one under PRAEFATIO.** Hand the E8 five VL and two NOTAE to E8's stint.

**1221–1222 (E6 ends, E4 9185 begins), leaf n649 = cols 1221/1222.** E6's last text fills the **top** of the page: left col 1221 (A, B) and right col 1222 (A, B), ending *… et sensum agitantem vitae viam siccis pertransierunt vestigiis.* (1222B). One NOTAE under it: **a** *Mallem docent. Graece διδάξαντες.*, key after *rationes docentes ᵃ* in the right column. Then a rule, then the black-letter **JOANNIS SCOTI / VERSUS / SECTIO I** block (E4), whose band marks start at 1221C/1221D, 1222C/1222D. No label collision on this seam (E6 ends B, E4 begins C). Below the rule the page is E4's, with its own VL (¹ *Glossa pugnas*, ² *Corr. Mai.* …, five or six keys) and NOTAE a, b: hand to E4's stint.

---

## 2. Plate

### Page map (calibrated against printed corners, 2026-12-08)

- **Archive copy** `patrologiaecurs113unkngoog` (same photographs as Google `q2mQHvy4_usC`; never a second witness to it):
  **leaf n = (odd column + 77) / 2** for this range. ⛔ **Not the +73 map of the 9176 range** (the front matter of the volume drifts two leaves between col 125 and col 1190). Corners read: n635 = 1193/1194 (head VERSIO AMBIGUORUM S. MAXIMI); n643 = 1209/1210; n644 = 1211/1212; n645 = 1213; n646 = 1215; n647 = 1217/1218 (corners legible, head VERSIO AMBIGUORUM); n648 = 1219; n649 = 1221/1222 (head VERSUS); n633 = 1189 (head VERSIO OPERUM S. DIONYSII.— EPISTOLAE), the calibration point before the range; the odd middle leaves n636–n642 read in a contact sheet (corners legible at 1195, 1199, 1203, 1207; others consistent by step 2). Range = **15 leaves, n635–n649**. A step of +73 puts you two leaves early: n633 is col 1189, not 1193.
- **Google second witness** `YkVOAAAAYAAJ` (Princeton): **`pg=PA<odd column>`** held in this range, no arithmetic: PA1193 = corners 1193/1194 (head VERSIO AMBIGUORUM S. MAXIMI), PA1221 = 1221/1222 (head VERSUS). Fetched by the signed-src recipe in `PL122-WITNESSES.md` (575 px wide, word level only; no `[sic:]` on one letter). Both seam pages read on both copies; the layouts agree line for line (title block, VL/NOTAE blocks, the E8 and E4 apparatus).

### Spot check, and the verdict on Floss's layers

I viewed the **foot of every leaf n635–n649 on the archive copy** (not a sample) and the two seam leaves in full on both copies.

- **VARIAE LECTIONES for 1193–1222: none.** No leaf prints a *VARIAE LECTIONES* rule over an E6 text. The only VL on the 15 leaves belong to the neighbours (n635: E8; n649: E4). This is not an omission by the recovery: Floss's own title block says the text is **Gale's, from Mabillon's copy** (no codex, no sigla). **0 rows for `vl` / `vl-prose`.** The ruling's "all entries for these columns" is satisfied by a complete zero, recorded as such.
- **Floss's NOTAE: present and heavy.** Lettered keys, restarting every page, set under both columns (or full width), prose notes that **collate Eriugena's Latin with the Greek**: *In Graeco μετὰ τοῦ εἰκότος, i.e. cum verisimilitudine. Legerat J. Scotus ἐπόντος.* (n638 a), *Legisse Scotus videtur δολιάσῃ; sed in Graeco … extat δελιάσῃ* (n640), *Omnino hic nihil vidit J. Scotus. Et paene omnia in hoc capite pervertit* (n638 b), *Qui sacram — introduxerunt desideratur in textu graeco* (n638 c), *Scl Joannes Scotus Graeca affectat* (n636 a). Greek is set in the notes, so letter-certainty matters; the stints must read them at the archive plate and check Greek on the Google copy.

  **Inventory (45 notes on 13 of 15 leaves; checked zeros n644, n645):**

| leaf | PL cols | NOTAE keys | | leaf | PL cols | NOTAE keys |
|---|---|---|---|---|---|---|
| n635 | 1193/94 | a (E6's; under PRAEFATIO) | | n643 | 1209/10 | a, b |
| n636 | 1195/96 | a–e | | **n644** | 1211/12 | **none** |
| n637 | 1197/98 | a–e | | **n645** | 1213/14 | **none** |
| n638 | 1199/1200 | a–c | | n646 | 1215/16 | a–d |
| n639 | 1201/02 | a–g | | n647 | 1217/18 | a–c |
| n640 | 1203/04 | a–d | | n648 | 1219/20 | a–f |
| n641 | 1205/06 | a | | n649 | 1221/22 | a (E6's; top of page) |
| n642 | 1207/08 | a–c | | | | |

  Keys are raised letters in the running text. I **did not place any of them** (the "never place a key by inference" rule; placement is the page-by-page collation's job). Not transcribed either: Greek letters were legible but unverified on the second witness.
- **Disposition (E10, per the spot-check rule):** NOTAE = `[fn: a | …]` in the Latin + translated `[nt: …]` in the English, label "Floss, notae". `data/plate-notes/coverage.json` now has a **9183 entry, `partial`** (layer found and sized, 0 recovered/placed; `why_partial` says so), which clears chunk-work's "PLATE SPOT CHECK OWED" line. **`data/plate-notes/9183.tsv` does not exist yet**: the translating stints create it. Expect **45 fn rows, 0 vl rows**; the n635 and n649 rows are the ones the neighbours' rows can be confused with (letters restart on those pages).
- **Aid, not evidence:** PG 91's Latin carries **Gale's 54 lettered notes** on exactly this text (list in §4). Floss's NOTAE are visibly Gale's notes reworded into Floss's idiom (*In Graeco …* for Gale's *Verte … / Lege …*; e.g. Gale (n) *Permotata, forte προκινηθέντα. Hic nihil vidit Erigena. Et pene omnia in hoc capite pervertit* = Floss n638 b). Gale's `anchorWord` / `anchorLine` fields in `translate/maximus-ambigua/notes/result-2..5.jsonl` give a Latin phrase per note, and the PG pages without Gale notes (pp. 601–605) line up with PL leaves n644–n645 (no Floss notes). That is a cross-check for key placement, never a substitute for reading the key at the plate.

### Other things seen at the plate (for the stints and the cruces)

1. **TEI vs plate, preface line 3:** our TEI has *quod sanctissimo atque beatissimo archiepiscopi Cyzici Joanne postulante* (1194C); on **both** the archive copy and Google the plate reads **archiepiscopo** (dative, agreeing with *sanctissimo … beatissimo*). Candidate E11 patch toward the plate (it is the construing reading; a vowel-level call, so the stint confirms at 400 dpi first). PG 91's reprint has *archiepiscopo Kyzico (a) Joanne*, agreeing with the plate.
2. **Floss's bracketed insertions in the running text** survive in the TEI: `[scripturam]` (Cap. II, ca. 1207–08, n642, *et per [scripturam] Patres*), `[ *omne quod fecit* ]`, `[ *videlicet animam* ]` (1215A–B, n646: italic brackets in the TEI; the plate not yet read there). Pattern 19 class: Migne's/Floss's apparatus, not ours to mark. Gale's PG note (h) at p. 599 says *Vocula et desideratur in ed. Gale*.
3. **PG 91 collated PL 122.** PG 91 p. 585's star note reads: *Exstat haec epistola inter Opera Joannis Scoti (nostrae Patrologiae Latinae tom. CXXII, ex recensione Joannis Henr. Floss, Bonnensis). Porro ex utriusque editionis collatione multa restituimus quae correctoris Halensis caecutiem oculum fugerant.* So the PG Latin of the preface is **not** an independent printing of Gale: it is a collation of Gale and Floss. For the preface the "two printings" are a conflation (CONTEXT §1's remark about «archiepiscopi … Cyzici» vs «archiepiscopo Kyzico» is a differing printing, not a second witness to the same text). Cols 1062–1115 of the body are Gale's Latin with PG's apparatus; that needs checking before the stints treat PG 91 as a witness to Floss's readings.
4. The TEI has the plate's **two title blocks** in different forms: the first (with the Gale line) is missing; the second (above Maximus's letter, n636, after the preface) is the `##` head in chunk 0000.

Coverage entry, plate-reads: **not recorded in `data/plate-reads.json`** (those are the stints' collation reads; mine are layout/foot reads). The ratchet is unaffected (no markers exist yet).

---

## 3. Crosswalk

`CROSSWALK.tsv`, 11 data rows (preface, letter, Caps. I–VIII, and the first omitted passage). Derived from the chunks' own anchors and heads, `SUBHEADS.tsv`, `GREEK-BREAKS.tsv`, the English chunks' `⟦p⟧⟦s⟧` markers, and the PG plates' corners (pp. 585, 588, 598, 607, 610, 612, 613 read).

| PL 122 | our Amb | PG pdf pages (Greek start) |
|---|---|---|
| Praefatio | — (Eriugena's, not the work) | 585, full width |
| letter to John | Letter to John | 585:2 – 587 |
| Cap. I | **Amb 6** (Gregory Or. 14) | 587:19 – 588:48 |
| Cap. II | **Amb 7** | 588:48 – 605:45 (18 pages) |
| Cap. III | **Amb 8** | 605:45 – 607:28 |
| Cap. IV | **Amb 9** (Or. 21, on Athanasius) | 607:28 – 607:38 |
| Cap. V | **Amb 10**, opening | 607:38 – 610:7 |
| Cap. VI | Amb 10, sub 1 *How the flesh is a cloud and a veil* | 610:7 – 610:25 |
| Cap. VII | Amb 10, sub 2 *How pleasure comes about* | 610:25 – 610:42 |
| Cap. VIII | Amb 10, sub 3 *How, and how many, are the motions of the soul* | 610:42 – end of 612 |
| (omitted) | Amb 10, sub 4 *Contemplation of the crossing through the sea* | 613:1 (print edition only) |

English chunks: `src/english/maximus-confessor-ambigua/0005` (letter, Amb 6) – `0006` (Amb 7) – `0010` (end Amb 7, Amb 8, 9, 10 opening) – `0011` (Amb 10 sub-headings). `translate/maximus-ambigua/am-0NN` and `src/…/00NN` are the same chunks (am-006 = 0006 = Greek cols 1068–1076). **Amb headings in the English are sentence labels at the end of the preceding paragraph** (`⟦p3⟧⟦s11⟧ AMBIGUUM 6`), so cite by `⟦p⟧⟦s⟧`, as the TSV does.

⚠ **A correction to CONTEXT.md §1/§5: "breaks off at PG col 1117".** The PL fragment's last Latin sits on **pdf p. 612, printed Latin column 1115** (facing Greek column 1116), and ends exactly *… vitae viam siccis pertransierunt vestigiis.* The next page, pdf p. 613 (printed 1117/1118), opens with the next sub-heading (Greek 1117, Latin 1118). "1117" is the Greek column where the omitted part begins. PG's Greek and Latin carry **different** column numbers on the same page: Latin 1062 faces Greek 1061, Latin 1063 faces Greek 1064, Greek and Latin of one passage are never numbered the same. A citation "PG 91.1117" therefore means a Greek column; the corresponding Latin is 1118 on that page. This matters for every citation the print edition will make.

---

## 4. PG 91's second printing of the Latin, cols 1062–1115

**Where:** `raw/kraken/maximus-ambigua/pages/p-NNNN.png` (600 dpi), **pdf pp. 585–612** (p. 613 top is the first page after the fragment). **Latin = RIGHT column on ODD pdf pages, LEFT on EVEN** (verified on p. 585, 612, 613). Formula for pp. 574–613 (d = 6): left corner = 2p − 109; Greek column = left corner on odd p, left + 1 on even p; Latin column = left + 1 on odd p, left on even p. **Corners read on pp. 585 (1061/1062), 588 (1067/1068), 598 (1087/1088), 607 (1105/1106), 610 (1111/1112), 612 (1115/1116), 613 (1117/1118).** pp. 614–615 are an alternate plate of 612–613. Other copies: BIM `raw/pg-alt/091--bim-1860.pdf` page = (left corner + 1)/2, so **p. 531 – 558** for pp. 585–612; HARV `raw/pg-alt/091--harvard-hopf.pdf` page = (left corner + 27)/2, so **p. 544 – 571** (confirm the corners).

| pdf p | left / right corner | Latin col (side) | | pdf p | left / right | Latin col (side) |
|---|---|---|---|---|---|---|
| 585 | 1061/1062 | 1062 (R) + full-width preface | | 599 | 1089/1090 | 1090 (R) |
| 586 | 1063/1064 | 1063 (L) | | 600 | 1091/1092 | 1091 (L) |
| 587 | 1065/1066 | 1066 (R) | | 601 | 1093/1094 | 1094 (R) |
| 588 | 1067/1068 | 1067 (L) | | 602 | 1095/1096 | 1095 (L) |
| 589 | 1069/1070 | 1070 (R) | | 603 | 1097/1098 | 1098 (R) |
| 590 | 1071/1072 | 1071 (L) | | 604 | 1099/1100 | 1099 (L) |
| 591 | 1073/1074 | 1074 (R) | | 605 | 1101/1102 | 1102 (R) |
| 592 | 1075/1076 | 1075 (L) | | 606 | 1103/1104 | 1103 (L) |
| 593 | 1077/1078 | 1078 (R) | | 607 | 1105/1106 | 1106 (R) |
| 594 | 1079/1080 | 1079 (L) | | 608 | 1107/1108 | 1107 (L) |
| 595 | 1081/1082 | 1082 (R) | | 609 | 1109/1110 | 1110 (R) |
| 596 | 1083/1084 | 1083 (L) | | 610 | 1111/1112 | 1111 (L) |
| 597 | 1085/1086 | 1086 (R) | | 611 | 1113/1114 | 1114 (R) |
| 598 | 1087/1088 | 1087 (L) | | 612 | 1115/1116 | 1115 (L), last PL word |

(The corner pair is the printed pair; on even pages the Greek is the right-hand number. The left column of an ODD page is Greek. I verified the formula by corners at the seven pages above and by the chunk anchors: Greek 1065 = p. 587, 1068 = p. 588, 1101 = p. 605, 1112 = p. 610, 1117 = p. 613.) ⚠ Because the Greek/Latin numbers interleave, a single `[NNNN]` anchor in our English or Greek chunks (which follow the Greek) names a column whose Latin is the **neighbour** printed number.

**Notes on the Latin in this range (from `notes/result-*.jsonl`):** 54 `lettered` (all Gale's, mostly signed *(Gale.)*; restarting a…v, a…c, x…z a few times), plus 26 `numbered` rows that are Scripture locators set on the Latin (pp. 591–606) and 2 `asterisk` rows on p. 585 (the Floss/PL star note above and *Joanne Scoto interprete*).

| pdf p | lettered keys (anchor word) |
|---|---|
| 585 | a (Kyzico), b (hoc), c (Eusebestate) |
| 586 | d (quis), e (apud), f (dubiorum), g (suis), h (curiosis) |
| 587 | i (sapientissimus), j (gravatus) |
| 588 | k (proprietatem) |
| 589 | l (mundi,), m (posthac,), n (permotata) |
| 590 | o (festinantem,), p (et) |
| 591 | q (fecit), r (est) |
| 592 | s (et), t (tio,), u (Deo), v (quod) |
| 593 | a (ad), b (per), x (contra), y (fluere), z (sunt) |
| 594 | c (pulchre) |
| 597 | d (Deum), e (et) |
| 598 | f (veluti), g (totum) |
| 599 | h (Scripturam), i (potuit) |
| 600 | j (et) |
| 606 | k (quod), l (distributam), m (copia) |
| 607 | n (exaltentur), o (posse), p (habere) |
| 608 | q (eam), r (manifestans), s (inconsequentiam), t (ostendens) |
| 609 | u (disputationum), v (nullam) |
| 610 | a (charitate), x (principali), y (maniens), z (intellexerunt) |
| 611 | b (inditi) |
| 612 | c (habitos), d (docentes) |

No lettered notes on pp. 595–596, 601–605 (and none beyond p. 612 until the Scripture locators). Full text with page, line, `anchorLine`: `translate/maximus-ambigua/notes/result-2.jsonl` … `result-5.jsonl`, series `lettered`. **Not collated**: this is the map only.

---

## 5. Pilot slice proposal (≈ 705 Latin words; all inside 1193–1222, so all in the web edition and all with a PG 91 Gale note or Floss note to test against)

All four kinds are in range; I took the sites CONTEXT §2a/2b list where they fall inside cols 1062–1117 (the plate-side numbers are PG's Greek columns).

| # | passage | chunk, PL cols | ≈ words | why |
|---|---|---|---|---|
| **S1** | **Preface, the translator's apology and his account of the Dionysian terms.** From *Domino gloriosissimo piissimoque…* to *…ad finem usque perduxi.* (99 w) and *Et quomodo praedicta quidem divina in omnia processio ἀναλυτικὴ …* to *… neque* (92 w) | 0000, 1193C–1195A and 1196A | 191 | The only place Eriugena speaks in his own voice, so the register decision for the whole series (humility, regal address, *orthodoxissime Regum*, *servulo vestro*) is made here. The Greek-in-Latin (ἀναλυτικὴ, θέωσις, καταφατικὴν, ἀποφατικὴν) forces the E3 rule (Greek verbatim, his Latin gloss beside it). Floss's NOTAE a here is the title note. Carries the TEI-vs-plate *archiepiscopi/-o* call (§2 item 1). |
| **S2** | **Literalism: Latin that will not construe, and his misreading of the Greek (Cap. I = Amb 6).** (a) *Non id ipsum deripi, quod est detineri … ostendatur* (≈ 100 w, 1197D–1198A); (b) *quippe meipsum applicans Deo … irrationabiles virtutes animae cogitando decenter, et menti per rationem adducendo* (≈ 45 w, 1198B–C); (c) *Si ergo, ut dictum est, talis quis sum … dereptus sum gravatus pueris, id est curis … dehonestans* (≈ 65 w, 1198D–1199A) | 0001, 1197D–1199A | 210 | (a) *superfluus verbis, et intellectum sermones supereminentem non habens manifestaretur* is word-for-word Greek, not Latin syntax: the type of E8/E6's "window on the Greek vs Latin as Latin" decision (CONTEXT §2d). (b) *cogitando decenter* = the λογίζομαι for λογίζω slip (CONTEXT §2b, am-006 n2, Greek col 1068). (c) *gravatus pueris … id est curis*: Gale (PG note j, p. 587) *Pueris, inscitissime. Verte compedibus, vinculis* («boys»: wrong; read «fetters»); Floss's NOTAE n637 d opens *Inscitissime vert.*, so he takes it over. His *id est curis* is his own patch on the mistranslation: an English must decide whether to render *pueris* (what he wrote) or the Greek's word. |
| **S3** | **Implied different Greek / an added clause (Cap. II = Amb 7, at the pages where the plate notes begin to pile up).** (a) *Si autem hoc aliquando fuisse ex praecepto jubent … juste sustinebunt.* (41 w, 0001, ≈1199D–1200A); (b) *Talem autem motum virtutem vocant naturalem … est per seipsum perfectio.* (41 w, 0002, 1200C) | 0001 / 0002, 1199D–1200C | 82 | (b) is **am-006 n18**, CONTEXT §2a: his Latin adds *qui sacram divinorum nobis mysteriorum scientiam sacre introduxerunt*, absent from the Greek of both Gale and cod. Gud.; Floss n638 c (*desideratur in textu graeco*) and Gale (PG p. 590 note o) both flag it. (a) is the sentence Gale (n, p. 589) and Floss (n638 b) cite for *Hic nihil vidit Erigena. Et paene omnia in hoc capite pervertit*: *permotata* for *προκινηθέντα*/*περικινηθέντα*. Two editors on the same two sentences is what the convention needs to be tested against: does the English render his Latin, his Greek, or the Greek we print? |
| **S4** | **Plain argument (Caps. VI + VII, Amb 10's first two sub-headings).** *Cur autem nimbum esse et velamen carnem dicit Magister …* (120 w) and *Omnis enim delectatio eorum, quae interdicuntur …* (107 w) | 0008, 1218D–1219B | 227 | Eriugena at his smoothest: a clean syllogism with *nimbus / velamen / passio / sensus / delectatio*. The fixed vocabulary comes out here (*species sensus*, *concupiscentia*, *delectatio* for the Greek's ἡδονή), the Maximus glossary can be checked against it, and the capitulum heads (*Quomodo est nimbus et velamen caro*, *Quomodo voluptas fit*) test E4/E5 heads. No Floss notes on these two capitula's text but PG notes (p. 610 x–z) sit on the next paragraph: a clean baseline, so a bad render is the translator's, not the apparatus's. |

**Optional fifth (≈ 50 w):** Cap. IV in full, *Videtur mihi per haec absolvisse … virtutem habet supereminentis negationis* (0007, 1216B–C): negation fidelity (7a) on *supereminentis negationis*, the only capitulum short enough to read whole.

Total S1–S4 ≈ 710 Latin words. The order I would give the pilot: S2 first (it decides the convention), then S3, S1, S4.

---

## 6. What the stints and the orchestrator inherit

- **Leaves:** n635–n649, map `(odd col + 77)/2`; read corners first anyway. Second witness: Google Princeton `YkVOAAAAYAAJ`, `pg=PA<odd col>` (word level). Never `q2mQHvy4_usC`.
- **Per leaf:** collate text and read the NOTAE in the same visit; **45 notes** to find, key positions read at the plate. Checked zeros n644, n645 (they still need a corner check and the collation, but the foot is empty).
- **No VL** to recover for E6. Say so in the work page ("Floss's text is Gale's, not a codex"). The page note per the VL ruling ("Floss's 1853 edition; the apparatus is his, not Migne's") applies to the NOTAE.
- **Banner owed:** the Gale/Mabillon title line (TEI patch, `<head type="book-title">`).
- **Owed decision:** the 1193C / 1194C label collision with 9184.
- **Owed decision (Wilson):** the PG 91 citation form, given §3's Greek/Latin numbering (a citation of the print edition against "col 1117" will point at the Greek).
- Not touched: `data/volumes.json`, `data/plate-reads.json`, any `src/english` file. Written: `src/latin/9183/*` (chunks 0000–0009 + manifest), `data/plate-notes/coverage.json` (9183 entry), this file, `CROSSWALK.tsv`, a «## 1. Setup DONE» block in `RUN.md`.
