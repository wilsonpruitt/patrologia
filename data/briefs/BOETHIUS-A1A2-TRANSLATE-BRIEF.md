# Brief: translate 7790 + 7792 (Boethius A1 + A2) and read the plates inline

Boethius queue A1 *Distinctio locorum rhetoricorum* (7790, PL 64.1221D–1224C, 1 chunk) and A2 *Speculatio de rhetoricae
cognatione* (7792, PL 64.1217C–1222C, 2 chunks). You are an Opus agent. Total ≈2,150 Latin words. **Do all three chunks,
do not stop early.** Orchestrator: Sonnet. Score: `translation-runbook.md` (agent template, steps 2–4b), `CLAUDE.md`,
`translation-style.md` (frozen; follow exactly), anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`.

## Inputs (all done; do not redo)
- Latin chunks `src/latin/7790/0000.md`, `src/latin/7792/0000.md`, `0001.md`, with `⟦pN⟧/⟦sN⟧` anchors stamped and
  Migne's foot-of-page notes already injected as `[cn: a | …]` (3 in 7790, 11 in 7792; all keys are raised LETTERS,
  restarting per page; read at the plate 2026-12-02, `data/plate-notes/7790.tsv`, `7792.tsv`).
- Scan: `raw/scans/pl064/pl064.pdf`, **PDF page = (column + 15) / 2**, so pages **616–619** (616 = cols 1217/1218,
  617 = 1219/1220, 618 = 1221/1222, 619 = 1223/1224). ⚠ **p618 is clipped on our copy**: col 1221 is blank above its last
  five lines and col 1222 loses 1–10 characters at every line opening. Second witness (a different printing, setting
  keys as (a)): archive.org `patrologiaecurs12unkngoog` (catalogued as Augustine; it IS PL 64). Download its PDF ONCE to
  `raw/scans/pl064-w2/` (`https://archive.org/download/patrologiaecurs12unkngoog/patrologiaecurs12unkngoog.pdf`, 53 MB;
  never page by page), and calibrate by the printed corners (the previous reader's leaf map was n = (col + 1985)/2, an
  archive LEAF number, not necessarily the PDF page). The previous stint found the clipped lines agree with our TEI.
- Notes stint's report is in `data/briefs/7790-7792-PLATE-READS-notes.json` and its sense-bearing leads: note f (7792, p617
  col 1220): codex reads *nam in exordiis sint* where we print *Nam nisi adsint*; notes a and b: codex has *illa…illa*
  for *haec…haec*; note c: Migne queries *nititur* → *utitur*; note e *et* for *quae*; note i *causam*; 7790 note a
  (p619, "Deest *sine* in cod.") reverses the sense of "Illa vero sine his esse non possunt". The 7790 note keyed to
  the author line is placed at the head as `## (a) Distinctio…` (precedent 7090).

## Do
1. **Translate** all three chunks to `src/english/7790/0000.md`, `src/english/7792/0000.md`, `src/english/7792/0001.md`.
   Copy each chunk's frontmatter verbatim. Follow the agent template in the runbook: column anchors verbatim, every
   `⟦p⟧` verbatim, an `⟦s⟧` where each English sentence begins (merged `⟦s2+s3⟧` / repeated id where needed), `## ` heads 1:1,
   negation fidelity (7a): translate what is printed, never rescue a sentence by reversing a word; rhetorical terms keep
   one English rendering throughout (set the glossary at the top of cruces). Em-dashes rare.
   **Notes `[cn: a | …]`:** read `translation-style.md` on the lettered/asterisk layer and run
   `node scripts/verify-english.mjs <idno>` to learn what it requires opposite them. The layer's ruling: a note that is a
   SENTENCE gets a translated `[nt: …]` at the same point; a bare codex reading ("Cod., *illa*.") needs the verifier's
   treatment, whatever it is; report what the verifier demanded. Do not invent a format.
2. **Read every page 616–619 at the plate in full, inline, while you translate** (runbook 4a″, "every page, not a
   sample"): corner numbers FIRST, collate our Latin against the plate, and where the TEI departs from Migne's page, decide
   by the plate and the second witness (never frequency alone). Markers `[sic:]`/`[var:]`/`[d:]` are public claims about
   Migne's page: fire one ONLY on a column you have read at the plate in this stint; a defect you cannot place stays a
   crux. TEI digitization faults go to the tei-patch mechanism used elsewhere (`data/tei-patches/<idno>.json`; read
   `scripts/chunk-work.mjs` for its find/replace shape; re-chunk would then be needed, so list them in your report and
   do NOT apply them yourself).
3. **Cruces** to `src/english/7790/cruces.md` and `src/english/7792/cruces.md` (column + reading + note); the codex-variant
   notes that change the sense belong there too, with the construal you chose.
4. **Plate reads** to the stint-scoped `data/briefs/7790-7792-PLATE-READS-tr.json` (shape: head of `data/plate-reads.json`).
   NOT `data/plate-reads.json` itself.
5. Run `node scripts/verify-english.mjs 7790` and `7792`; both must pass. Fix what you broke.

## Do NOT
Edit `src/latin/`, re-chunk, touch `data/plate-notes/`, build the site, set `englishState`, deploy, or delegate.
Never write a reading you did not see. One page at a time through the image reader; stop at the first failure and say so.

## Report (exact, short)
Chunks written; verify results; the verifier's demands about `[cn:]`/`[nt:]`; every marker fired (with the column and
the plate read behind it); proposed TEI patches; cruces count; what you could not read; tokens used if you can see it.
