# BLIND READ — the two print-only pieces of R8 (for the revised Vol. I)

Opus, 2026-12-10, one reader. Files: **`print/ep2-thomas.en.md`** (Second Letter to Thomas, from Canart 1964; ≈3,290 English words, 44
notes) and **`print/ep8-ending.en.md`** (the end of Letter 8, from Devreesse 1937, RevSR 17, pp. 34–35; ≈406 words, 18 notes). One Opus
translator made them from page images. You did not translate them and have not seen the translator's report: read the printed Greek
and our English side by side and report what is wrong. **You do NOT edit the English files**; the coordinator applies fixes.

## Read
`RUN.md` here (R8: the rights rulings, the translation DONE sections, the coordinator's rulings on Ep. 2 Thomas cruces and the Ep. 8
ending), `SETUP.md`-style notes in `~/patrologia/raw/maximus-r8-print/{canart,devreesse}/` (gitignored: they stay there), the Maximus
house glossary the translators bound themselves to (named in RUN.md; `../maximus-epistulae/GLOSSARY.md` and the Opuscula's: a choice
made by ruling is not a defect, but report where the English departs from its own glossary), and `~/patrologia/translation-style.md`.
Our existing English of Letter 8 (`~/patrologia/src/english/maximus-confessor-epistulae/`, me-008) so you can see the join at PG 91.445B8.

Sources: working transcriptions `raw/maximus-r8-print/canart/greek.txt` and `raw/maximus-r8-print/devreesse/greek.txt` (NEVER copy
any of that Greek into a committed file beyond a single word or ≤5-word phrase in your report), and the page images in `pages/`
beside them (400 dpi; re-render from `dl/` if needed). **The image governs**: check the transcription at the image wherever the English
turns on it; report any transcription error that reaches the English. Do not read or consult Lollar's, Jacobs's or any other
translation. Copyrighted editions' apparatus and notes are not to be translated or quoted.

## What to hunt, in this order
1. **Polarity.** Every printed negative (οὐ/οὐκ/οὐχ, μή, οὐδέ/μηδέ, οὐδείς/μηδείς, οὔτε/μήτε, οὐδέποτε, α-privatives that carry the
   sense) carried; none added; οὐ μόνον … ἀλλὰ καί kept. Count per piece, Greek against English, and give the counts. Never propose
   flipping a negation on sense.
2. **Omission / addition** of a clause, phrase or meaningful word.
3. **Misreading**: case relation, subject, referent, tense/mood that changes sense, a word mistaken for a similar one — especially the
   five transcription queries and the open cruces RUN.md lists for each piece, and Ep. 2 Thomas §5, §15, §17, the Gregory lemma (note 8).
4. **The join** (Ep. 8 ending): it enters at PG 91.445B8 between «…deserter in the trial of what is required.» and «By the letter, as
   if present…»; check the join against our me-008 English and Migne's Greek, that nothing of Migne's text is doubled or dropped, and
   that the closing greeting (which Migne also prints) agrees with our existing English or is deliberately different.
5. **Tags and numbering**: paragraph tags and note anchors — each note's anchor stands at the word it was written for.
6. **Scripture / Fathers** in notes: references correct; quotation vs «cf.» right; no reference given that cannot be checked.
7. **Notes**: a note stating something false about the printed text; any note quoting an editor's apparatus beyond a single reported
   fact with a page citation (ruling of 2026-12-08); any workshop wording a book reader would not understand (scans, chunks, file names).

## Report
Write `BLIND-PRINT-REPORT.md` in this folder: one row per finding — piece, tag/§, class (1–7), the English as it stands, the issue
(≤5 Greek words quoted), proposed fix, severity (must / should / consider). Then the polarity counts. Commit only that file (name it;
never `git add -A`; leave `htr/queue/*` and `data/pg-heads/*` alone); do not push. Commit message ends with:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PcEe11B8kyYBSromJSpLRC
Scratch: `/private/tmp/claude-501/s/958591025633/scratchpad/r8blind/`.
