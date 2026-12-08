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
