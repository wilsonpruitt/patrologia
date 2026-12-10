# BLIND READ — the *Additamenta* (Epifanovich 1917), print-only

Opus, 2026-12-10, two readers: **R1 = `print/ad-001.en.md`** (Add. 9, 14, 16, 18) · **R2 = `print/ad-002.en.md` + `print/ad-003.en.md`**
(Add. 19, 21 surplus, 23 surplus, 26, 29 surplus, 31; Add. 34). One Opus translator made them from Epifanovich's page images. You
did not translate them and you have not seen the translator's report: read Epifanovich's printed Greek and our English side by side
and report what is wrong. **You do NOT edit the English files.** The coordinator applies fixes.

## Read
`RUN.md` (scope + coordinator rulings — note Add. 17 is OUT), `CARD.md`, `GLOSSARY.md` (a choice made by ruling is not a defect;
but DO report where the English departs from its own glossary), `greek/QUERIES.md` (adopted readings), `CHUNKS.tsv`, `SETUP.md` (the
pdf ↔ book page map; there is a plate leaf between pp. 78 and 79).

Source: `~/patrologia/raw/epifanovich-1917/epifanovich-1917.pdf` (PD). Two book pages per pdf page. Extract at native size
(`pdfimages -f N -l N -png`) or `pdftoppm -r 400`; crop and enlarge when a breathing, accent, negative or small word matters. Check
the working transcription `greek/add-NN.txt` against the image as you go — **the image governs**, report any transcription error that
reaches the English. Epifanovich's Russian notes: only to locate; do not translate them. Do not consult any modern translation.

## What to hunt, in this order
1. **Polarity.** Every printed negative (οὐ/οὐκ/οὐχ, μή, οὐδέ/μηδέ, οὐδείς/μηδείς, οὔτε/μήτε, α-privatives carrying the sense)
   carried; none added; οὐ μόνον … ἀλλὰ καί kept. Count per item, Greek against English; give the counts.
2. **Omission / addition** of a clause, phrase or meaningful word.
3. **Misreading**: case relation, subject, referent, tense/mood that changes sense, a word mistaken for a similar one.
4. **Surplus spans** (Add. 21, 23, 29): the pointer to our existing English names the right place, and ONLY the text Migne lacks is
   translated — no overlap translated twice, no surplus missed. Our existing English: `~/patrologia/src/english/maximus-confessor-
   opuscula/` (Opusc. 14 = mo-016) and `…-epistulae/` (Ep. 8 = me-008, Ep. 15 = me-019/020); Greek in `~/patrologia/src/greek/`.
5. **Tags**: every `[E<page>.<line>]` where its paragraph begins (check every one).
6. **Scripture / Fathers** in notes: references correct; quotation vs «cf.» right.
7. **Notes**: a T note that states something false about the printed text; headnote flags (14 doubtful, 26 contested, 34
   derivative) present and accurate to RUN.md.

## Report
Write `BLIND-R1.md` / `BLIND-R2.md` in this folder: one row per finding — item, tag, class (1–7), the English as it stands, the
issue (≤5 Greek words quoted), proposed fix, severity (must / should / consider). Then the polarity counts per item. Commit only
your report file (name it; never `git add -A`); do not push; message ends with:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PcEe11B8kyYBSromJSpLRC
Scratch: `/private/tmp/claude-501/s/958591025633/scratchpad/r5/blind-R1/` or `/blind-R2/`.
