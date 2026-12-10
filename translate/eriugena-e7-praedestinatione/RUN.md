# RUN — Eriugena queue E7: *De divina praedestinatione* (text 9179), PL 122.347–440A, ≈28,936 words.
Opened 2026-12-09 (Opus coordinator). Wilson: "Opus go" on ≈2.5–3.5M.
Eriugena's own Latin (class A, as E3/E5): no `[gr:]` layer. Brennan 1998 (English) exists and is copyrighted: never consulted, never in raw/ outside gitignore.
Method (carried from E3 + E8): setup → letter sweep of the Latin (OCR tier + latin-lm frequency pass, plate on residue) and Floss apparatus placed BEFORE translation → stints (Opus, ≤3 at once) → harmonise → stamp → 3 blind reads + fixers → build → Wilson's four OKs.

## Setup DONE (Sonnet, 2026-12-09) — `SETUP.md`; 31 chunks, 333 marks, 32,080 words; leaf n = (odd col + 73)/2, n210–n256; Floss 375 VL + 199 NOTAE + Monitum (a)–(g) 7.
### Coordinator rulings on SETUP § flags (2026-12-09)
1. Monitum IN, head "Monitum ad lectorem" (editor's, 1853, PD).  2. TEI banner + "Ad fidem codicis ms. S. Germani 1314 … recognitus" line: patch from the plate (Google PA347 for "Regiae").  3. Monitum (a)–(g): recovered as `fn` from n213.
4. Locator NOTAE: `fn` + English `[nt:]` (E8 RULING 4).  5. Prose NOTAE and `vl-prose`: translated in full, Floss's abuse of Prudentius included, as printed.  6. Undefined sigla (al., Corr., Conj., Corr. B) stay Latin inside `vl`; glossed in the cruces.
7. Cap II head *praedestionationes*: read PA359; if the plate has it, E12 (sense, no marker); if not, TEI patch.  8. coverage.json 9179 "partial" written at the first merge.
Names: English usage for persons (Gottschalk, Hincmar, Prudentius) as E8 ruling 4. *liberum arbitrium*: PROPOSED "free choice" — round 1 uses it; harmoniser confirms.
Order: letter sweep of the Latin NOW (before translation, so stints translate corrected Latin) → round 1 stints A–C → harmonise → round 2 D–F.

## Letter sweep DONE (Sonnet, 2026-12-09) — `LETTER-SWEEP.md`: P 46 / D 5 / ? 12 / B 6; recall pass residue 104 tokens, 0 differences.
Coordinator: 45 patches accepted → `data/tei-patches/9179.json`; 426 *se ipsam* declined (word division only). 351: two TEI-only phrases (*humillimaque eruditione*; *de cetero meditaturum, nunquam*) deleted to the plate (both copies agree) — stint A records the TEI's longer text in its cruces as a possible other-printing reading (E11). n250 *liis*: E12 (sense *his*, crux, no marker). Re-chunked: 31 chunks, anchors identical.
## Round 1 stints A–C (Opus) — brief `data/briefs/E7-STINT-BRIEF.md`
## Round 1 DONE — stints A (42 rows), B (75), C (66); harmonised (`HARMONISE-R1.md`, GLOSSARY § R1: 74 net replacements, negations unchanged). Coordinator: *animus* "mind" (E3 row 55, logged E22 exception), *diligere* "cherish", "prevenient"/*praevenire* "go before".
## Round 2 stints D–F (Opus), bound by GLOSSARY § R1.
## Round 2 DONE — stints D (124 rows), E (149), F (130); harmonised (`HARMONISE-R2.md`, GLOSSARY § R2, 68 replacements; one note-only negation from a translated `vl-prose`). Coordinator: 0435B "authorship" confirmed; *proditor* "traitor", *traditor* "betrayer"; *Multa inversa* `vl`. Dry-run merge (harmoniser): 584/586 placed, verify OK 31 chunks.
## Integration (Sonnet) next: merge A–F TSVs/reads/patches, re-chunk + inject, frontmatter, verify, then stamp.

## Integration + stamping DONE (2026-12-09, Sonnet integrator; no commit, no deploy, no API; scratchpad `e7-integ/`, backups in `e7-integ/bak`)
1. **Plate notes:** `data/plate-notes/9179.tsv` = **586 rows** (A 42, B 75, C 66, D 124, E 149, F 130, text order, 9180's header). The two rows unplaced by design (n215 0357C VL 2; n239 0405A VL 1) are kept as rows with EMPTY `anchor_words` and a "no — key not visible…" `anchor_in_our_latin` (the E row already had this shape; the format has no other way). chunk-work: **586 notes, 584 injected, 2 skipped** (those two). Seven narrow-window warnings (0425A c/d, 0425D i, 0430B e/f, 0432A g, 0432C h): placed, wider anchor disagrees; not changed.
2. **Plate reads:** `data/plate-reads.json` `works.9179` inserted as text before 9185 (pure addition, +604 lines, no other work touched): **52 reads** (8/8/8/9/10/9), stint page_map/second_witness joined `[Stint A]…`, `floss_notae` (27) and `unplaced_keys` (2) carried. `coverage.json`: chunk-work wrote the 9179 entry itself (see below).
3. **TEI patches:** `data/tei-patches/9179.json` 45 → **51** (+6): 0370C full stop, 0382A, 0382B full stops, 0381D *quamdam* (accepted), 0413A doubled *perfidiae … fidiae* (IS in the TEI XML, not a chunker artefact: patched to *perfidiae [0413A] suae*), 0417A *essentiae?*. **Declined:** 0416B *Iesum* (I/J orthography). All finds unique; chunker "applied 51".
4. **Chunk:** `chunk-work.mjs 9179`: 31 chunks, 333 column marks, 32,092 words; `volumes.json` md5 unchanged (788a2ae8…). Column-anchor sequence of every chunk = English's. English frontmatter re-copied from the Latin twin in **0022 only** (`words` 1211→1210, the 0413A patch).
5. **English follow-ups:** none needed; the English already carried the stops/question mark at 0370C, 0382A/B, 0417A (no wording or punctuation edited). The 0024 question-mark warning is gone.
6. **Gates/stamp:** `verify-english 9179` OK; `mark-sentences`: 160 paragraphs, 1346 sentences; `align-sentences --write`: **160/160 sentence-level (100%)**, 0 fallbacks, 0 ragged, ratio 1.14.
⛔ **THE LATIN IS NOW STAMPED: NOTHING MAY BE RE-CHUNKED OR RE-INJECTED** (`chunk-work.mjs`, `inject-plate-notes.mjs` would erase the stamps). Any further Latin change is a hand edit of the stamped chunk with the English re-checked.

## Blind reads DONE (Opus A/B/C, 2026-12-09): A 0000–0009 11 findings (err 2, neg 1); B 0010–0019 8 (err 2, neg 2); C 0020–0030 16 (err 2, neg 3). Reports `data/briefs/E7-BLIND-READ-{A,B,C}.md`. No negation dropped or added anywhere; sentences and question marks agree.
### Coordinator rulings for the fixer (one Opus fixer, all 35 findings; shape `translate/eriugena-versio-dionysii/BLIND-FIXES-C.md`)
1. Verify each finding against the Latin before editing; APPLY / APPLY-MOD / REJECT with the reason. A reader can be wrong (A F1/F2 dispute the stint's cruces-B reading: decide on the Latin, record both).
2. Negation-scope findings (A F3; B F5, F7; C F2, F3, F4): the English must say unambiguously what the Latin's polarity and scope say; restructure, never add or drop a negation.
3. Glossary: *constituere* "constitute" in A–C too (§ R2 applies to the whole work); *necessitudo* "necessitude" (§ R1); *adstruere* one English (choose, add to GLOSSARY); *ignavia* "cowardice" (apart from *desidia* "sloth"); *relicti* "those left" (apart from *deserere*); *tractatores* "treaters"; *reflexim* one English. *Eptateuci* keeps the printed form in italic, as *Exemeron* (§ R2).
4. Floss's `[nt:]` carry only Floss: our "(so printed, the rest illegible)", "5[4]", "10[9 or 0]" go to the cruces; the note gives the printed figures as legible (a figure we cannot read: "…").
5. C F10: the `[var:]` at 0418C is withdrawn (the words are Job 40:14 Old Latin, not Ps 103:26); the source goes in the cruces.
6. Stamps (A F11, C F11, F12): do not hand-edit stamps; the coordinator re-runs `align-sentences --write` after the fixes.
7. After: negation counts per chunk before/after (explain every change), anchors/frontmatter unchanged, `verify-english 9179` OK.
