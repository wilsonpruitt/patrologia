# SETUP — R5 *Additamenta* (Epifanovich 1917): map, items, counts, burn

Written 2026-12-10 by the setup agent (brief 157). No translation was done. No modern translation was consulted. Epifanovich's
Russian was read only to locate texts.

## 1. The page map (calibrated against the printed corner numbers)

Source: `raw/epifanovich-1917/epifanovich-1917.pdf`. It has 126 pdf pages, each one JPEG of 3396×2197 at 200 ppi, with two
book pages per pdf page. To read, render at 251 dpi (`pdftoppm -r 251 -gray`, 4262×2758). The left book page then sits at
x ≈ 1000–2500 and the right at x ≈ 2520–4150.

| pdf pages | left page | right page | checked at |
|---|---|---|---|
| 18–52 | 2n − 28 | 2n − 27 | pdf 20 = pp. 12–13; 28 = 28–29; 41 = 54–55; 52 = 76–77 |
| 53 | p. 78 | **unnumbered plate** (MS facsimile of Add. 26) | corners read |
| 54 | blank (verso of the plate) | p. 79 | corners read |
| 55–126 | 2n − 30 | 2n − 29 | pdf 55 = 80–81; 57 = 84–85; 60 = 90–91; 61 = 92–93; 120 = 210–211 |

- **The drift is the inserted plate leaf between pp. 78 and 79.** Before it, book page = 2·pdf − 28 (left); after it,
  2·pdf − 30.
- RUN.md's "pdf 20 = pp. 12–13; pdf 120 = pp. 210–211" agrees with both arms of the map.
- The table of contents is at pdf 2R–3. His Roman item numbers are the Add. numbers (IX = Add. 9).
- Errata are on pdf 125R–126L (pp. 220–221).

**Epifanovich's line numbers.**
- He numbers lines per page, every 5 lines, in the margin. The count includes Greek titles and Russian titles but not the
  Roman item numerals.
- Our tags `[E<page>.<line>]` follow his count, checked against his apparatus line references.
- Two exceptions:
  - p. 79 is unnumbered, so its tags are `E79.~N`, our own count.
  - On p. 92 his numbers run one short between 15 and 20, so the uncounted line is `E92.18a`.

**His signs.**
- `——` marks an incipit——explicit standing for text identical with Migne.
- `[ ]` means "to be omitted" (p. 78, fn 2).
- `( )` marks his supplement or restoration.
- Spaced type is scripture.
- `|` with a margin numeral marks a folio change in the MS.
- The apparatus line at the foot of each page gives MS readings he did not print.

## 2. The items

Greek titles are given as printed. The sigla are recorded only; the apparatus is not translated.

