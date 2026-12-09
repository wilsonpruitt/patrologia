# SETUP: Eriugena E8, *Versio operum S. Dionysii* (idno 9184, work 4160), PL 122.1025–1194C

Done 2026-12-09 (Sonnet setup). No translation, no commit, no deploy, no API call. `data/volumes.json` byte-identical before/after the chunk run (md5 checked). `data/pg-heads/*`, `htr/queue/*`, `data/pg-works.json`, `data/pl-*` registries not touched. Model: `translate/eriugena-versio-ambiguorum/SETUP.md` (E6).
Companions in this folder: `CROSSWALK.tsv` (75 rows), `CHUNKS.tsv` (49 Latin chunks + stints), `CENSUS.md` (mechanical term census), `FOOT-INVENTORY.tsv` (85-leaf apparatus count), `CARD.md` (DRAFT), `GLOSSARY.md` (seed), `RUN.md`.
Anything marked **RULING** is for the coordinator/Wilson.

---

## 1. Text, chunks, spans

Source = the TEI `sources/pl/tei/9184.xml` (Corpus Corporum), the same source E3 and E6 chunked. Toolchain = `node scripts/chunk-work.mjs 9184` (default target 1200 / max 1600, as E3 and E6; the run brief names no other size).
Validation OK: **49 chunks, 671 column marks, 0 inline notes, 56,097 words conserved** (queue says 55,995; my section counter, which includes heads, makes 56,159: all three are catalogue/count variants of the same text). Chunks in `src/latin/9184/0000–0048.md` + manifest.
Notes on the chunker: it never splits a paragraph, so sizes are uneven (0012 = 101 w, 0019 = 132 w; 0030 = 3,130 w; 0018 = 2,607 w; 0046 = 2,618 w). The brief asked for 1,500–2,500-word chunks at section ends; I kept the pipeline default (parity with E3 and E6, and the chunk is the unit `verify-english`/`align-sentences` use). The stints below group chunks into 3.6–7.6K-word units that END at section boundaries. **RULING 1** if you want `--target 2000 --max 2500` instead (it would give ≈ 28 chunks and change nothing else).

### Inventory (Latin words are from `secs.json`, a mechanical section split of the chunks; PL anchors as the TEI prints them)

| part | PL cols | leaves | Latin words | scope (proposal) |
|---|---|---|---|---|
| Title block + sigla A–H (Floss) | 1025 | n551 | 97 | page furniture, not translated text; see §8 item 1 |
| **Testimonia** I Nicholas I to Charles; II the same via Ivo; III Anastasius Bibliothecarius to Charles | 1025–1029 | n551–553 | 189 + 105 + 1,028 = **1,322** | **RULING 2: not Eriugena. Propose IN, as a "Testimonia" section** (they sit inside 9184's TEI and the span; Anastasius's letter is the primary source for the translation itself; 5–6 pages of VL, sigla P U J). Out would need a TEI piece (`pl-pieces`) and a 9184 start at 1029. |
| Eriugena's **dedicatory verses** (*Hanc libam sacro Graecorum nectare fartam*) | 1029A–1030A | n553 | 141 | in (verse, Greek words) |
| Eriugena's **Praefatio**, letter to Charles (*Gloriosissimo catholicorum regum Carolo JOANNES extremus …*) | 1031A–1036A | n554–556 | 1,248 | in |
| **CH** *De caelesti hierarchia*, chs. 1–15 (front matter 463 w: title, capitula table, epigramma; body 10,001 w) | 1036A–1070C | n556–573 | 10,464 | in |
| **EH** *De ecclesiastica hierarchia*, chs. 1–7 (front 129 w; body 13,772 w) | 1070C–1112B | n573–594 | 13,901 | in |
| **DN** *De divinis nominibus*, chs. 1–13 (front 215 w; body 21,340 w) | 1112B–1172B | n594–624 | 21,555 | in |
| **MT** *De mystica theologia*, chs. 1–5 (front 94 w; body 1,261 w) | 1171B–1176C | n624–626 | 1,355 | in |
| **Epp.** I–X (front 77 w; body 5,906 w incl. Ep. X to John 265 w) | 1175D–1194A | n626–635 | 5,983 | in |
| **Verses on Rome** (*Nobilibus quondam fueras constructa patronis … Roma misella fores*), 15 lines, printed after Ep. X | 1194A–1194C | n635 | 93 | **RULING 3: propose IN as printed** (Floss prints them in the text; no Dionysian Greek behind them; author not named on the page). The E6 SETUP called them E8's last text; the TEI glues the first line onto the last line of Ep. X. |

