# Brief: Boethius Tier D, D3 *De musica libri quinque* (text 7748, work 2755), PL 63.1167C–1300B. THE LAST BOETHIUS WORK

Written 2026-12-23 (Opus orchestrator) after all 67 pages were opened and every table, diagram and foot note counted. ✅ **Wilson 2026-12-23: "yes on all"** (rulings A and B as
recommended; Opus, ≈6M). 34,158 words (TEI), 35 chunks (dry chunk, 35,146 with heads, 476 column marks). Five books, 116 chapters.
It runs exactly as D2 did: `data/briefs/BOETHIUS-D2-BRIEF.md` and `translate/boethius-d2/{RUN,STINT}.md` are binding wherever this brief is silent.

## What the TEI lacks (orchestrator's count, 208 printing, 150 dpi; stint 1's inventory at 400 dpi is the authority)
**1. ≈390 lettered foot notes** (*a, b, c …*, restarting on each page; 65 of 67 pages have them, up to 15 on one). They are the marginal readings of Glareanus's edition, as Migne
says at 1167 (*Quae in margine Glareani editionis e regione textus notata sunt, nos ad columnarum nostrarum calcem exscripsimus*): nearly all a word or two (*b Sensibilibus. d Est non
legitur.*), a few in his own voice (1220 *f Henrici Glareani additio*; 1250 *c … Sed haec lectio non placet Glareano*; 1287 *f*, on *asciculum*). Daggers too at 1239–1242. Layer `vl` in
`data/plate-notes/7748.tsv` (9180, 9184 are the models): raised key read in the text, note at the foot. ALL of them (project rule).
**2. ≈151 tables and diagrams: 39 tables + 112 diagrams** (allow ±12), and they are harder than D2's:

| cols | tables | diagrams | |
|---|---|---|---|
| 1167–1198 (Bk I–II.4) | 1 | 25 | hand-lettered arcs; the seven string diagrams 1183–1188 |
| 1199–1222 (Bk II) | 26 | 18 | number strips, stepped triangles, six-figure numbers |
| 1223–1246 (Bk III) | 1 | 32 | the densest: hand-lettered, up to 30 arcs in one (1236) |
| 1247–1258 (IV.1–5) | 2 | 15 | |
| 1259–1282 (IV.5–16) | 7 | 10 | **page-wide tables of the monochord** (1265–1266, 1267–1268, 1269–1272) and the **two tables of musical signs** (1279–1282) |
| 1283–1300 (IV.17–V.18) | 2 | 12 | two music staves (1291), pipes and strings (1293–1294) |

**3. ≈30 musical signs in the running text** (1251C–1252D, IV.3) and the tone signs of IV.6 (1259–1260). The text describes each in words (*Z non integrum et tau jacens*) and then PRINTS it; our TEI has
a blank (or a bare *T*). The witness lacks some and misprints others: both printings, 600 dpi.
**4. Printed matter by Glareanus and Migne's editor, partly in the TEI:** *Ad lectorem* (1295), *Glareanus ad lectorem* (1296–1297), *Pinxissem …* (1220) and *Haec ultima figura …* (1178) are there;
*Quae hic luto tribus figuris …* (1259), *Diapason totius distantiae …* (1265–1266) and *Henrici Glareani speculatio* (1271) are not: they go in as captions of their figures.
⚠ Two `<LACUNA>` tags in the TEI (1240D–1241C, 1259D): the words inside are kept by the chunker; stint 1 checks both places at the plate.

## ✅ RULED (Wilson 2026-12-23, both as recommended)
**A. The musical signs in the sentences.** Recommended: each is shown as a small tracing of the printed sign, in its place in both columns (new inline marker `[sg: sNN]`, one small addition to the page builder,
verifier, raw-marker scan and lookup). Unicode has some ancient notation, but Migne's sorts are makeshift and a typed character would be our interpretation.
**B. The two tables of signs (1279–1280, 18 strings × 8 modes, two signs each; 1281–1282, the stair of modes).** Recommended: tracings, with modes and string names given as text in both languages and the signs left to the
tracing. Transcribing ≈500 worn signs one by one would cost much and be guesswork in many cells. The page says so.
Not in question (existing rules): all lettered notes recovered; *18 [read 81]* for misprinted numbers; tables transcribed, diagrams traced.

