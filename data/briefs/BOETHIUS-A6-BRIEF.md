# Brief: Boethius A6 *De disciplina scholarium* (text 7783, work 2790), PL 64.1223D–1238D, THREE sequential stints

6,616 Latin words in 6 chunks (0000 1223D–1226D 956w *Prooemium* + *Caput primum*; 0001 1227A–1228C 902w *Caput II*; 0002 1228D–1230A
649w *Caput III*; 0003 1230B–1233C 1,699w *Caput IV*; 0004 1233D–1234D 585w *Caput V*; 0005 1235A–1238D 1,832w *Caput VI* + a closing
passage of SEVEN LINES OF VERSE at 1238D). A medieval school-life treatise (the duties of the student and the master, in six chapters)
printed by Migne in the Appendix to the philosophical works of Boethius: **do not name an author but Migne's heading** (the plate
head reads "APPENDIX AD OPERA PHILOSOPHICA BOETII. AN. MANL. SEV. BOETII DE DISCIPLINA SCHOLARIUM"). It begins at the FOOT of p619
(cols 1223D–1224), under the end of the previous work. Pipeline = the A3/A4/A5 pipeline: read `data/briefs/BOETHIUS-A5-BRIEF.md`
(the template for a multi-stint work; its "Do NOT" list and Report format apply) and `data/briefs/BOETHIUS-A4-BRIEF.md`, `CLAUDE.md`
(sections: conjecture notes, the asterisk/letter layer, second witnesses, exhaustiveness), `translation-runbook.md` (agent template,
1a, 1a′, 2–4b), `translation-style.md` (frozen), the anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`, and the PL
precedents `src/english/7792/`, `7749/`, `7779/`, `7745/` (glossary + cruces shape; `[nt:]` opposite every `[cn:]`).

## The scan, and the PAGE MAP (calibrated 2026-12-02)
`raw/scans/pl064/pl064.pdf` (archive.org `patrologiaecurs16goog`, PL 64, 837 pp). **PDF page = (column + 15)/2 across this whole work**
(p619 = 1223/1224 at its start; p626 = 1237/1238 at its end, both corners read). Pages: **619 (from 1223D), 620 (1225/1226),
621 (1227/1228), 622 (1229/1230), 623 (1231/1232), 624 (1233/1234), 625 (1235/1236), 626 (1237/1238)**; look at 627 only to confirm
the bounds. Read the PRINTED corners of EVERY page first. Render `pdftoppm -f P -l P -r 300 -png raw/scans/pl064/pl064.pdf
<scratch>/pNNN`; scratch under `/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/a6-<stint>/`.
Second printing of PL 64: `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`, page = (col − 13)/2 (re-check the corners). ⚠ In A1/A2 and A4
it agreed with our scan and the TEI; in PL 63 (A5) a second printing DIFFERED from our scan. **If you find two printings differing in a
reading, record each difference and which copy agrees with the TEI; the English translates the TEI twin; do not fire [sic:]/[var:] unless
both printings agree on the defect and you read it in this stint.** Our scan clipped p618's left edge in A1/A2; if any page is clipped
or worn, use the second printing, never guess a letter.

## ⚠ VERSE (7 lines at the end of chunk 0005)
New to this queue; the 7 lines are elegiac couplets (hexameter + pentameter), obscure and punning ("Obliqua facie surdus ab arce vehor …
Dum loquor, ex quarto capite confer opus … Suggerat innocuos nunc mea lyra modos"). Stint 3 renders them LINE FOR LINE, literally, one
English line per Latin line, following the Greek-verse section of `translation-style.md` (V1–V10) by analogy where it fits; no rhyme or
metre imposed; the sentence markers as stamped. Note in the cruces that this is not a verse pilot and flag every line that does not
construe. Wilson decides if the verse needs a pilot later.

## STINT 1 (A6a): notes, re-chunk, anchors, chunks 0000–0001
1. Read ALL EIGHT pages (619–626) in full at the plate: every foot note (letters, numbers, asterisks, marks) → `data/plate-notes/7783.tsv`
   (format of `7792.tsv`; dry-run `node scripts/inject-plate-notes.mjs 7783 --dry-run`, every row placed). Inventory any figure or
   table (expect none). Checked zero is a real result. Note: on p616–619 the neighbouring works used LETTER keys that restart per page;
   expect the same layer here.
2. `node scripts/chunk-work.mjs 7783` (injects the notes), then `node scripts/mark-sentences.mjs 7783` ONCE, before translating (you are
   authorised for these two on this work; never re-run mark-sentences afterwards). Update the `7783` entry in
   `data/plate-notes/coverage.json` (tier 3 / "full" with `notes_recovered`/`notes_placed`).
3. Translate chunks **0000 and 0001** to `src/english/7783/0000.md`, `0001.md`; collate cols 1223D–1228C (pp. 619–621) word by word at the
   plate while you translate; `[nt:]` opposite every `[cn:]`.
4. `src/english/7783/cruces.md`: a WHOLE-WORK GLOSSARY at its head (read ahead in all six Latin chunks: the school vocabulary, *scholares,
   magister, disciplina, lectio, memoria…*, one English rendering each, so stints 2–3 inherit it), a CONVENTIONS section, then your chunks'
   cruces and your own polarity read.
5. Stint-scoped plate reads `data/briefs/7783-PLATE-READS-a.json` (shape of `data/briefs/7745-PLATE-READS-a.json`, top key `7783`; pp. 619–621
   depth "full", pp. 622–626 depth "read" if read only for notes).
6. `verify-english 7783` is expected to FAIL only on the missing later chunks; report the exact output. TEI digitization faults found in
   YOUR pages: write `data/tei-patches/7783.json` and re-chunk + re-stamp BEFORE translating (stint 1 only).

## STINT 2 (A6b): chunks 0002–0003 (launched after stint 1)
Reads stint 1's glossary, conventions and cruces FIRST; translates `0002.md` and `0003.md`; collates cols 1228D–1233C (pp. 621–624);
appends to `cruces.md` under "Stint 2 (chunks 0002–0003)"; `data/briefs/7783-PLATE-READS-b.json`.

## STINT 3 (A6c): chunks 0004–0005 and the verse (launched after stint 2)
Same; collates cols 1233D–1238D (pp. 624–626); appends under "Stint 3 (chunks 0004–0005)"; `data/briefs/7783-PLATE-READS-c.json`; passes
`verify-english 7783` for the whole work.

## Do NOT (all stints)
Edit outside the files named; build the site; set `englishState`; touch the author bio; deploy or push; delegate. Never write a note,
reading or key you did not see; one page through the image reader at a time; stop at the first failed read and say so.

## Report (exact, short)
Corners read per page; notes by layer; dry-run result; commands run and output; verify result; every marker fired with the plate read behind
it; any two-printings differences; proposed TEI patches; cruces count; what you could NOT read; tokens if visible.
