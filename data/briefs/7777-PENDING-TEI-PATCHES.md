# 7777 · pending TEI patches (for the orchestrator to apply to `data/tei-patches/7777.json` and re-chunk)

## Stint 2 (C9b, 2026-12-04), chunks 0002–0004 (77B–86A)

These were read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 42–46). They
were also read on the second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on
pp. 43, 45, 46, 47). The English (`src/english/7777/0002.md`, `0004.md`) ALREADY follows the plate at each site below. The Latin twin
converges when these patches land. No marker was fired for either site: the English is the same either way. Each find string is copied
from `sources/pl/tei/7777.xml`, with line breaks as in the TEI, and occurs exactly once there. ⚠ Each patch touches a single word or
point inside a sentence, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0081D",
  "find": "speciem sine genera et differentia",
  "replace": "speciem sine genere et differentia",
  "why": "TEI 'sine genera' (ablative required after 'sine'). Our scan p44, col. 81D, read at 600 dpi, prints 'sine genere'; the second printing w2 p45 also prints 'sine genere'. Digitization fault; patched toward both printings; no marker. Crux 7777 stint 2 no. 1."
 },
 {
  "col": "0083A",
  "find": "divelli nequeant aut,\nseparari, aut si",
  "replace": "divelli nequeant aut\nseparari, aut si",
  "why": "TEI has a comma after 'aut' that neither printing sets: our scan p45, col. 83A, prints 'divelli nequeant aut | separari,', and w2 p46 prints 'nequeant aut | separari,aut si'. Punctuation only (digitization); no marker. Crux 7777 stint 2 no. 2."
 }
]
```

## Stint 3 (C9c, 2026-12-04), chunks 0005–0008 (86B–95B)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 46–51) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 47–52). Both
sites are E11 cases: our scan prints the same non-word as the TEI, and the second printing prints the word that construes. Under E11 as
extended to PL 64, the TEI is patched TOWARD the construing printing. The English (`src/english/7777/0007.md`) ALREADY renders the
construing word at both sites, with no marker. Each find string is copied from `sources/pl/tei/7777.xml` and occurs exactly once
there. ⚠ Each patch touches a single word inside a sentence, so a re-chunk shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0091C",
  "find": "cum supponitur illice species fit",
  "replace": "cum supponitur illico species fit",
  "why": "E11 (PL 64): our scan p49, col. 91C, prints the non-word 'illice' (as the TEI); the second printing w2 p50 prints 'illico'. Patched toward the printing that construes; no marker. Crux 7777 stint 3 no. 9."
 },
 {
  "col": "0091D",
  "find": "significemus evemplo, hoc modo",
  "replace": "significemus exemplo, hoc modo",
  "why": "E11 (PL 64): our scan p49, col. 91D, prints the non-word 'evemplo' (as the TEI); the second printing w2 p50 prints 'exemplo'. Patched toward the printing that construes; no marker. Crux 7777 stint 3 no. 10."
 }
]
```

## Stint 4 (C9d, 2026-12-04), chunks 0009–0011 (95B–102B)

Read at the plate on our scan `raw/scans/pl064/pl064.pdf` (PDF page = (column + 7)/2; corners read first on pp. 51–54) and on the
second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf` (PDF page = (column + 9)/2; corners read on w2 pp. 52–55). Both are
digitization faults: BOTH printings print the patched reading and only the TEI differs. The English (`src/english/7777/0010.md`,
`0011.md`) ALREADY follows the plate at each site, with no marker. Each find string is copied from `sources/pl/tei/7777.xml` and occurs
exactly once there (checked with `grep -o … | wc -l` = 1). ⚠ Each patch touches a single word or point inside a sentence, so a re-chunk
shifts no `⟦p⟧`/`⟦s⟧`.

```json
[
 {
  "col": "0099A",
  "find": "eum ordinem, collocavit quem",
  "replace": "eum ordinem collocavit quem",
  "why": "TEI has a comma after 'ordinem' that neither printing sets: our scan p53, col. 99A, prints 'in quo eum ordinem collocavit quem', and w2 p54 prints the same. Punctuation only (digitization); no marker. Crux 7777 stint 4 no. 2."
 },
 {
  "col": "0100A",
  "find": "propter obsecuritatem ejus",
  "replace": "propter obscuritatem ejus",
  "why": "TEI non-word 'obsecuritatem'. Our scan p53, col. 100A, prints 'propter obscuritatem ejus'; the second printing w2 p54 also prints 'obscuritatem'. Digitization fault; patched toward both printings; no marker. Crux 7777 stint 4 no. 3."
 }
]
```
