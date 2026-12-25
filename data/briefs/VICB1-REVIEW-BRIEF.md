# Victorine tier B, first run: harmonise and blind-read brief (2026-12-24, Opus)

## Harmonise R1 (S1-S3: 11077, 11071, 11090, 11541) and R2 (S4-S6: 11538, 11533, 11540, 11060, 11074; then all nine)
Read `translate/victorine-b1/{RUN,GLOSSARY}.md`, the stints' cruces and reports, then EVERY chunk of the round, Latin beside English.
1. One Latin term, one English. GLOSSARY § A is Wilson's: check every hit of *amor, dilectio, charitas, diligere* by script and by eye. R1 settles § C and writes `## R1` into GLOSSARY (short: what the next stints and the later Victorines follow).
2. A sentence that cannot be understood without the Latin is a finding: fix it if the fix stays literal, else list it. Never smooth an argument, never touch polarity or a speaker.
3. Whatever error of sense you see on the way (negation and scope, who does what to whom, words left out, thou/you), fix and log.
4. Shared passages (`CENSUS.md` d) alike in both works; the live works stay as they are.
5. Vulgate lists re-checked on disk; `[var:]` by one rule through all nine.
6. Markers, anchors, stamps, frontmatter, notes unchanged in number (script, before and after); negation counts before and after, every change explained.
Edit `src/english/<idno>/*.md` directly. Write `translate/victorine-b1/HARMONISE-R<n>.md`. Nothing in `src/latin/`, `data/`, `scripts/`.
R2 also ends with twelve passages, over the nine works, that you would most want a blind reader to test. Final reply at most 40 lines, decisions needed first.

## Blind reads (two readers, every sentence)
A: 11090, 11077, 11071, 11074, 11060 (Hugh) · B: 11541, 11538, 11540, 11533 (Richard).
Follow `data/briefs/PL122-BLIND-READ-BRIEF-2026-09-16.md` for the rules of the read. ⛔ Until your findings are written open no `cruces*`, `HARMONISE-*`, `GLOSSARY.md`, `RUN.md`, `reports/` or briefs file of these works; then say for each finding whether it was logged.
Told in advance, not defects: "love" is *amor*, "dilection" *dilectio*, "charity" *charitas*, "cherish" *diligere* (ruled).
Hunt, in order: (1) a negation lost, added, reversed, or of the wrong scope, against the Latin alone, and places where the PRINT itself seems to have lost or gained one; (2) who loves, binds, looses, wounds whom; (3) an argument that no longer proves its conclusion; (4) words left out; (5) MAN and SOUL confused (11090); (6) each `[cj:]`: needed? right?
Write `data/briefs/VICB1-BLIND-READ-<A|B>.md`: exact Latin, English as it stands, exact replacement, class, why, certain or probable; chunks clean, named; candidates rejected. Edit nothing else. Final reply at most 30 lines, worst first.

Both: no sub-agents, commits, web or paid API; no existing English of these works, ever, from any source or from memory.