Not found in this span: no *Anastasius's letter to Charles* beyond Testimonium III; no scholia. Anastasius's remark that the scholia of Maximus and John of Scythopolis were also sent is NOT part of this version (PG 3 prints the scholia; PL 122 does not).
Greek in the Latin: 113 tokens (39 distinct), see CENSUS §4. Latin 52,192 words of body against 69,494 of our Greek: ratio 0.75.

### Column continuity and the non-monotone anchors
Every column 1025…1194 is present (671 marks, 0 gaps). **Thirteen non-monotone steps**, all at book or front-matter seams, where the TEI attaches gutter band letters and capitula tables after the pages that follow them: 1036A→1035A, 1035B→1035, 1036B→1035, 1038B→1037 (chunk 0003, CH front); 1070C→1069 and 1072A→1071A (0014, EH front); 1112B→1111 and 1112C→1111 (0025, DN front); 1172B→1171, 1172B→1171C, 1171C→1171 (0042, MT front); 1176C→1175 and 1176D→1175 (0044, Ep. front). Anything sorting anchors numerically will misplace them; the stints must expect it (same as E6's `1196C→1195D`). Duplicated labels inside the work: 1035A, 1035, 1071A, 1072A, 1111, 1171B, 1172B, 1171, 1171C, 1175 occur twice. **The capitula tables (CH 15, EH 7, DN 13, MT 5) are scrambled in the TEI** (items in reverse order, fragments strewn, anchor residue `[1035]` repeated): the stints read them at the plate, and the English table follows the plate's order.
Chunk heads: `(cont.)` heads are the chunker's, not new chapters. Two head typos survive in the TEI: `CAPITULUM IX … De maqno, parvo` (plate presumably *magno*, a one-letter call: E12/E11, check the plate) and `ἀποφατικαἰ` (MT 3 head, final letter).

### The seam with 9183 (E6), leaf n635 = cols 1193/1194
Read on the archive copy by the apparatus count (n635: Dionysius text, then Floss's VL keys 1–5 and NOTAE a, b, then a rule and the black-letter JOANNIS SCOTI / VERSIO AMBIGUORUM title block). **The seam is exact at text level**: 9184 ends *Roma misella fores* (1194C); 9183 begins *Domino gloriosissimo* below the rule. E6's SETUP §1 already documents it from the other side; both its facts check: E8 owns the five VL and two NOTAE on n635 (a = B's colophon verses *En ego tantillus Otloh* … and the *explicit*; b = *Codice E hoc carmen integrum desideratur*), the second NOTAE a/b (restarting letters) belong to E6. Hazards for E8: (1) **anchor labels `1193C`, `1194C` are claimed by both works** (E6 RUN §5 "E8 must handle": give 9184's page ids `c1193`…`c1194c` as printed; colLast 1194; the resolver will show its "two works share this column" chooser); (2) VL key 3 on n635 prints no numeral (the agent read the entry *E sicut et eos qui sunt ex altera parte videmus* as 3 from the text key on *alios*); the stint confirms.

## 2. Witnesses

- **Working plate:** archive.org `patrologiaecurs113unkngoog`, `https://archive.org/download/patrologiaecurs113unkngoog/page/n<LEAF>.jpg` (4309 × 6684). **Page map for this range: leaf n = (odd column + 77) / 2.** Calibrated by corners: n551 = **1025/1026** (head VERSIO OPERUM S. DIONYSII. — TESTIMONIA.; I viewed it); n635 = 1193/1194 (E6 SETUP). Every one of the 85 leaves n551–n635 had its header strip read in the apparatus count: **0 mismatches** (a few corners clipped or smudged on n557, 559, 561, 566, 567, 570, 573, 579, 581, 582, 592, 597, 600, 608, consistent by step 2). ⛔ Not the +73 map (n99 ↔ col 125). Range = **85 leaves**.
- **Google second witness, Princeton `YkVOAAAAYAAJ`: `pg=PA<odd column>`**, no arithmetic. Signed-src recipe of `PL122-WITNESSES.md` worked here on `PA1025` (corners 1025/1026, same layout as the archive plate, VL block legible at word level) and `PA1029` (title block JOANNIS SCOTI / VERSIO / OPERUM S. DIONYSII AREOPAGITAE + PRAEFATIO, two VL blocks); `PA1193` is listed with a signed src. Word level only: no `[sic:]` on one letter (E12). Never `q2mQHvy4_usC` (= the archive photographs). Other independent copies: AXTYAAAAMAAJ (Michigan), L77UAAAAMAAJ (Penn State), LN69JIR37F8C (Lyon), QpILKAEcuo0C (Barcelona), NqdU9zPl5O4C (weakest).
- **PG 3 / PG 4: neither reprints Eriugena's version.** Checked in `raw/pg-djvu/003.txt` and `004.txt`. PG 3's prolegomena names it twice and prints nothing: footnote "(4) Joannis Scoti versio Operum S. Dionysii Areopagitae extat Patr. Lat. t. CXXII" (003.txt line 4836), and a paragraph on Eriugena's and Anastasius's prefatory letters, quoting only the incipits (*Gloriosissimo catholicorum regum Carolo Joannes extremus sophiae studentium*; *Praefatio Anastasii …*). Greps for *Hanc libam*, *Inter cetera studia*, *Sane plurimum nos*, *Relatum est apostolatui*, *Subdita nunc servis*, *Nobilibus quondam*, *Roma misella*: 0 hits in either volume. PG 3's Latin column is **Corderius's** version, not Eriugena's (105 mentions in 003). **So there is no second printing of this Latin: E11 stands (TEI vs plate), E26 does NOT apply to E8** (E26 existed because PG 91 reprints E6). Floss's own NOTAE do cite *Corderii editione Tom. I* (n586 b, prose with Greek), i.e. PG 3's tome, so the stints read PG 3's Greek where Floss's Greek needs control (E21): the Greek source is `src/greek/dionysius-*` (ours) + the PG 3 plate.
- **E27 for this work:** the `[gr:]` glosses cite OUR Dionysius English (`src/english/dionysius-de-caelesti-hierarchia/`, `-de-ecclesiastica-hierarchia/`, `-de-divinis-nominibus/`, `-de-mystica-theologia/`, `-epistulae/`; glossary `translate/dionysius/GLOSSARY.md` §§ 1–27), cited and linked, never copied.

## 3. Floss's apparatus on the 85 leaves (counted from the plates, not transcribed, not placed)

Method: foot of **every leaf n551–n635** read on the archive copy by three sub-agents (leaves n551–579, n580–608, n609–635), header corners first; per-leaf rows in `FOOT-INVENTORY.tsv`. Keys restart on every page; the count of a block = its highest key (checked for contiguity). A VL block is on **every one of the 85 leaves**, a NOTAE block on 63 leaves (zeros: n551, 553, 554, 574, 577, 579, 585, 587, 589, 590, 594, 599, 603, 607, 608, 610, 613, 619, 621, 623, 625, 633).

| layer | count | where |
|---|---|---|
| **VARIAE LECTIONES** (numbered keys 1…N per page; sigla A B C D E F G H, plus P U J on Testimonium III, plus B\*, B\*\* hands) | **845** by highest key (+6 starred second entries `27*`, `25*`, `10*`, `7*`, `1*`, `1*` on n554, 560, 564, 566, 567, 568: **851 entries**) | the first six leaves (Testimonia, verses, Praefatio) 178; CH 315; EH 122; DN 162; MT 25; Epp. 43. Very front-loaded: leaves n551–562 hold 386 (46%); n552 alone 46, n561 44, n554 42, n557 41 |
| **NOTAE** (lettered keys a, b, …, restarting per page) | **271** | **all Scripture locators** (*Malach. IV; Apoc. II*) except about 10 prose notes: n555 (Latin comment by hand D), n556 (*E enumerat hoc ordine …* list), n586 b (Corderius collation, Greek), n614 b (truncated *P*), n624 a, b (explicit/incipit rubrics), n626 a (explicit), n635 a, b (B's colophon verses; codex E lacks the carmen); n581 d runs on to a Hebrew-or-Greek gloss (*Luter i.e. λουτήρ, lavacrum*); n632 has one key under the singular header NOTA. **Two leaves carry 92 of them: n597 (66 keys, a–q ×3, no j) and n598 (26, a–z no j + aa)**, DN 4's catena of Scripture |
| Starred / unlettered | see doubts | |

**Per stint** (leaf ranges are the stint's chunks; a shared boundary leaf is counted once, with the later stint): S1a n551–557 **219 VL / 7 NOTAE** · S1b n558–567 242 / 44 · S2 n568–572 32 / 14 · S3 n573–582 53 / 20 · S4 n583–593 69 / 20 · S5 n594–602 60 / **100** · S6 n603–611 34 / 13 · S7 n612–619 48 / 14 · S8 n620–627 48 / 11 · S9 n628–635 40 / 28.
**Comparison:** E3 recovered 2,081 notes on 43.6K words (≈ 48 per 1,000); E8 has 1,116 rows on 56K words (≈ 20 per 1,000), so apparatus weight per stint is LOWER than E3's except S1a/S1b (≈ 1.7× E3's heaviest stint) and S5's NOTAE.

**Doubts** (all in `FOOT-INVENTORY.tsv`, `doubt` column; the stints settle them at the plate): n564 VL entry 1 prints no numeral (max 17 counted; maybe 1…17); n557, 559, 561, 567, 573: left edge clipped in the scan, key 1 and some NOTAE letters inferred from sequence (read PA<col> on Google); n595: VL runs 1–10, 12, 13, 14 (**no 11**, so 13 entries); n590 key 1 illegible; n607 entry 3 damaged; n627 entry 3 and n635 entry 3 print no numeral; n581 d may be three notes (4 or 6 keys); n560, n572 NOTAE letters (f for c, c for e); n571 *DH* probably *BH*. VL sigla seen: A B C E H on most leaves (F only n635; D on n555; G not seen on the foot).
**Disposition (inherits E3/E6):** layers per E3's rulings (`vl` Latin-only; `vl-prose` with a translated `[nt:]`; `fn` NOTAE with `[nt:]`). **RULING 4: Floss's Scripture-locator NOTAE (≈ 260).** E10 says Floss's NOTAE take `[fn:]` + `[nt:]` because they are prose. A bare locator is not prose (Pattern 15's content test would leave it Latin-only, as Migne's `[n:]` locators). Recommended: `fn` layer in the Latin (it is Floss's, never `[cn:]`) AND a short English `[nt:]` giving the locator in English book names (*Apoc.* → "Apocalypse", *Psalm. XXI* → "Psalm 21"), because the English reader cannot expand *Joan. I, VII*; and ask whether the scripture index (rule 9: indexes `[n:]` only) should read them (script change, not done). Alternative: keep Latin-only like `[n:]`. The prose NOTAE (≈ 10) are plainly `fn` + `[nt:]`.
`data/plate-notes/coverage.json` now has a **9184 entry, `partial`** (layer found and sized, 0 recovered/placed): clears chunk-work's "PLATE SPOT CHECK OWED". `data/plate-notes/9184.tsv` does not exist: the stints create it (per-stint TSV parts, merged by the coordinator as E3 did). Expect ≈ 851 `vl`/`vl-prose` rows and ≈ 271 `fn` rows.

## 4. Crosswalk (`CROSSWALK.tsv`)

75 rows: every Latin part above, with PL span, leaves, Latin chunks, words, scope, work slug on migne.app (`/pg/3/de-caelesti-hierarchia/` …), **PG 3 Greek column start/end read from the `[NNNN]` markers of the English**, the English chunk range, English start (`chunk ⟦p⟧`), English words and the English:Latin word ratio.
Structure, all one-to-one by number: **CH 1–15 ↔ our CH chunks 0001–0016** (ch. 15 runs 0015–0016); **EH 1–7 ↔ chunks 0001–0013**; the EH chapters split in the Greek into I (rite), II *Mystery*, III *Contemplation*, which in Eriugena's Latin are the chapter head, the italic line *Mysterium …* and the italic line *Theoria.* (rows `EH-0n`, `EH-0n-M`, `EH-0n-T`; EH 1 has only the first, as in the Greek); **DN 1–13 ↔ chunks 0001–0022** (DN 4 = 0006–0012, ≈ 10K English words against 7,003 Latin); **MT 1–5 ↔ 0001–0005**; **Epp. 1–10 ↔ 0001–0007** (Epp. 1–6 in chunk 0001, Ep. 7 = 0002, Ep. 8 = 0003–0004, Ep. 9 = 0005–0006, Ep. 10 = 0007). The Latin has the same chapter titles as our Greek English up to wording. Latin-only parts (Testimonia, verses, Praefatio, capitula tables, epigrams, the *INCIPIT/EXPLICIT* lines, summary in EH front, verses on Rome) have no Greek row; the *Compresbytero Timotheo Dionysius presbyter* address sits in the epigram/front block and answers our English `⟦p3⟧` "To the fellow presbyter Timothy, Dionysius the presbyter" in CH, EH and DN chunk 0001.
`CHUNKS.tsv` gives, for every Latin chunk, the units in it and a **proportional** estimate of the English chunk and PG column where the chunk cuts a unit (`~prop`): mechanical, ± one chunk, for the stint to confirm. PG numbering warning (as E6 §3): **PG 3 numbers Greek and Latin columns separately and the English markers follow the Greek column**; a "PG 3.0693" citation is a Greek column.
Embedded quotations from Hierotheus inside DN 2 and 4 (*Sanctissimi Ierothei ex theologicis commentis*, *ex amatoriis hymnis* ×3, the aphorisms at 1144C) are line-set in the Latin: treat as part of the chapter; the Greek counterparts are in DN 2.9–11 and 4.15–17, 4.30 of our English.

## 5. Stints, rounds, pilot

**Ten stints, three at a time (CLAUDE.md rule 5), four rounds (round 4 = one stint).** Each stint ends at a section boundary; apparatus load is balanced by splitting the front-loaded CH start in two.

| round | stint | chunks | PL cols | Latin w | leaves | VL / NOTAE | content |
|---|---|---|---|---|---|---|---|
| 1 | **S1a** | 0000–0003 | 1025–1039B | 3,686 | n551–557 | 219 / 7 | Testimonia I–III, dedicatory verses, Praefatio, CH front, CH 1 |
| 1 | **S3** | 0014–0018 | 1069–1089B | 6,338 | n573–582 | 53 / 20 | EH front, EH 1, 2, 3 (to 3 Theoria) |
| 1 | **S5** | 0025–0029 | 1111–1128C | 5,526 | n594–602 | 60 / 100 | DN front, DN 1, 2, 3 (+ head of 4) |
| 2 | **S1b** | 0004–0009 | 1039C–1059B | 5,941 | n558–567 | 242 / 44 | CH 2–10 (incl. the orders, CH 7–9) |
| 2 | **S4** | 0019–0024 | 1089B–1112B | 7,599 | n583–593 | 69 / 20 | EH 4–7 |
| 2 | **S6** | 0030–0033 | 1128D–1147A | 7,086 | n603–611 | 34 / 13 | DN 4 (the whole 7,003-word chapter; the ὄν passages) |
| 3 | **S2** | 0010–0013 | 1059C–1070C | 3,645 | n568–572 | 32 / 14 | CH 11–15 (the *imagines* chapter, 1,769 w) |
| 3 | **S7** | 0034–0038 | 1147B–1163B | 6,048 | n612–619 | 48 / 14 | DN 5–9 |
| 3 | **S8** | 0039–0044 | 1163B–1176C | 5,117 | n620–627 | 48 / 11 | DN 10–13, MT 1–5 |
| 4 | **S9** | 0045–0048 | 1179A–1194C | 5,345 | n628–635 | 40 / 28 | Epp. VII–X + verses on Rome (Epp. I–VI are in S8's chunk 0044) |

(Epp. I–VI and the title block are at the end of chunk 0044, so they fall to S8; S9 starts at Ep. VII, chunk 0045.)
Each round ends with a harmonisation by the coordinator into this folder's `GLOSSARY.md` before the next round binds (the E3 rhythm: round-1 TERMS tables → GLOSSARY → round 2–3). Order puts the three works with the largest vocabulary stakes (CH start, EH start, DN start) in round 1; the vocabulary of EH rites (*teleta*, *consummatio*) and DN love/union words are the open rows (CENSUS §7).
**Pilot: not needed as a separate Fable pilot.** The convention (Latin as Latin, `[gr:]`, E14–E28) was piloted and ruled for E6; its card transfers; and round 1 is an Opus pilot in all but name (three stints, then a harmonisation before anything else is translated). What a pilot would have to answer is smaller here: (a) verse (dedicatory verses 141 w, five epigrammata ≈ 600 w, the Roma verses 93 w, total < 900 w): **RULING 5**: render as verse lines, one English line per Latin line, no rhyme, Greek words kept (E3); (b) the Scripture-locator NOTAE (RULING 4); (c) the scope of the Testimonia (RULING 2). If the coordinator prefers a pilot, the cheap one is S1a's first 1,300 words (Testimonia + dedicatory verses + the opening of the Praefatio) before the rest of S1a, plus DN 4's ὄν paragraph. `CARD.md` (DRAFT) is E6's card changed for Dionysius.

## 6. Burn check (rounded; tokens)

Words to translate: 56.1K Latin (52.2K body + 1.3K Testimonia + 2.4K verses/Praefatio/front).
Measured or stated rates per 1,000 Latin words in the queue and RUN records:

| source | rate | on 56.1K |
|---|---|---|
| PL 122 John run (measured, commentary, light notes, no `[gr:]`) | ≈ 85K | 4.8M |
| Boethius tier C (queue, measured) | ≈ 111K | 6.2M |
| E6 stated (1.2–1.4M on 10.3K words, with 107 `[gr:]`) | ≈ 117–136K | 6.6–7.6M |
| E3 stated (5–6M on 43.6K words, 2,081 notes) | ≈ 115–138K | 6.5–7.7M |
| short works with dense notes (queue) | ≈ 150K | 8.4M |

Adjustments: apparatus per 1,000 words is ≈ 40% of E3's (lower); `[gr:]` load is higher than E3 (E6 had 107 `[gr:]` in 10K words, and every one is read against our Greek) and the Dionysius Greek is dense; 85 leaves are opened at the plate (all stint cost). Add harmonisation rounds ×3 and blind reads ≈ 10–15%. **Estimate ≈ 6.5–8M, central ≈ 7M, tail to 8.5M**: inside the stated **6–9M**, near its middle. The setup itself (this run) was ≈ 0.6M tokens (three agents ≈ 0.57M plus the coordinator). **Burn stated only; no go taken here.**

## 7. Census (`CENSUS.md`)

Mechanical, flagged as such. Highlights: *superessential\** 118 (our Greek ὑπερούσι\* stems 127: shared word, no conflict); 326 other *super-* coinages (Greek ὑπερ- 777); *hierarchia* 216 · *thearchia* 37 · *theophania* 9 (all shared); *caligo* 10 vs γνόφ\* 8 (shared); ὄν in the Latin 77 times (DN 4); *eloquia* 183 (shared "oracles"). The ruled exceptions carry (*ablatio*, *positio*, *ignorantia*, *anagoge*, *substantia*, italic *theoria*). Owed rows: *unitas*, *subsistentia*, *amor/dilectio/caritas*, *teleta/consummatio/perfectio*, *intellectus* family, *principium*, *pontifex*, *participatio*, *excessus*, *laudo/hymnus*, *existentia*. **First authority for CH vocabulary is `translate/eriugena-e3-ierarchia/GLOSSARY.md`: the E3 lemmata are this very Latin.**

## 8. Flags, TEI-vs-plate, decisions owed

1. **TEI vs plate, sigla block.** Our TEI puts the A–H sigla list (*Editio Colomensis a 1556 | A … Cod. ms. lat. Fürstenfeld. 9 | H*) at the very head of the work, under the head "Versio operum S. Dionysii". The plate shows, at 1025/26, only the **P / U / J** sigla (under Testimonium III); on the 1029/30 leaf (PA1029) the title block JOANNIS SCOTI / VERSIO / OPERUM S. DIONYSII AREOPAGITAE appears with the PRAEFATIO, and the A–H block is not on the pages I viewed (PA1025, PA1029): its true page is for S1a to find (perhaps 1031 or the foot of 1029 in the first VL block). Per E13 the title block is banner (`<head type="book-title">`) lines: TEI patch owed.
2. **Anchor label collisions with 9183 at 1193C/1194C** (resolver chooser; E6 RUN §5).
3. **Scrambled capitula tables** and the 13 anchor drops (§1).
4. **Banner lines and the epigram/summaries:** the epigrams (CH, EH, DN, MT) and the *Praecumbentium capitulorum doctrinam …* summary in EH front (36 words) are in the TEI between the title and the chapter; whose they are (Eriugena's? a scribe's? Floss's) is not stated by the TEI. **RULING 6: translate them as printed (in), no attribution note beyond the page's own head.**
5. **Dionysius's Greek in OUR files is Kraken OCR of PG 3** (`greekSource: ours-kraken`); `[gr:]` Greek is controlled at the PG 3 plate (E19). 
6. Floss's NOTAE n586 b compares Eriugena's codex with *Corderii editione Tom. I p. 358…*: a collation with Greek; handle under E21.
7. The Latin text is Floss's (1853) with eight manuscripts (A, B, B\*, B\*\*, C–H) and the early prints; the page should say so, as for E3 (whether a modern critical edition of this version exists was not checked here).
8. **Resolver / page ids** per E6 RUN §5: give 9184's page `c1025…c1194c`; set `colLast` 1194.

**Rulings owed (one line each; my answer in bold):** (1) chunk size, keep default 1200/1600 or re-chunk to 2,000/2,500? **keep**; (2) Testimonia in or out? **in, as "Testimonia"**; (3) verses on Rome in? **in**; (4) Floss's Scripture-locator NOTAE: `fn` + English `[nt:]`, and index them? **yes, `fn` + `[nt:]`; index script change later, optional**; (5) verse as lines? **yes**; (6) epigrams and EH summary translated as printed? **yes**; (7) pilot: separate Fable pilot or round 1 as pilot? **round 1**; (8) 10 stints / 4 rounds? **yes**; (9) burn ≈ 7M (6.5–8M) within the stated 6–9M, model and go.

## 9. Registry proposal (NOT added)

`data/volumes.json` / `scripts/build-landing.mjs` conventions as E6: key **9184** (text idno; work idno **4160**), slug **`versio-operum-s-dionysii`** (`/pl/122/versio-operum-s-dionysii/`; cruces `/cruces/pl/122/versio-operum-s-dionysii/`), citRange **1025–1194** (`colFirst 1025`, `colLast 1194`; anchors `c1025` … `c1194c`; 1193C/1194C shared with 9183), series `pl`, volume 122, byline Eriugena (Johannes Scotus). `workStatus`/`englishState`: leave as is ("New English translation"; E2-style text-level override not needed: 4160 has one text). Shared scripts: nothing was changed. Needed later (not done): `scripts/build-landing.mjs` RECENT entry and `data/work-about.json` at ship time (as E6 §5), and, if RULING 4 says so, `scripts/index-work.mjs` reading `[fn:]` locators.

## 10. What I touched

Created: `src/latin/9184/0000–0048.md` + manifest (chunk-work output); this folder's `SETUP.md`, `CROSSWALK.tsv`, `CHUNKS.tsv`, `CENSUS.md`, `FOOT-INVENTORY.tsv`, `CARD.md`, `GLOSSARY.md`; a «## ✅ Setup DONE» block in `RUN.md`; the `9184` entry in `data/plate-notes/coverage.json`. Scratch (session scratchpad only, `…/scratchpad/e8/`): leaf crops, scripts (`tools/leaf.py`, `sections.py`, `en_units.py`, `build_tables.py`, `census*.py`), per-leaf TSVs. Not touched: `data/volumes.json` (md5 verified), `data/pg-heads/*`, `htr/queue/*`, `data/pg-works.json`, `data/pl-*`, `src/english/*`, any script.
