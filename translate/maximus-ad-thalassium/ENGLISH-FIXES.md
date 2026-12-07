# ENGLISH FIXES — Maximus *Quaestiones ad Thalassium* + scholia, after the image check and the apparatus (coordinator 2026-12-06; three Opus fixers)

**Ranges (as the sweep): A = tq-001 … tq-023 · B = tq-024 … tq-046 · C = tq-047 … tq-068.** Edit ONLY the `tq-NNN.en.md` files of YOUR range in
`~/patrologia/translate/maximus-ad-thalassium/` (English + `## Notes`; never the `## OCR` tables). Targeted Edits; preserve every other word; renumber a file's notes in
order if you add or remove one (markers and definitions; every marker stays in its sentence). Read `CARD.md`, `GLOSSARY.md` § XI and `SWEEP.md` first (the term rulings stand:
do not re-open them). For each row read the Greek in the scaffold `tq-NNN.md` (find the tag) and the verdict in `IMAGE-CHECK.tsv`
(columns: sheet slot chunk tag printed reading kind verdict comment; `plate=` in the comment is what Migne prints). **The plate verdicts are FINAL.**
The patched Greek is `verify/GREEK-PATCHES.tsv` (rows the build applies; `¶` = a restored line). The apparatus is `notes/result-{1..27}.jsonl` (Migne's foot notes,
transcribed from the plate; `bracket-inline` = his brackets inside the Greek). **No images, no web, no agents, no other files.**
Final message, and ALSO appended to `FIXES-<A|B|C>.md` as you finish each file: each item, what you changed (old → new, Question/scholion) or why nothing; any place where the
printed Greek does not construe; a short list for Wilson's reading.

**Bracket rule:** Migne's square brackets are the editor's apparatus set into the Greek, with Latin sigla («[Fr. X]», «[al. X]», «[marg. X δηλονότι]» …). The English follows the
PRINTED word outside the bracket; the bracket goes in a T note that quotes it EXACTLY as printed (siglum included: take it from the `bracket-inline` lines and the `plate=` comments)
and says what kind it is (variant, gloss, deletion, conjecture). **«Er.» in OCR or notes is «Fr.»: fix every quotation.** «mary.» is «marg.». Never name the editor («Migne prints»);
sigla are quoted, never expanded into names.

