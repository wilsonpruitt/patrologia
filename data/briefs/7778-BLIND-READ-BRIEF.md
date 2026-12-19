# 7778 (Boethius, *Commentaria in Topica Ciceronis*) — blind read brief (2026-12-19). Binds readers R-A, R-B, R-C.
Ranges: **R-A chunks 0000–0013** (1039D–1083, ≈18.6K words) · **R-B 0014–0027** (1083B–1129, ≈20.0K) · **R-C 0028–0041** (1129C–1174A, ≈18.7K).

You are a BLIND polarity reader (`translation-runbook.md` step 4a — read it). Read the English against its Latin twin
(`src/latin/7778/NNNN.md` ↔ `src/english/7778/NNNN.md`), sentence by sentence, over YOUR range only, hunting:
1. **Our defects (the serious class):** a negation the Latin prints that the English drops, or one the English adds; scope of a negation
   changed; a word translated as its opposite or as something it does not mean to rescue a sentence; an omitted or added clause; a
   mistranslation that changes who does what to whom.
2. **Migne's defects:** a sentence that contradicts its own neighbour because of the printed Latin (a dropped/intrusive *non*, a
   sense-reversing letter or comma). Report; do not fix.
3. **Errors of sense** generally (wrong referent, tense, mood, person), and register breaches against `translation-style.md`.

This is a commentary on the topics, and its examples ARE the argument: the civil-law cases (wills, wards, usucapion, walls, rain water),
the definitions, and above all the **modes of the hypothetical syllogism in Book V** (0028–0032: *si dies est, lux est*; *non et dies est et
nox*; the seven modes, their premisses and conclusions). Check that every example's negations, their placement and their conclusions match
the Latin exactly. Cicero's lemmata are translated as Boethius prints them (no correction toward a modern *Topica*). The tier rule *hoc/id
esse A quod B* = "what is B is A" (subject-first): flag inversions.

⛔ Do NOT read `src/english/7778/cruces.md`, `translate/boethius-c12/RUN.md`, `data/briefs/7778-PENDING-TEI-PATCHES.md` or any other
reader's output before forming your findings (they become an answer key and cap recall). AFTER your findings are written you MUST open
`translate/boethius-c12/RUN.md` "Owed to later stints" → the "For the blind read" list, and give a verdict (stands / fix: … / Migne) on
every item in YOUR range; and you may consult cruces.md to mark each of your findings "already logged" or "new". Glossary choices are ruled
(e.g. *consecutio* "sequel", *consequentia* "consequence", *intelligentia* "intelligence", *privatoria* "privatory", *colligere* "to infer"
where it concludes): not findings unless a site uses the wrong one.
Markers in the English (`[var:]`, `[sic:]`, `[cj:]`, `[d:]`, `[nt:]`, ⟦p⟧/⟦s⟧, anchors) are not your subject unless one makes the English
say something the Latin does not — but DO say, for each `[cj:]` in your range, whether you agree the printed Latin fails.

**Count negations per chunk on both sides** (non, nec, neque, nisi, haud, nunquam, nullus, nihil, nemo, ne, nescio/nolo forms) and
explain every mismatch. **Name every chunk you read and found clean**, and every candidate you rejected with the reason.

Output: `data/briefs/7778-BLIND-READ-<X>.md` — per finding: chunk/⟦p⟧/⟦s⟧/column, Latin, English, class (neg / err / migne / register),
proposed fix, confidence. Then the verdicts on the RUN.md list, clean chunks, rejected candidates, negation table. No edits to any chunk.
No sub-agents, no commits, no API calls, no web. Scratch: `/private/tmp/claude-501/s/449005677541/scratchpad/blind-7778-<X>/`.
