# Cruces: 9180, stint G, chunks 0029–0034 (cols 0242D–0266B)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint G, 2026-12-08. **This range is the end of the work.**

These cruces are governed by:
- `translation-style.md` (Pattern 7, Pattern 14, E1–E13);
- `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`;
- `data/briefs/E3-STINT-BRIEF.md`, including "Added after round 1";
- `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds the vocabulary.

The lemmata are rendered as Eriugena's Latin version prints them. They are never conformed to the Greek, and no `[gr:]` is used. Where Eriugena himself cites the Greek, the Greek script is carried as printed.

**Plate.** Every column of the range was read at the archive plate, on leaves n157–n169:
- The corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout (n157 = 241/242 … n169 = 265/266).
- Each leaf was read in column strips with zooms, and its foot was cropped full width.
- A tesseract-lat OCR of every column was diffed against the twin on every leaf.
- **Second witness:** Google Books Princeton `YkVOAAAAYAAJ`, consulted at PA243, 245, 247, 249, 251 and 263, at word level. The fetch was not refused this session. PA253–261 and PA265 were not consulted; those leaves collated clean on the archive copy, and nothing rests on them.

The records are in four places:
- Reads: `data/briefs/9180-PLATE-READS-0029.json`.
- Floss rows: `data/briefs/9180-PLATE-NOTES-0029.tsv`, 345 rows (332 `vl`, 11 `vl-prose`, 2 `fn`).
- TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0029.md`, six sites (one of them flagged, not clean).
- A dry run in a scratch copy of the tree injected 345/345 with 0 skipped. `verify-english` then passed 0029–0034, note-marker parity included. The real tree was NOT injected.

**Seams.**
- **n157 (241/242) is shared with stint F.** All of its VL keys 1–28 sit above § 4 (key 28 is at *pro ablativo ponitur*), so all are F's. G took none, and read 242D from § 4 only.
- **n169 (265/266) is shared with 9181.** G took only 9180's VL 1–15, above the double rule. 9181's title block and its notes below the rule were not taken.
- **9180's end banner:** the plate prints ***Explicit* ¹⁵** at the end of 266B, closing the line *et non nisi in animo.* Floss VL 15 reads *Explicit om. A.*, so codex A has no explicit. There is no fuller rubric (no *Explicit liber …*) and no NOTA on the banner. The English renders it "*Here it ends*."

## Standing decisions for this range

