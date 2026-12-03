# Brief: Boethius Tier B, the theological tractates (*Opuscula sacra* I, II, III, V), PL 64

Four works, 10,772 Latin words, run as FOUR agent jobs (three may run at once; B4 is two stints in sequence) plus one blind read per
work. Pipeline = the A4 pipeline: read `data/briefs/BOETHIUS-A4-BRIEF.md` in full (A4 *Confessio fidei*, 7779, is the sibling
tractate, Opuscula sacra IV, in the same volume and the finished precedent: `data/plate-notes/7779.tsv`, `src/english/7779/`),
then `CLAUDE.md` (conjecture notes, the asterisk/letter layer, "A volume has more than one scan", exhaustiveness),
`translation-runbook.md` (agent template, 1a, 1a′, 2–4b), `translation-style.md` (frozen; E11 extended to PL 63/64 on 2026-12-02),
and the anchor pair `src/latin/9741/0000.md` + `src/english/9741/0000.md`. A4's "Do", "Do NOT" and "Report" sections apply to every
job below, with the work's own idno in place of 7779 and the exceptions written here.

| job | # | text idno | work | PL col. | words | shape |
|---|---|---|---|---|---|---|
| B-1 | B1 | 7786 | De praedicatione trium personarum (Opuscula sacra II, *Utrum Pater*) | 64.1299D–1302C | 540 | one stint, together with B2 |
| B-1 | B2 | 7791 | Quomodo substantiae bonae sint (*De hebdomadibus*, Opuscula sacra III) | 64.1311A–1314C | 1,374 | (same stint) |
| B-2 | B3 | 7780 | De Trinitate (Opuscula sacra I) | 64.1247–1256A | 2,947 | one stint |
| B-3/B-4 | B4 | 7785 | De persona et naturis duabus (*Contra Eutychen*, Opuscula sacra V) | 64.1338D–1354D | 5,911 | two stints in sequence |

## The scan and the PAGE MAP
`raw/scans/pl064/pl064.pdf`. The map DRIFTS: `(col + 15)/2` at cols 1217–1224, `(col + 35)/2` at 1313–1338 (p674 = 1313/1314,
p684 = 1333/1334, p686 = 1337/1338). So B2 and B4 should sit on that line (B2 ≈ pp. 673–675, B4 ≈ pp. 686–694), and B1 and B3 lie
in the stretch where it drifted: **calibrate at the printed corners before trusting any page number; read the corners of EVERY page.**
Second printing `raw/scans/pl064-w2/patrologiaecurs12unkngoog.pdf`: page = (col − 13)/2 held at 1217–1224 and 1333–1338; check
its corners before use. A difference between the printings: collate it against both before calling it Migne's (A6 found them
to be different settings). E11: where the TEI does not construe and one printing does, the English follows the construing printing
and the TEI is patched toward it (`data/tei-patches/<idno>.json`, `why` naming both printings and pages); no `[sic:]`/`[var:]` for a
printing difference; the crux records the other printing.
Scratch: `/private/tmp/claude-501/-Users-wilsonpruitt/5ad90f6e-53cf-4e38-8366-18cbe6a459ff/scratchpad/tierb-<job>/`.

## ⚠ What else is on these pages: GILBERT OF POITIERS
Migne prints the tractates with Gilbert of Poitiers' (Gilbertus Porretanus) twelfth-century commentary, which takes up most of the
columns between them (e.g. after De Trinitate from 1255 on). **Translate only the text of our TEI work.** Where Boethius and Gilbert
share a page, Gilbert's text and its notes are NOT ours; a foot note keyed into Gilbert is not recovered for us. Say in the report
where each work begins and ends on the page and what stands before and after it. If the plate interleaves Boethius's text in
lemmata inside Gilbert (rather than printing it whole), STOP and report: that changes the job.

## The texts are famous: the glossary is the work
These are among the most-read Latin texts of the Middle Ages, and English translations exist (hence the weak badge). Do not read,
quote or follow any existing English; translate the Latin in front of you by our style. Each job opens its `cruces.md` with a glossary
that holds ONE English rendering per term across all four works: *substantia, subsistentia, essentia, natura, persona, hypostasis,
forma, esse / id quod est, participare, praedicatio / praedicari, relatio, ad aliquid, communis animi conceptio, bonum, unio,
adsumptio, Deus / divinitas, homo / humanitas.* **B-2 (De Trinitate) writes the master glossary first**; B-1 and B-3 read it if it
exists when they begin, otherwise they write their own and the orchestrator reconciles them before B-4 starts (B-4 inherits the
reconciled list; a term rendered differently across the four is a defect the orchestrator fixes, not the agents).
**Greek** (above all in Contra Eutychen: *οὐσία, οὐσίωσις, ὑπόστασις, πρόσωπον, ὑφίστασθαι*): read every Greek word at the plate,
patch the TEI to what Migne prints where it differs (accent and breathing included), keep the Greek in italics with the English
the Latin itself gives for it, exactly as A7 did.

## Per job
- **B-1 (B1 + B2), one stint.** Both works whole: notes, re-chunk, `mark-sentences` ONCE each, translate, collate, cruces, plate reads,
  `verify-english` passes for both. *De hebdomadibus* sets its axioms as a numbered list: if the plate sets them as a list, they stay
  a list (one paragraph each, numbered as printed; a TEI that runs them on is patched with `</p>\n<p>` breaks as A7 did, BEFORE
  chunking).
- **B-2 (B3), one stint.** Whole work, as A4. Write the master glossary.
- **B-3 (B4, first stint).** Plate notes and Greek for the WHOLE work, TEI patches, chunk, `mark-sentences` ONCE; translate the
  chunks covering roughly the first half (the preface to John the Deacon and the chapters through the definition of *persona*, if
  that falls near a chunk boundary; say which chunks). `verify-english 7785` is expected to fail only on the missing chunks.
- **B-4 (B4, second stint, after B-3 reports).** Reads glossary, conventions and B-3's cruces first; translates the rest; may NOT
  re-chunk or re-stamp (a TEI fault found now goes in the crux and `data/briefs/7785-PENDING-TEI-PATCHES.md`); `verify-english 7785` passes.
- Plate reads go to stint files `data/briefs/<idno>-PLATE-READS[-a|-b].json`; **do NOT touch `data/plate-notes/coverage.json`**
  (three jobs run at once; report notes recovered / placed, and the orchestrator writes coverage).
- **Blind read** after each work is finished (one agent per work, cheap tier is fine): the polarity pass of the runbook on that work
  alone, recorded in `data/polarity/<idno>.json` by the orchestrator.

## Do NOT (all jobs)
Edit outside the files named for your job; build the site; set `englishState`; touch `data/work-about.json`, the author bio,
`data/plate-reads.json` (never re-serialize it), `data/plate-notes/coverage.json` or `data/pl-verse.json`; deploy or push; delegate.
Never write a note, reading or key you did not see; one page through the image reader at a time; stop at the first failed read.

## Estimate (from measured A3–A7 rates: ≈195K per 1,000 words for a small single stint, ≈148K for multi-stint works)
B-1 ≈ 400K · B-2 ≈ 500K · B-3 + B-4 ≈ 900K · four blind reads ≈ 200K → **≈ 2.0M tokens in all** (range 1.7–2.3M).
