# De mystica theologia: where the plate differs from what the English translated

Image check, 2026-12-08. The English was NOT changed (Part 3 rule). Each item gives the tag, what the plate prints, what the English assumed, and whether the sense changes. Verdicts are in `IMAGE-CHECK.tsv`.

**Scan caveat.** The only scan is 133 ppi (PG003 pdf image 910×1555; archive.org `Patrologia_Graeca_vol_003` PG003_jp2 is the same 1100-px image). At that resolution **smooth and rough breathing cannot be told apart**, and some accents and iota subscripts are marginal. Every breathing-only call is verdict `?`. Those calls are patched orthographically in `verify/GREEK-PATCHES.tsv` and flagged there.

## Readings the English takes from the apparatus, not from the printed text

| tag | plate prints | English assumed | apparatus | sense |
|---|---|---|---|---|
| p0500.40 | **κατὰ**⁸² τῶν ἐκκρίτων⁸³ ἱερέων | μετὰ, "with" (mt-001 n13) | ⁸² μετά. (no siglum) · ⁸³ ἐγκρίτων, S. P. · Cordier *et cum electis sacerdotibus* | None against the English. The printed κατά does not construe, so the English follows Migne's own variant 82. Note 13's "the text we were given" is the plate, and the plate's apparatus supplies the reading the note conjectures. The note could cite n. 82. |
| p0501.06 | **ἀπομυεῖ**⁸⁶ (circumflex) | ἀπομύει (mt-001 n16) | ⁸⁶ ἀπομύει, S. P. D. Sc. · Cordier *in qua omnes scientificas apprehensiones excludit* | None against the English. Four witnesses support it, and the note could cite them. |
| p0513.09 | **αὐτὸ τὸ**⁹² μὴ ἰδεῖν | dative αὐτῷ τῷ (mt-002 n1) | ⁹² αὐτῷ τῷ, D. τοῦτο τό, S. · Cordier *hoc ipso quod non videmus neque cognoscimus* | None against the English, which follows D. With the accusative as printed, the clause reads "to see and know this very not-seeing". |
| p0501.09–10 | τῷ … ἀγνώστῳ **τῆς** πάσης γνώ-σεως⁸⁹ | (no note; the English takes τῆς) | ⁸⁹ τῇ πάσης γνώσεως, D. | No change of sense ("by the inactivity of all knowing" either way). |

## Punctuation the English runs over

- **p0501.01 ὑπερέ-χοντι.** The plate prints a full stop, and the next word is lowercase δι᾿. The English treats the clause as running on. The sense is not changed.
- **p0517.29 βραχυλογίαν.** The plate prints a full stop, followed by lowercase ἀλλ᾿. The English treats the clause as running on. The sense is not changed.

Kraken has the stop at both places, so the checked Greek keeps it (verdict P).

## Letters corrected in the Greek that the English had already read rightly

These are no change of sense; the English rendered the right word.

- **p0513.25.** Kraken has ἀποκυ-, and the plate prints ἀποκρυ-πτόμενον ("hidden"). Corrected in checked/.
- **Lowercase θεῖος and θεολογ-.** The plate prints these lowercase, where Kraken had capitals: p0500.21 θεῖος, p0500.22 θεολογίαν, p0516.42/45/46, and p0517.14/24/26. Corrected.
- **Book titles in italic Greek.** p0517.11 *Περὶ θείων ὀνομάτων* and p0517.14/26 *Συμβολικῇ / Συμβολικῆς θεολογίᾳ / θεολογίας* are set in italic Greek. RUN.md said the only Greek italics are the chapter titles; that is wrong. A builder that wants to mark book titles can use the plate's italics.
- **p0517.12.** The plate prints σοφία¹⁰⁰, with a comma after the call.
- **p0523.42.** The plate prints αἴτιος. with a full stop.

## Other plate facts

- **Title, p499.** The plate prints «ΤΟΥ ΕΝ ΑΓΙΟΙΣ / ΔΙΟΝΥΣΙΟΥ ΑΡΕΟΠΑΓΙΤΟΥ / ΠΕΡΙ / ΜΥΣΤΙΚΗΣ ΘΕΟΛΟΓΙΑΣ / ΠΡΟΣ ΤΙΜΟΘΕΟΝ». The Μ of ΜΥΣΤΙΚΗΣ is a broken sort, with its left half missing. The two lost lines are restored as GREEK-PATCHES on p-0499 lines 1–2, joined to their neighbours so that no line is renumbered.
- **Chapter 2 head.** The plate prints ΚΕΦΑΛΑΙΟΝ Βʹ. with the numeral sign; Kraken has Β. Patched.
- **Chapter 4 title, p0520.33.** The plate line is complete: «Ὅτι οὐδὲν τῶν αἰσθητῶν ὁ παντὸς αἰσθητοῦ καθ᾿ / ὑπεροχὴν αἴτιος.». Patched.
- **Αὖθις, p0523.43.** In this scan the Α's crossbar is faint, so the letter looks like Λ. Calfa (another photograph of the same edition) reads Α. Corrected.
- **Breathings left `?`.** p0499.14 ἁπλᾶ, p0500.34 ἁπλῶς, p0501.02 ἁγιωτάτων, p0524.07 ἑνότης. Kraken's smooth breathing is very likely the scan, not Migne: Kraken reads the same glyph as rough at p0524.20 ἁπλῶς. These are patched as orthography, not as a plate reading.
- **Breathing on p0500.11.** The plate's ἐν (Kraken ἓν) shows a second mark beside the breathing, possibly a grave. This is at the limit of the scan. The sense is ἐν τοῖς οὖσιν.
- **Stray marks in Kraken's text that are note calls:** δὲvα (72), δὲ» (93), τί» (99), ἐστιν» (7).
- **Latin locator lines under the Greek:** «.ι.» at p0500.47 is Corderius's Latin locator line («p Psal. xvii. 12. q Exod. xix. r Exod. xxxiii.»), as is p0513.27 («r Exod. xxiv.»).

## A tip for later

archive.org `Patrologia_Graeca_vol_003` also has `PG003_djvu.xml`, an OCR text layer that includes **Corderius's Latin column**. RUN.md says no Latin twin is on disk. This file would give a Latin witness for these 7 pages without a new OCR pass. It was not downloaded here.
