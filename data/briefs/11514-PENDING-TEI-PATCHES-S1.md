# 11514 pending TEI patches: stint S1 (chunks 0000–0003, cols 1423A–1453B)

Filed under the brief's misprint rules (RUN "RULING W2 WITHDRAWN", R2/R5). Page numbers are cur/ours PDF pages (u0 PDF = +2;
s262 = +73 from col 1427; s262 p803/804 = cols 1423–1426). "TEI now" is our Latin twin as prep left it
(`data/tei-patches/11514.json` applied). Nothing here has been applied: S1 wrote no shared file.

## A. Migne's type in both printings (s262 carries it too): patch TEI → plate, English marker per R5

| where | TEI now | plate | s262 | marker in the English | note |
|---|---|---|---|---|---|
| III 31 (col 1432D, chunk 0001, the row before `[1433A]`) | *Frondis, floris, nucis, roris,* | *Fondis* (p736: u0 p738 and cur p736 at 600 dpi; ours) | *Fondis* (p809) | `[sic: *Fondis*]` "Of leafage" | **patch needed**: find *Frondis, floris* → *Fondis, floris*. Until applied, verify-english fails 0001 (`[sic:]` not verbatim in the twin) |
| VIII 19 (col 1448A, chunk 0003 p75) | *O quam felix quam festiva* | *æstiva* (p745 R: u0 p746 and cur p744 at 600 dpi; ours) | *estiva*, with a widened space before it (p817, 600 dpi): no *f* in either printing | `[cj: *aestiva*; read *festiva*, "festive"]` after "how summery" | **patch needed**: *quam festiva* → *quam aestiva* (TEI's ae spelling). RULING T2-2: real word; it misleads (Adam wrote *festiva*), so the cj fires. Until applied, verify-english fails 0003 (cj word not in the twin) |
| I intro (col 1423B, chunk 0000) | *unusquisquam* | *unusquisquam* (p732: u0 p734, cur p732 at 600 dpi) | *unusquisquam* (p803) | `[sic: *unusquisquam*]` "anyone" | **no patch needed** (TEI = plate); evidence on file |
| III intro (col 1431, chunk 0001) | *laeta* | *læta* (p736: u0 p738, cur p736 at 600 dpi) | *læta* (p809) | `[cj: *laeta*; read *laesa*, "injured"]` | **no patch needed** (TEI = plate) |
| III 39 (col 1433, chunk 0001) | *virgo* | *virgo* (p737: u0 p739, cur p737 at 600 dpi) | *virgo* (p810) | `[cj: *virgo*; read *virga*, "rod"]` | **no patch needed** (TEI = plate) |
| II:42 note (chunk 0000) | (note text) *Apocalysi* | *Apocalysi* (600 dpi u0, cur) | *Apocalysi* | **none: ruling N1** (no marker inside `[nt:]`); rendered by sense, recorded in `cruces-S1.md` NOTES | plate-notes row already = plate |

## B. Plate clean, construes, differs from TEI: patch TEI → plate

None new in this range. The prep's own B-class patches in 0000–0003 were checked against s262 and stand, including T2 B12
(*Fide duo populi.*, s262 *Fide, duo*) and T2 B13 (*liquore.*, s262 *liquore,*): clean pointing that construes.

## C. ⚑ REVERT recommended: a prep patch that R2 now classes as a plate-only misprint

| where | TEI now (prep patched) | plate | s262 (= TEI's copy-text) | proposed | English |
|---|---|---|---|---|---|
| I intro (col 1423B, chunk 0000) | *creberrima. et* (T1 B9 / RULING T1-4) | *creberrima. et* (full stop before lower-case *et*; u0 600, ours 300) | ***creberrima, et*** (p803) | revert to *creberrima, et*: a stop before lower-case *et* in mid-sentence is a misprinted point, and s262 corrects it (R2 plate-only) | already has the comma ("very frequent, and of all the most used") |

## D. For the coordinator (not patches)

- **II:34 and VI:33 — two plate eye-skips inside Clichtove's notes**, both restored in s262 (II:34: *quod nullæ sacri illius
  corporis reliquiæ aut vestigia, in loco …*; VI:33: *resurrectionis gloriam. Ipsa etiam Christi caro*). The English follows
  s262 (the T8-1 class). The `[cl:]` rows in `data/plate-notes/11514.tsv` carry the plate's short text, so Latin and English
  disagree there by design until the coordinator decides whether the rows take s262's words. II:34 adds a negation (*nullæ*) the
  Latin twin lacks: the 0000 notes count is LA 18 / EN 19 for that reason alone.
- **VIII:53 *sanctific…t*** (T2-1 OPEN): s262 p818 prints ***sanctificat***. The row may now read *sanctificat* (s262 witness).
- **IX:29 *liganti*** (plate; *ligandi* meant): not checked in s262 at this word; plate-notes row = plate; rendered by sense.
- **11328 ⟦p9⟧ *enerabili*** (PL 185 leaf 282, one witness): non-word in plate and TEI; no second copy on disk covers col 569, so
  no marker; crux only in `src/english/11328/cruces-S1.md`.
