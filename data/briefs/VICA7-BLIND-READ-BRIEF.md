# A7 blind read brief (2026-12-15). Binds readers R-A, R-B, R-C. Work: 11514 (*Sequentiae*, 18 chunks) + 11328 (*Epitaphium*, 1 chunk).
You are a BLIND polarity reader (`translation-runbook.md` step 4a: read it). Read the English against its Latin twin
(`src/latin/11514/NNNN.md` ↔ `src/english/11514/NNNN.md`; same for 11328), line by line, ALL chunks, in your assigned ORDER
(given in your prompt, so the three readers are freshest on different chunks). Each chunk has three layers: the verse (one Latin line
= one English line), Clichtove's prose introduction, and Clichtove's notes (`[cl: KEY | Latin]` in the Latin ↔ `[nt: English]` at the
same position in the English). Read all three. Hunt:
1. **Our defects (the serious class):** a negation the Latin prints that the English drops, or one it adds; a negation's scope moved; a
   word rendered as its opposite or as what it does not mean to rescue a line; an omitted or added clause (in the notes, a sentence or a
   quotation left out); who-does-what-to-whom changed; a Scripture quotation rendered from memory rather than as Clichtove prints it.
2. **Migne's defects:** a line or note that contradicts its neighbour because of the printed Latin. Report; do not fix.
3. **Errors of sense** (referent, tense, mood, person, case: e.g. an ablative absolute read as a subject), and breaches of
   `translation-style.md` LS1–LS12 (a word moved out of its stanza, a point the Latin line does not have, padding, a gloss in the verse).
Known and ruled, not findings: the English follows the corrected printing where the Latin note keeps a plate eye-skip (a few notes
carry words their Latin lacks); markers never stand inside `[nt:]`; *virtus* is "virtue" and *Dominus virtutum* "Lord of hosts".

⛔ Do NOT read any `cruces*.md`, `translate/victorine-a7/*` (except to find your copy maps after you finish), `HARMONISE-*`, `reports/*`
before forming your findings. Afterwards you may consult the cruces to mark each finding "already logged" or "new".
Markers (`[sic:]`, `[cj:]`, `[nt:]`, ⟦p⟧/⟦s⟧, column anchors) are not your subject unless one makes the English say what the Latin
does not.

**Count negations per chunk on both sides, per layer** (non, nec, neque, neu, nisi, haud, nunquam, nondum, nusquam, nullus, nihil,
nemo, ne, nescio/nolo/nequeo forms, sine, minime) and explain every mismatch. **Name every chunk you found clean**, and every
candidate you rejected with the reason.

Output: `data/briefs/VICA7-BLIND-READ-<X>.md` — per finding: chunk/column/line or note key, Latin, English, class (neg / err / migne /
register), proposed fix, confidence. Then clean chunks, rejected candidates, the negation table. No edits to any chunk. No
sub-agents, no commits, no API calls, no web. Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-blind-<X>/`.
