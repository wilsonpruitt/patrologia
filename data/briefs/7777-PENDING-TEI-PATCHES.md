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
