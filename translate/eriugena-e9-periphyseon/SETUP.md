# SETUP: Eriugena E9, *Periphyseon* / *De divisione naturae* (idno 9177, work 4153), PL 122.441–1022D

Done 2026-12-23 (Opus, one agent). No translation, commit, deploy or paid API; no existing English consulted. `data/volumes.json` byte-identical (md5 `7507b16e98475490864d7f2f2ae7e671`), `coverage.json` and every script untouched.
Companions: `PAGE-MAP.tsv` (292 leaves) · `CHUNKS.tsv` · `CROSSWALK.tsv` (Books, chapters) · `STINTS.tsv` · `FOOT-SAMPLE.tsv` · `TEXT-CHECK.tsv` · `CENSUS.md` · `GLOSSARY.md` (seed) · `data/briefs/E9-STINT-BRIEF.md`.
**M** = measured here or in a RUN file. **E** = my estimate.

---

## 1. Price first

**About 27M tokens (E). Range 20M to 38M.** Coordinator's own tokens not included.

| part | low | expected | high | basis |
|---|---|---|---|---|
| Letter sweep of the Latin, before translation (Sonnet) | 1.2M | 1.8M | 2.8M | E: 291 leaves against E7's 47; no sweep's burn is recorded |
| 36 stints: translate, read every page, recover every note | 11.8M | 16.1M | 20.4M | E: 55K / 75K / 95K per 1,000 words |
| 14 harmonise passes | 2.0M | 3.2M | 4.5M | E: 0.15–0.32M each |
| Integration, five times | 0.7M | 1.0M | 1.5M | E |
| Blind reads and fixes | 3.7M | 4.7M | 7.5M | C14's measured 17K per 1,000 is the low; John's 38K is just above the high |
| Build | 0.3M | 0.5M | 0.8M | E |
| **Total** | **19.7M** | **27.3M** | **37.5M** | 92K / 127K / 175K per 1,000 words |

**By Book (expected, pro rata by words):** I 3.9M · II 4.3M · III 5.8M · IV 5.6M · V 7.6M.

### The rates behind it (tokens per 1,000 words)

| run | words | notes | rate | status |
|---|---|---|---|---|
| PL 122 John, 9176 and fragments | 21,008 | about 1 per 1,000 | **85K** (stints 46K, readers 38K) | M, `ERIUGENA-QUEUE.md`; note recovery extra |
| C14, *De interpretatione* maior | 108,131 | none | **90K** (stints 71K, reads and fixes 17K, fold 2K) | M, its RUN |
| C12 | 57,270 | 2 | 112K (≈6.4M) | M, queue |
| D3 *De musica* | 34,158 | 387 + figures | 178K (6.1M) | M, its RUN |
| E3 | 43,626 | 2,081 | 115–138K | **stated in advance (5–6M); the actual was never recorded** |
| E7 | 32,092 | 586 | 94–131K | **stated (3.0–4.2M); actual never recorded** |
| E8 | 56,097 | about 1,147 | 116–143K | **stated (6.5–8M); actual never recorded** |

So the three nearest runs give no measured rate. If the coordinator can read their totals from the usage record, this price can be tightened before the go.

**What drives the spread.** (1) *Notes:* about 6,000, three times E3. (2) *Stint size:* in C14 a stint cost about 264K whether it held 2,300 words or 4,800 (16 recorded stints), so the cost is mostly fixed and larger stints are cheaper, until one runs out of room. (3) *Blind reads:* 17K to 38K per 1,000 words is the widest measured gap. (4) *Google:* six leaves are missing from our scan and many edges are clipped, so the second copy is needed often.

**Natural stops.** After each Book: its stints, harmonise pass, merge, blind read and fixes are complete before the next Book opens. The run can pause at five points without leaving half-finished state. Book I is also the honest test of the price: after it, re-price the other four from real numbers.

---

## 2. Text, chunks, speakers

