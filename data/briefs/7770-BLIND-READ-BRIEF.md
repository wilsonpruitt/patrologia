# 7770 (Boethius, *In librum De interpretatione*, editio secunda) — blind read brief (2026-12-22). Binds readers R-A … R-E.
Ranges (≈21K Latin words each): **R-A chunks 0000–0017** (393A–447B, Book I and the opening of Book II) · **R-B 0018–0035** (447C–495A) ·
**R-C 0036–0053** (495A–542A, incl. future contingents) · **R-D 0054–0072** (542A–591C, incl. the 553–556 table, Book V, modal enunciations) ·
**R-E 0073–0094** (591C–640A, Book VI to the end).

You are a BLIND polarity reader (`translation-runbook.md` step 4a — read it). Read the English against its Latin twin
(`src/latin/7770/NNNN.md` ↔ `src/english/7770/NNNN.md`), sentence by sentence, over YOUR range only, hunting:
1. **Our defects (the serious class):** a negation the Latin prints that the English drops, or one the English adds; scope of a negation
   changed; a word translated as its opposite or as something it does not mean to rescue a sentence; an omitted or added clause; a
   mistranslation that changes who does what to whom.
2. **Migne's defects:** a sentence that contradicts its own neighbour because of the printed Latin (a dropped/intrusive *non*, a
   sense-reversing letter or comma, true/false interchanged). Report; do not fix.
3. **Errors of sense** generally (wrong referent, tense, mood, person), and register breaches against `translation-style.md`.

This is the longer commentary on Aristotle's *De interpretatione*, and **negation is its subject matter**: name and verb (by convention,
*ad placitum*); the enunciation, affirmation and negation; contradiction and contrariety; the square of opposition; universal / particular /
indefinite (*indefinita*) and infinite (*infinitum*) names and verbs (*non homo*, *non currit*); future contingents (the sea battle) and
necessity; transposed terms (*est homo albus* / *est albus homo*, kept in Latin order on purpose); modal propositions (*possibile,
contingens, impossibile, necessarium*) and where the *non* falls (at the mode or at the verb: *non possibile esse* ≠ *possibile non esse*);
the modal consequences; contrary opinions (true/false, good/not-good). Where the argument is ABOUT the particle *non*, the English names
the particle ("the 'not'"), and that is correct. Check that every example's negations, their placement, their order and their conclusions
match the Latin exactly, and that every TABLE row (cells set ` | `) matches its Latin row cell for cell. Aristotle's lemmata are Boethius's
own Latin and are translated as printed (no correction toward the Greek or toward 7771's printing). ⚑ *non omnino*, *omnino non* and
*nec omnino* are rendered BY THE SENSE OF EACH SITE ("not altogether" / "not at all"): judge every site in your range.

⛔ Do NOT read `src/english/7770/cruces.md`, `translate/boethius-c14/RUN.md`, or any other reader's output before forming your findings (they
become an answer key and cap recall). AFTER your findings are written you MUST (a) open `src/english/7770/cruces.md`, find every item in
YOUR range that a stint section names for the blind read (search "blind read", "polarity-adjacent", "crux only", and every `[cj:]`), and
give a verdict (stands / fix: … / Migne) on each; and (b) mark each of your own findings "already logged" or "new". Glossary choices are
ruled (e.g. *enuntiatio* "enunciation", *propositio* "proposition", *ad placitum* "at pleasure", *praedicamentum* "predicament",
*infinitus* "infinite", *indefinitus* "indefinite", *contingens* "contingent", *animus* "mind", *anima* "soul"): not findings unless a site
uses the wrong one or a term is rendered two ways inside your range without a stated reason.
Markers in the English (`[var:]`, `[sic:]`, `[cj:]`, `[d:]`, `[fig:]`, `[nt:]`, Migne's own "[perhaps: …]", ⟦p⟧/⟦s⟧, anchors) are not your
subject unless one makes the English say something the Latin does not — but DO say, for each `[cj:]` and `[sic:]` in your range, whether
you agree the printed Latin fails. The conjecture classes ruled: polarity by EFFECT (a dropped/doubled/intrusive negative or privative the
work's own argument contradicts; true/false interchanged; a comma that moves a *non* to the wrong clause); a lemma word the commentary
ARGUES FROM in a different form; a paraphrase that contradicts or misnames its own lemma; a word division or non-word that leaves the
construction broken. A real word that merely reads oddly, a case slip, a converse paraphrase, or an emphatic negative that agrees with the
argument is crux only by ruling.

**Count negations per chunk on both sides** (non, nec, neque, nisi, haud, nunquam, nullus, nihil, nemo, ne, nescio/nolo forms; im-/in-
privatives where they carry the argument) and explain every mismatch. **Name every chunk you read and found clean**, and every candidate you
rejected with the reason.

Output: `data/briefs/7770-BLIND-READ-<X>.md` — per finding: chunk/⟦p⟧/⟦s⟧/column, Latin, English, class (neg / err / migne / register),
proposed fix, confidence. Then the verdicts on the cruces items, clean chunks, rejected candidates, negation table. Write the file AS YOU GO
(findings appended per chunk), so nothing is lost if your context fills. No edits to any chunk. No sub-agents, no commits, no API calls, no
web. Scratch: `/private/tmp/claude-501/s/558897768654/scratchpad/blind-7770-<X>/`.
