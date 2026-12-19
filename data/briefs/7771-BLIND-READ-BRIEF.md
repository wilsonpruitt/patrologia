# 7771 (Boethius, *In De interpretatione*, ed. minor) — blind read brief (2026-12-19). Binds readers R-A, R-B, R-C.
Ranges: **R-A chunks 0000–0011** (293D–327B) · **R-B 0012–0023** (327C–359B) · **R-C 0024–0034** (359C–392D).

You are a BLIND polarity reader (`translation-runbook.md` step 4a — read it). Read the English against its Latin twin
(`src/latin/7771/NNNN.md` ↔ `src/english/7771/NNNN.md`), sentence by sentence, over YOUR range only, hunting:
1. **Our defects (the serious class):** a negation the Latin prints that the English drops, or one the English adds; scope of a negation
   changed; a word translated as its opposite or as something it does not mean to rescue a sentence; an omitted or added clause; a
   mistranslation that changes who does what to whom.
2. **Migne's defects:** a sentence that contradicts its own neighbour because of the printed Latin (a dropped/intrusive *non*, a
   sense-reversing letter). Report; do not fix.
3. **Errors of sense** generally (wrong referent, tense, mood, person), and register breaches against `translation-style.md`.

This is a logic commentary: the examples (*est homo justus*, *non est non justus homo*, modal formulas) ARE the argument. Check that every
example's negations, their placement, and the infinite names (hyphenated "not-man", "not-just") match the Latin exactly, and that each
table's cells match their Latin cells. The tier rule *hoc/id esse A quod B* = "what is B is A" (subject-first): flag inversions.

⛔ Do NOT read `src/english/7771/cruces.md`, `translate/boethius-c11/RUN.md`, `data/briefs/7771-PENDING-TEI-PATCHES.md` or any other
reader's output before forming your findings (they become an answer key and cap recall). You may consult cruces.md AFTER, to mark each
finding "already logged" or "new". Glossary choices (e.g. *potestas* "power" / *potentia* "potency", *secundum placitum* "according to
pleasure", *colligere* "to infer") are ruled: not findings unless a site uses the wrong one.
Markers in the English (`[var:]`, `[sic:]`, `[cj:]`, `[d:]`, `[nt:]`, `[fig:]`, ⟦p⟧/⟦s⟧, anchors) are not your subject unless one makes the
English say something the Latin does not.

**Count negations per chunk on both sides** (non, nec, neque, nisi, haud, nunquam, nullus, nihil, nemo, ne, nescio/nolo forms) and
explain every mismatch. **Name every chunk you read and found clean**, and every candidate you rejected with the reason.

Output: `data/briefs/7771-BLIND-READ-<X>.md` — per finding: chunk/⟦p⟧/⟦s⟧/column, Latin, English, class (neg / err / migne / register),
proposed fix, confidence. Then clean chunks, rejected candidates, negation table. No edits to any chunk. No sub-agents, no commits, no
API calls, no web. Scratch: `/private/tmp/claude-501/s/495194810034/scratchpad/blind-7771-<X>/`.
