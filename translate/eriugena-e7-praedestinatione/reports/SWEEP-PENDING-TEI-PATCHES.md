# SWEEP-PENDING-TEI-PATCHES, 9179 (letter sweep of leaves n210-n256): for the coordinator to merge into `data/tei-patches/9179.json`

Format as `data/tei-patches/*.json` (`work`, `col`, `find`, `replace`, `why`). The sweeper may not write `data/*`, so they are filed here. **`data/tei-patches/9179.json` does not exist yet** (checked 2026-12-09), so these are the first patches for this text. Every `find` was checked by script to occur exactly once in `sources/pl/tei/9179.xml` **at the moment it is applied, applying the 46 patches below in the order listed** (each `find` is a raw XML string, newlines and `<hi>` tags included where the XML has them; the list is in column order except the two coordinator-ruling patches at the end). The patches do not overlap.

Evidence for each: `LETTER-SWEEP.tsv` (verdict P; the `why` names the strip). Every reading was made on the archive copy and the second witness (Google Princeton, `YkVOAAAAYAAJ`) consulted for each; where the archive scan is clipped at the right edge, the Google reading is the evidence (stated in `why`).

**Clear letter errors in the TEI** (the plate is distinct): *hamanaque/humanaque*, *Hiericonthino/Hierochontino*, *consituta/constituta*, *aufere/auferre*, *inesitabilesque/inevitabilesque*, *cum/eum* (ad eum), *nultus/nullus*, *seculus/secutus*, *eum/cum* (per hoc cum), *pariliter/pariter*, *substantia/substantiae*, *nonnulla/nonnullas*, *notis/notas*, *nec/non*, *praepugnatoribus/propugnatoribus*, *praedestionationes/praedestinationes* (Cap. II head, ruling 7). **Words in the TEI that the plate does not have (the Monitum):** two extra words *humillimaque eruditione* (n212_04) and four *de cetero meditaturum, nunquam* (n212_05); both re-checked by the sweeper at the plate: it prints "eruditissima humilitate et sanxit" and "libros nunquam lecturum". **Punctuation** (the rest): commas, stops, semicolons as the plate prints them. **Moderate confidence / judgement calls:** *Catholicae* and *Filius* (capitals, n211_03, n213_04); *omittendum.* (no stop on either copy, probably dropped type); *jactetur.* (the plate prints a round full stop where sense wants a comma: patched to the plate); *numquam* (the TEI has *nunquam* 14 times, this one place prints *numquam*); *se ipsam* (n249_07, archive clipped, Google shows no hyphen); *saec.* in the banner (the plate prints sec./sæc.).

