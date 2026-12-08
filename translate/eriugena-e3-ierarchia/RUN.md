# RUN — Eriugena queue E3: *Expositiones super Ierarchiam caelestem S. Dionysii* (text 9180), PL 122.125C–266B, 43,626 words, 35 chunks.
Opened 2026-12-08 (Opus coordinator). Wilson: "e3 opus go" (est. 5–6M). Floss's text; Barbet CCCM 31 supersedes it — the page says so (gap map defect 5).
Not waiting for our PG 3 Dionysius (Wilson asked; ruled: only E8 needs it — E3 is a commentary, lemmata rendered as their Latin says, as 9181/E1).

## Stints (≈5–7.6K words each; THREE at a time, CLAUDE.md rule 5)
| stint | chunks | cols | words | round |
|---|---|---|---|---|
| A | 0000–0004 | 125C–142A | 5,068 | 1 |
| B | 0005–0009 | 142B–159D | 5,388 | 1 |
| C | 0010–0014 | 160A–178B | 5,816 | 1 |
| D | 0015–0018 | 178C–198A | 6,408 | 2 |
| E | 0019–0022 | 198B–219B | 6,807 | 2 |
| F | 0023–0028 | 219C–242C | 7,192 | 3 |
| G | 0029–0034 | 242D–266B | 7,636 | 3 |
Terms: round 1 records its Dionysian vocabulary in each cruces TERMS section; the coordinator harmonises into `GLOSSARY.md` here BEFORE round 2, which binds D–G.
Protocol: `data/briefs/PL122-RUN-BRIEF-2026-09-16.md` + `data/briefs/E3-STINT-BRIEF.md`.

## Harmonisation (round 1 → `GLOSSARY.md`, 2026-12-08, Opus harmoniser)
`GLOSSARY.md` (this folder) now BINDS D–G and supersedes the three cruces TERMS tables. No Latin, TEI or PENDING-TEI-PATCHES file was touched. Backups of the pre-harmonisation English and TSVs are in the session scratchpad only.