## The copies
- **BASE = 208** (`raw/scans/pl063-w2/patrologiaecurs208unkngoog.pdf`), PDF page = (col + 7)/2, pp. 587–653, corners seen on every page. **Witness = `raw/scans/pl063/pl063.pdf`, (col + 11)/2** (seen at 1167, 1207, 1269, 1279).
  204: (col + 19)/2 (seen at 1167). Calibrate on every page. The printings differ in heads (1167 *Musicam* / *Musica*), numbers and signs. That 208 is the TEI's copy text here too is to be CONFIRMED by stint 1.
- Column marks: descents at 1174, 1177, 1190, 1195, 1208, 1229, 1245, 1285 and bare or missing marks (1253, 1265, 1272, 1281, 1286, 1299): most are full-width figures or book openings. Stint 1 gives each a verdict. Headers
  misprinted by Migne: 1268 as *1663*, 1290 as *1270*, 1281 as *1231*.
- **Misprinted numbers are many.** Seen in passing in 208: 1200D (*6, 5, 25* under 9, 6, 4 for 9, 15, 25), 1203A *28* for 27, 1203B *27 · 27* for 27 · 36, 1269–1272 *4068, 372, 2034, 5194, 6832* for 4608, 3072, 2304, 5184, 5832. Every table row gets
  a rule in `7748.rules.tsv` and `scripts/check-arith-tables.py 7748` must end with 0 problems. The monochord numbers are fixed by the text of IV.5–10.

## Vocabulary
D2's §0 (`src/english/7746/cruces.md`) binds entire, "Music (D3 inherits)" above all: *symphonia, consonantia, harmonia*; diatessaron, diapente, diapason, bis diapason (never fourth, fifth, octave); epogdous, tone; *ratio* never "ratio"; *potestas* power,
*potentia* potency; *thou*. Stint 1 fixes the rest for the whole work before anything is translated: *musica mundana / humana / instrumentorum*; *cantilena, melos, modulatio, concinentia, aequisonus, emmelis, ecmelis*; *vox* against *sonus* against *phthongus*;
*acutus / gravis, acumen / gravitas, intendo / remitto*; *nervus* string, *chorda* chord; *genus* (*diatonum, chroma, enharmonium*); *semitonium majus / minus, apotome, diesis, limma, comma, schisma, diaschisma*; *modus, tropus, tonus*; *regula* (the monochord's ruler),
*magada*; the fifteen strings (*proslambanomenos … nete hyperboleon*) in roman, spelled as our Latin prints them. The ones that also occur in 7745–7764 keep those renderings.
The Spartan decree (1169D–1170A) is Laconian Greek: read letter by letter in both printings, carried as printed, with the English of it in the form the project already uses for a long Greek quotation; Boethius's own summary follows in Latin.
The published English translation is in copyright: never consult, quote or echo it.

## Stints (≈14, Opus)
- **1a (setup, cols 1167–1222)** and **1b (setup, 1223–1300, then chunk + stamp ONCE):** maps, anchors, all notes to the tsv, all figures (tsv with `scan` column, traces VIEWED, tables from both printings, English twins, rules, arithmetic), inline signs, patches with
  paragraph splits so each figure stands at its words, glossary. ⚠ Figures AND notes are injected before stamping: check that the note injector and the figure injector do not disturb each other on a scratch chunking first. **Orchestrator first:** the `[sg:]` marker, with the usual
  byte-identical regression on 7746, 7764, 9180.
- **2–13:** ≈2,700–3,200 words each at chunk boundaries (0001–0002 with 0000, 0003–0004, …), D2's STINT.md plus: every `[vl:]` note checked at the page and carried in the English (the variant stays Latin, italic).
- Then fold, **two blind readers** (split at 0016/0017) who also work every number, fixes, local build, preflight, DRAFT About. **Stop there: deploy gets its own OK.**

## Estimate
D2 measured: translating stints 101K per 1,000 words, setup 0.69M for 124 figures, blind read 0.51M.
Text 35.1K words ≈ 3.5M · setup of 151 harder figures ≈ 1.1M · ≈390 notes, recovered, placed and carried ≈ 0.5M · signs ≈ 0.1M · blind read ≈ 0.6M · fold and fixes with the orchestrator.
**≈6M; plan on 5.5–7M.** The figures and notes are the soft part: after 1b the orchestrator reports the burn; if setup has passed 2M, stop and tell Wilson.