| Add. | Epif. pp. (book) | pdf | Greek title as printed | MS (his sigla) | Status / where it attaches |
|---|---|---|---|---|---|
| 9 | 28.17–29.4 | 28 L–R | Τοῦ ἁγίου Μαξίμου περὶ τῆς θείας ἐνανθρωπήσεως | Vindob. 157 (324) f. 307v | new |
| 14 | 60.8–61.3 | 44 L–R | Τοῦ πανοσιωτάτου καὶ μακαριωτάτου Μαξίμου τοῦ ὁμολογητοῦ τῆς ἀληθείας καὶ εὐσεβείας / Διαίρεσις τῶν τριῶν ψυχικῶν δυνάμεων πρὸς τὰς τέσσαρας γενικωτάτας ἀρετάς, πῶς ἐν ταῖς τρισὶν εἰσιν αἱ δ΄ (+ Схолія) | Hierosol. S. Sabbae 408, s. X, ff. 65v–66 | new; **flag 14: doubtful** |
| 16 | 61.16–62.19 | 44 R – 45 L | Τοῦ αὐτοῦ κεφάλαιον κατὰ Ἀρειανῶν (+ Πρὸς τοὺς λέγοντας …) | Vindob. gr. 248 (307) f. 94–94v, after Opusc. 13 | fragment → **Opusc. 13** (PG 91.145A–149A), our **mo-016**, after its last column [149] |
| 17 | 62.20–63.26 | 45 L–R | Τοῦ αὐτοῦ περὶ τῶν ἰδιωμάτων τῶν δύο τοῦ Χριστοῦ φύσεων κεφ. νη΄ / … κεφάλαιον νθ΄ / Τοῦ αὐτοῦ ἐκ τοῦ ϟβ΄ κεφαλαίου | Mosc. 247 (509) f. 116 (margin: 140–140v), in Sophronius Περὶ πίστεως | fragment → J–B: the lost treatise on operations and wills (whose chs. 50–51 are **Opusc. 2–3**, our **mo-004/005**; RUN.md: "to Thalassius"). ⬜ TOC says "extracts from Damascene" |
| 18 | 64.1–65.25 | 46 L–R | Τοῦ αὐτοῦ κεφάλαια ιγ΄ περὶ θελημάτων, ἤγουν κατὰ τῶν λεγόντων ἓν θέλημα ἐπὶ τοῦ Κυρίου καὶ Θεοῦ καὶ Σωτῆρος ἡμῶν Ἰησοῦ Χριστοῦ | Vat. gr. 507 ff. 127v–128, after Opusc. 25 | new (Clarke 2026 has it in English: never "first") |
| 19 | 66.1–67.24 | 47 L–R | Τοῦ αὐτοῦ περὶ θελημάτων καὶ ἐνεργειῶν κεφάλαια ι΄ μετὰ πατρικῶν ἀποδείξεων | Mosc. 425 ff. 242–243v, after Opusc. 24 | new (Clarke 2026: never "first") |
| 21 | 68.9–70.5 | 48 L–R, 49 L | Τοῦ αὐτοῦ θεόφρονος Μαξίμου … / Ὅροι σαφηνίζοντες· τί οὐσία καὶ φύσις … θεωρούμενα | Mosc. 425 ff. 238v–240; Paris. 854 ff. 131–132v | **surplus only** over **Opusc. 14** (PG 91.149B–153B), our **mo-016**; span-by-span map in `greek/add-21.txt` |
| 23 | 71.24–72.24 | 49 R – 50 L | Τοῦ αὐτοῦ· τί ὑπόστασις καὶ τί ἐνυπόστατον ἐκ τῆς πρὸς Κοσμᾶν διάκονον Ἀλεξανδρείας δογματικῆς ἐπιστολῆς | Paris. 854 ff. 133v–134 | E71.26–72.2 = **Ep. 15** PG 91.557D–560A (our **me-020**), not ours; **surplus** = title + E72.3–24 (incl. sub-title Τί ὑπόστασις καὶ τί οὐσία) → printed after me-020's 557D–560A |
| 26 | 78.1–80.12 + plate | 53 L, plate 53 R, 54 R, 55 L | (circle legend) Μονὰς ἡμῖν ὁ Θεός ἐστι …; diagram legends; Θεώρημα τοῦ θείου Μαξίμου | Paris. 887 f. 1 (hand of Constantine Palaeocappa, 1539–40) | new; **flag 26: contested**; figure `greek/add-26-figure.png` |
| 29 | 84.1–11 | 57 L | Μαξίμου μοναχοῦ πρὸς Σωφρόνιον μονάζοντα τὸν ἐπίκλην Εὐκρατᾶν ἐπιστολὴ γέμουσα καλῶν μερίων | Vat. gr. 507 ff. 148–149v (V); Laur. plut. 57.7 f. 1v (L) | short form of **Ep. 8** (PG 91.440C–445B, our **me-008**); **surplus** = title + E84.4 δόξης αἰσχύνην ἀντικαταλλαττόμενος + the extra ending E84.4–11 (Ἵνα δὲ … ἀναστάσεως), which replaces me-008's last sentence and greeting |
| 31 | 85.16–19 | 57 R | (Russian title) / Γρηγορίου Νύσσης· Ὅτι τὸ ἀπαράλλακτον … | Mosc. 425 f. 238 | fragment → **Ep. 15** at PG 91.549A, after παντελῶς ἐκτραπέντας (end of ⟦p1⟧ s22 of 0019.md), our **me-019**; a Gregory of Nyssa testimony (cf. *Quod non sint tres dii*, PG 45.133D–136A) |
| 34 | 91.1–93.22 | 60 R, 61 L–R | Τοῦ αὐτοῦ μακαρίου Μαξίμου εἰς τὴν Εἰσαγωγὴν Πορφυρίου καὶ εἰς τὰς Κατηγορίας Ἀριστοτέλους | Vat. gr. 507 ff. 130v–131, after Opusc. 24 | new; **flag 34: derivative** |

**J–B identifications.** All are confirmed against what Epifanovich prints, with two limits:
- **17**: the identification holds, but whether the chapters are Damascene's is open (⬜).
- **23**: the item is half Ep. 15, not wholly a fragment. Only its second half is new.

Exact surpluses:
- **21**: 16 spans (`greek/add-21.txt`, SURPLUS MAP).
- **23**: E72.3–72.24, plus the title.
- **29**: the title, the phrase δόξης αἰσχύνην ἀντικαταλλαττόμενος, and E84.4 Ἵνα δὲ … E84.11.

Out of scope and not transcribed: 20, 22, 24, 25, 30, 37 and all other items, as RUN.md lists.

## 3. Words and burn

Counts are of Greek words in the working transcription (a scratch script, not kept; method below). They include
titles and printed chapter numerals; they exclude Russian, `#loc` locators, the apparatus and notes. For 21, 23 and 29 only
the surplus is counted.

| Add. | words | note |
|---|---|---|
| 9 | 100 | |
| 14 | 259 | incl. scholion |
| 16 | 268 | |
| 17 | 398 | ⬜ may drop (Damascene) |
| 18 | 571 | |
| 19 | 545 | |
| 21 | 402 surplus | (498 printed, incl. Migne lemmas) |
| 23 | 240 surplus | (282 printed) |
| 26 | 382 | incl. diagram legends |
| 29 | 95 surplus | (107 printed) |
| 31 | 33 | |
| 34 | 625 | |
| **total** | **3,918** | (3,520 without 17) |

**Burn.** At ≈330–400K tokens per 1,000 Greek words, the translation of 3,918 words is ≈**1.3–1.6M tokens**. Without
Add. 17 it is ≈1.2–1.4M. This is in line with RUN.md's ≈1.5M for R5, and the figure excludes the print build.

Method: word = a maximal run of Greek letters, monotonic and polytonic, in U+0386–03FF and U+1F00–1FFC with punctuation
excluded. Lines broken by a hyphen are joined first.

## 4. Files

- `greek/add-NN.txt`: the working transcription, 12 items, each read twice against the page image. The header of each file
  holds footnotes, margins and apparatus, recorded but not translated.
- `greek/add-26-figure.png`: the plate.
- `greek/QUERIES.md`: every printed misprint, sign and doubtful reading, with ⬜ where a ruling is wanted.
- `CHUNKS.tsv`: three chunks.
- `CARD.md`: the translator card.
- `GLOSSARY.md`: inherits Opuscula, with ⬜ proposals for new terms.
- `_briefs/ad-001_003.md`: one stint, all three chunks.
