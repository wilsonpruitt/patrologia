# ENGLISH FIXES — Maximus *Capita theologica et oeconomica*, after the image check and the apparatus (coordinator 2026-12-06; Opus fixer)

Edit ONLY `ct-0NN.en.md` in `~/patrologia/translate/maximus-capita-theologica/` (English + `## Notes`; never the `## OCR` tables). Targeted Edits; preserve every other word;
renumber a file's notes in order if you add or remove one (markers and definitions; every marker stays in its sentence). Read `CARD.md` and `GLOSSARY.md` first. For each row, read the Greek
in the scaffold `ct-0NN.md` (find the tag) and the verdict in `IMAGE-CHECK.tsv`; **the plate verdicts are FINAL** (columns: sheet slot chunk tag printed reading kind verdict comment; `plate=` in the comment is what Migne prints).
The apparatus is in `notes/result-{1..5}.jsonl` (the editor's foot notes, transcribed from the plate). **No images, no web, no agents, no other files** (the coordinator settled the plate questions below).
Final message: each item, what you changed (old → new, century.chapter) or why nothing; any row where the printed Greek does not construe; and a short list of what remains for Wilson's reading.

**Bracket rule (as for the *Capita de caritate*):** Migne's square brackets are **the editor's apparatus set into the Greek**, with Latin sigla («[Fr. X]», «[unus Reg. X]», «[duo Regii X, ut et Fr.]», «[Regii quidam et Fr. X]», «[deest τό, μονάς, in tribus Regiis]», «[lego κατέσπευσεν ut est in Sixt.]» …).
The English follows the PRINTED word (outside the bracket); the bracket goes in a T note that quotes it EXACTLY as printed (siglum included: take it from the `bracket-inline` lines of the result files and the `plate=` comments) and says what kind it is
(variant, deletion, editor's conjecture). **«Er.» in the OCR and in the translators' notes is always «Fr.»: fix every quotation.** Do not name the editor («the editor», «Migne prints»). Sigla are quoted, never expanded into names.

## A. The clipped page p0582 (ct-007, II.~25–30)
1. `WITNESS-CLIPPED.md` gives the myriobiblos text of the clipped column. Read the Greek (scaffold) and the English against it, line opening by line opening; correct the English where the witness gives a word the translator guessed differently.
   **p0582.01 ἀψευδής rests on the witness only:** keep it; the page's one T note must say «Our scan clips the left margin of this column; the line openings are supplied from the myriobiblos transcription and the facing Latin, and are not checked against the plate.» Negatives supplied there: confirm each from the witness or report it.

## B. Plate readings that bear on the English (verdicts final; read every M, every P and every `?` whose comment names a reading)
2. **I.91 p0574.02**: Migne prints «οὖν ἁμαρτήσεται» (M); the English «will not miss the truth» stands; the T note must say Migne prints οὖν, a misprint for οὐχ, and that the facing Latin has *is a veritate nihil aberraverit*.
3. **II.63 p0589.34**: a line dropped by our OCR was restored from the plate («φημι, καὶ τὸ πνεῦμα, καὶ τὸ πῦρ, καὶ τὸ πνεῦμα»); the English «These four, the water, I mean, and the spirit, and the fire, and the Holy Spirit,[^24]» stands. Do not touch.
4. **M rows** (Migne's misprints; Greek unchanged, English follows the sense; T note only where a note already discusses the word, then begin «Migne prints …»): p0558.02 ἀραδιούργητον, p0563.16 ἀπὺ, p0570.46 ὤμοῖς, p0571.14 εἶνυι,
   **p0573.34 πνευματικῶς** (Rom 7:14 citation: the English follows the Scripture «spiritual»; T «Migne prints the adverb»), p0585.10 Πίνε, p0587.24 μέγαλου, **p0589.50 «[ἀναγκαζόμενον»** (a stray opening bracket, no close: not an apparatus bracket; no note unless one exists),
   **p0589.51 λογισθὲν** (printed; the Latin *ratione imbutum* wants λογωθέν: if the English follows λογωθέν, T «Migne prints λογισθέν; the Latin *ratione imbutum* needs λογωθέν»), **p0592.01 ὃ́ν** (for ἄν), p0595.03, p0599.41, **p0599.03 «ἀγαπῶν;»** (Migne prints a question mark where the sense wants a raised point: the English follows the sense; report whether a question reading also construes), p0600.28 ὁπόκειται, **p0599.49 ἀυδῇ** (for αὐδᾷ, Latin *Deum alloquatur*).
5. **P rows: the English follows the plate.** **II.22 γεννητῶν** is printed (the English «things that have come to be» = γενητῶν: keep it if a T note says Migne prints γεννητῶν «begotten» and why the sense needs γενητῶν; else add that note). **II.67 ποιότητα** is printed (the English follows it). Read every other P row and make the English follow the printed word or say why it cannot.
6. **The 18 NOT FOUND rows of `verify/APPLIED.tsv`** (corrections kt-apply could not place because the word is split across a line break): make sure the ENGLISH follows the verdict for each; list them in your report as GREEK-PATCHES for the build (tag, printed, reading).

## C. Blotted columns
7. Ink smears along column edges: p0557, 0562, 0563, 0567, 0574–0577, 0583, 0587, 0593–0597, 0599; p0600 speckled; p0594 lines blotted. Where a T note discusses a word at a smeared line, add «(under an ink smear in our scan)». No per-page notes.

## D. The editor's notes and the numbered calls
8. Read EVERY lettered and asterisk note in `notes/result-1..5.jsonl`. Most say a chapter is Mark the Monk's (νηπτικῶν cap. N) or quote Pico's Latin version. Where one bears on a word the translators flagged or a T note discusses, make the English and the note agree with what the editor says (his Latin translated). Do NOT add a note per editorial note (they are placed at the build).
   Asterisk notes: p0575 «* Unus Reg. σαφῶς· alter, συχνῶς, quæ et videatur melior lectio.»; p0587 «Nempe Salomonis, quod dictum a pace nomen»; p0593 «Cf. Quæst. 9 ad Thalassium» (call before «Ὁ μὲν θεῖος», II.76); p0600 «* Ex V. Cl. Raphaelis Dufrenii cod., nunc Regio.» (keyed to the ANONYMOUS SCHOLIA heading: make the scholia heading's T note say so, translated).
   **Settled at the plate by the coordinator:** the lettered series has no (w) and no (b) (p0583's call at «ὁ κρατῶν ἄδυτον» is clearly «(c)»); (t) on p0572 is uncertain (t/l/ι) — keep it as (t) by position, say nothing in the English.
9. **The numbered calls (1)…(12) in the Greek** (`orphanCall` lines: (2) p0566, (3) p0568–69, (5) p0571 at ἀξίωμα, (6) p0579, (7) (8) p0581, (9) p0582, (10) p0586, (11) (12) p0587; find (1) and (4) in the text) **never have a foot note on their page, and there are exactly TWELVE ANONYMOUS SCHOLIA** (ct-012).
   Test the hypothesis that the calls key the scholia: read each scholion and the chapter carrying its number. If each scholion glosses the chapter carrying its call, add ONE T note at the `ANONYMOUS SCHOLIA` heading: «The numbers (1)–(12) printed in the Greek text of the chapters key these scholia (e.g. (1) at I.x, (12) at II.y).» Report the evidence either way, call by call.
10. Report every lettered/asterisk note you read and whether it changed anything.

## E. Leave for Wilson (change nothing; list in your report)
11. **I.100 and II.10 «ὁ τοῦ Θεοῦ λόγος»**: lower case «the word of God» (Son or Scripture?): keep as the sweep left it, with its T note.
12. Any other place where the sense is open between the Son and Scripture, or where a negative rests on the witness or the Latin alone.