- **Floss's layer.** `vl` rows are Latin-only. The `[nt:]` twin is written for every `vl-prose` row: Floss's *addidi* / *supplevi* sentences, his *forte leg.* conjectures, *se supervacaneum esse videtur*, and his *quae vox forte … respicit*. It is also written for both NOTAE (`fn`).
- ⚑ **Stint call, n161 VL 11 (0249C), *Sic AB, forte* ut.** It is classed `vl-prose`, by analogy with *forte leg.* (stint D's n129 17), and given an English twin: "So AB; perhaps *ut*." If the coordinator reads it as a bare reading, flip the row to `vl` and delete the `[nt:]` after "and" at 0249C.
- **The NOTAE sit in the chapter heads.**
  - The ch. XIV NOTA (a) is written inside the `## CHAPTER XIV.` head line of 0030, as at n140 / 0020.
  - The ch. XV NOTA (a) is written in the head of 0031 only.
  - The `(cont.)` heads of 0032–0034 carry no `[nt:]`, because the Latin key is anchored to 0031 alone (`hoc est et reliqua (a)* . § 1. *Fer`).
- **B\* marginal glosses of one or two words** stay `vl`. Examples are n169 VL 6 and VL 12, *ab angustia*: these are readings, not sentences.
- **`[var:]` fired, four times (all on plate-read columns):**
  - **0243C, Is 6:4–7.** Eriugena quotes Jerome ("in hebraica veritate"). The Vulgate has *domus repleta est fumo* (no *thymiamatis*), *Et dixi*, and *Ecce tetigit hoc labia tua*. The plate prints *impleta est fumo thymiamatis*, *Et dixit* and *Ecce tetigi*. The speaker changes, so it is sense-bearing.
  - **0244B, "I am a consuming fire."** The same `[var:]` as at 0166C in chunk 0011 (Dt 4:24; Hbr 12:29), reused verbatim.
  - **0245B, Rom 11:33.** The plate has *inscrutabilia … in omni tempore*; the Vulgate has *quam incomprehensibilia … investigabiles viae ejus* and no "in all time".
  - **0266A, Ps 44:7.** The plate has *virga correctionis*; the Vulgate has *virga directionis*. This is a single word, but it carries Eriugena's argument (the rod as *corrigentem disciplinam*), so it is sense-bearing under Pattern 14.
- **Collated and NOT fired:**
  - **0250C, Dn 7:9–10.** The only difference is word order (*quasi nix candidum* against *candidum quasi nix*), and Eriugena names the version as Jerome's.
  - **0251B, Ps 135:5.** The plate's *Qui fecisti caelos in intellectu* against the Vulgate's *Qui fecit* is a change of person only.
  - **0266A, Mt 3:10 / Lc 3:9.** The plate's *radicem arboris* against *arborum*, and *omnis arbor* against *Omnis ergo arbor*, do not change the sense.

## 0029 (cols 0242D–0250A)

- **0243A *nou habemus*.** The archive copy prints *nou*, as the twin does. Google PA243 prints *non*. This is E12 (one letter), so the English renders the sense: "we do not have the Seventy at hand". The patch is FLAGGED, not clean; the coordinator decides. ⚑ Floss VL 4 anchors on `nou habemus`. **Coordinator, 2026-12-08: patch DECLINED** (the copies differ: a damaged sort or press variant, no one to accuse). The English keeps "not"; crux.
- **0243A *uiuminativam*.** The plate on both copies prints *illuminativam*. The English follows the plate, and a patch is proposed.
- **0248A *aut sacerdos purgans*.** Both copies print *sacerdotes*. The English, "through his ministers or priests", follows the plate, and a patch is proposed.
- **0246D *manifestiorem [se] facit*.** Floss's brackets are printed on the plate. The English keeps "[himself]" with the `[nt:]` for VL 32.
- **0249B–C.** Floss's two conjectures, *in ipsum* (VL 9) and *ut* (VL 11), are carried as `[nt:]`. The text itself is rendered as printed.
- **0247A *Deinde ex secundis … conducit*.** Eriugena glosses *conducit* as *congregat*. "Conducts", then "gathers", is kept literal.
- **0246A *ipsum conficiunt*.** "They bring about that very thing" is rendered literally: the two theologies together effect the same truth.

## 0030 (cols 0250A–0251B)

- **0251B *sapientes lacit*.** The archive copy prints *lacit*, as the twin does. Google PA251 cannot settle the letter. Under E12 the sense is rendered ("which makes them wise") and no `[sic:]` is fired.
- **0251B *Sanitate divina*.** Rendered "By divine soundness", then Eriugena's own gloss *ab integritate divina* as "by divine integrity". It is not conformed to the Greek.
- **0250D *commensuritionem*.** This is a non-word, and the archive plate prints it too (n161, right column, band D, re-checked). The English renders the sense ("commensuration"). It is not filed: a single-letter class, and the plate does not contradict the twin.

## 0031 (cols 0251C–0256A)

- **0252C *indicationes*.** The archive copy reads like *iudicationes*. That is n/u on a 1-bit scan; the twin construes, and the English has "indications".
- **0254A *nunquam autem earundem*.** Eriugena says *nondum* would be the proper rendering. The English keeps "never, or … not yet".
- **0255C–0256A.** Floss's three supplements (*essentias*, *significare*) and B\*'s *caelestium* note (VL 13, 15, 17) are carried as `[nt:]`.

## 0032 (cols 0256A–0261A)

- **0256B *siquidem sine aliqua materia est*.** This is rendered literally ("since indeed it is without any matter"), though it seems to contradict the preceding gloss. The plate agrees with the twin.
- **0259A *liberum voluntatis arbitrium inter data naturae*.** Rendered "among the gifts of nature, not among the gifts of grace". *Data* and *dona* both become "gifts", because English has no clean pair.
- **0260A *promotuum* / *promotus*.** Rendered "advances", with Eriugena's gloss *nutrientia incrementa* as "nourishing increments".

## 0033 (cols 0261A–0265A)

- **0264B *actuo sum*.** This is a line-break hyphen; the plate prints *actuo-|sum*. The English "active" follows the plate, and a patch is proposed.
- **0264B ῤάβδους.** The breathing is unsettled on both copies, so it is carried as the twin has it.
- **0264C *signatos T*.** Rendered "signed with the T" (the Tau of Ez 9:4). No note is added.
- **0265A *In amore et contemplativae veritatis*.** This does not construe cleanly: perhaps *in amore et [contemplatione] contemplativae veritatis*. It is rendered literally, "In love and of contemplative truth", and the plate agrees with the twin. **This crux needs a human.**
- **Floss VL 15 and 24 on n168.** VL 15 is *B aestim…* and VL 24 is *Corr., AB Τα[?]*. Both are partly illegible on both copies. They are transcribed as far as legible and flagged in the TSV; neither is guessed.

## 0034 (cols 0265B–0266B)

- **0266B εὐπαθείας … Ἐὐπαθείαν … ἐὐπαθείαι.** The Greek is carried as the twin prints it, including the doubled breathing on the capital.
- **0265A *hoc est gesta sunt*.** This glosses *acta sunt*. It is rendered "that is, have been carried", because in context the gloss is on the vessels the angels carry (*gestare*).

## Chunks found clean at the plate

0030, 0032 and 0034 have no TEI divergence filed. In 0034 that is subject to the seam at n169, where 9180's part collated clean. In 0029, 0031 and 0033 the only divergences are the patches listed above.

## TERMS (stint G; GLOSSARY and the stint E table bind; ⚑ = new, or a choice that may clash)

| Latin | English | note |
|---|---|---|
| theosophi | theosophers | as stint E |
| virtus | power(s) · virtue(s) (moral: *spirituales virtutes*, *constantia virtutum custos*) | GLOSSARY |
| substantificus | substance-making | as 0003 |
| superessentialis, -itas | superessential, -ity | |
| cognominatio | cognomination | |
| anagoge | anagoge | |
| gnosticus | gnostic | GLOSSARY |
| ⚑ diagnosticus | diagnostic | |
| ⚑ analytice · ἀναλυτικὴ · analytica | analytically · Greek kept · analytic | |
| ⚑ resolutio · reseratio | resolution · unlocking | |
| ⚑ custoditivus | guarding / guardian (of) | |
| ⚑ sociabilis processio | sociable procession | |
| ⚑ conversibiliter | convertibly | |
| ⚑ subjecte / subdite · superposite | subjectly · superposedly | calques |
| ⚑ humaniformis · igniformis | human-formed · fire-formed | |
| ⚑ conformare · conformatio | conform · conformation | |
| ⚑ tectonicus | tectonic (glossed *fabricativus* "building") | |
| ⚑ organa · vasa · amictus | instruments · vessels · garments | |
| zona · virga · secures · tela | girdle · rod · axes · spears | *secures* as stint E |
| ⚑ amphibolia | amphibology | |
| ordo verborum · ordo et intellectus verborum | The order of the words: · The order and understanding of the words: | |
| subaudi · subaudis · subauditur | understand: · thou understandest: · it is to be understood: | as stints C–E |
| ⚑ Explicit | *Here it ends* | the banner |
