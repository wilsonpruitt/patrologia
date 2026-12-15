# 11577 Walter of St Victor, *Contra IV labyrinthos* (excerpts): pending TEI patches (stint S6, chunks 0010–0013)

These are sites where this stint read the column at the plate in BOTH PL 199 copies and Migne's type differs from our Corpus Corporum twin:
- **a** = `patrologiaecurs145unkngoog.pdf` pp. 599–605, the 1855 printing and the copy our TEI follows.
- **b** = `patrologiaecurs10unkngoog.pdf` pp. 597–603, the 1860 printing.

The pages were read at 300 dpi, corners first. The English already renders the plate. Do not edit from here: the orchestrator merges these into `data/tei-patches/11577.json`. Each find string was checked against `sources/pl/tei/11577.xml` (the TEI has hard line breaks inside some finds, shown as `\n`) and matches exactly once.

## 1160D: the second `1160C` pb is **1160D** on the plate (anchor patch, NOT applied)
- **Plate:**
  - a p. 599 sets the marginal **D** in the gutter beside the line `homo; vel, Christus et Petrus sunt homines. Alii`, which is the line the TEI's second `<pb n="1160C"/>` precedes.
  - b p. 597 sets D one line lower, beside `dicunt, in quorum opinione` (b's setting differs slightly).
- **Proposed:** find `Petrus est\n<pb n="1160C"/>\nhomo; vel,` and replace with `Petrus est\n<pb n="1160D"/>\nhomo; vel,`. Unique.
- **English:** per the brief, 0010 carries `[1160C]` verbatim. If this patch is applied, re-chunk and the English anchor follows.

## 1161A: stray `?` in an italic before the locator
- **Plate (a, b):** `(C. 2.) « Quaeritur`. There is no question mark.
- **Proposed:** find `<hi>? <note>(C. 2.)</note>\n          </hi>` and replace with `<note>(C. 2.)</note>`.
- **English:** 0010 p31 carries `[n: (C. 2.)]` with no `?` or italic. This is why verify warns "question marks 4 EN vs 5 LA" on 0010.

## 1161D: `eum` in our twin, **`cum`** on the plate
- **Plate (a, b), clean:** `Eadem ratione cum dissimiliter dicatur homo`.
- **Proposed:** find `Eadem ratione eum dissimiliter` and replace with `Eadem ratione cum dissimiliter`.
- **English:** 0010 p33 s3 reads "since *man* is said dissimilarly".

## 1163A: `est` in our twin, **`et`** on the plate
- **Plate (a, b):** `mortuus est Christus et non est mortuus`.
- **Proposed:** find `<hi>mortuus est Christus est non est mortuus</hi>` and replace with `<hi>mortuus est Christus et non est mortuus</hi>`.
- **English:** 0010 p35 s20 reads "*Christ died and did not die*".

## 1164C: `eum` in our twin, **`cum`** on the plate
- **Plate (a, b):** `nec quidquam cum corpore vel corpus gessit`.
- **Proposed:** find `nec quidquam eum corpore` and replace with `nec quidquam cum corpore`.
- **English:** 0011 p2 s4 reads "nor did anything with the body or the body".

## 1165A: `incorpore` in our twin, **`in corpore`** on the plate
- **Plate:** a breaks the phrase as `in | corpore` at the line end, and b sets `in corpore`.
- **Cause:** a fusion across the line break in the digitization.
- **Proposed:** find `nec incorpore\nfuit` and replace with `nec in corpore\nfuit`.
- **English:** 0011 p1 s17 reads "nor was it in the body".

## 1170B: `minustissimorum` in our twin, **`minutissimorum`** on the plate
- **Plate (a, b):** `id est minutissimorum corporum`.
- **Proposed:** find `minustissimorum` and replace with `minutissimorum`.
- **English:** 0013 p2 s1 reads "most minute bodies".

## 1170D: `substilius` in our twin, **`subtilius`** on the plate
- **Plate (a, b):** `licet nihil sit subtilius telis aranearum`.
- **Proposed:** find `substilius` and replace with `subtilius`.
- **English:** 0013 p2 s8 reads "subtler".

## Not patches (press variants a ≠ b, TEI = a: crux only)
- Capitula: item 9 `dialecticorum`/`dialectirorum`; item 10 `illorum,`/`.`; item 20 `opprimuntur,`/`.`; item 26 `sententia.`/`,`.
- 1161B: `natum ex est`/`natum est ex`.
- 1162A: `Praedicam.`/`,`.
- 1163B: `collige.`/`,`.
- 1164A: `violentiam,`/`.`.
- 1165C: `fabularum,`/`.`.
- 1166B: `habuisse`/`abuisse`.
- 1167A: `augustiamini` ×2 / `angustiamini`; `dilatatum est,` / no comma.
- 1167B: `a Deo. Creditis` / no stop.
- 1167C: `una persona, non sicut Petrus` / `una persona non sicut, Petrus`.
- 1169D: `[ad]` / `ad` without brackets.

Full list in `src/english/11577/cruces-S6.md`.