**Chunks (M).** `node scripts/chunk-work.mjs 9177` (defaults 1200/1600): **200 chunks, 2,321 column marks, 214,950 words conserved** (chunker's count; 214,398 alphabetic). 78 to 2,996 words; 15 run over 1,600 because the chunker never splits a paragraph. Independent check: every word of the TEI is in the chunks (nothing missing; the only extras are 56 "(cont.)" heads), the anchor sequence is identical, all 582 columns 441–1022 are present.
**Seen to survive:** the 12 cells of the sigla table (as `text | siglum` lines); the 7 verse lines (0476C–D Virgil 3, 0550B 2, 0712C 2); all 474 `<foreign>` places (581 Greek words, equal to the TEI). **Lists: the TEI body has none**; its three `<list>` tags are empty ones in the header.

**The four anchor descents (M, all four seen at the plate).** Each is a Book opening in mid-page: the old Book ends across both columns, a full-width head follows, and the text starts again in the left column. 0524B → 0523 (II) · 0620A → 0619 (III) · 0742B → 0741C (IV) · 0860C → 0859 (V). Plate order; nothing to fix.
Other odd marks: `0441` occurs twice; bare `0523`, `0619`, `0859` stand for the band where the head sits; 917/918 and 931/932 have bands A–C only, because their notes fill the foot (C seen at 918).

**Chapters.** I 1–78 (after an unnumbered opening) · II 1–36 · III 2–40 · IV 2–27 · V 1–40. **III and IV print no number 1** (plate and TEI agree): the text before § 2 is chapter 1. No chapter has a title.

**Speakers (M).** This edition has **Magister and Discipulus**, not Nutritor and Alumnus: *MAGISTER.* and *DISCIPULUS.* once each at 0441A, then *MAG.* and *DISC.*, in small capitals on the plate and as plain text in our Latin, never in a tag.

| | I | II | III | IV | V | all |
|---|---|---|---|---|---|---|
| Magister | 183 | 104 | 130 | 83 | 115 | **615** |
| Discipulus | 185 | 106 | 130 | 83 | 115 | **619** |

**1,234 turns.** Irregular marks: *M.* (0494A, 0512B, 0736C), *D.* (0494A), *DISC* without point (0870B), *DIC.* (0882B, so on the plate). At **seven places the same speaker is named twice running** (0467B, 0518D, 0552C, 0554C, 0652B, 0688A, 0911D). The second mark is on the plate at all seven; the likeliest change points between them (§ 73, § 23, and spots at 551, 651, 911) carry none either, though the whole stretches were not read. The name seems lost before our file: carry as printed, log a crux, never supply it.
**On the page.** The plate runs all turns on inside a numbered section. Corpus Corporum gives 1,033 turns their own paragraph and leaves 201 inside one, by no rule. **Proposed: every turn its own paragraph in both columns** (201 mechanical splits before translation, patches to the TEI's layout only, said on the page). It departs from "paragraphs follow the plate", but the TEI already does, and dialogue in walls of text cannot be read.

**TEI against the plate.** 47 leaves (33,321 words) compared by three OCR passes each, then every likely difference read at the plate: **7 found, on 7 leaves; 40 leaves with none** (`TEXT-CHECK.tsv`). Six are errors in our file, two of which change the sense: 0447 *exuperant* (ours *exuberant*), 0853/4 *calcaneum* dropped; also *transferre, extensum, producta, instabilitas*. One goes the other way: 0441 plate *Angelus cum Scoto*, ours *Anglus*, which construes (E11).
⚠ **A floor, not a rate.** No pass reproduced 18% of the words (mostly clipped edges and faded ink), those were not all read, and punctuation was not compared. E7's full sweep found 45 patches on 47 leaves. Expect **about 150 to 350** here (E).

**Front matter.** The Monitum (622 words with the table) is the editor's, unsigned: in, as in E7. Its first half stands on 439/440 with no anchor in the TEI.

---

## 3. Plates

**The archive leaf formula in the brief does not hold. Use `PAGE-MAP.tsv`.** `patrologiaecurs113unkngoog` has pages missing and pages photographed twice, so the offset changes six times:

| columns | leaves | leaf n = |
|---|---|---|
| 439–472 | n256–n272 | (odd col + 73) / 2 |
| 475–478 | n274, n275 | + 73 |
| 481–516 | n277–n294 | + 73 |
| 517–600 | n297–n338 | **+ 77** |
| 603–612 | n340–n344 | **+ 77** |
| 615–620, 623–688 | n345–n347, n349–n381 | **+ 75** |
| 691–968 | n382–n520 | + 73 |
| 969–1022 | n523–n549 | **+ 77** |

Every leaf was matched to its columns by comparing its OCR with our text; the printed corners were then read at the start, the end, all Book openings and each slip. The PDF page is leaf + 1.
- **MISSING from the archive copy (six leaves, twelve columns): 473/474, 479/480, 601/602, 613/614, 621/622, 689/690.** All six were fetched from Google and are whole and legible there. These columns rest on Google alone: never a letter-level claim.
- **Bad:** n273 (a hand over 477/478; use n275) · n295, n296 (cropped duplicates; use n297, n294) · n339 (use n341) · n348 (cropped duplicate of n350, out of order) · n350 (625/626 cropped at the left: read the edge on Google) · n521 (969/970 askew; use n523) · n522 (duplicate of n520) · n276 (duplicate of n274).
- **Edges:** right-hand pages often lose the first letters of the left column, left-hand pages have blots at the right margin. Whole stretches are faded (n352, n435).
- **Second copy:** Google Princeton `YkVOAAAAYAAJ`, `pg=PA<odd column>`, proved at PA441 and PA1021 and on the six missing leaves.
- **Seams.** 439/440 (n256): 9179 ends in the top three lines with its own note; 9177's title block, sigla, Monitum and note (a) follow. 1021/1022 (n549) ends 9177; 1023/1024 (n550) begins 9178 at the head of the page. No shared leaf at the end.

**Diagrams: none.** All 285 archive leaves were looked over as thumbnails and the six Google pages as whole pages; there is no figure or table beyond the sigla list.

### Floss's manuscripts (from his Prooemium § 11, read at n19–n20, and his notes)

| siglum | what | covers |
|---|---|---|
| **A** | Gale's first edition, Oxford 1681 | all five Books |
| **B** | the St-Germain codex as reported in Gale's appendix; Floss thinks it is C | cited rarely (517, 531, 601) |
| **C** | St-Germain 309, sec. XI | I to V.38: **ends at 1007/1008** |
| **D** | Paris lat. 1764, sec. XII | I to II.23: **ends at 567/568** |
| **E** | St-Germain 280, sec. XII, "agrees with C almost everywhere" | I.4 (443) to I.74 (517), then II.13 (541) to II.23 (575) |
| **F** | St-Germain 830, sec. XI | IV and V only, from 741 |

So the evidence is A C D E in Book I and half of II, **A and C alone in III**, A C F in IV and V, A and F at the very end. He also used, but could not see, an Avranches codex. A small slip of his: the Prooemium puts C's end at col. 1015, his note at 1007.

---

## 4. The apparatus (for pricing only; the stints recover every note)

51 leaves sampled, spread evenly (9 / 9 / 11 / 9 / 13 by Book; `FOOT-SAMPLE.tsv`), two more looked at on purpose.

| Book | leaves | sampled | keys per leaf (range) | Variae lectiones (E, 95% range) |
|---|---|---|---|---|
| I | 41 | 9 | 22.7 (9–30) | 930 (790–1,070) |
| II | 48 | 9 | 22.3 (14–36) | 1,070 (880–1,270) |
| III | 61 | 11 | 22.2 (12–36) | 1,350 (1,130–1,570) |
| IV | 59 | 9 | 20.6 (9–30) | 1,210 (980–1,450) |
| V | 82 | 13 | 17.1 (8–34) | 1,400 (1,100–1,700) |
| **all** | **291** | **51** | | **≈ 6,000 (5,450–6,450)** |

A second method (the amount of foot text on every leaf, from OCR) gives 5,980. That is **28 per 1,000 words** (E3 48, E7 18).
- **What they are:** about 99% bare readings, Latin-only `vl` (*Sic CDE; A posse*; *in om. A*). About 1% say something (10 of 1,056 in the sample), so **roughly 60 `vl-prose`** (E). No scholia layer of its own: C's marginal glosses are reported inside the notes.
- **NOTAE: 33 on 28 leaves** (I 4, II 13, III 5, IV 6, V 5), found by OCR over every archive leaf; all eight NOTAE leaves in the sample were caught, so few are missing. Three or four are locators; the rest are prose: where a codex starts or stops, C's glosses, and Floss attacking the doctrine (*falsissima doctrina*, 777; *pessimam*, 847). Translate in full. The Monitum has one more, (a), on Google or n256.
- **No Migne conjecture layer** was seen. `coverage.json` not written; "partial" is right at the first merge.

### ⚠ A finding that matters: Floss does not always print Eriugena's own quotations
At 917–918 (Gregory of Nyssa) and 931–933 (Dionysius, *Divine Names* IV) the text follows Gale's edition while both codices carry **a different Latin translation**, relegated to the notes. Note 24 at 932 is a passage of about 190 words, and Floss says the bracketed words there are in no codex. So the printed text is perhaps not what Eriugena wrote. Rule proposed: translate the printed text; the short alternatives stay `vl`; note 24, and any other of a sentence or more, `vl-prose` with an English `[nt:]`; a line in "On this text". There may be more such places in Book V: a stint that finds the VL suddenly full of long CF readings reports it.

---

## 5. Method and stints

Order per Book: letter sweep of its Latin → patches → stints, three at a time at most → harmonise after each round → merge, stamp → blind read → fixes → build.
**36 stints in 14 rounds; none crosses a Book except the one paragraph noted below** (`STINTS.tsv`).

| Book | stints | rounds | words per stint | VL per stint (E) |
|---|---|---|---|---|
| I | S01–S05 | 3 + 2 | 5.5–6.6K | 176–230 |
| II | S06–S11 | 3 + 3 | 5.3–6.2K | 133–307 |
| III | S12–S19 | 3 + 3 + 2 | 5.3–6.0K | 122–270 |
| IV | S20–S26 | 3 + 2 + 2 | 6.0–6.6K | 136–248 |
| V | S27–S36 | 3 + 3 + 2 + 2 | 5.2–7.0K | 92–217 |

**Why about 6,000 words:** E3 ran 5.1–7.6K and E7 5.0–6.3K with heavier or equal notes, and finished; C14's 3.7K stints show the fixed cost is most of the bill. Nine leaves on two copies with some 170 notes is about what one agent can hold.
**Harmonise every round,** cumulative, over the Book. After Book I the glossary should be nearly closed.
**Letter sweep first,** as in E7 and E8: it stops stints translating errors like *exuberant*.

## 6. One page or five?

**Recommendation: ship Book by Book, each Book on its own page, with links between them.**
- *Size.* C14 (108K words, no notes) is a 2.0 MB page and the largest on the site is 2.6 MB. This work on one page would be about **4.5 to 5 MB** (E), heavy on a phone.
- *Money and risk.* A finished Book is public after about 4M tokens; the run can stop with whole Books live.
- *Cost.* It needs script work I was told not to do: a **"Book" cut** of 9177. The existing pieces mechanism (`data/pl-pieces.json`) wraps its slice in one paragraph, so it cannot take chapters as it stands. The checks also fail any work with a missing chunk, so one page growing Book by Book needs a change too.
- *If neither:* build all at once at the end. No new code, nothing public until about 27M is spent.

## 7. Problems and script wishes

1. **Book breaks fall inside chunks.** The head of Book II ends chunk 0030; chunk 0152 holds the end of IV and V.1 (634 words, now with S26). Wanted: the chunker starts a new chunk at each `LIBER` head. Then Books are clean, and the tables must be regenerated.
2. **Layout patches owed before stints:** 201 turn splits; `<pb n="0439"/>` at the title (E7 used the odd number for full-width pages) and one `0441` dropped; the title block and *Libri quinque* as a banner (E13); *(lib. IV et V)* in the sigla table is marked as a note and should be plain text; "INCIPIT LIBER QUARTUS ." has a stray space.
3. **"MAG." for *Magister* also reaches word lookup and the indexes** as ordinary words. Worth a small style for speaker names; not required.
4. **Resolver:** 439 and 440 will be shared by 9179 and 9177.
5. The Greek accents in our file are uneven (*οὐσὶα, ὐπόστασιν, μέρισμος*) and the archive copy cannot settle them: E12 class, no markers.
6. Not checked: whether a critical edition differs at the places in § 4. The page should say, as for E3, that this is Floss's text of 1853.

## 8. Rulings asked

**Wilson:** (1) model and go, for all or for Book I only (**Book I first, then re-price**); (2) five pages, Book by Book (**yes**); (3) every turn its own paragraph (**yes**); (4) the five glossary questions at the end of `GLOSSARY.md`.
**Coordinator:** the seven glossary conflicts (§ F there); 917/931 rule (§ 4); chunk break at Books; Monitum in (**yes**, as E7).

## 9. Registry proposal (not added)
Work 4153, one text; `workStatus` null, so the badge is "New English translation". Catalogue slug `de-divisione-naturae`. Byline John Scottus Eriugena.

## 10. What was touched
Created: `src/latin/9177/` (200 chunks, manifest), this folder's files except `RUN.md`, `data/briefs/E9-STINT-BRIEF.md`. Scans and tools are in the session scratchpad only.
