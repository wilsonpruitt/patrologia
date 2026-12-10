# E7 round-2 harmonisation (Opus harmoniser, 2026-12-09)

**Scope.** This pass makes the English of stints D (0015–0019), E (0020–0025) and F (0026–0030) one hand with § R1, rules every D–F ⚑ and every collision with A–C, and applies those rulings across the whole work (0000–0030).
- The rulings are in **`GLOSSARY.md` § R2** (Latin | English | reason | sites).
- The coordinator's round-2 pre-rulings were applied as given.
- The rest was ruled from the three TERMS tables, § R1, the E3 GLOSSARY and E22. Sites were found by script: per-chunk counts of each Latin stem (chunk text plus the Latin of Floss's translated notes in `data/briefs/9179-PLATE-NOTES-{A–F}.tsv`) against the English. Every mismatch was then read in context.
- The English was changed by targeted string replacement only: **68 replacements in 23 chunks**. Each was asserted to match exactly once.
- Nothing else was touched: no Latin, scripts, or `data/` beyond the two TSV files named below plus D's (the coordinator's n232 ruling needs D's TSV too). Column anchors and frontmatter are identical before and after in all 31 chunks. The `#` heads are identical except the English text of the Cap. X head in 0015, where "by contrast" became "from the contrary". The marker inventory is identical except for the 4 `[nt:]` (0015 ×2, 0022, 0030) and the 1 `[cj:]` (0025) that the rulings add.
- Each of the six cruces files got an appended «## Harmonisation R2» section with its own site table.

Backup of the pre-harmonisation English and TSVs, the replacement script (`apply.py`), the site log (`log.json`), the negation counter and the dry-run tree: `/private/tmp/claude-501/s/958591025633/scratchpad/e7-harm2/`.

## 1. The rulings in brief (full table, reasons and sites in GLOSSARY § R2)

| Latin | English | change made |
|---|---|---|
| *a / e contrario* | **from the contrary** (the place, and the trope read by it) · **on the contrary** (connective) | 16: D 10, F 6. Connective sites: 0347, 0377B, 0382C, 0423D, 0434C; every other site is the place or the trope |
| *a simili* | from the like | confirmed (0398A) |
| *auctoritas* | authority; **authorship** at 0378A, 0420B, 0435B ⚑ | none. The third site (F, 0435B) is not on the pre-ruling list; justified in § R2 and flagged |
| *eligere* | **elect** | 7, Scripture included (0355A, 0369A, 0381C, 0398C, 0399A, 0404B, 0436B) |
| *traditor* | betrayer | 1 (0407C; *interemptorem* "his slayer"). ⚑ *proditor* is also "betrayer" |
| *torquere* | **rack** | 6 (0381C, 0403B ×2, 0417B, 0417C, 0419A); all 19 sites now "rack" |
| *tormentum*, *cruciatus* | torture (R1) | 3 F sites that had "torment" (0435B; n255 d, e) |
| *recludere* | **shut away** | 1 (0425C) |
| 0422A *eum* | "him" + `[cj: *eum*; read *cum*, "though"]` | 1 (Pattern 18; see § 3) |
| n242 VL 9 · n256 VL 1 | `vl-prose` + `[nt:]` | 2 TSV rows reclassed, 2 `[nt:]` added. n242 VL 8 stays `vl` ⚑ |
| n232 NOTAE g, h | placed by content | 2 TSV rows set to placed, 2 `[nt:]` added |
| *Exemeron* | *Exemeron* | 1 (0418B) |
| *praeventrix* | prevenient | 1 (Monitum 0347, missed in R1) |
| *praecedere* | **precede** (*praevenire* keeps "go before") | 4 |
| *prohibere* | never "prevent" | 2 |
| *constituere* · *substituere* | **constitute** · establish | 3 + Floss's *constat* "is certain" (1) |
| *vitium* | vice (logical sense included) | 2 (D 0401D) |
| *species* | species | 1 (0427C) |
| *honestas* family · *turpis* family · *foedus* · *decus* · *contumelia* | **comeliness / comely / comelily** · **foul / foulness / foully** · **hideous** · **seemliness** · contumely | 15, eleven of them in A–C (0357A, 0358B, 0365A, 0373A, 0383A ×2, 0383B, 0387B ×2, 0389C, 0395B–C ×4) |
| D–F new words (*interitus*, *plectere*, *filiolitas*, *abdicatio*, *pragmata*, …) | as used | none; no collision found, and D, E and F agree wherever they share a word |

**R1 conformance of D–F.** The R1 rows were checked by Latin-to-English stem counts, chunk by chunk: *liberum arbitrium* phrases, *poena / supplicium / tormentum / cruciare*, *conditor / Creator / creatrix*, *donum / munus*, *caritas / dilectio / amor*, *diligere / amare*, *animus / mens / ingenium*, *conficitur / concluditur*, *duplus / duplex*, *incommutabilis*, *beatitudo / felicitas*, *rationalis / rationabilis*, *damnare / condemnare*, *malefactum*, *species / forma*, *notitia*, *praevenire*, *substituere*, *opifex / artifex*. D–F had already conformed, except for the F *tormentum* / *cruciatus* sites listed above. D–F has no *notitia*, so it has no idiom sites to list.

## 2. Counts per chunk (script, before → after)

Negations are counted as in R1: not, no, nor, neither, never, nothing, none, nobody, nowhere, cannot, n't. The count runs over the whole body, `[nt:]` and `[cj:]` included.

| chunk | stint | replacements | negations | k ("Latin 0, English k") |
|---|---|---|---|---|
| 0000 | A | 0 | 0 → 0 | — |
| 0001 | A | 1 | 49 → 49 | — |
| 0002 | A | 0 | 24 → 24 | 7 |
| 0003 | A | 3 | 40 → 40 | 6 |
| 0004 | A | 0 | 35 → 35 | 9 |
| 0005 | B | 1 | 41 → 41 | 4 |
| 0006 | B | 0 | 42 → 42 | 5 |
| 0007 | B | 1 | 32 → 32 | 1 |
| 0008 | B | 1 | 51 → 51 | 2 |
| 0009 | B | 0 | 80 → 80 | 6 |
| 0010 | C | 0 | 73 → 73 | 3 |
| 0011 | C | 2 | 40 → 40 | 3 |
| 0012 | C | 3 | 58 → 58 | 4 |
| 0013 | C | 2 | 33 → 33 | 2 |
| 0014 | C | 1 | 30 → 30 | 2 |
| 0015 | D | 6 | 39 → 39 | 9 → **11** |
| 0016 | D | 8 | 56 → 56 | 4 |
| 0017 | D | 5 | 43 → 43 | 5 |
| 0018 | D | 4 | 38 → 38 | 22 |
| 0019 | D | 3 | 34 → 34 | 11 |
| 0020 | E | 1 | 58 → 58 | 12 |
| 0021 | E | 0 | 44 → 44 | 6 |
| 0022 | E | 1 | 58 → **59** | 11 → **12** |
| 0023 | E | 0 | 54 → 54 | 8 |
| 0024 | E | 5 | 82 → 82 | 21 |
| 0025 | E | 3 | 49 → 49 | 15 |
| 0026 | F | 2 | 39 → 39 | 16 |
| 0027 | F | 3 | 55 → 55 | 7 |
| 0028 | F | 3 | 71 → 71 | 15 |
| 0029 | F | 4 | 45 → 45 | 5 |
| 0030 | F | 5 | 43 → 43 | 7 → **8** |

**One negation was added, and it is Floss's:** 0022 gains the *non* of n242 VL 9 (*al. ut faciant ea quae non conveniunt*), now translated in its `[nt:]` as the ruling requires. No negation was added to or dropped from the text, and no replacement in the body contains a negation word.

**`node scripts/verify-english.mjs 9179`**, diffed against the run before harmonising:
- The k values change only as tabled: 0015 9 → 11, 0022 11 → 12, 0030 7 → 8. Every other chunk is unchanged.
- The ratio warnings move by a word or two: 0028 1.69 → 1.70, 0030 1.61 → 1.62, 0024 2191 → 2190 words. 0026 crosses the warning line at 1.60, which is the extra word of "on the contrary". This is the pre-merge `[nt:]` inflation the stints reported, and the merged dry run shows no ratio warning.
- Nothing else is new.

**Dry run of the merge** (scratch copy; the six stint TSVs concatenated as `data/plate-notes/9179.tsv`):
- The injector placed 584 of 586 rows. The 2 skips are the known unplaced rows, round 1's 0357C VL 2 and n239 VL 1. n232 g and h are now placed, and n242 VL 9 and n256 VL 1 come out as `[vl: 9+ | …]` and `[vl: 1+ | …]`.
- `verify-english` then gave **"verify OK: 31 chunks"**. The only warning left is the known 0024 question mark (*essentiae? Quid*, patch filed by E).

## 3. Decisions worth reading

- **0422A *eum*.** E rendered the *cum* sense silently, and the coordinator does not allow that. The printed *eum* (both copies) is a real word, and the sentence cannot construe with it:
  - *vituperetur* has no subject but *factum*;
  - the clause is concessive and has no conjunction.

  Rendering "him" alone garbles Augustine's claim, which is that the deed and not the stylus is blamed. So Pattern 18 applies, in B's 0371A form, with an internal grammatical control: "him [cj: *eum*; read *cum*, "though"] that very deed would rightly be blamed". Rule 18a closes only the 2026-08-18 census, and this is a new site.
- **0425C *recludit*.** The sentence defines *includere* as *clausis non aperire* and goes on *Recludit itaque hominem, quem … relinquit*. Only the late-Latin "shut away" construes here, and "open" would contradict the definition. "Shuts up" was also dropped, because it reads as "silences".
- ***auctoritas* 0435B "authorship"** (F, not on the pre-ruling list) is kept. The punishment there is the slave's self-torment, *a se ipso cruciatur … inobedientiae suae facibus incenditur*: his sin punishing itself, which is Eriugena's thesis. "Authority" would make the sentence deny that God may punish, which it does not discuss. ⚑
- ***a contrario* 0430B** (*quicquid de beatitudine creditur, de ejus defectu … necesse est e contrario credatur*) is the argument from contraries, so it takes "from the contrary". 0423D and 0434C are connectives, so they take "on the contrary".
- **The *honestas* / *turpis* / *foedus* / *decus* knot.** 0395B sets *decus* and *honestas* in one sentence and *foedum* beside *pulchrum*, and D had "comeliness" for *decus*, "honesty" for *honestas* and "foul" for *foedum*. F had ruled *honestas* "comeliness" and *turpis* "foul", and A–C had "honourable", which collides with *honor*, and "shameful". The resolution, one English per Latin word: *honestas* comeliness, *turpis* foul, *foedus* hideous, *decus* seemliness (beside F's *decorus* "seemly").

## 4. For the coordinator

1. ⚑ **0435B *auctoritas* "authorship"**: confirm the third exception, or revert it to "authority".
2. ⚑ ***proditor* and *traditor* are both "betrayer".** The ruling named *traditor* alone. If E22 is to hold strictly, *proditor* (Judas, 5 sites: 0406C, 0407A, 0407B ×2, 0415D) could take "traitor".
3. ⚑ **n242 VL 8 *al. Multa inversa*** stays `vl`: two words, no verb, set as a reading. If it is read instead as Floss's statement ("much is transposed"), it is prose by content and wants `vl-prose` plus an `[nt:]` (0022 k would become 13).
4. **TSVs edited:** E n242 VL 9 and F n256 VL 1 (class), and also **D n232 g and h** (placement). The pre-ruling named "the two TSVs" for the class changes, and the n232 ruling itself requires setting D's rows to placed.
5. **Not ruled, noticed:** *prohibere* still has two Englishes, "forbid" generally and "prohibit" in the idiom *quid nos prohibet*. *foedari* (0347) keeps "defiled" beside *foedus* "hideous". A–C's *libera voluntas* count (14 Latin, 22 "free will" in English) includes book titles; R1 conformed those phrases and they were not re-audited here.
