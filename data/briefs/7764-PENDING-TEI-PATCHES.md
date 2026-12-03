# 7764 · pending TEI patches (for the orchestrator to apply to `data/tei-patches/7764.json` and re-chunk)

## Stint 2 (A8b, 2026-12-02), chunks 0003–0005 (1329C–1340B)

Read at the plate on our scan `raw/scans/pl063/pl063.pdf` (PDF page = (column + 11)/2; corners read first on pp. 670–675) and, where
stated, on the second printing `raw/scans/pl063-w2/patrologiaecurs204unkngoog.pdf` (PDF page = (column + 15)/2; corners read on pp.
672–677). The English (`src/english/7764/0003.md`–`0005.md`) ALREADY follows the patched reading at each site below; the Latin twin
converges when these land. No marker was fired for any of them (E11 printing differences and digitization faults). Find strings are
copied from `sources/pl/tei/7764.xml` (line breaks as in the TEI). ⚠ Re-chunking shifts no `⟦p⟧`/`⟦s⟧` here (each patch is a word inside
a sentence), but re-run the sentence stamp only per the runbook's order.

```json
[
 {
  "col": "1331C",
  "find": "quod sint genera angulorum, et linaearum, et",
  "replace": "quod sint genera angulorum, et linearum, et",
  "why": "TEI 'linaearum' (a non-word); our scan p671 (300 dpi, clean) prints 'linearum'. Second printing not read at this word. Digitization; patched toward the plate; no marker."
 },
 {
  "col": "1332D",
  "find": "<p>Omnium autem summitatum in vintiundo duae",
  "replace": "<p>Omnium autem summitatum in vinciundo duae",
  "why": "E11: TEI 'vintiundo' (no word) follows the second printing p673 (clear); our scan p671 (300 dpi, clear) prints 'vinciundo' (archaic gerund of vincio, 'in binding'). Patched toward the construing printing; no marker. Crux S9."
 },
 {
  "col": "1333C",
  "find": "curiosi, totum philosophiae culmen innumerorum",
  "replace": "curiosi, totum philosophiae culmen in numerorum",
  "why": "Our scan p672 (300 dpi) sets 'culmen in-' at the line end and 'numerorum vi' on the next line; the TEI fused it to 'innumerorum', which does not construe with 'vi'. The English renders 'in the power of numbers'. A line-break fusion (CLAUDE.md, the hyphen class); second printing not read at this word. Orchestrator's call; no marker. Crux S12."
 },
 {
  "col": "1335A",
  "find": "et articulos in centenis et millenis. Multipliplicans",
  "replace": "et articulos in centenis et millenis. Multiplicans",
  "why": "E11: the second printing p675 sets 'Multipli-|plicans' (a doubling across the line break, 500 dpi, clear) and the TEI copied it; our scan p673 (300 dpi, clean) prints 'Multipli-|cans' = 'Multiplicans'. Patched toward the construing printing; no marker."
 },
 {
  "col": "1335C",
  "find": "quaestionarius et omnium podismal um quaestionum",
  "replace": "quaestionarius et omnium podismalium quaestionum",
  "why": "TEI 'podismal um' (a dropped letter and a space); our scan p673 (300 dpi, clean) prints 'podismalium'. Digitization; patched toward the plate; no marker."
 },
 {
  "col": "1336C",
  "find": "Enodatiusque cum dempnentorum minutorumque",
  "replace": "Enodatiusque cum de elementorum minutorumque",
  "why": "E11: TEI 'dempnentorum' (no word) follows the second printing p675 (500 dpi, clear: 'cum dempnentorum minutorumque'); our scan p673 (300 dpi, clear) prints 'cum de elementorum minutorumque'. Patched toward the construing printing; no marker."
 },
 {
  "col": "1339C",
  "find": "explicabis; quibus si summa basis vel 25 mataps",
  "replace": "explicabis; quibus si summa basis vel 25 pedes",
  "why": "E11: TEI 'mataps' (no word) follows the second printing p677 (500 dpi, clear: 'vel 25 mataps'); our scan p675 (300 dpi, clear) prints 'vel 25 pedes'. Patched toward the construing printing; no marker."
 }
]
```

Not patched (the TEI construes; the English follows it, crux only): 1330A *D F* (ours *D E*), 1333B *quos* (ours *quod*), 1339A *25*
(ours *23*), 1339B *se movendo* (ours *si*), 1340A *hypotemisae* (ours *hypotenusæ*), and the spellings listed in the cruces' stint-2 variant
table. 1333C *innumerorum* is in the list above as the orchestrator's call (crux S12).

## Stint 3 (A8c, 2026-12-02), chunks 0006–0008 (1340C–1352C)

Read at the plate on our scan `raw/scans/pl063/pl063.pdf` (PDF page = (column + 11)/2; corners read first on pp. 675–681) and on the
second printing `raw/scans/pl063-w2/patrologiaecurs204unkngoog.pdf` (PDF page = (column + 15)/2; corners read on pp. 678–683, p678's
worn). Every site below was read on BOTH printings. The English (`src/english/7764/0006.md`–`0008.md`) ALREADY follows the patched
reading. No marker fired. Find strings copied from `sources/pl/tei/7764.xml` (line breaks as in the TEI); each patch is a word inside a
sentence, so no `⟦p⟧`/`⟦s⟧` shifts.

