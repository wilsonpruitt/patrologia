# E9 letter sweep brief (Sonnet): one Book of *Periphyseon*, Latin only, BEFORE translation

Method = `translate/eriugena-e7-praedestinatione/LETTER-SWEEP.md`, all of it (machine tier with archive AND Google passes; plate tier on every flagged token; recall pass
against `~/latin-lm/data/wordfreq.pkl` with this text's own words, all of 9177, subtracted; your own spot check). Read it first, then
`data/briefs/PL122-WITNESSES.md` (Google recipe), `translate/eriugena-e9-periphyseon/{RUN,SETUP}.md` §§ 2–3, `PAGE-MAP.tsv`, `TEXT-CHECK.tsv`.
- Leaves come from `PAGE-MAP.tsv` ONLY (the old +73 formula fails from col. 473). Columns missing from the archive scan rest on Google: report word-level differences there, never a letter.
- The body only: stop above the VARIAE LECTIONES rule. The stints recover the notes.
- Compare against `src/latin/<idno>/` as chunked. Punctuation counts; I/l, u/v, æ/ae and bare Greek accents do not. Speaker marks (MAG./DISC.) do count: a missing, extra or swapped one is a P row even though it is small.
- `finds` must match exactly once in the Book's slice of `sources/pl/tei/9177.xml` (line breaks and tags included): test every one.
- A form the PLATE prints that does not construe is B (plate's own), never patched. Copies disagree: D. Cannot tell: ?.
- One request at a time to archive.org and Google, a pause between, plain browser User-Agent, no personal or project details.
- Sub-agents for reading strips: at most 3 at once, Sonnet; no other delegation. No commit, push, deploy or paid API; do not run chunk-work; touch nothing in `src/`, `data/`, `scripts/`.
Deliver in `translate/eriugena-e9-periphyseon/`: `LETTER-SWEEP-<Book>.md` + `.tsv`, `reports/SWEEP-PATCHES-<Book>.json` (list of {col, find, replace, why}). Reply: counts per verdict, the
sense-changing rows quoted, what the method cannot see, anything odd about the plate.

## Added after Book I (binds for Books II–V)
**The base is Google Lyon `LN69JIR37F8C` (`pg=PA<odd col>`), the earlier state of the plates, which our TEI follows.** The archive scan, Michigan and Princeton share a later, corrected state. A difference counts as P only if Lyon differs from
our file, or if Lyon = our file but the reading does not construe and the later state's does (say which). Where Lyon = our file and it construes: no patch, one row `state` in the TSV. Book I: 18 of 29 patches had to be withdrawn for want of this.

## Book II (text 90012, opened 2026-12-23)
Columns 0523D–0620A, `src/latin/90012/`, 36 chunks. Slice = `cut: "div"` record 90012 in `data/pl-pieces.json`. Leaves 601/602 and 613/614 are missing from the archive scan: Lyon only.
Known, not a finding: DISC. named twice running at 0552C and 0554C (so on the plate). Outputs `LETTER-SWEEP-II.md` + `.tsv`, `reports/SWEEP-PATCHES-II.json`.
Also write `SETTLE-S06.tsv` … `SETTLE-S11.tsv` (the `?`, `B` and `D` rows by stint, columns in `STINTS-II.tsv`), same columns as `SETTLE-S01.tsv`. Look at every flagged spot yourself or through a reader: "not pictured" is not a verdict.

## ⭐ METHOD FROM BOOK III ON (coordinator, 2026-12-24). Replaces the plate tier and the recall pass above
Tools: `translate/eriugena-e9-periphyseon/sweep/` (dl → sweep2 → sweepL → `cons.py` → `rule.py`; local OCR, no tokens; change the column range, `CHDIR`, `IDS`). The COORDINATOR runs this part.
`rule.py` sends a word to a reader only if two or more copies' OCR agree on the SAME other reading, that reading is a real Latin word, and it has at least as many passes as ours; plus words no pass confirms, and words the copies print that we lack.
**Tested on Book II as it stood before any patch: 239 flags instead of 1,578; every sense-changing patch caught, and also 0528B *in*, 0595C *eum*, 0595D *in*, which the readers had missed.** Not caught: accents, 0554A *eadem que*, a point after a section number, a reading on Lyon alone. The stints see those.
- **One Sonnet reader, one pass:** only the rows `letters`, `space`, `case`, `punct`, `insert` (Book II: 112), one line-strip each from Lyon, archive and Michigan side by side. Lyon first; verdicts P / B / D / ? / state as above. No round 1, no recall pass, no sub-agents.
- `unconfirmed` rows with no rival reading (Book II: 127, mostly words cut at a column edge) go straight to the stints' `SETTLE-SNN.tsv`: they open every page anyway.
