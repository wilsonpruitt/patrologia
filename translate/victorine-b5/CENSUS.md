# CENSUS 11054 (B14), 2026-12-25

## Lemmata (LEMMATA.tsv, 683 italic spans in the TEI body)
By book: Gn 352, Ex 199, Lv 79, Nm 42, Dt 11. Strong Vulgate match (>=0.8): 285 / 173 / 54 / 26 / 9; weak (<0.5): 6 / 4 / 8 / 3 / 1.
How the plate sets them off (read pp. 29-77, 85 on g135): a Scripture locator "(GEN. III.)" / "(EXOD. V.)" / "(LEVIT. II.)" / "(NUM. XXIV.)" / "(DEUT. XXIX.)" in roman small caps, normally opening a paragraph; then the lemma in ITALIC, run on into the gloss in roman in the same line, the italic ending where the gloss begins (usually at a full stop or "etc."). Not every italic span is a lemma: italic is also used for (a) quoted words inside a gloss, (b) inline citations "(Eccl. XVIII)", "(Supra, cap. XX.)", (c) run-in heads ("CAP. II. - De nomine..."), (d) capitula list lines, (e) the editor's remark at 74A. Several lemmata are ADJACENT: a lemma is followed by a short gloss and the next italic lemma follows within a sentence. Some glosses have a locator but NO italic lemma (GEN. XI). Lemmata are not printed unitalicised; the page printed some quoted words in italic that are lemma-like but sit mid-gloss ("Facies in rationali catenas..." quoted text). Non-italic lemma candidates were NOT searched.
Not lemmata among the weak spans: the editor's italic remarks (73D/74A "Et haec in Exodum ...ab Hugone nostro...") and capitula lists.
The TEI puts the locator `<note>` INSIDE the lemma `<hi>` span; the plate has the locator OUTSIDE (roman), so the chunker output shows `*[n: (GEN. XIV.)] Chodorlaomor*` with the locator italicised. Translators must treat the locator as roman.
The plate omits locators the TEI also lacks: GEN. XVI, XXXII, XLVII, EXOD. IX. Plate prints "GEN. XXVI.)" and "GEN. XXVII.)" without the opening parenthesis.
Authority quotation: "AUGUSTINUS : « Pluma est acus ... »" (70B/C): small-caps name, guillemets.
Locators were NOT checked against the Vulgate verse one by one (flag F156, XXXVIII/XXXVII at 57B, left open).

