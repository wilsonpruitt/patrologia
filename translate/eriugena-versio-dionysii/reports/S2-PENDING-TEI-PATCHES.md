# PENDING TEI PATCHES, 9184 (stint S2, chunks 0010–0013): for the coordinator to merge into `data/tei-patches/9184.json`

Format as `data/tei-patches/9180.json` (`work`, `col`, `find`, `replace`, `why`). Stint S2 may not write `data/*`, so the patches are filed here. Each `find` was checked to occur exactly once in `sources/pl/tei/9184.xml` (the TEI has line breaks where shown as `\n`). Readings were made on the archive copy (`patrologiaecurs113unkngoog`) and on Google Princeton `YkVOAAAAYAAJ`, PA<odd col>.

⚠ **Patch 3 moves two S3 anchors.** S3's rows for n573 VL 4 and NOTA c (`data/plate-notes/9184.tsv`) are anchored on `ut ait theologus, (4)` and `ut ait theologus, (c)`. Once the Hebrew is restored, the keys follow the Hebrew word, and the plate prints them in the order 4 then c. Both rows then need the anchor `ut ait theologus, הגלגל (4)` / `(c)`, and the injected order becomes `[vl: 4] [fn: c]`. The English (0013) already has the Hebrew word, with the `[nt:]` for c after it. Until the patch lands, the Latin and the English differ by that one word.

```json
[
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1060B",
  "find": "virtute relinquuntur ultima.\nMedia",
  "replace": "virtute relinquuntur ultimi.\nMedia",
  "why": "PLATE READ n568 + Princeton PA1059: ultimi on both copies (the t is broken on the archive copy, 'ul'imi'); masculine plural, as the Greek οἱ τελευταῖοι. English 'the last' either way. Stint S2."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1068C",
  "find": "transeundem in sanctam rescrationem",
  "replace": "transeundum in sanctam reserationem",
  "why": "PLATE READ n572 + Princeton PA1067: both copies print 'transeundum' and 'reserationem' (TEI e/u and c/e are OCR confusions). Stint S2."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1070A",
  "find": "ut ait theologus,   .",
  "replace": "ut ait theologus, הגלגל.",
  "why": "PLATE READ n573 + Princeton PA1069: the plate prints the Hebrew word (pointed; the points are not reproduced here) after 'theologus,', followed by keys 4 and c. The TEI drops the word and leaves the spaces. S3 reported the drop. Stint S2."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1070B",
  "find": "fecimus memoriam: respondemus",
  "replace": "fecimus memoriam ? respondemus",
  "why": "PLATE READ n573 + Princeton PA1069: a question mark on both copies, set with Migne's French space. The question ('quomodo non … fecimus memoriam?') wants it. Stint S2."}
]
```

**Not patched (E12, the plate's own):**
- **1065C *ignis pro rietatem*.** Both copies print *pro*, then a dropped or worn sort (a comma-like mark on Princeton, a point on the archive), a gap, and *rietatem*. The *p* is missing on the plate itself. The English gives the sense "property", and the crux is in `cruces-S2.md`. If the coordinator prefers the TEI to read as a word, the patch would be `ignis pro rietatem` → `ignis proprietatem`. But that would be a correction of Migne, not of the digitization, so I have not filed it.
- **1067D *angustae libertatem*.** Both copies print *angustae*. The Greek (στενοχωρίας … ἐλευθερίαν) and the *Expositiones* lemma ("freedom from straits") point to *angustiae*. The word stands, and the English gives "freedom of the strait", with a crux.
- **1067D *oppositionem*.** Both copies print it. The *Expositiones* lemma (9180 chunk 0034) reads *appositionem*, and the Greek is προσθήκην. The English follows the plate, and a `[gr:]` is placed there.
- **1068B *aëris*.** The diaeresis prints on the archive copy (the Princeton line is too faint to tell). It stands, and a `[gr:]` is placed there.
