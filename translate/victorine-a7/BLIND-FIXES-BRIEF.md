# BLIND FIXES brief — A7, 2026-12-15. Two fixers: F1 = chunks 0000–0008 + 11328; F2 = chunks 0009–0017.

You adjudicate the three blind reads for your range and fix what stands. **No commit, no deploy, no API, no sub-agents, no web.** You may
edit ONLY the English chunks of your range and the stints' cruces files for your range (to add or update a crux), and write
`translate/victorine-a7/BLIND-FIXES-Fn.md` (+ `BLIND-FIXES-Fn-READS.json` if you read plates, shape as `data/plate-reads.json` entries).
Never touch `src/latin/`, `data/tei-patches`, `data/plate-notes`, `data/plate-reads.json`. Stamps, column markers and `[nt:]` positions
are sacred. Precedent for method and write-up: `translate/victorine-a/BLIND-FIXES-LETTERS.md`.

Read: the three reports `data/briefs/VICA7-BLIND-READ-{A,B,C}.md` (every finding in your range, all classes), `translate/victorine-a7/RUN.md`
(every ruling: N1, R2, LS rulings, H1-*, H2-*, S1-1 eye-skips), `TERMS-RULING.md`, `translation-style.md` LS1–LS12, Patterns 7, 7a, 17,
and the cruces of your range.

## Rules
- **Every finding in your range gets a verdict**: FIXED (before → after, ⟦p⟧), REJECTED (reason), or LOGGED (already in the cruces, no change).
  Where readers disagree (e.g. XXI 28 *aetate praematura*: A "untimely" vs C "past its time"), decide from the Latin and Clichtove's own note,
  and give the reason.
- Never add or drop a negation (7a). A scope fix (e.g. XXIV 31–33 under *nescit*) must leave the negation count equal on both sides.
- The pleonastic *ne* after a verb of forbidding (V:25 *prohibuit … ne immolaret*) is rendered without an English "not": "forbade … to
  sacrifice". This is a ruled fix (7a protects sense, not the token).
- The eye-skip notes (II:34, XV:58; S1-1): **read s262 at the plate** (calibrate per page at the corners: s262 ≈ cur + 73 up to p839, cur + 75
  from p842; `raw/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf`) and confirm s262 prints the negative the English carries (*nullæ*,
  *non*). If it does not, the English follows the Latin as printed. Record each read.
- Silent repairs inside `[nt:]` (Nox→Vox, *videndi*, *pœnitentia* …) are RULED (N1: translate by sense, crux in cruces). Check only that each
  has its crux; add one if missing. Do not re-litigate N1.
- Migne/Clichtove defects (class migne): add a crux if not logged; no English change.
- Low-confidence register items: fix where the reader is right and the fix is small; otherwise REJECT with the reason.
- English glosses after Virgil or other verse quotations: keep only if they are in the Latin; a gloss of ours inside a note is removed (LS6
  spirit: the English adds no gloss), unless Clichtove's own text glosses.
- Run `node scripts/verify-english.mjs 11514` (and 11328) at the end: OK required.
- **BLIND-FIXES-Fn.md**: the verdict table, the negation counts of every chunk you changed (before = after), plate reads, cruces added.
Scratch `/private/tmp/claude-501/s/143311969742/scratchpad/a7-Fn/`. Final message: counts FIXED / REJECTED / LOGGED, anything for a RULING.