## A. Plate verdicts (read EVERY M, P and `?` row of your range in IMAGE-CHECK.tsv; counts over the work: M 184 · P 112 · ? 144)
1. **M rows** (Migne's misprint; the Greek stays as printed and goes on the cruces page; the English follows the sense): where a note already discusses the word, its T note begins
   «Migne prints …»; where the English silently follows the sense at a sense-bearing word (a negative, a name, a numeral, a verb that changes the meaning), ADD a T note
   «Migne prints X, a misprint for Y» (with the Latin if it settles it). A merely orthographic misprint gets no note. Confirmed setup cases: p0302.44 ὀδύνη, Q59 πόσον,
   γεγεννημένος ×3, p0159.28 γέννησιν, p0360.10 περισπαρῇ; **Q57 head: δέησις omitted** — the English supplies «prayer» in [ ] with a T note.
   ⚠ **p0322.30 is WITHDRAWN (now R)**: the raised point after Θεοῦ is the call of the asterisk note «* Reg. et Seg. Κυρίου · ex. Fr. Θεοῦ…»; no misprint, no note on punctuation.
   Give the asterisk note in a T note there, translated («The Regius and Séguier manuscripts read "of the Lord"; …» — quote it exactly from result-20 and translate).
2. **P rows: the English follows the plate** (the translator's conjecture is withdrawn). Known: p0195.34 (no [τέλος]), p0346.49 (no καί), p0150.40, p0155.24, p0280.17.
   **p0148.22 and p0241.06**: Migne prints a full stop + capital where note (a) says the sentence runs on: the English joins the sentence, per note (a), with a T note.
   Read every other P row; make the English follow the printed word or say why it cannot.
3. **`?` rows**: unreadable on the plate. Where the English rests on the reading, it stands; where a T note asserts what Migne prints at that spot, soften it to «our scan is
   unreadable here».
4. **Restored lines (GREEK-PATCHES `¶` rows and the plate finds)**: the supposed «lost lines» are ON the plate — Q1 and Q2 openings (p0137.52, p0138.53), p0141.51 «Μερίζονται
   τοίνυν οἱ δαίμονες…», p0167.56, p0183.01, p0255.56 «ἐρεῖ φιλοτιμούμενος» (033/034 seam: the English has «will say»; check «eager for honour» is rendered once), p0326.49
   (Q62's question in full), p0247.14. Read each restored Greek line and make the English carry it whole, once; DELETE every T note that says a line is lost or supplied from the
   Latin or the online transcription where the plate now gives it, or rewrite it to say what was supplied.
   **Not lost:** p0172.28–29 and p0291.09 carry Migne's own lacuna dots (the T note says Migne prints a lacuna); p0331.33 is a gap in Migne's Greek (say so).
   p0373.10 is a press variant (Ἐρμογθί / Ἐρμονθί: our copy vs Google Books); p0381.14 «[fort. add. καταστάσεως]» is Migne's own conjecture (quote it);
   p0307.47 «Reg. et Fr. non habent οἰκείαν» is an omission note (quote it).
5. **p0261.21 προπαθείᾳ**: our copy only; say in its note «(our scan; not checked against a second copy)».

## B. Specific items
6. **Q52, p0251.54 «Μὴ μόνος γάρ» (B's range):** the call «(9)» before it keys **scholion 9** («Τῆς λεγούσης υἱὸν ὑπὲρ πατρὸς μὴ ἀποθανεῖν»): the scholiast reads the clause as
   the commandment that a son shall NOT die for his father. Re-read Q52 with scholion 9 and rewrite the «For not alone …» T note: it must not say the sense wants the opposite
   unless the passage, read with the scholion, still requires it; give the scholion's reading and translate the clause as it then construes.
7. **Λόγος capital / lower case** (p344.26, p346.29, p348.05, p356.08, p357.45, p0328.45): the verdict says which letter is printed; apply SWEEP.md § 1 (Scripture → «the word»
   with T «Migne prints Λόγος with a capital»; the Son → «the Word»).
8. **«Sun of justice» → «Sun of righteousness»** (scriptural phrase). **ἐπίνοια → «conception»** everywhere. **«judgment» → «judgement»** everywhere.
9. **tq-035:** three supplements without T notes — add them. **tq-051:** «the Word of God»: check against the Greek case of Λόγος (item 7). **tq-060 T 21:** rewrite it so it says
   only what the Greek and the plate support.
10. **p342.48 θέσει** (Latin *voluntatis motu*): stands as printed; the call «(23)» after «κίνησιν» keys a scholion, not a note. Keep «by position» and its T note.

## C. The editor's notes (Migne's foot notes) — `notes/result-*.jsonl`
11. Read EVERY lettered and asterisk note of your pages. Most are the editor's Latin on Hebrew name-etymologies, manuscripts and Photius. Where one bears on a word a translator flagged
    or a T note discusses, make the English and the note agree with what the note says (its Latin translated). Do NOT add a note per editorial note (they are placed at the build).
    Known: p326 «* Sequentia ex Seguier. duplici cod., …» keyed at the start of Q62; p298 «* Ex Regio iterum Codice, emendato ex Seg. et cl. viri Dufrenii.»; p363–364 note (o),
    the long note with the two iambics «Τὸ λεῖπον ὧδε χεὶρ χαράττει Μαξίμου / Ἐξ ἀντιγράφων εἰς ἄπαν ἐσκεμμένων» (Migne's apparatus, NOT Maximus's text: if the English
    renders the iambics in the body, move them to a T note at that point quoting and translating them); p364 note (p) «Νινευὴ γάρ»; p208 (i): «Nile» → «Nilus» in the note's `en`
    and in any English that follows it; p334 (h) on «Nilus the Italian».
12. **The numbered calls «(1)…(n)» in the Greek** key the scholia after each Question (verified on Q52 call 9). Where a T note says a numeral in the text is unexplained or a
    stray, rewrite it: «The numeral (n) printed in the Greek keys scholion n.» Add no new note where none exists.

## D. Leave for Wilson (change nothing; list in your report)
13. Any place where the sense is open between the Son and Scripture; any negative that rests on the Latin or a witness alone; any Hebrew etymology whose English depends on an
    uncertain letter.
