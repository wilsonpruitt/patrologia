# 7748 (Boethius, *De musica*): blind read brief (2026-12-23). Binds readers R-A and R-B.
Ranges: **R-A chunks 0000–0016** (1167C–1232D, Books I–II, III.1–8, ≈18.2K Latin words) · **R-B 0017–0034** (1233A–1300B, III.9 to the end, ≈16.9K).

You are a BLIND reader (`translation-runbook.md` step 4a: read it; and `translation-style.md` Patterns 7, 7a, 17, 18). Read the English against its Latin twin
(`src/latin/7748/NNNN.md` ↔ `src/english/7748/NNNN.md`), sentence by sentence, over YOUR range:
1. **Our defects (the serious class):** a negation dropped, added or moved in scope; a word turned into its opposite; an omitted or added clause; who does what to
   whom; **greater / lesser, higher / lower in pitch against longer / shorter in space, stretched / slackened, acute / grave, one string or letter for another, movable / immovable, whose opinion a clause is, crossed**; a comparison attached to the wrong member.
2. **Errors of sense:** wrong referent, tense, mood, case; a construction misread.
3. **The mathematics.** For every sentence that states a number, a sum, a product, a difference, a proportion or a rule, WORK it from the English alone. If the English
   is false, look at the Latin: ours false = class 1; Latin false too = Migne's (report whether a marker stands). Work each construction by letters and each step of the monochord to its result. This is the main thing your eyes add.
4. **Silent repairs:** the English translates a word or number the Latin does not print, with no marker (such a place carries `[cj:]` or `[sic:]`).
5. **Tables and diagrams:** at each `[fig: fNN | …]` open `data/plate-figures/7748/fNN.html` (and `fNN.en.html`) for a table; for a diagram judge the caption. Does the
   sentence before it introduce THIS one, and are the numbers the text states in it? *18 [read 81]* style marks and `(?)` are ruled. `[sg: sNN]` is a printed musical sign: only its place and the words describing it
   are your subject. `[vl: …]` in the Latin is a variant from Glareanus's margin and is Latin-only; a `[vl: x+ | …]` has its English in `[nt: …]`: check it.
6. **Register:** an English sentence a careful reader cannot follow at all, with a wording that would stay literal. The house style is literal on purpose: mere stiffness is not a
   finding. `[1097A]`-style marks and ⟦p⟧/⟦s⟧ are not your subject.

RULED renderings (a finding only where the wrong one stands or two are crossed): D2's number words (*sesquialter, sesquitertian, sesquioctave, superparticular, superpartient, multiple*; *proportio* proportion, *ratio* account / reason, NEVER "ratio"; *medietas* mean / half); *symphonia*
symphony, *consonantia* consonance, *concinentia* accord, *concordia* concord, *harmonia* harmony; diatessaron, diapente, diapason, bis diapason; *vox* voice, *sonus* sound, *phthongus* phthong; *acutus / gravis* acute / grave; *intendo / remitto* stretch / slacken; *nervus* string,
*chorda* chord; *cantilena* song; *genus* kind; *semitonium* semitone, *hemitonium* hemitone, *diesis, apotome, comma, schisma, diaschisma*; *regula* ruler / rule; *spissus* close-set; *immobilis, stabilis, stans* immovable, stable, standing; string names roman, nominative; *arbitror*
think, *puto* suppose, *appello* name, *voco* call; *thou* for every singular; British spelling. The English reads on across a full stop where the page's stop cuts one sentence in two (ruled): check that each such join is right, and report any fragment still standing.

⛔ Do NOT read `src/english/7748/cruces.md`, `translate/boethius-d3/RUN.md` or the other reader's file before your findings are written. AFTERWARDS: open cruces.md, give a verdict
(stands / fix: … / Migne) on every numbered crux in your range that concerns sense and on every marker, and mark each finding "already logged" or "new".
⛔ No English translation of this work, of Nicomachus or of Ptolemy may be consulted or quoted, from memory included: judge the English by the Latin alone.

**Count negations per chunk on both sides** and explain every mismatch. Name every chunk found clean, and every candidate you rejected with the reason.
Output, written AS YOU GO: `data/briefs/7748-BLIND-READ-<X>.md`: chunk/⟦p⟧/⟦s⟧/column, Latin, English, class, proposed fix, confidence; then verdicts, clean chunks, rejected
candidates, negation table. No edits to any chunk, no sub-agents, no commits, no API calls, no web.
Scratch: `/private/tmp/claude-501/s/558897768654/scratchpad/blind-7748-<X>/`.
