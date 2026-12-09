# PENDING TEI PATCHES, 9184 (stint S1a, chunks 0000–0003): for the coordinator to merge into `data/tei-patches/9184.json`

Format as `data/tei-patches/9180.json` (`work`, `col`, `find`, `replace`, `why`). Stint S1a may not write `data/*`, so they are filed here. Each `find` was checked to occur exactly once in `sources/pl/tei/9184.xml`. Every reading was made on the archive copy (`patrologiaecurs113unkngoog`) and on Google Princeton `YkVOAAAAYAAJ`, and the two agree at every site.

```json
[
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1023",
  "find": "<head>Versio operum S. Dionysii</head>\n\n<table>",
  "replace": "<head>Versio operum S. Dionysii</head>\n<head type=\"book-title\">JOANNIS SCOTI VERSIO OPERUM S. DIONYSII AREOPAGITAE.</head>\n\n<table>",
  "why": "TEXT LOST FROM THE DIGITIZATION (E13 heads ruling; the 9180, 21405 and 9174 banner precedents). Plate n550 (cols 1023/1024) prints the banner JOANNIS SCOTI / VERSIO / OPERUM S. DIONYSII AREOPAGITAE. at the foot of the page, below the end of the preceding work, with the A–H sigla table under it. Kept as a second head UNDER Corpus Corporum's own head, as in 9180. NOTE: the plate prints the same banner a second time at 1029/1030 (n553) over the PRAEFATIO, where our TEI already has it. That one is the chunk-0002 head. Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1025",
  "find": "Joanne Scoto, Operam S. Dionysii",
  "replace": "Joanne Scoto, Operum S. Dionysii",
  "why": "PLATE READ n551 + Princeton PA1025: Testimonium III head prints Operum, as head I does. Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1025",
  "find": "et nostro debuit udicio approbari",
  "replace": "et nostro debuit sudicio approbari",
  "why": "PLATE READ n551 + Princeton PA1025: both copies print sudicio, which is Migne's wrong or broken sort for judicio. Our digitization dropped the letter and so made a different non-word. This patch takes the digitization TO THE PLATE and nothing further. English 'judgement' under E12, no [sic:]. COORDINATOR'S CALL: file it, or decline and leave udicio (it changes no English). Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1027",
  "find": "qul hunc ardentem",
  "replace": "qui hunc ardentem",
  "why": "PLATE READ n552 + Princeton PA1027: qui on both copies. Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1028",
  "find": "imperitus apposni,",
  "replace": "imperitus apposui,",
  "why": "PLATE READ n552 + Princeton PA1027: apposui on both copies. Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1028",
  "find": "in calce sni siguum vivificae",
  "replace": "in calce sui signum vivificae",
  "why": "PLATE READ n552 + Princeton PA1027: sui signum on both copies. Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1039A",
  "find": "caelestium lerarchiarum et imitationem",
  "replace": "caelestium Ierarchiarum et imitationem",
  "why": "PLATE READ n558 + Princeton PA1039: the face's capital I, the same glyph that the digitization reads as I in every other Ierarch- of this page. Stint S1a."},
 {"work": "9184 Versio operum S. Dionysii (PL 122)", "col": "1039A",
  "find": "materiali, manuductione utatur",
  "replace": "materiali manuductione utatur",
  "why": "PLATE READ n558 + Princeton PA1039: no comma after materiali on either copy. Stint S1a."}
]
```

## Not filed: the coordinator to decide

1. **The capitula of CH (1035–1036).**
   - Our TEI scrambles the fifteen capitula into fragments, with eleven residual `[1035]` anchors and a `[1036B]`.
   - The plate prints them in order: I–IX in col 1035 and X–XV in col 1036.
   - The English (0003) follows the plate order and keeps every anchor in the Latin's sequence at the fragment joins.
   - A clean fix would replace the whole capitula block in the TEI. That is a large patch, and it removes anchors, which hard rule 1 protects. Not filed. The ruling belongs to the coordinator, because it touches the column-anchor sequence.
2. **Work start.**
   - The sigla block and the first banner are on col 1023/1024 (n550), not 1025. If the work's citation range should begin at 1023, that is a `works.json` or CHUNKS change.
   - No `[1023]` or `[1024]` anchor exists in our TEI, so the banner patch above sits in front of the first `[1025]`.
3. **Sites left as they are** (the plate's own; E12; cruces only): *quailtate* (1025), *ab nominibus* (1027), *o a* / *ora* (1036, cap. XV: the TEI construes and the plate does not), *potentates* (1037D; `[gr:]`), cap. III numeral printed *II.*
