# INTEGRATION: A7 (11514 Adam of St Victor, Sequentiae; 11328 Epitaphium), 2026-12-15

Integrator (Sonnet). No sub-agents, no commits, no deploys, no API calls, no web. `chunk-work.mjs`, `inject-plate-notes.mjs`, `mark-sentences.mjs` were NOT run (stamps intact). `data/volumes.json` md5 before and after = `788a2ae8186d166d71fc58701af403e2`. Backups: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-integ/bak/` (tei-patches 11514.json, `latin-11514/`, `english-11514/`, plate-reads.json, plate-notes 11514.tsv, volumes.json + md5). Scripts used (same folder, one level up): `latin_edit.py` (hand edits to the stamped Latin, assert-once per line), `patches.py` (patch table), `merge_reads.py`, `sim.py` (applies the patch list to the raw TEI in order and counts every find: all 154 finds match exactly once).

## 0. English edits (only the ruled ones)

- **H1-5** `0003.md` VII:24 note: "with so great a force" → "with so great an onset" (*impetu*; inside that `[nt:]`; "a" → "an").
- **Cruces for the six line-end full stops** (H1): III 6, III 15, III 28, III 40, IV 13, V 51. All six sit in **cruces-S1** `## VERSE` (V is chunk 0002, S1's range, not S2's): a four-item block at the end of III, one entry under IV, one under V. Each says: no point on the plate, the English clause is complete, the next row opens a new clause.
- Nothing else in the English was touched by me (the aligner's id normalisation aside, section 6).

## 1. TEI patches (data/tei-patches/11514.json: 154 before, 7 removed, 7 added = 154)

Added at the end (each find unique in the TEI after all earlier rows, in order; hand-applied to the stamped Latin; `col` set to the band the match sits in, which `patch-audit` checks):

| # | where | find → replace | source |
|---|---|---|---|
| 148 | III 31 (col 1432B, chunk 0001) | *Frondis, floris* → *Fondis, floris* | S1 A (both printings; `[sic: *Fondis*]`) |
| 149 | VIII 19 (1448A, 0003) | *quam festiva* → *quam aestiva* | S1 A (both printings; `[cj: *aestiva*…]`) |
| 150 | XIX 44 (1483B, 0009) | *Cujus nomen, tristia,* → *Cujus nomen tristia,* | S3 B2 |
| 151 | XX 47 (1487A, 0009) | *Nec lecythus olei* → *Nec lecytus olei* | S3 B3 |
| 152 | XX 70 (1488A, 0009) | *salus, vale.* → *salus, vale,* | S3 B4 |
| 153 | XXX 63 (1517B, 0014) | *fontis vivi* → *fontis vivi.* | S4 B1 |
| 154 | XXXV 19 (1530A, 0017) | *apparet etiam* → *apparet etiam.* | S4 B2 |

S2 filed no new patch (its section A is evidence for TEI = plate; section B is empty). H1 and H2 filed none beyond these. The row's `note` field of the JSON was extended with a line recording the integration.
No patch changes a word count (all seven are a letter, a point or a spelling), so nothing in `words`, `manifest.json` `sourceWords` or `CHUNKS.tsv` moves (task 6: no change).

## 2. Reversions (prep row removed AND the TEI's own word restored in the Latin chunk; every word read from `sources/pl/tei/11514.xml`)

| where | restored (TEI) | prep row removed | Latin chunk |
|---|---|---|---|
| I intro (S1-3) | *creberrima, et* | #1 (T1 B9) | 0000 |
| X 17 (S2-1) | *Tu peccatum* | #35 | 0004 |
| XIII 34 (S2-1, **H1 ruled *Huc* does not construe**) | *Hic Moyses a puella.* | #47 | 0005 |
| XVIII 2 (S2-1) | *Triumphale pange melos* | #63 | 0008 |
| XVIII 32 (S2-1) | *Causa crucis cruciatur,* | #64 | 0008 |
| XIX 21 (S3-2) | *Nec virorem nocuit.* | #65 | 0009 |
| XX 31 (S3-2) | *Non sunt nova sacramenta* | #66 | 0009 |

⚑ **Consequence the briefs did not mention:** the 36 stanza rows (P1-3) carry the text-patched lines inside their `find`/`replace` blocks, so removing a text row alone would have made the stanza row fail. Five stanza rows were conformed (find AND replace restored to the TEI word, nothing else touched): prosae X, XIII, XVIII (two words), XIX, XX. The I-intro row had no stanza row. `sim.py` confirms every find still matches once.

**English check:** all seven already render the TEI word: "Thou destroyest" (X 17), "Here Moses by a girl," (XIII 34), "Sing a triumphal melody" (XVIII 2), "For the cause of the cross he is tormented," (XVIII 32), "Nor harmed its greenness." (XIX 21), "The sacraments are not new" (XX 31), "very frequent, and of all the most used" (I intro, comma). None fails.

## 3. Plate-notes

No transcription misread was reported under `## NOTES` or in the stint reports (S4 says so in as many words; S1-S3 list only plate-vs-s262 differences and eye-skips). Therefore **no row of `data/plate-notes/11514.tsv` and no injected `[cl:]` was edited** (the TSV is byte-identical to the backup). Left alone by ruling or because they are not misreads: S1-1 eye-skips II:34 and VI:33 (the `[cl:]` row keeps the plate as printed, the English translates s262 and the crux says so); S2-2 XVII:57 key; VIII:53 *sanctific…t* (s262 reads *sanctificat*; the row is broken type, not a misread; S1 left it as "coordinator's call"); IX:29 *liganti* (plate as printed).

## 4. Plate reads (data/plate-reads.json)

Text insertion of two blocks before `"9185"`, written in the file's own indentation (checked: re-rendering the existing 11518, 11525 and 11577 blocks with the same function reproduces them byte for byte). `git diff --numstat` = **768 insertions, 0 deletions**; the file parses.

| work | reads | notes |
|---|---|---|
| `11514` | **59** = S1 16 + S2 15 + S3 16 + S4 12 | `scan`, `page_map`, `second_witness` joined `[S1] … | [S2] … | [S3] … | [S4] …`; every read as filed (S2's rows carry bare `from`/`to` and no `cols`/`corners_checked`, as S2 filed them; nothing invented) |
| `11328` | **2** (leaf 281 = cols 567/568; leaf 282 = 569/570) | built from S1's report, setup SETUP.md and cruces-S1 of 11328 (S1 filed no JSON for it). `depth: read`, not `full`: the epitaph's lines and the Aquicinctensis note were collated word by word, the other works on the same leaves were not. `second_witness` = none (RULING W5). |

## 5. Cruces: stale English quotations and process statements

Quotations brought to the English as it now stands (substance untouched):
- **cruces-S1:** I 20 "Contend certain of the recompense" (no comma); II 10-12 "this virgin kept / Her who knew no man." (with the explanatory clause adjusted for *Virgo* moving up to *hic*); II 22-24 "loving-kindness"; II 32 "By the friend I call Christ /" (comma out); TERMS *primitiae* "firstfruits".
- **cruces-S2:** X 1-3 "By force thou proceedest from both / To the Begetter"; XVI 5-6 "odour"; XVII 10-12 "Dominion governed."; TERMS *refugium* (no longer clashes: *asylum* is "sanctuary") and *asylum / tutela* "sanctuary / safeguard". (TERMS *emeritus* "his service done" still true.)
- **cruces-S3:** XXIII 78 "pain of the cross"; XXIII 84-85 "Let your might's"; TERMS *pietas* "loving-kindness" (XIX 15, XXV 57) / "piety" (XXVIII:11, XX:30).
- **cruces-S4:** XXIX 11-15 and the XXIX:12-13 lemma (no comma after *Thou*); XXXII 41 "Hearing these things grows mad,"; XXXIII 26-28 "By which is bright the power" (G1 *claret*); XXXIII:9 "the caution of living well"; TERMS *militia* ("host" at XXXII 63 and XXXV 43, "military service" at XXXV 14 and XXXIV:9).

Process language in the public cruces, made to match the final state: seven "revert recommended / PENDING row / the Latin column now shows X" statements (S1 I intro; S2 X 17, XIII 34, XVIII 2, XVIII 32 and the MISPRINTS rows; S3 XIX 21, XX 31) now say "reverted at integration"; S1 VIII 19 ("until the patch is applied") and S4 XXX 63 / XXXV 19 ("PENDING B1/B2") now say the patch was applied.
**N1 cases:** H1 and H2 each report none new; checked that every marker held out of an `[nt:]` is already recorded in its stint's cruces (S1 I:16, I:28, II:42; S2 XI:16, XIV:16, XV:7, XII:1, XII:46, XIII:64; S3 XX:82, XXIV:42, XXV:8; S4 XXXI:33, XXXI:55, XXXIII:9, XXXIII:46, XXXIV:9): all present.

## 6. Gates (final state)

- `verify-english 11514`: **OK** (18 chunks). `verify-english 11328`: **OK** (1 chunk). (Before the patches, 0001 and 0003 failed for `Fondis` and `aestiva`; both clear.)
- `plate-gate 11514`: **OK**, 5 `[sic:]/[var:]` markers (*unusquisquam* 1423B, *Fondis* 1432B, *Varias* 1467A, *emitum* 1481B, *Nestra* 1534A), 59 recorded reads, all on read columns. `plate-gate 11328`: **OK**, 0 markers, 2 reads.
- `align-sentences --write`: **11514: 2,423 paragraphs, 2,422 sentence-level (100.0%), 1 paragraph-level fallback, 0 ragged, ratio 1.18**; fallback = 11514.7.26 (worst Z 2.23 against Z_MAX 2.2, one Latin and one English sentence). **11328: 10/10 (100.0%), 0 fallbacks, ratio 1.20.** Wrote `data/sentence-align/11514.tsv` and `11328.tsv` (new files); it also normalised `⟦s⟧` ids in English 0000 and 0005 (a marker-stripped diff against the backup shows no text change in either; 0003's only text change is the onset edit).
- `scan-raw-markers.mjs` takes no work (it scans a built site), not run.
- `patch-audit 11514`: 0 warnings for the seven new rows; **37 failures, all pre-existing and not mine**: the 36 stanza rows are labelled `col: "NNNN (prosa X)"` (the audit cannot resolve a label of that form) and row #1 (the banner, declared 1423A, "matches in column null": it is inserted before the first `<pb>`). Not altered. The patches apply cleanly (`sim.py`).

## 7. For a RULING / open

1. **H2-4** (ruled in RUN: *clarissimus vir* as honorific is "most illustrious", revert): not in my brief's English edits and not done. English 0015 ⟦p78⟧ still reads "the most bright man Baptist of Mantua". One-line edit for whoever holds the English.
2. **XXVI:25 note** (0012 ⟦p172⟧) still says "by the power and help of Saint Bartholomew" for the plate's *victute* (*virtute*): H2's *virtus* = "virtue" sweep missed it, and cruces-S3's MISPRINTS row quotes "power". Not changed.
3. **S1 D / plate-notes rows**: the rows for II:34 and VI:33 keep the plate's eye-skipped Latin while the English translates s262's full words (S1-1 ruled so); VIII:53 *sanctific…t* could now read *sanctificat* on s262's witness (coordinator's call, left).
4. **Sentence boundaries at the new points**: none; the new full stops (XXX 63, XXXV 19) and the commas at XX 70, XIX 44 fall between stamped sentences or inside one stamped row and no `⟦s⟧` was added or renumbered.
5. **ANCHOR.en.md** rows now differing from the chunks (H1 list) were not touched.
6. **patch-audit** cannot read the stanza rows' `col` labels (pre-existing); not a chunking blocker as `chunk-work` itself matches every find once.

## 8. Files touched

- `data/tei-patches/11514.json` (7 rows out, 7 in, 5 stanza rows conformed, `note` extended; a re-dump with indent 4 reproduces the original file byte for byte, so the format is unchanged)
- `data/plate-reads.json` (768 insertions, 0 deletions)
- `src/latin/11514/{0000,0001,0003,0004,0005,0008,0009,0014,0017}.md` (14 hand edits, stamps and column markers untouched)
- `src/english/11514/0003.md` (onset), `0000.md`, `0005.md` (aligner ids only), `cruces-S1..S4.md`
- `data/sentence-align/11514.tsv`, `11328.tsv` (new), this file.
- Not touched: TEI XML, `data/volumes.json`, plate-notes TSV, coverage.json, manifests, `words` frontmatter, scripts, any commit or deploy.
