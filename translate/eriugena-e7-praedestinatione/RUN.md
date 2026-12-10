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
