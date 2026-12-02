# Brief: recover Migne's foot-of-page notes for 7790 + 7792 (Boethius A1 + A2), PL 64 cols 1217–1224

You are an Opus agent doing STEP 1a of `translation-runbook.md` for two short works, in full (CLAUDE.md "BIAS TO
EXHAUSTIVENESS": every page, every note, one visit). Read `CLAUDE.md` (sections "Migne's conjecture notes", "THE
ASTERISK LAYER", "A VOLUME HAS MORE THAN ONE SCAN") and the header comment of `scripts/inject-plate-notes.mjs` first.

## The works
- **7790** *Distinctio locorum rhetoricorum*, 64.1221D–1224C, Latin chunk `src/latin/7790/0000.md`.
- **7792** *Speculatio de rhetoricae cognatione*, 64.1217C–1222C, chunks `src/latin/7792/0000.md`, `0001.md`.
- Both are Pseudo/minor rhetorical pieces printed by Migne from Boethius's *Opera*, with codex variants noted at the foot.

## The scan (already on disk; do NOT download anything else bulk)
`raw/scans/pl064/pl064.pdf` (archive.org `patrologiaecurs16goog`, 837 pp). **Calibrated 2026-12-02 against the printed
corners: PDF page = (column + 15) / 2** — p616 = cols 1217/1218, p619 = cols 1223/1224. Your pages are **616, 617, 618,
619**. Render with `pdftoppm -f P -l P -r 300 -png raw/scans/pl064/pl064.pdf <scratch>/pNNN`. Read the corner numbers
FIRST on every page. Use your OWN scratch subdirectory under the session scratchpad
`/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/` (make `notes-agent/`).

## What the first look found (verify, do not trust)
- p616 (1217/1218): asterisk note at foot ("Ita loquitur auctor etiam c. 11."), plus a raised `*` in the text near the top of
  col 1217 ("…est. *"). Work division (Speculatio begins 1217C?) falls mid-page; also a second note(s) near the head.
- p617 (1219/1220): a LETTERED layer, a–i, restarting on the page (`a Cod., illa.`, `b Cod., illa.`, `c Num pro utitur?`,
  `d Ita cod. At infra, hisdem.`, `e Cod., et pro quae.`, `f Cod., nam in exordiis sint.`, `g Cod., earum.`, `h Deest in cod.
  rhetoricae.`, `i Cod., causam.`). Also raised `*` marks? Check.
- p618 (1221/1222): ⚠ **OUR SCAN IS CLIPPED/DAMAGED ON THE LEFT: the text of col 1221 loses its line openings.** Notes
  at foot: an asterisk note ("Fit epilogus. Recole autem II. 2." under 1221/1222) and, under the opening of the Distinctio
  (1221D onward), two lettered notes `a In cod. Mallii, et mox Boecii. Sed rectiorem horum nominum scripturam pono ex
  antiquissimo Boetii de Consolatione codice Vat. 3363` and `b Confer Cic. Rhet. II, 9 sqq.`; the Distinctio's title also
  carries a raised `*`/mark after BOETII. Read all of it.
- p619 (1223/1224): the end of the Distinctio (ends col 1224C) with a foot note `* Deest sine in cod.`, then the APPENDIX
  head for *De disciplina scholarium* (a DIFFERENT work, 2790, not yours; do not record its notes).
Treat all of the above as leads: **read every page in full, columns AND foot, and find everything.**

## Deliverables
1. **`data/plate-notes/7790.tsv`** and **`data/plate-notes/7792.tsv`**, in the format of `data/plate-notes/7090.tsv` /
   `11613.tsv` (header: `page col note_no note_text anchor_words anchor_in_our_latin layer`). Keys exactly as Migne prints
   them: the letter, or `*`. Follow the injector's rules for anchors: strict, findable ONCE in our Latin chunk, apparatus
   invisible to the matcher; run `node scripts/inject-plate-notes.mjs <idno> --dry-run` and fix every reported row (a row it
   skips or finds ambiguous is a defect in your row, never guess a placement). The raised letter/mark in OUR TEI may be
   present as ª or a superscript, or absent: look at the chunk text and say which. Latin chunks are NOT to be edited by hand.
   Layer = `cn` for all of these (they are Migne's editorial/codex notes in his own voice).
2. **Second witness for the clipped p618.** Our scan clips col 1221's line openings. `data/volumes.json` lists other
   scans for PL 64 (two Google Books ids `Ov-Mhvb60-wC`, `jfIQAAAAYAAJ`); check whether either is reachable without bulk
   download (Google Books page images by id; the anonymous API quota is known exhausted, so try the web reader image URL
   only a few times) and for **Gallica** if a PL 64 ark is known to you or findable in two searches. **Do not spend more than
   a modest effort**; if no second witness is reachable, say so plainly. For every line opening on p618 that our scan
   clips AND that matters (a note anchor, a reading you cannot confirm), record it in the report. A text defect in our TEI
   is a TEI-patch or a crux, never an invented reading. Never guess a clipped letter.
3. **Record reads** in a stint-scoped file `data/briefs/7790-7792-PLATE-READS-notes.json` (do NOT edit
   `data/plate-reads.json`): for each page 616–619: page, corners as read, "read in full: yes", notes found (count), clip
   status. Format: follow whatever `scripts/plate-gate.mjs` expects in `data/plate-reads.json` (read its head to copy shape).
4. **Do NOT** re-chunk, set coverage, translate, or touch `src/`. The orchestrator re-chunks after you report.

## Report (end of your run)
Short and exact: per page the corners you read, the number of notes by layer (letters / asterisk), the dry-run result for
each TSV (rows placed / skipped), p618's clip status and any second witness found, and anything that would make a
translator misread the Latin. Name what you could NOT read. Do not summarize what you did not do as done.

## Stop rules
If an image read fails or a page is illegible, say so and stop on that page; never write a note text you did not see
(image-reading agents have written unseen text when a limit bit: ONE page at a time, and stop at the first failure).
No delegation, no sub-agents.
