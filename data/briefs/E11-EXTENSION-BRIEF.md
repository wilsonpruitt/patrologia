# Brief: apply the E11 ruling to 7745 (A5) and 7783 (A6): PL 63 and PL 64

**Wilson's ruling, 2026-12-02:** extend `translation-style.md` E11 ("Two printings: the English follows the reading that CONSTRUES") from PL 122
to PL 63 and PL 64. Read E11 and E12 (translation-style.md lines ≈ 492–510) first. Both printings are Migne; where they differ, the English follows
the one that construes, the cruces record the other; the construing reading must be PRINTED somewhere (our scan, or a copy of the second
printing), never conjectured; it applies only where the two readings are a printing difference.

**What changes for these two works (decided by the orchestrator, because here the TEI sides with the DEFECTIVE printing):** the TEI is patched
TOWARD the construing printing, so the Latin pane and the English agree. The patch mechanism is `data/tei-patches/<idno>.json`, applied by
`chunk-work.mjs`; a patch `why` names both printings and the pages. **No marker** (`[sic:]`/`[var:]`) is fired for a printing difference
(it accuses no one); the crux records the other printing.

## Works and scans
- **7745** *Ars geometriae et arithmeticae* (PL 63): our scan `raw/scans/pl063/pl063.pdf`, page = (col + 11)/2; second printing
  `raw/scans/pl063-w2/patrologiaecurs204unkngoog.pdf` page = (col + 15)/2 and `…208unkngoog.pdf` page = (col + 7)/2. Cruces §Z in `src/english/7745/cruces.md`
  lists the six sites where the English already follows OUR SCAN's reading because the TEI's (= the second printing's) does not construe:
  1355B *sine rationis* → *ratione finis*; 1361A *sucorescit* → *succrescit*; 1361B *quidun quam* → *quid unquam*; 1361C *medietatis* → *medietatem*;
  1363A *insipientes* → *incipientes*; 1363C *paralitatis* → *parallelitatis*. Here our scan is the construing printing: **patch the TEI toward it**
  (the English needs no change at these six, but check each against the Latin pane after the re-chunk, and update the crux to say "patched under E11").
- **7783** *De disciplina scholarium* (PL 64): our scan `raw/scans/pl064/pl064.pdf`, page = (col + 15)/2; second printing
  `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 13)/2. Here our scan has dropped or split type and the TEI copied it; the second
  printing prints the whole word: **patch the TEI toward the second printing and change the English from the italic fragment to the whole word and its
  translation** (the sentence must now construe: e.g. at 1226D *De et* → *Debet* gives the sentence its main verb). Sites (cruces Convention 2 and the
  printing-difference tables in all three stints): 1225D *es et* → *esset*; 1226C *li et* → *licet*; 1226D *De et* → *Debet*; 1230D *es* → *est*;
  1231C *al quo* → *aliquo*; 1231D *cuja* → *cujas* (a real word, so decide: does *cujas* construe where *cuja* does not? say why); 1232B *a finium* →
  *affinium*; 1232D *bima um* → *bimatum*; 1234C *inte est* → *interest*; 1237D *favo is* → *favoris*. **Also the three cases held for one-witness doubt,
  now licensed by E11 where the second printing's reading is printed and construes and ours does not:** 1234C *uni nesciens* / ours *u␣i* → *uti nesciens*;
  1238B *Cante* (ours *u*/*n* unclear) → *Caute* if it construes better; 1230D *ariocopi* (non-word; second printing *artocopi*, "baker's").
  **Read each cruces entry for the site, and look at the plate (both printings, 600 dpi) at any site you are not sure of.**
  Do NOT patch the many other differences where the TEI/our scan reading already construes and only the second printing differs (E11 applies only where
  the TEI's reading does not construe). `data/briefs/7783-PENDING-TEI-PATCHES.md` lists patches already applied or held.

## Do
1. For each work: add the patches to `data/tei-patches/<idno>.json` (find/replace shape as the existing entries; find strings must match exactly once in
   `sources/pl/tei/<idno>.xml`; if a find string crosses a TEI line break, narrow it, as stint 1 of A6 did).
2. Back up `src/latin/<idno>/` to your scratch dir, run `node scripts/chunk-work.mjs <idno>`, then `node scripts/mark-sentences.mjs <idno> --force`
   (this is licensed for these two works only; sentence ids must not move: diff against the backup and confirm that only the patched words and the
   `words:` counts changed and the sentence count is unchanged: 7745 = 243, 7783 = 343).
3. Edit the English at each changed site (7783: fragment → whole word; sentence re-read so it construes; 7745: check only). Also mirror the changed
   `words:` count in each English chunk's frontmatter (it must be a verbatim copy of the Latin's).
4. Update the cruces: change each affected entry (and Convention 2 in 7783, §Z in 7745) to say the site was resolved under E11 (Wilson, 2026-12-02), naming the
   printing followed. Do not delete the history.
5. `node scripts/verify-english.mjs <idno>` must pass for both; `node scripts/plate-gate.mjs <idno>` too.
6. Report: the patch list per work, the English edits (before → after) at each 7783 site, any site you did NOT change and why, the diff summary, verify output.

## Do NOT
Edit translation-style.md (the orchestrator records the ruling), `data/plate-reads.json`, scripts, the site, `englishState`, the author bio, or anything outside
`data/tei-patches/`, `src/latin/{7745,7783}/`, `src/english/{7745,7783}/`; deploy; push; delegate. Never invent a reading: every replacement must be a word you
saw printed in a copy.
