# 7775 *Interpretatio Topicorum Aristotelis*: pending TEI patches

Faults found after stint 1 chunked and stamped the work. Not applied (later stints may not re-chunk or re-stamp). The English renders
the reading named below; the crux is in `src/english/7775/cruces.md`. Later stints append below under their own heading.

## Stint 2 (C10, chunks 0003–0005, cols 918A–924B), read at the plate 2026-12-04

| idno | col | chunk / sentence | TEI reads | our scan (first printing) | second printing | kind |
|---|---|---|---|---|---|---|
| 7775 | 0923B | 0005 / p3 s1 | `et nulla valuptas bonum;` | `valuptas`, clean type (p467 left col., 300 + 600 dpi) | `voluptas` (w2 p456 left col.) | **E11** (PL 64): our scan's reading is a non-word and the TEI copies it; the construing reading is printed in the second printing. Patch TOWARD the second printing; no marker. |

Suggested patch (for `data/tei-patches/7775.json` at the next re-chunk; the `find` string occurs once in `sources/pl/tei/7775.xml`,
on one line):
- `col` = `0923B`, `find` = `et nulla valuptas bonum;`, `replace` = `et nulla voluptas bonum;`, `why` = "E11 printing difference (PL 64):
  our scan raw/scans/pl064/pl064.pdf p467 col. 923B prints the non-word 'valuptas' (clean type, read at 300 and 600 dpi) and the TEI
  follows it; the second printing raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf p456 prints 'voluptas', as both printings do for
  the same word three more times in the sentence. Patched toward the construing printing; no [sic:]."
