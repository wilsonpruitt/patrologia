# SWEEP-PENDING-TEI-PATCHES, 9184 (letter sweep of leaves n551-n635): for the coordinator to merge into `data/tei-patches/9184.json`

Format as `data/tei-patches/9184.json` (`work`, `col`, `find`, `replace`, `why`). The sweeper may not write `data/*`, so they are filed here. Each `find` was checked to occur exactly once in `sources/pl/tei/9184.xml` **as patched by the 72 patches already in `data/tei-patches/9184.json`** (applied in order, in memory). The 15 patches do not overlap, so they may be applied in any order. Every reading was made on the archive copy; the second witness (Google Princeton) agrees or is too coarse to say, as stated in each `why`. Row-level evidence: `LETTER-SWEEP.tsv` (verdict P).

All are punctuation or single-letter corrections to the digitization; only *antiquam/antiquum* (1085) and *scipsum/seipsum* (1158) touch a letter of a word in the running text. Clear first: 1059 (anteperfectae), 1158, 1085, 1131, 1181, 1115. **Coordinator ruling 2026-12-09: accept all except two, which are DECLINED and removed from this list:** *periphrasticós* (1059 diacritic) and the full stop after the CAPITULUM V title *consummationibus.* (1096).

Not patches (see `LETTER-SWEEP.md`): capitula scrambles at 1036 / 1172 / 1176 (R1), broken-type spots where the TEI already has the intended letter (n617 *superat*, *ens.*; n628 *contrarias*), D rows (copies disagree), `?` rows (Greek accents, Hebrew pointing, n576 *fieri,*).

```json
[
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1025",
  "find": "Cod ms. Florentin. Hut. LXXXIX.",
  "replace": "Cod. ms. Florentin. Hlut. LXXXIX.",
  "why": "PLATE n551 (sigla table under Testimonium III): the plate prints Cod. ms. Florentin. Hlut. LXXXIX. Our TEI lacks the full stop after Cod and the l of Hlut (the plate's own Hlut for Plut.; both copies print H-l-u-t). Verified at the plate by the sweeper. No English effect. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1059",
  "find": "luminis anieperfectae perfectionis",
  "replace": "luminis anteperfectae perfectionis",
  "why": "PLATE n568 (recall pass; re-checked by the sweeper at the plate) + Google: anteperfectae (clear t and e; a te/ie misreading shared by TEI and OCR). Found by the rare-form frequency pass, not by the first sweep. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1085",
  "find": "in antiquam revocat",
  "replace": "in antiquum revocat",
  "why": "PLATE n581 + Google: antiquum (the -um accusative neuter). Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1099",
  "find": "uno inclinant\npede tantum",
  "replace": "uno inclinant,\npede tantum",
  "why": "PLATE n588 + Google: a comma after inclinant. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1111",
  "find": "manifestorios hymnos</hi>",
  "replace": "manifestorios hymnos.</hi>",
  "why": "PLATE n594 left col (epigram) + Google: full stop after hymnos (the point inside the italics, where the italic run ends). Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1112",
  "find": "V. De existente in quo, et de paradigmatibus.</item>",
  "replace": "V. De existente in quo, et de paradigmatibus</item>",
  "why": "PLATE n594 + Google: no stop after paradigmatibus in the DN capitula item V. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1115",
  "find": "circumvelantis, et formas",
  "replace": "circumvelantis. et formas",
  "why": "PLATE n596 + Google: a full stop after circumvelantis (clear at 3x), lower-case et follows. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1131",
  "find": "congregat dispersa,et",
  "replace": "congregat dispersa, et",
  "why": "PLATE n604 + Google: a word space after the comma; the TEI runs the two words together. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1132",
  "find": "ibi autem\nnon, tanquam",
  "replace": "ibi autem\nnon. tanquam",
  "why": "PLATE n604 (verified by the sweeper) + Google: full stop after non; lower-case tanquam follows. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1143",
  "find": "naturam, non\nmalum, corruptio",
  "replace": "naturam, non\nmalum; corruptio",
  "why": "PLATE n610 + Google: semicolon after malum. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1143",
  "find": "malum, non posse, quae sunt propriae naturae,\nperficere",
  "replace": "malum, non posse quae sunt propriae naturae\nperficere",
  "why": "PLATE n610 (verified by the sweeper) + Google: no comma after posse and none after naturae at the line end. Two differences, one patch. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1148",
  "find": "per seipsam ordinationem, et aliorum",
  "replace": "per seipsam ordinationem. et aliorum",
  "why": "PLATE n612 + Google (coarse): full stop after ordinationem. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1158",
  "find": "Deum scipsum negare",
  "replace": "Deum seipsum negare",
  "why": "PLATE n617: the archive e has a broken bar and looks like c; Google reads e clearly, and seipsos/seipso print plainly nearby. TEI c is not the intended letter. Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1181",
  "find": "amore principatus,\net accepit",
  "replace": "amore principatus;\net accepit",
  "why": "PLATE n629 (verified by the sweeper): semicolon after principatus; Google coarse (comma-like). Letter-sweep (E8)."
 },
 {
  "work": "9184 Versio operum S. Dionysii (PL 122)",
  "col": "1188",
  "find": "valentem contristari, et fatigari",
  "replace": "valentem contristari et fatigari",
  "why": "PLATE n632: no comma between contristari and et (the gap is clear); Google cut off at that spot. Letter-sweep (E8)."
 }
]
```