```json
[
 {
  "col": "1342B",
  "find": "summas utrasque\nbasi et catheci comprobabis.",
  "replace": "summas utrasque\nbasis et catheci comprobabis.",
  "why": "E11: TEI 'basi et catheci' (a dative coordinated with a genitive; does not construe with 'summas utrasque') follows the second printing p678 (600 dpi: 'basi et catheci'); our scan p676 (300/400 dpi, clean) prints 'summas utrasque basis et catheti'. Patched toward the construing printing; no marker."
 },
 {
  "col": "1342C",
  "find": "<p>Num etiam quod Architae judicio in hoc eodem",
  "replace": "<p>Nunc etiam quod Architae judicio in hoc eodem",
  "why": "E11: TEI 'Num' (an interrogative in a declarative sentence: '... operae pretium duximus non esse praetermittendum.') follows the second printing p678 ('Num etiam', clear); our scan p676 (300 dpi, clean) prints 'Nunc etiam quod Archytae'. Patched toward the construing printing; no marker. (Our 'Archytae' spelling not adopted.)"
 },
 {
  "col": "1343B",
  "find": "aream reperiri constituit, non hanc sumpta est summam",
  "replace": "aream reperiri constituit, non hanc sumptam esse summam",
  "why": "E11: TEI 'non hanc sumpta est summam ... sed minorem posse contineri existimans' does not construe (a finite verb inside the accusative-infinitive of 'existimans', and 'sumpta' with 'summam'); it follows the second printing p679 ('sumpta est summam', clear). Our scan p677 (400 dpi, clean) prints 'non hanc sumptam esse summam'. Patched toward the construing printing; no marker."
 },
 {
  "col": "1348D",
  "find": "dictam nostrae institutionis regulam per si",
  "replace": "dictam nostrae institutionis regulam per se",
  "why": "Digitization: TEI 'per si' (does not construe: 'si ... per si multiplicaveris'); our scan p679 (400 dpi) prints 'per se' and the second printing p681 'per se' (the e worn, 600 dpi). Patched toward both printings; no marker."
 },
 {
  "col": "1350C",
  "find": "summam, et in 392 pervenitur, et hoc summa",
  "replace": "summam, et in 392 pervenitur, et haec summa",
  "why": "E11: TEI 'hoc summa' (no agreement) follows the second printing p682 ('et hoc summa', 600 dpi, clear); our scan p680 (400 dpi, clean) prints 'et hæc summa'. Patched toward the construing printing; no marker."
 },
 {
  "col": "1352A",
  "find": "palmum per quod dividerent id quod palmo esse\nminus",
  "replace": "palmum per quod dividerent id quod palmo esset\nminus",
  "why": "Digitization: TEI 'esse' (an infinitive inside the relative clause 'id quod palmo ... minus'; does not construe); our scan p681 (400 dpi) and the second printing p683 (600 dpi) both print 'esset'. Patched toward both printings; no marker."
 }
]
```

Orchestrator's call, NOT in the JSON (the English does not follow it): **1341C *iteritatis (sic)***. Our scan p676 prints Migne's own
*(sic)* after *iteritatis* (*iteritatis (sic) linea absque dubio perducat*); the second printing p678 and the TEI print *iteritatis linea*
with no *(sic)*. Both printings print the non-word. If wanted, patch `"find": "desiderant accedere, iteritatis linea absque dubio"`,
`"replace": "desiderant accedere, iteritatis (sic) linea absque dubio"` (col 1341C) and add *(sic)* after *iteritatis* in the English
(0006 p10 s1). Crux T5.

Not patched (the TEI construes; the English follows it, crux only; see the stint-3 variant table in the cruces): 1341C *hanc vestigia*
(ours *hinc*), *cautissima* (ours *cautissime*), 1341D *Hunc vero* (ours *Nunc*), 1341D *23 abstuleris* (ours *25*), 1342A *Idem de eodem*
(ours *Item*), *et aliis* (ours *ex*), 1343C *colligeret* (ours *colligere*), *basis 20* (ours *28*), 1344A *25* and *84* (ours *23*, *85*),
1344C *latitudinem* (ours *latitudine*), 1345D *professio* (ours *processio*), *De rhombon* (ours *De rhomboide*), 1346A *reserabimus* (ours
*reseramus*), 1346C *adinveniendo* (ours *adveniendo*), *quot* (ours *quod*), 1347A *hos … 108* (ours *hoc … 107*), 1348D *De hennagono*
(ours adds *(enneagono)*), 1349B *370* (ours *770*), 1350B *De hemicyclo* (ours *emicyclo*), *habeas* (ours *habens*), 1351B *700* (ours
*790*), 1352A *geometricae* (ours *geometrae*), *De minutiis rubrica.* (printed only in the second printing).

## ✅ APPLIED 2026-12-02 by the orchestrator: every entry above in data/tei-patches/7764.json (1341C *(sic)* deliberately not); see cruces "Orchestrator: held fixes applied".
