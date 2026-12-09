# PENDING TEI PATCHES, 9184 (stint S1b, chunks 0004–0009): for the coordinator to merge into `data/tei-patches/9184.json`

Format as `data/tei-patches/9180.json` (`work`, `col`, `find`, `replace`, `why`). Stint S1b may not write `data/*`, so they are filed here. Each `find` was checked to occur exactly once in `sources/pl/tei/9184.xml`. Readings made on the archive copy (`patrologiaecurs113unkngoog`) and, where marked, on Google Princeton `YkVOAAAAYAAJ`.

⚠ Patch 1 touches the word in S1b's n558 VL 11 neighbourhood. The VL 11 anchor (`aestimamus (11), et quid ipsius unaquaeque`) was built to avoid the patched word, so it matches before and after the patch.

```json
[
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1039C",
  "find": "omnis lerarchiae aestimamus",
  "replace": "omnis Ierarchiae aestimamus",
  "why": "PLATE READ n558: the face's capital I, the glyph the digitization reads as I in every other Ierarch- on the page (S1a filed the same at 1039A). Stint S1b."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1045D",
  "find": "omnimo suum superexcellens",
  "replace": "omnino suum superexcellens",
  "why": "PLATE READ n561 + Princeton PA1045: omnino on both copies. Stint S1b."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1056D",
  "find": "Secundum vero, quae completur",
  "replace": "Secundam vero, quae completur",
  "why": "PLATE READ n566 + Princeton PA1055: Secundam on both copies (the feminine, resuming secundam [dispositionem] just before). Stint S1b."}
]
```

## Considered and NOT patched

| col | our TEI | plate | why not |
|---|---|---|---|
| 1043C | *quodomnium* | fused on the plate | the plate's own (E12) |
| 1050C | *sicsic* | *sicsic* | the plate's own |
| 1053C | *continentia circumligans* (no stop) | *circumligans.* | punctuation at a chunk end; the coordinator may add the stop (`find` "continentia circumligans\n</p>" is unique) |
| 1056C | *ut dictum est dispositionem* | archive *est,*; Princeton *est.* | the copies disagree on the mark |
| 1057B | *paticipatam* | *paticipatam* | Migne's misprint (E12) |
| 1059B | *anieperfectae* | *t* or *i* undecidable on both copies | one letter, no witness decides it |
