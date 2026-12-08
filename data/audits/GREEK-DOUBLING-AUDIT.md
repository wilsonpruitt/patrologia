# Greek doubling audit (opened 2026-12-07, Wilson: "Let's check out the doubling bug")

**Cause (fixed in `scripts/kt-apply.py`, 2026-12-07):** a reading that carries CONTEXT words (`plate=οὐκ ἂν` for printed «ἂν»; a translator's «Τὸ γὰρ Θεῖον» for printed
«Τὰ / γὰρ Θεῖον») replaced the printed word with the whole string, so the context doubled («οὐκ οὐκ ἂν»); a slash-less reading over a slashed printed form put every word on the
first line and left the old next-line word («τυπω- θέντα / θέντα»). Fix: `trim_span` keeps only the core when the context words already stand beside the word (whole words
only); a slash-less reading is distributed over the printed parts by token count. `--old` reproduces the old logic and `--out=DIR` writes to scratch: an old/new diff over a
work's `ruled/` is the exact list of sites where the bug fired. Tested: all 5 known sites (Vita 3, Acta 2) fixed.

**Old/new diff over every kt work → doublings still in the LIVE Greek (built `src/greek`):**
- Ad Thalassium: «συν-δέσμῳ δέσμῳ» ×2, «κατὰ κατὰ», «[θεώσεως δηλονότι] Θεώσεως δηλονότι]», «πως πως», «φησιν φησιν», «μέσος μέσος» (+ «ἐν τῷ .....»: lacuna dots? plate)
- Ambigua: «τὰ ὄντα ντα», «ἐφ᾿ ᾧ ᾧ»
- Opuscula: «τόν τε τε», «προσεξετάσαι δεχώμεθα εξετάσαιδεχώμαθα» (an OCR fragment left beside the correction)
(others the diff found were already hand-fixed before shipping.)

**Whole-corpus scan** (any adjacent repeated word/phrase in every built PG Greek text, any pipeline): 168 hits in 22 works → `greek-doubling-scan-2026-12-07.txt`.
Most are genuine (anadiplosis, liturgical/biblical repetition, genealogies). Triage + plate reads: below.

## Triage + plate reads DONE (Sonnet, 2026-12-07) → `GREEK-DOUBLING-VERDICTS.tsv` (172 rows; every S site plate-read, 0 unread)
**20 live errors, Migne prints once** — Ad Thalassium 11 sites (p235 L10, L16 «συν- δέσμῳ δέσμῳ» = plate «καὶ / δέσμῳ», no «συν-»; L38 «κατὰ κατὰ»; p298 L38 «τὸ τὸ ἐνεργουμένη.
ἐνεργουμένη.»; L45 «ψιλῷ ψιλῷ»; p310 L13 repeated «Θεώσεως δηλονότι]» tail; p332 L11 «πως πως»; p337 L17 «φησιν φησιν»; p346 L49 «μέσος μέσος»; p365 L37 «γενομένην γενομένην»
(+ [Fr. γενωμένην]); p374 L35 «ἀηδίας ἀηδίας»), Ambigua 2 (p673 L21 «τὰ ὄντα ντα»; p743 L14 «ἐφ᾿ ᾧ ᾧ»), Opuscula 3 (p41–42 «ἀναιρεῖται (ἀναι-ρεῖται)»; p70 L26 «τόν τε τε»; p57 L2
fragment «εξετάσαιδεχώμαθα»), Diversa capita 2 (p663 L12 «λύπης λύπης» = plate «λύπης [unus Reg. ὀδύνης]»; p672 L32 «λόγος Λόγος» = plate «λόγος [qq. ad Thalas. q. 61. Θεὸς]»),
Mystagogia 1 (p391–392 «προνοίας (προνοίας)»).
**Related misreads (not doublings):** Moschus 0030 p161 L18 «οὕτως οὕτως» = plate «οὕτω; οὕτως»; Nicetas 0007 (PG 139 pdf p102, col 208) «τὰ κῶ» = plate «τὰ κδʹ».
Every other S hit: Migne prints the repeat (genuine). ⬜ Repair: patch + rebuild the 7 works (local), then ONE deploy on Wilson's OK.