## Greek and Hebrew
- 29A: Greek italic type, plate reads "pente" (printed πέντε-like, mis-set as πέντε with a final form close to ε) and "teuchos" (printed τευχος with a capital-style Chi: τευΧος); TEI has "τεῦχος". Zoom at native size: the plate type is ambiguous (accents not legible); NOT patched.
- 31B: Greek phrase, plate legible at strip scale only; TEI "ἀγγαθοῦ" not enlarged, NOT patched, open.
- 57D: plate prints Greek (stolon); TEI has Latin "stolon"; not enlarged, open.
- HEBREW TYPE on the plate (TEI gaps): 72A "urim ורים" and "tumim תמים"; 78B "marhesit," (Hebrew word on the next line, probably מרחשת, not read cleanly), "mahhebat, מחבת", "michar, מימר/מיםר" (letters 4-5, reading uncertain). These Hebrew words are ABSENT from the TEI and were NOT patched (the TEI patch format and the chunker's handling of Hebrew were not tested). Translators will see "urim tumim ." with a gap. Transliterations (Latin letters) stand in the text as printed.
- Not looked at on the plate (upper halves of pp. 79-83 and p. 86 unseen): 80D "hatrat", 86A "In Hebraeo autem prototo" (pp. 79-83 upper halves and 86).
- Printed in Latin letters, not Hebrew: miscenoth, Adonai, el, eloym, anoth adonay, Vagethra.

## Bracketed readings in the TEI (Migne's or the editor's marks, not ours)
[l. sunt] 43A, [spastici, i. e. concussi et stare nequeuntis] 44D, [amato] and [si] 55A, [auriphrygium] 70C (plate spelling: OCR reads auriphrigium, unzoomed), [male], [patris], [Jeboc], [Cathmos], [lapsi], [Nophe], [Medaba], [Cin] (Numbers; seen on p. 85 as "[Cathmos]", "[lapsi]", "[Nophe]", "[Medaba]", "[Cin]").

## Hebrew-reading references ("In Hebraeo ...", 57 stems Hebra-)
In Hebraeo sic habetur at 70D and at two later places in Leviticus (TEI lines 2674, 3363, 3395); column of the last two not located. These are Hugh's reports of the Hebrew text; keep as printed.

## Argument heads and "mancae"
The editor (Rouen 1648) heads: "CAP. XV. Adnotatiunculae in Deuteronomion itidems mancae, et nescio quo pacto, interceptae" = "likewise maimed, and (I know not how) broken off". Mancae = mutilated, incomplete. Numbers (CAP. XIV) and Deuteronomy are fragmentary: Numbers ends in a short set of glosses; Deuteronomy ends at DEUT. XXIX. The 74A editor's note says the Exodus notes stop and "in reliqua enim capita nihil scriptum ab Hugone nostro hactenus comperi" = "I have found nothing written by our Hugh on the remaining chapters so far".
The TEI reads "itidems"; the plate (flags F311/F312) shows "itidem manca," / "itidem-mancae": NOT enlarged, open.

## Capitula vs heads
Front list (p29, 16 items, italic) vs 16 heads CAP. I-VII... The first list item reads on the plate "quando ubi et qualis" (TEI "quando, ubi"); item 10 punctuation differs. The Leviticus list at 74A (five lines) vs heads: CAP. IV et XII list "De temporibus offerendi", head "De temporibus et causis in eis offerendi"; V et XIII list "De locis, causis et expositione litterali", head adds "Levitici". CAP. I et IX list item is longer than the head ("De nomine Levitici et quinque in eo distincte tractatis ... / De nomine Levitici, et caeteris jam dictis"). Numbers/Deuteronomy have no list.

## Argument terms (stem counts in the Latin, TERMS.tsv)
Hebra- 57, nomen 26, Septuaginta 19, Graec- 10, recapitul- 10, translatio 9, interpretatur 7, figur- 5, sacrament- 5, metaphor- 4, Hieronym- 4, anticip- 3, litteral- 3, spiritual- 3, historia 2, Beda 2, sensus 2, Chaldaic- 1, Augustin- 1, Josephus 1; allegori-/mystic-/tropolog- 0. The work is philological and exegetical-historical, not allegorical.

## Shared runs of 8+ words (CENSUS-SHARED.tsv; TEI header boilerplate excluded)
11052 Posteriores excerptiones: NONE. 11082 De sacramentis: three runs of 8, 8 and 18 words ("duo igitur sunt sabbata exterius unum dei et unum hominis et duo"). 11089 Institutiones in Decalogum: runs of 8, 13, 18 (the same sabbath passage); 11089 IS LIVE IN ENGLISH (src/english/11089 exists; not opened). 11091 Summa sententiarum: 18 runs, longest 21 words (de costa illa mulier ...), plus 16, 13, 12. Others single runs of 8-12 words (11066, 11081, 11093, 11528, 11529, 11535, 11551, 11552, mostly shared Scripture words). Nothing repeats 11052 or 11082 as a part; a few sentences of the Genesis glosses recur in 11091 (Summa sententiarum), to be translated consistently with whatever is live; 11082/11089 only share the sabbath sentence.
Live in English: only an `ls` of src/english was done (11055-11059, 11080, 11081, 11083-11085, 11089 ...). No translation opened.


## SECOND PASS (2026-12-25): corrections and results, every page read at native size
**These supersede the strip-scale statements above where they differ.**
- **Greek (RULING 4: as the plate has it):** 29A plate prints small Greek `τευΧος,` (capital chi, no accent) and `πέντε`-like `pente`; TEI `τεῦχος,` PATCHED to the plate form. 31B `ἀγγαθοῦ` PATCHED to `ἀγαθοῦ` (single gamma; the rest of the Greek phrase as ours). 57D Latin `stolon` PATCHED to `στολον` (small upright Greek, no accents or breathings; "Graeco" is set with the ligature, as the plate).
- **Hebrew (RULING 4, coordinator: restore as printed, unpointed; no points are printed anywhere):** 72A urim `ורים` (vav resh yod final-mem; NO aleph), tumim `תמים`; 78B marhesit `מרחשת`, mahhebat `מחבת`, michar `מיכר` (LOW CONFIDENCE: the third letter is a rounded glyph, kaf or similar, not securely told from mem/vav at this scan; four letters mem yod ? resh as best read); 80D hatrat `חצאת` (het tsade aleph tav; the plate has tsade where tet would be expected, kept as printed). 86A has NO Hebrew: the "gap" the brief names was the fused TEI word `prototo`; the plate has `pro toto`. These are Hugh's transliteration-plus-Hebrew-letters as the plate prints them; translators keep them.
- **Locators against the Vulgate (Clementine flat file):** the stored `locator_in_force` column in LEMMATA.tsv stops updating after Lv 1 (a tool fault, not data), so it was redone: all 104 `(BOOK. N.)` locators in the TEI were set against the best Vulgate verse of the lemma that follows. 74 agree on chapter and book at 0.7 or above. The 30 others were each looked up in the cited chapter. **No locator is certainly wrong.** Loose or unmatched (the lemma is Hugh's gloss word or a paraphrase, not a verse): 0041B Gen III "Sed et serpens" ok (3:1); 0054B Gen XXV "Cuncta quae possederant" (25:5, 0.67); 0054C Gen XXVII "Benedicens ergo ait illi: Tu es" (27:27-ish, weak); 0083C Lev XX "De semine tuo, non dabis, idolo Moloch" is Lev 18:21 verbatim (the chapter XX opens with the same prohibition, 20:2-4; printed XX is defensible); 0084D Num XVIII "Sume sceptrum fratris tui" paraphrases 18:2; 0049B Gen XI and 0051B Gen XIV head-words only (Chodorlaomor = 14:1). 0057B Gen XXXVIII was queried (F156: g37/u175 OCR XXXVII): the plate reads (GEN. XXXVIII.) at x3 on g135, ours is right; the lemma is Gen 38:1. Plate typography of locators: roman small caps, some without opening paren (GEN. XXVI.), (GEN. XXVII.), DEUT. XXII.), or without stop (EXOD XVI.); listed in PASS2.tsv.
- **Capitula list vs heads (small table; compared on the plate at native size for the Genesis list at 29A, Exodus VIII at 61C, the Leviticus list at 74A/B, Numbers and Deuteronomy at 84C and 86A; the exact wording of list items II-VII was compared in the first pass and in this pass only for punctuation).**

| Cap. | List (plate) | Head (plate/TEI) | Result |
|---|---|---|---|
| I | In Prologum divi Hieronymi in Pentateuchon | CAP. I. In Prologum ... adnotationes elucidatoriae | agree (TEI head had lower-case `prologum`, patched) |
| II-VI | as listed at 29A | as heads | agree except punctuation |
| VII | Expositiones tam verborum quam sententiarum Geneseos ... (uti ea adnotabimus) | Adnotationes elucidatoriae tam verborum ... | differ in the opening word (editor's list vs head) |
| VIII | Adnotationes expositoriae in Exodum quae constituunt | Sequuntur ejusdem Adnotatiunculae elucidatoriae in Exodum | differ by design |
| IX | De nomine Levitici, et quinque in eo distincte tractatis ... | De nomine Levitici, et caeteris jam dictis | differ by design |
| II/X, III/XI | De sacrificiis, oblatione et libatione; De personis a quibus fiunt praedicta | same | agree |
| IV/XII | De temporibus et causis in eis offerendi | same | agree (first-pass note "De temporibus offerendi" was wrong) |
| V/XIII | De locis, causis et expositione litterali Levitici | same | agree |
| XIV | Adnotationes paucae in Numeros | Adnotatiunculae elucidatoriae in Numeros | differ by design |
| XV | Adnotationes etiam paucae in Deuteronomium | Adnotatiunculae in Deuteronomion itidem mancae ... | differ by design |

- **Open rows settled:** `itidems` PATCHED to `itidem` (plate `iti-/dem`, flags F311/F312 closed). `igneae naturae` (35A): plate prints `igne naturae sit`; ours `igneae naturae` kept, plate variant LISTED (a misprint that does not construe in its place). `itidems`, `igneae naturae`, all 323 flags: settled, none open (FLAGS-S20..S23.tsv hold open rows only: none).
- **Lemmata set in roman (item 7):** none found. Every lemma is italic on the plate; the locator, the editor's own sentences and the lemma-less remarks are roman. Lemma words fused with the next word where the plate fuses them: 82A `Adipem` (patched), 82A `Animaquae` (plate fuses; ours kept).
- **TEI faults found only at native size (patched):** 43A `oris` (plate eris), 49C `cupidate`, 81B `super cum`, 82A `A dipem`, 82C/D doubled `junxit`, 82D `congregotio`, 71A `nucchhar` (one place), 72D `Bescleel`, 75A `secerdotum`, 76B `holocautum`, 76D `rimi`, 86A `prototo`, `itidems`; doubled stops 42C 70A; false sentence breaks 39B 64C 84A; stray hyphen 61A; missing stops 30B 60D 62A.
- **Plate omissions (ours has text the plate lacks; ours kept, listed prominently):** 59D `diversarum regionum` (plate lacks `regionum`, all four copies); 74D `Eorum item quorum, pars comburebatur, et pars reservabatur:` (plate lacks it, an eye-skip of Migne's compositor).
- **Plate misprints kept as ours and listed (examples):** figuravitam 33B, tristiam 36D, errat 54D, vastor 61B, posset 65A, tibi 65D, ecce 67A, casa 73C, proprietam 73D, visio Deo 74A, sive sunt 75B, libano 75C, Non 78C, se 78D, intelltigamus 79C, iliam 81D, mtnistrare 82D, moralantur 83C, quan 83D, es 86A, bitem 86B, par 86B, Quadranguliis 86B (full list in PASS2.tsv).
- **Foot notes:** (37) plate "lib. v, part." (no II), (38) "super Ge[n.] XXII" (the n. is not printed; the end of the line is damaged), the figure 39 is printed without parentheses, (43) prints "lib. II, II part.", (44) "Gen xxvii" without a stop; data/plate-notes/11054.tsv corrected and the printing oddities moved to FOOT-INVENTORY.tsv remarks. Keys read on the plate: (38*) follows "Chodorlaomor" at 51B; (48*) follows "quaestio" at 72D; the anchor of each key checked.