Not patches (see `LETTER-SWEEP.md`): D rows (copies disagree, TEI stands), `?` rows (unreadable or undecidable), B rows (the plate's own misprints, the TEI has the intended form: *totem*, *indicandum*, *viraciter*, *quadririo*, *contrintent*, a stray comma before *praecipitia*), and artefacts of the strip text (not differences). **Optional, a `?` row, not in the JSON:** n250_01 TEI *liis,* where both copies print a damaged *h* (reads *lis*/*liis*): sense demands *his,* (find `in liis, quae nec ab eo sunt`, replace `in his, quae nec ab eo sunt`); the coordinator may accept it on sense.

```json
[
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "mirabile perfici gaudium,",
  "replace": "mirabile perfici gaudium;",
  "why": "n211_01 PLATE + Google: semicolon after gaudium (clear at 4x); TEI comma. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "ut integritate eorum substantia nullo",
  "replace": "ut integritate eorum substantiae nullo",
  "why": "n211_01 PLATE + Google: substantiae (ae digraph clear); TEI lacks the final e. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "et angelos ejus,\nnec",
  "replace": "et angelos ejus,\nnon",
  "why": "n211_01 PLATE + Google: non (clear at 3x); TEI nec. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "in quo ignem sentiret » .",
  "replace": "in quo ignem sentiret. »",
  "why": "n211_01 PLATE + Google: the full stop precedes the closing guillemet (sentiret. »); TEI has the order » . Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "adiecit, nonnulla,",
  "replace": "adiecit, nonnullas,",
  "why": "n211_02 PLATE + Google: nonnullas (final s). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "Scoti erroribus\nmederemur,",
  "replace": "Scoti erroribus\nmederemur",
  "why": "n211_02 PLATE + Google: no comma after mederemur (very tight spacing). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "suo loco notis",
  "replace": "suo loco notas",
  "why": "n211_02 PLATE + Google: notas. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "a catholicae",
  "replace": "a Catholicae",
  "why": "n211_03 PLATE + Google: capital C (taller than the c of cultoribus); line-initial smear, moderate confidence. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "fidei cultoribus ac praepugnatoribus",
  "replace": "fidei cultoribus ac propugnatoribus",
  "why": "n211_03 PLATE + Google: propugnatoribus (pro-, not prae-). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "olim errores,",
  "replace": "olim errores",
  "why": "n211_03 PLATE + Google: no comma after errores. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "penitus omittendum.",
  "replace": "penitus omittendum",
  "why": "n211_03 PLATE + Google: no mark after omittendum (wide space before Verum; probably dropped type, but both copies agree); moderate confidence. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "349",
  "find": "gratiam\npariliter",
  "replace": "gratiam\npariter",
  "why": "n211_04 PLATE + Google: pariter; TEI has an extra li. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "divina hamanaque",
  "replace": "divina humanaque",
  "why": "n212_02 PLATE + Google: humanaque (hu- clear at 4x). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "esse devotius offerenda;",
  "replace": "esse devotius offerenda,",
  "why": "n212_03 PLATE + Google: comma (tail clear). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "propheta intentando praedicit.",
  "replace": "propheta intentando praedicit,",
  "why": "n212_03 PLATE + Google: comma (clear at 3x). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "auream regulam ex\nHiericonthino",
  "replace": "auream regulam ex\nHierochontino",
  "why": "n212_04 PLATE + Google: Hierochontino. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "eruditissima humilitate humillimaque eruditione et",
  "replace": "eruditissima humilitate et",
  "why": "n212_04 PLATE (re-checked by the sweeper) + Google: the plate reads \"eruditissima humilitate et sanxit et docuit\"; the TEI has two extra words (humillimaque eruditione). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "Ciceronis libros nunquam de cetero meditaturum, nunquam",
  "replace": "Ciceronis libros nunquam",
  "why": "n212_05 PLATE (re-checked by the sweeper) + Google: the plate reads \"libros nunquam lecturum, quin epistola\"; the TEI has the extra words \"de cetero meditaturum, nunquam\". Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "351",
  "find": "devotus teneas,",
  "replace": "devotus teneas",
  "why": "n212_06 PLATE + Google: no mark after teneas. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "353",
  "find": "et licet jactetur,",
  "replace": "et licet jactetur.",
  "why": "n213_05 PLATE + Google: a round full stop (clear at 4x); the plate prints it, though sense wants a comma. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "353",
  "find": "Spiritus\nsancti interdicimus,",
  "replace": "Spiritus\nsancti interdicimus;",
  "why": "n213_06 PLATE + Google: semicolon (dot above comma, clear at 3x). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "353",
  "find": "Putas filius",
  "replace": "Putas Filius",
  "why": "n213_04 PLATE + Google: capital F (clear in both copies); moderate confidence. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "358",
  "find": "Conficitur inde,",
  "replace": "Conficitur inde;",
  "why": "n215_05 PLATE + Google: semicolon (raised dot over comma). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "358",
  "find": "artis utemur.",
  "replace": "artis utemur",
  "why": "n215_09 PLATE + Google: no full stop before Cum. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "360",
  "find": "nititur aufere.",
  "replace": "nititur auferre.",
  "why": "n216_03 PLATE + Google: auferre (TEI lacks one r). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "360",
  "find": "effectivaque causa consituta",
  "replace": "effectivaque causa constituta",
  "why": "n216_04 PLATE + Google: constituta (TEI lacks the t). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "367",
  "find": "pronuntiare praedestinationem",
  "replace": "pronuntiare praedestinationem,",
  "why": "n220_06 Google (archive clips the line at praedestinati): a comma after praedestinationem, clear on Google. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "370",
  "find": "necessarias inesitabilesque",
  "replace": "necessarias inevitabilesque",
  "why": "n221_08 PLATE (v clear; inevitabiles-/que) + Google: TEI has s for v. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "374",
  "find": "ad cum,",
  "replace": "ad eum,",
  "why": "n223_08 PLATE + Google: eum (TEI c for e). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "381",
  "find": "sentiuntur, et nunquam",
  "replace": "sentiuntur, et numquam",
  "why": "n227_05 PLATE (m clear on enlargement) + Google: numquam; the TEI normalises to nunquam (14 other nunquam in 9179 were not individually checked as they were machine-confirmed). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "382",
  "find": "numerandum inter\nbona,",
  "replace": "numerandum inter\nbona",
  "why": "n227_07 PLATE + Google: no comma after bona (line break after inter, next line begins bona quae). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "382",
  "find": "causa peccati et peccatum?",
  "replace": "causa peccati et peccatum.",
  "why": "n227_07 PLATE + Google: the italic heading ends with a period (peccatum.), not a question mark. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "382",
  "find": "uti potuit?",
  "replace": "uti potuit.",
  "why": "n227_08 PLATE + Google: period, not a question mark. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "399",
  "find": "mortem,</hi>,",
  "replace": "mortem</hi>,",
  "why": "n236_04 PLATE + Google: no comma between mortem and the note key b; only the comma after the key (TEI has two). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "401",
  "find": "extendere, nultus",
  "replace": "extendere, nullus",
  "why": "n237_01 PLATE + Google: nullus. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "403",
  "find": "operum eorum, seculus",
  "replace": "operum eorum, secutus",
  "why": "n238_06 PLATE (t enlarged) + Google: secu-/tus. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "407",
  "find": "non desererent;",
  "replace": "non desererent,",
  "why": "n240_05 PLATE (6x) + Google: comma, not a semicolon. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "413",
  "find": "mysteria Regni.",
  "replace": "mysteria regni.",
  "why": "n243_02 PLATE + Google: lower-case r. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "413",
  "find": "poenasque\npassuros,",
  "replace": "poenasque\npassuros",
  "why": "n243_03 PLATE + Google: no comma after passuros (wider gap before ut). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "414",
  "find": "contra naturam est.",
  "replace": "contra naturam est:",
  "why": "n243_10 PLATE + Google: a colon after est. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "426",
  "find": "CAPITULUM XVII.",
  "replace": "CAPITULUM XVII",
  "why": "n249_05 PLATE + Google: no full stop after XVII (CAPITULUM XVII). Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "426",
  "find": "in se ipsa, per seipsam,",
  "replace": "in se ipsa, per se ipsam,",
  "why": "n249_07 Google (archive clipped): per se / ipsam, two words, no hyphen; moderate confidence. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "436",
  "find": "CAPITULUM XIX.",
  "replace": "CAPITULUM XIX",
  "why": "n254_08 PLATE (zoomed) + Google: no full stop after XIX. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "438",
  "find": "per hoc eum",
  "replace": "per hoc cum",
  "why": "n255_10 PLATE (4x) + Google: cum. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "359",
  "find": "duas praedestionationes fieri",
  "replace": "duas praedestinationes fieri",
  "why": "PLATE n216 head of Cap. II (ruling 7) + Google PA359: the plate prints praedestinationes (praedes-tinatio-/nes); the TEI has praedestionationes. Letter-sweep (E7)."
 },
 {
  "work": "9179 De divina praedestinatione (PL 122)",
  "col": "347",
  "find": "<head>De praedestinatione</head>",
  "replace": "<head type=\"book-title\">JOANNIS SCOTI</head>\n        <head>De praedestinatione</head>\n        <head type=\"book-title\">LIBER</head>\n        <p><hi>Ad fidem codicis ms. S. Germani 1314 (olim 634) membran. saec. x, 4°, bibliothecae Regiae Parisiensis recognitus.</hi></p>",
  "why": "PLATE n210 title block (ruling 2) + Google PA347 (Regiae complete): the banner JOANNIS SCOTI / de praedestinatione / LIBER and the italic line \"Ad fidem codicis ms. S. Germani 1314 (olim 634) membran. saec. x, 4°, bibliothecae Regiae Parisiensis recognitus.\" are missing from the TEI. Markup (head type=\"book-title\", p/hi) is a PROPOSAL for the coordinator/chunker; the plate prints the date abbreviation as sec./sæc. (ae ligature), read as saec. Letter-sweep (E7)."
 }
]
```