## Repair (2026-12-07, LOCAL: no commit, no push, no deploy)
Every site re-opened at the plate (own crops) before patching. Patches are GREEK-PATCHES rows (+ the same rows in the work's post list so a table rerun keeps them: `scripts/tq-post.py`, `scripts/am-post.py`, `scripts/dc-tables.py` MANUAL). Chain per work: kt-to-site → mark-sentences → align-sentences (`DEDUP_LABELS=1 WIDE_PARA=1` for ambigua/tq; `WIDE_PARA=1` elsewhere; result diffed against HEAD: English text unchanged, labels unchanged except as noted) → verify-english-pg → plate-gate → build-work-page-pg → index-work-pg → build-site <key> → build-lookup-grc. `kt-apply.py` / `mp-bands.py` NOT rerun. Backups: scratchpad `repair/backup/`.
Line numbers = checked/ lines (the verdict TSV is off by one on p298, p346).

**Ad Thalassium (10 of 11 fixed; GREEK-PATCHES +11 rows via tq-post.py)**
- p235.10, p235.16 «τῷ, καὶ, συν- δέσμῳ | δέσμῳ» → «τῷ, καὶ, συν- | δέσμῳ» (= συνδέσμῳ). ⚠ DIFFERS FROM THE VERDICT («no συν-»): p235 is clipped at the right edge in our scan, so the line end cannot be read there; Google Books col. 464 (raw/pg-alt/wilson-dl/090--content.pdf pdf p237, 400 dpi) prints «τῷ, καὶ, συν- / δέσμῳ διακρινομένην» at both sites, and the 3rd occurrence prints συνδέσμῳ. Only the duplicated «δέσμῳ» was removed.
- p235.38 «κατὰ κατὰ πρόσθεσιν» → «κατὰ πρόσθεσιν». p298.46 «ψιλῷ ψιλῷ» → «ψιλῷ». p332.11 «πως πως» → «πως». p337.17 «φησιν φησιν» → «φησιν». p346.50 «μέσος μέσος» → «μέσος».
- p310.13-14 «[κατὰ χάριν θεώσεως δηλονότι] Θεώσεως δηλονότι],» → «[Marg. κατὰ χάριν | θεώσεως δηλονότι],» (bracket opens line 13 as printed; Merton splice leaf; the band marker B now falls inside the bracket, where the plate's band letter is).
- p365.37 «γενομένην γενομένην» → «γενομένην [Fr. γενωμένην]». p374.36 «ἀηδίας ἀηδίας [ἀλλ. ἀειδίας]» → «ἀηδίας [ἀλλ. ἀειδίας]» (the bracket opens line 36).
- **NOT FIXED (held): p298.39-40 Q.57 title «τὸ τὸ ἐνεργουμένη. ἐνεργουμένη.» → plate «τί ἐστι τὸ ἐνεργουμένη.»** Patch is right (rows saved: scratchpad `repair/held-298-rows.tsv`, commented in tq-post.py) but it collapses the English alignment of chunk tq-044: the short Greek question paragraph (p20) no longer pairs with the long English one, and the aligner merges Greek p18–p22 into one wide bead (English «QUESTION 57» lands on Greek p21, «ANSWER»/answer paragraphs unlabelled). Per the brief I did not force it. Fix needs an alignment decision (e.g. hand-pair tq-044 p19–p22 or a Greek-length tolerance for that bead), then re-add the two rows.
- Page diff (site/pg/90/quaestiones-ad-thalassium/index.html): only the Greek words above; English and all sentence ids unchanged (3607 sentences, 965/983 as before).

**Ad Thalassium p298.39-40 Q.57 title: FIXED (2026-12-07, LOCAL, second pass; supersedes the HELD item above).** Plate re-read (p-0298 crop): «τί ἐστι τὸ / ἐνεργουμένη.», τὸ and ἐνεργουμένη once. The two rows are live again in `scripts/tq-post.py` (GREEK-PATCHES.tsv regenerated by tq-tables.py: +2 rows, nothing else changed) → place.py → kt-to-site → mark-sentences → `DEDUP_LABELS=1 WIDE_PARA=1` align-sentences → verify OK → plate-gate OK → build-work-page-pg → index-work-pg → build-site → build-lookup-grc (kt-apply / mp-bands not rerun; volumes.json restored). Greek 0044 ¶20 now «Πολὺ ἰσχύει δικαίου ἐνεργουμένη· τί ἐστι τὸ ἐνεργουμένη.» (one sentence).
- **The alignment decision: `data/sentence-align/PARA-MAP.json`** = `{ "<work key>": { "<chunk NNNN>": [[latStart, latEnd, engStart, engEnd], …] } }`, read by `scripts/align-sentences.mjs` (step 1). A listed work+chunk takes these groups instead of the length-based paragraph pairing; they must cover every Greek and English paragraph exactly once, in order, else exit 1 with a message (tested: a map ending at English ¶29 of 30 stops the run, TSV untouched). Work/chunk not listed = old behaviour. Only entry: ad Thalassium 0044 (Greek 26 ¶, English 30 ¶): Greek ¶0-20 1:1 with English ¶0-20 (QUESTION 57 ↔ ΕΡΩΤΗΣΙΣ ΝΖʹ, question ↔ question, ANSWER ↔ Ἀπόκρισις), Greek ¶21 (the answer) ↔ English ¶21-25 (its five paragraphs), then Q.58 1:1 (¶22↔26, 23↔27, 24↔28, 25↔29).
- **Proofs.** (a) Page diff vs HEAD (index.html, .txt, .json): only chunk 0044 ¶20 (Greek «τὸ ἐνεργουμένη. [s2] ἐνεργουμένη.» → «ἐνεργουμένη.» and the English marker s1,2 → s1); English text unchanged. Chunk 0044 sentence-level before/after: 25 of 26 paragraphs sentence-level both (p24 falls back to paragraph level before and after, as it always did); the work 965/983 (98.2%) before and after; p20 bead 2:1 → 1:1; every other 0044 row identical. (b) Rest of the Ad Thalassium TSV: all groups, bead shapes and levels unchanged; only the worstZ figure moves by 0.01 in 9 rows (11.8, 15.12, 20.10, 22.13, 37.8, 37.9, 41.1, 41.6, 42.16: the corpus-wide length constant shifts a hair because the Greek lost a word; no label moves). English files outside 0044 are label-identical to HEAD (0001, 0003, 0043 were re-emitted with a stray double space before ⟦p2⟧/⟦p5⟧ by the current aligner and were restored from HEAD, whitespace only). (c) Guard: align-sentences new vs old (HEAD) script on 10047 (PL), maximus-confessor-diversa-capita, capita-theologica, quaestiones-et-dubia: TSV + src/english byte-identical. (d) preflight 13/13 OK.

**Ambigua (2; am-post.py)**: p673.22 «τὰ ὄντα ντα» → «τὰ ὄντα» (plate: line 21 ends «ἔχει τὰ», line 22 opens «(ὄ)ντα ὁ…» with the ὄ clipped; the fragment «ντα» dropped, same joined text). p743.15 «ἐφ᾿ ᾧ ᾧ» → «ἐφ᾿ ᾧ». Page diff: only these two words; alignment identical (97.2%).

**Opuscula (3 + 1 gloss; rows appended to GREEK-PATCHES.tsv)**: p41–42 «ἀναιρεῖται (ἀναι-ρεῖται)» → «ἀναιρεῖται» (the table row had written the gloss); p70.26 «τόν τε τε» → «τόν τε»; p57.2-3 fragment «εξετάσαιδεχώμαθα» removed (plate «κἂν προσ- / εξετάσαι δεχώμεθα παντελῶς»). Page diff: those three removals only.

**Diversa capita (2; dc-tables.py MANUAL + rows appended)**: p663.13 «λύπης λύπης» → «λύπης [unus Reg. ὀδύνης]»; p672.33 «λόγος Λόγος,» → «λόγος [qq. ad Thalas. q. 61. Θεὸς],» (plate spelling «Thalas.»). ⚠ the stop in «q. 61.» makes mark-sentences cut a sentence inside the bracket (Greek s3 inside the bracket; English «s2» → «s2+3»; later ids in that paragraph +1: data-s 3→4). Cosmetic; fixable by masking `[qq. …]` in lib/segment.mjs (shared, not touched). ⚠ pre-existing: running dc-tables.py now DROPS four hand rows that live only in GREEK-PATCHES.tsv (p687.19, p671.26, p621.34/35); I restored the file from backup and appended my rows by hand.

**Mystagogia (1)**: p391.48–392.1 «προνοίας (προνοίας)» → «προνοίας» (row appended). Page diff: «(προνοίας)» removed only.

**Moschus 0030 (1)**: p161.18 «οὕτως οὕτως» → «οὕτω; οὕτως» (row appended to translate/moschus-pratum/verify/GREEK-PATCHES.tsv). Re-aligning Moschus rewrites every English label (HEAD was stamped by an older aligner), so I restored src/english + sentence-align from HEAD; Greek stamps reproduce exactly, so the existing labels still fit. Page diff: that word only.

**Nicetas 0007 (1)**: «τὰ κῶ γράμματα» → «τὰ κδʹ γράμματα» (PG 139 pdf p102, col. 208 read at 400 dpi; the English cruces note already recorded this correction). Greek is Calfa-sourced, so: edited in place in src/greek/nicetas-maroneia-dialogi/0007.md (stamps kept) and recorded in new `data/calfa-patches/nicetas-maroneia-dialogi.json` so a re-chunk keeps it. Page diff: κῶ→κδʹ, plus the rebuilt page now carries the site-wide `shelves.js` script tag the old page predated (builder standard, not a Greek change).

**Checks**: preflight 12/12 OK; no «DRAFT (Wilson» under site/; data/volumes.json restored (date only).

## SHIPPED 2026-12-07 (Wilson: "Deploy and push") — dpl_GaRsSjZw3388hitoCJ6t7N9MqHqo, pushed 793ba828
21 sites live (smoke-tested). ⬜ OPEN: Ad Thalassium Q.57 title p298 «τὸ τὸ ἐνεργουμένη. ἐνεργουμένη.» — patch ready (`scratchpad/repair/held-298-rows.tsv`, commented out in
`scripts/tq-post.py`), applying it breaks tq-044's alignment (QUESTION 57 lands on Greek p21): needs a manual alignment of that chunk. ⬜ Diversa capita: `[qq. … q. 61.]` splits a
sentence (mask brackets in `scripts/lib/segment.mjs`, shared: test byte-identical first). ⚠ Do NOT rerun `dc-tables.py` (drops 4 hand rows).
- ✅ Q.57 title SHIPPED 2026-12-07 (dpl_FgDg4qiMxJHWSk9w25AcTWHqwg59). **Audit closed: 22 of 22 live errors fixed.**
