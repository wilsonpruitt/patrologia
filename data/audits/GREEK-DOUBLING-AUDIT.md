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
