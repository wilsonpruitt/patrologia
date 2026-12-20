# 7769 (Boethius, *In Categorias Aristotelis*) — blind read brief (2026-12-20). Binds readers R-A, R-B, R-C.
Ranges: **R-A chunks 0000–0014** (159A–204C, ≈19.5K words) · **R-B 0015–0028** (204D–247A, ≈18.8K) · **R-C 0029–0044** (247A–294C, ≈20.1K).

You are a BLIND polarity reader (`translation-runbook.md` step 4a — read it). Read the English against its Latin twin
(`src/latin/7769/NNNN.md` ↔ `src/english/7769/NNNN.md`), sentence by sentence, over YOUR range only, hunting:
1. **Our defects (the serious class):** a negation the Latin prints that the English drops, or one the English adds; scope of a negation
   changed; a word translated as its opposite or as something it does not mean to rescue a sentence; an omitted or added clause; a
   mistranslation that changes who does what to whom.
2. **Migne's defects:** a sentence that contradicts its own neighbour because of the printed Latin (a dropped/intrusive *non*, a
   sense-reversing letter or comma). Report; do not fix.
3. **Errors of sense** generally (wrong referent, tense, mood, person), and register breaches against `translation-style.md`.

This is a commentary on Aristotle's *Categories*, and its examples ARE the argument: what is said *of* a subject vs *in* a subject
(Socrates, man, animal, grammar, white); the definitions of equivocals, univocals, denominatives; the properties of substance, quantity
(continuous / discrete, the line, number, time, place), relatives (master/slave, double/half, knowledge/the knowable — "simul natura"),
quality (the four species), and above all **Book IV on opposites** (0035–0044: relatives, contraries with and without a middle, privation
and habit, affirmation and negation, "prior", "simultaneous", the species of motion, "having"), where negation is the subject matter.
Check that every example's negations, their placement and their conclusions match the Latin exactly. Aristotle's lemmata are Boethius's
own Latin and are translated as printed (no correction toward the Greek). The tier rule *hoc/id esse A quod B* = "what is B is A"
(subject-first): flag inversions. ⚑ *non omnino* is rendered "not altogether" or "not at all" BY THE SENSE OF EACH SITE (ruling): judge every
site in your range against its lemma.

⛔ Do NOT read `src/english/7769/cruces.md`, `translate/boethius-c13/RUN.md`, or any other reader's output before forming your findings (they
become an answer key and cap recall). AFTER your findings are written you MUST open `translate/boethius-c13/RUN.md` "Owed to later stints" →
the "For the blind read" list, and give a verdict (stands / fix: … / Migne) on every item in YOUR range; and you may consult cruces.md to mark
each of your findings "already logged" or "new". Glossary choices are ruled (e.g. *praedicamentum* "predicament" vs *categoria* "category",
*ad aliquid* "towards something", *passio* "passion", *pati* "to suffer", *studiosus* "zealous", *intelligentia* "intelligence" / *intellectus*
"understanding", *in eo quod quale sit* "in respect of of-what-quality it is"): not findings unless a site uses the wrong one.
Markers in the English (`[var:]`, `[sic:]`, `[cj:]`, `[d:]`, `[fig:]`, ⟦p⟧/⟦s⟧, anchors) are not your subject unless one makes the English
say something the Latin does not — but DO say, for each `[cj:]` in your range, whether you agree the printed Latin fails (the conjecture
classes ruled: the Latin does not construe; a negative printed dropped or doubled against the work's own argument; a paraphrase that
contradicts or misnames its own immediately preceding lemma).

**Count negations per chunk on both sides** (non, nec, neque, nisi, haud, nunquam, nullus, nihil, nemo, ne, nescio/nolo forms; im-/in-
privatives where they carry the argument) and explain every mismatch. **Name every chunk you read and found clean**, and every candidate you
rejected with the reason.

Output: `data/briefs/7769-BLIND-READ-<X>.md` — per finding: chunk/⟦p⟧/⟦s⟧/column, Latin, English, class (neg / err / migne / register),
proposed fix, confidence. Then the verdicts on the RUN.md list, clean chunks, rejected candidates, negation table. No edits to any chunk.
No sub-agents, no commits, no API calls, no web. Scratch: `/private/tmp/claude-501/s/449005677541/scratchpad/blind-7769-<X>/`.
