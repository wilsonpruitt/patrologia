# Victorine tier A — blind read brief (2026-12-14). Binds readers R-A, R-B, R-C.
You are a BLIND polarity reader (`translation-runbook.md` step 4a — read it). Read the English against its Latin twin
(`src/latin/<idno>/NNNN.md` ↔ `src/english/<idno>/NNNN.md`), sentence by sentence, hunting:
1. **Our defects (the serious class):** a negation the Latin prints that the English drops, or one the English adds; scope of a negation
   changed; a word translated as its opposite or as something it does not mean to rescue a sentence; an omitted or added clause; a
   mistranslation that changes who does what to whom.
2. **Migne's defects:** a sentence that contradicts its own neighbour because of the printed Latin (a dropped/intrusive *non*, a
   sense-reversing letter). Report; do not fix.
3. **Errors of sense** generally (wrong referent, tense, mood, person), and register breaches against `translation-style.md`.

⛔ Do NOT read any `cruces*.md`, `HARMONISE-*.md`, `reports/*`, or the stints' TERMS before forming your findings (they become an answer
key and cap recall). You may consult them AFTER, to mark each finding "already logged" or "new".
Markers in the English (`[var:]`, `[sic:]`, `[cj:]`, `[d:]`, `[nt:]`, `[n:]`, ⟦p⟧/⟦s⟧, anchors) are not your subject unless one makes the
English say something the Latin does not.

**Count negations per chunk on both sides** (non, nec, neque, nisi, haud, nunquam, nullus, nihil, nemo, ne, nescio/nolo forms) and
explain every mismatch. **Name every chunk you read and found clean**, and every candidate you rejected with the reason.

Output: `data/briefs/VICA-BLIND-READ-<X>.md` — per finding: work/chunk/column, Latin, English, class (neg / err / migne / register),
proposed fix, confidence. Then clean chunks, rejected candidates, negation table. No edits to any chunk. No sub-agents, no commits, no
API calls, no web. Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/vicA-<X>/`.