**Floss VL layer (coordinator ruling applied; the rule is in GLOSSARY.md's preamble).** Fourteen TSV rows were flipped, each with its English twin added or removed:
- A, `9180-PLATE-NOTES-0000.tsv`, **vl → vl-prose, `[nt:]` added:** n103 ²⁵ (*recens manus* B, *quod Dei Patris Verbum in universitatem cet.*, 0003), n104 ¹⁵ (B, *De quo agitur in libro sequenti …*, 0003), n104 ²³ (B\*, *De quo agitur in libro tertio …*, 0003), n105 ¹¹ (B\* *theletarcis vocatur pater*, 0004), n105 ²⁰ (B\* *Not. numerat operationes …*, 0004).
- A, **vl-prose → vl, `[nt:]` removed** (the bare "(punct. B\* adj. videtur)" formula, which B and C class `vl` in about a dozen rows): n102 ²¹ (0002), n103 ⁵ (0003), n105 ²⁵, n106 ¹¹, n106 ¹³, n107 ⁶ (0004).
- B, `…-0005.tsv`, **vl-prose → vl:** n108 ² *epygrama est i. e. superscriptio* (a word gloss; `[nt:]` removed from 0006).
- C, `…-0010.tsv`, **vl → vl-prose, `[nt:]` added:** n120 ²⁴ *omnium om., addidi ex vers. et text. graec.* (0011), n122 ¹ *dicit om. ABC, add. ex coni.* (0012).
- Kept `vl`, as borderline cases: A n104 ⁸ / ⁹ (*De … in hoc libro*; *De prophetica visione … et quare sic fit revelatio*: *De* headings) and C n120 ³² (*Ego sum vermis et non homo*: a tag repeating the verse). Kept vl-prose: C n120 ³⁰ (*Not. morum (?) ad humilitatem*: a *nota* injunction).
- Layer totals now: A 197 vl / 19 vl-prose / 1 fn · B 240 / 19 · C 267 / 16 / 1 fn. So `[nt:]`-paired VL rows per chunk: 0001 2, 0002 1, 0003 7, 0004 9 (+1 fn), 0005 1, 0006 8, 0007 7, 0009 3, 0010 5, 0011 4, 0012 3, 0013 3 (+1 fn), 0014 1.
- Two other TSV fixes: **A n101 ¹³** anchor widened to *numerositatem multiplicata. Qua (13) autem ratione*, because *Qua autem ratione* recurs at 0238A (chunk 0028) and the injector skipped it as ambiguous work-wide. **C n124 ²³** had an English remark inside `note_text`, which would have been injected into the Latin. The note text is now `A *e?f?cit*.` and the remark has moved to column 6.

**English changes per chunk** (86 renderings; frontmatter, column anchors, `[n:]/[var:]/[sic:]/[d:]`, sentence stamps all unchanged, checked by diff):
- **0000, 0001, 0005:** none.
- **0002 (5):** `[nt:]` n102 ²¹ removed; *eloquia* utterances → oracles ×3; Floss *om.* "is lacking in" → "is omitted by".
- **0003 (6):** `[nt:]` n103 ⁵ removed; `[nt:]` added for n103 ²⁵, n104 ¹⁵, n104 ²³; *eloquia* → oracles ×1; *Ac si plane diceret* "As if he said plainly:" → "As if he plainly said:" (E2).
- **0004 (15):** `[nt:]` n105 ²⁵, n106 ¹¹, n106 ¹³, n107 ⁶ removed; `[nt:]` added for n105 ¹¹, n105 ²⁰; *luculentia* brightness → brilliance ×2 (lemma and Eriugena's "we have put"); *eloquia* → oracles ×2; *manuductio* "leading by the hand" → manuduction ×2; *hostia* "purgative victim" → "purgative sacrifice"; Floss formula in the n107 ⁸/¹² twins ×2: "is lacking in" → "is omitted by", "on the faith of" → "on the authority of", "J. Scottus's" → "John Scotus's".
- **0006 (4):** `[nt:]` n108 ² removed; similitude → likeness ×2; "As if he said openly:" → "As if he openly said:".
- **0007 (5):** similitude(s) → likeness(es) ×5.
- **0008 (1):** "As though he said openly:" → "As though he openly said:".
- **0009 (6):** similitude(s) → likeness(es) ×5; *substitutiones* "substitutions" → "establishments" (0157C).
- **0010 (11):** similitude(s) → likeness(es) ×10; *adunationis* "adunation" → "unification".
- **0011 (10):** `[nt:]` added for n120 ²⁴ (the lemma's italic run is split around it); similitude → likeness ×2; *species* "appearance" → "species" ×3 (*leonis … speciem*, *vermis specie*, *in specie vermis*) and "sight" → "species" ×1 (*clarissima species … Theophaniae*); *ceterarumque virtutum, quae … peregit* "virtues" → "powers" (as B 0142C); *adunatio* "adunation" → "unification" ×2.
- **0012 (21):** `[nt:]` added for n122 ¹; similitude(s) → likeness(es) ×7; *intellectus*, plural, for the beings the symbols figure: "understandings" → "intellects" ×10 (*sancti intellectus sanctorum*, *ipsis intellectibus per eam significatis*, *veris intellectibus / veros intellectus*, *sanctorum intellectuum* ×2, *divini intellectus pervii*, *divinorum intellectuum formationibus / excelsitudines / margaritas*). "understanding" stays for *litterae*, *spiritualis*, *mysticus intellectus*, *paupertas* and the sacraments' *intellectus*. Also *eloquia* → oracles ×2 and "As if he said openly:" → "As if he openly said:".
- **0013 (1):** *notitia* "notice" → "notion" (0174B).
- **0014 (1):** *aduno* "I adunate" → "I make one" (0177B).

**Scratch dry run** (a copy of `scripts/`, `src/latin/9180`, `src/english/9180` and `coverage.json` in the session scratchpad; the three TSVs merged into a scratch `data/plate-notes/9180.tsv`; the real tree was never injected): `inject-plate-notes 9180` placed **760 / 760**, 0 skipped. Before the n101 ¹³ anchor fix it was 759 / 1 ambiguous. `verify-english 9180` on 0000–0014 gave **0 errors** and 2 warnings, the question marks in 0007 and 0009 (B's rhetorical questions, explained in cruces-0005). The run's only failures are "MISSING English chunk" for 0015–0034, which are not yet translated. The earlier pre-merge warnings (0004 ratio and guillemets, 0013 ratio) clear once the notes are injected.
⚑ For the merge: concatenate the three TSVs (one header) into `data/plate-notes/9180.tsv`, then inject. The stints' cruces "expected mismatch" counts are stale after the flips; use the per-chunk counts above.
