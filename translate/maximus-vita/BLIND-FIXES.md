# Blind-read fixes — Maximus *Vita* (R7). Coordinator rulings, 2026-12-07

Apply to the CARDS (`translate/maximus-vita/vi-00N.en.md`), then rebuild. Reports: `data/briefs/MAXIMUS-VITA-BLIND-READ-R{1,2}.md` (proposed wording there).

## R1 (0001–0003 = vi-001–003)
1. **F1 ACCEPTED (vi-001 §3, col. 72).** «ὃν γε οὐδὲν τῶν ὄντων ἐπῆρεν»: ἐπῆρεν is the main verb → «whom nothing of the things that exist lifted up, nor persuaded to think
   greater things of himself» (fit to the sentence).
2. **F2 ACCEPTED, as a denial (vi-001 §3, col. 72).** «πολλοῦ δέον καὶ φάναι, ἢ … ἢ …»: recast as a statement: «it is far from being so much as sayable that anything of the
   sort ever concerned that man, or that …» (R1's wording; fit). Update the T note / crux wording if it calls them questions.
3. **F3 ACCEPTED (vi-001 §5, col. 73).** «οὐκ ἀρχὴν μᾶλλον ἢ λειτουργίαν ὑπεύθυνον» → «thinking it not an office so much as an accountable service».
4. F4 REJECTED: ὑπερούσιος = «supra-essential» is the Maximus series rule (the *Acta* and the Capita); «supra-good» follows it.
5. Sentence-marker «duplicates» (⟦s1⟧… per ⟦pN⟧): numbering restarts per paragraph — by design, no change.

## R2 (0004–0006 = vi-004–006): English clean (0 findings in classes 1–3, 5)
6. **BUILD BUG — Greek doublings Migne does not print (plate-read by R2, p52 + p54):** `src/greek/maximus-confessor-vita/0005.md` §28 col. 97 «προὔφερε· προὔφερε·»;
   §29 col. 97 «εἰ μία ἐνέργεια, φησὶν,» twice; §33 col. 101 «οὐκ οὐκ ἂν ἐπαύσαντο». Find the cause (a hand/table patch applied over text already corrected? a break row?),
   fix it at the source table, and **audit all six Greek chunks**: every repeated word or repeated 2–6-word sequence (shingles) must be checked against the plate and stand only if
   Migne prints it twice. List each.
7. Brief error only (no change): μίαν not printed is col. 97, not 101.

## Then
8. Apply items 1–3 to the cards; rebuild the *Vita* chain as in `BUILD.md` (the *Acta* page must stay byte-identical; nothing else rebuilt).
   `node scripts/polarity-record.mjs maximus-confessor-vita --chunks 6 --sites 1 --note "blind read 2 Opus readers 2026-12-07; 1 site (§5 οὐκ ἀρχὴν μᾶλλον ἢ …), fixed"`,
   then `node scripts/preflight.mjs` → 12/12. Confirm: built Greek 0 «…», 0 doublings (item 6 list), the three English fixes on the built page.
   Report: each item old → new, the item-6 audit, preflight. Do NOT deploy, push or commit.
