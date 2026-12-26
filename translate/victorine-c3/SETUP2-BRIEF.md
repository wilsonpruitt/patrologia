# Second setup pass: C3 = 11526 (2026-12-25, two agents, Sonnet)
**`translate/victorine-c1/SETUP2-BRIEF.md` binds,** with idno 11526, F = `translate/victorine-c3/`, control s262 (1855), images `raw/scans/victorine-c3/s262/`. **Agent A: cols 265D-334. Agent B: cols 335-404D.** Every line of your columns, both columns of every sheet, at native size; enlarge three times where a letter is doubtful. The first pass did almost none of this: assume nothing.
Changes, because two of you and a translator work at once:
1. **Do not edit `data/tei-patches/11526.json`, `src/latin/11526/`, or any shared file.** Write your patches to `F/tools/pass2-A.json` (or `-B.json`): a list of `{col, chunk, tei_find, tei_replace, chunk_find, chunk_replace, why}`; each find occurring exactly once (test it by script). The coordinator applies them.
2. Faults that s262 itself prints: rows in `F/FLAGS2-A.tsv` (or `-B.tsv`): chunk, col, what, reading, reprint's reading.
3. The OPEN flags of `FLAGS.tsv` in your columns: look at each as you pass.
4. Look at the whole sheet for foot notes, asterisks, *al.*, marginal keys, mid-page notes.
5. Italics that begin or end in the wrong place; a comma or stop that changes who does what; a word lost at a line end; *non* lost or added; *hoc / nos / non*, *quod / quid / quo*, *in- / im-*, *-ur / -unt*, *vestra / nostra*.
6. Log each sheet in `F/PASS-LOG-A.md` (or `-B.md`) as you finish it; `F/SETUP2-A.md` (or `-B.md`) at the end.
Hard limits as in `SETUP-BRIEF.md`. Final message at most 25 lines.
