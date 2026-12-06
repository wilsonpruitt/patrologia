# BLIND READ — the 13 chunks of *Quaestiones et dubia* not in Migne

Opus, 2026-12-05, three readers (R1 dq-001–004 · R2 dq-005–009 · R3 dq-010–013). The chunks were translated by five Opus
translators from Declerck's page images and swept by Sonnet. You did not translate them and you have not seen the translators'
reports: you read Declerck's printed Greek and our English side by side, unit by unit, and report what is wrong. You do NOT edit
the English files. The coordinator applies fixes.

## Read
`RUN.md`, `CARD.md` (the rules the translators worked to: they bind you too — ⛔ never write Declerck's Greek into any file
beyond a single word or ≤ 5-word phrase in your report), `CHUNKS.tsv` and `DECLERCK-MAP.tsv` (your units' pdf pages and lines),
`../maximus-quaestiones-dubia/GLOSSARY.md` + `SWEEP.md` and this folder's `SWEEP.md` (the term rulings: a choice made by ruling
is not a defect).

Source: `~/patrologia/raw/maximus-qd-declerck/declerck-ccsg10.pdf` (ed. page = pdf − 254). Extract each page at native size with
`pdfimages -f N -l N -png <pdf> <scratch>/p` (NOT pdftoppm); crop and enlarge ×2 (PIL LANCZOS) when a breathing, accent,
negative or small word matters. Scratch: given in your brief. Read his printed text only — not his apparatus or notes.

## What to hunt, in this order
1. **Polarity.** Every printed negative (οὐ/οὐκ/οὐχ, μή, οὐδέ/μηδέ, οὐδείς/μηδείς, οὔτε/μήτε, οὐδέποτε, α-privatives that carry
   the sense) carried; none added; οὐ μόνον … ἀλλὰ καί kept. Count per unit, Greek against English, and say the counts.
2. **Omission / addition.** A clause, phrase, or meaningful word on the page with nothing in the English, or English with nothing
   on the page (beyond what grammar requires).
3. **Misreading.** Wrong case relation, subject, referent, tense/mood that changes sense, a word mistaken for a similar one.
4. **Signs.** His `***`, `[ ]`, `< >`, `† †` each rendered as CARD.md says, with a T note.
5. **Tags.** Every `[D<page>.<line>]` points to where its paragraph begins on the page (check every one).
6. **Scripture.** Each S-note reference correct; a verbatim quotation marked as such, an allusion as «cf.».
7. **Notes.** A T note that states something false about the printed text.

Also, specifically: R3 — dq-013 l. 78 (D167.3) «eternal life»: is the word αἰώνιος (house rendering "everlasting") or ἀΐδιος?
Qu. 191.49 — confirm that the negative in «impossible» rests on Declerck's supplied letter and is rendered and noted as such.
R2 — dq-009 Qu. 133 «attack» (D96.3) and R3 — dq-011 Qu. 178 «onset» (D121.3): give the Greek word (one word) for each.

## Report (exact)
Per chunk: units read, negatives (page/English) per unit, then each finding as one line:
`<file> | [Dpage.line] | class | what the page has (English gloss, ≤ 5 Greek words if needed) | what our English has | proposed fix (exact replacement text)`.
Rank nothing; list in file order. Then: pages you could not read (stop at the first and say so). Do not edit, commit, delegate,
or touch any file except your scratch directory.
