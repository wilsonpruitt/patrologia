# BUILD record — Pseudo-Dionysius, *De mystica theologia* (local build, 2026-12-08)

Page `/pg/3/de-mystica-theologia/` (site/pg/3/de-mystica-theologia/index.html); cruces `/cruces/pg/3/de-mystica-theologia/`. Local only: nothing committed, pushed or deployed.

## Chain, in order
1. `scripts/mt-tables.py` (new, work-specific): writes `verify/GREEK-DROPS.tsv` (12 Latin/band/locator lines), `verify/GREEK-BREAKS.tsv` (13 breaks: chapter titles, bodies, Cordier's § II p0500.4 and § III p0500.21), and appends 20 `MT-TABLES` rows to `verify/GREEK-PATCHES.tsv` (8 glued call glyphs and strays; 5 italic chapter titles; 3 italic Greek book titles at p0517.11/14/26). `GREEK-BANDS.tsv` unchanged (18 letters).
2. `checked/` edit (4 lines, logged in `verify/APPLIED.tsv`): the call glyph » removed at p0513.09, p0513.16, p0517.03, p0520.43, because `kt-to-site` locates note anchors from the raw line and the » made three notes (92, 99, 7) land on an earlier word.
3. `notes/result-1.jsonl` row for call 92: `anchorWord` «τὸ» -> «αὐτὸ τὸ» (the call follows the second τὸ of the line). `notes/place.py`: 35 placed, 0 unplaced.
4. `kt-to-site.py dionysius-mt` -> mark-sentences (18 paragraphs, 32 sentences) -> `DEDUP_LABELS=1 WIDE_PARA=1` align-sentences (18/18 paragraph groups sentence-level, 100%) -> verify-english-pg OK -> plate-gate OK (0 markers, 9 reads) -> build-work-page-pg (9 column blocks: 997, 1000, 1001, 1025, 1032, 1033, 1040, 1045, 1048) -> index-work-pg (32 cruces) -> build-site -> build-lookup-grc -> preflight 13/13 exit 0; scan-raw-markers clean (234 pages).
5. Data: registry entry (pg-works.json, no englishState, citRange "PG 3, 997–1048"), author bio "Pseudo-Dionysius the Areopagite", `work-about.json` `pg:dionysius-de-mystica-theologia` (DRAFT), DRAFT line in build-landing RECENT, plate-reads.json (9 pages), `data/polarity/dionysius-de-mystica-theologia.json` (98 sites read, 1 fix).

## Shared-script changes (kt-to-site.py only; every other work byte-identical)
- `CONF['dionysius-mt']` (prefix mt, cmap pg003, editor Cordier, `xml=None`, `before_noital=True`).
- Guard in `latin()`: `if not C.get('xml'): return ''`; guarded branch writing an empty "No Latin twin" comment file. (No djvu coordinate XML exists for PG 3.)
- Guard `before_noital`: strips `*` from the 8-word context quoted in cruces (a window can cut an italic run in half and the lone `*` mis-paired with the note's own italics).
- Proof: Mystagogia rebuilt with the original and the new script; greek, english and pg-latin trees `diff -r` identical.

## Checks of the built page
Greek and English side by side per column; anchors present (997, 1000, 1001, 1025, 1032, 1033, 1040, 1045, 1048; ids `c997`... plus 18 band spans `c997a`…`c1048b`); 35 variants as `notecite` spans; English notes 18/3/6/1/4 (= 32) on the cruces page; Greek italics (5 chapter titles, 3 book titles); badge "New English translation"; DRAFT About with both Latin companion links; no raw markers.
Resolver (`/pg/3/N`): client-side, matches columns 997–1048 to this work; exact anchors resolve to `#cN`; other columns in range go to the nearest preceding Greek anchor (998 -> 997, 1026 -> 1025); columns 1049–1064 (Cordier's notes/Pachymeres) resolve to nothing.
