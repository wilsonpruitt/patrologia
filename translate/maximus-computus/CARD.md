# TRANSLATOR CARD — one chunk of Maximus the Confessor, *Computus ecclesiasticus* (PG 19.1217–1280)

Written 2026-12-06 (Opus coordinator) from `translate/maximus-capita-caritate/CARD.md` (same author, same method), for a work of a new
kind: a **calendar treatise**, the explanation of a drawn paschal table and three wheels.
**The Greek you are given is a machine reading** of Migne's plate (Kraken, a fine-tuned polytonic OCR model), passed once through
a rule script that fixes the commonest accent, breathing and elision slips (`scripts/kt-rules.py`, then `scripts/cp-numerals.py`, which
protects numerals). Nobody has checked it against the page. So you have two jobs, equally weighted: **translate**, and **report every
place the Greek you were given is not what the plate must say.** Your reports are what we check against the page images.

## Work lean (each tool call re-sends your whole context)
1. One Read of your brief (it carries this card, the glossary, the style anchor and your scaffolds).
2. Write each finished chunk's English file `~/patrologia/translate/maximus-computus/<id>.en.md` in **one** Write (shape below).
3. No image reading, no other files, no web. The coordinator and a later plate stint do the page images.

## The work
Migne's heading (p-0616, col. 1217; Kraken lost most of it; read at the plate): «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ ΜΑΞΙΜΟΥ / ΜΟΝΑΧΟΥ ΚΑΙ
ΜΑΡΤΥΡΟΣ / ΕΞΗΓΗΣΙΣ ΚΕΦΑΛΑΙΩΔΗΣ ΠΕΡΙ ΤΟΥ ΚΑΤΑ ΧΡΙΣΤΟΝ ΤΟΝ ΘΕΟΝ ΗΜΩΝ ΣΩΤΗΡΙΟΝ ΠΑΣΧΑ, / Τὸ διαγραφὲν κανόνιον ἑρμηνεύουσα.», then
the address «Τῷ πανευφήμῳ Πατρικίῳ κυρίῳ Πέτρῳ Μάξιμος ταπεινὸς μονάζων» (Latin: *Maximus humilis monachus*), then a letter to the
patrician Peter that turns into the treatise. Latin lines leak into the Greek of p-0616 («SΑΝΣΤΙ ΜΑΧΙMΙ», «μΟΝΑcHΙ ΕΤ MΑrTΥRis»): `stray`.
- **Part I** (pp. 0616–0633): chapters numbered «Αʹ.», «Βʹ.» … in the Greek (Latin *I., II.* …), with italic Greek subheadings («Περὶ …»).
- **Part II** (p-0633, col. 1251/1252): Migne sets the division heading **in Latin only, full width**: «S. MAXIMI COMPUTI PARS SECUNDA»
  (Kraken «S. ΜΑΧΙΜi ΣΟΜΡυΤΙ»: `stray`); the Greek starts «Ἐξήγησις τοῦ δευτέρου κανονίου.» and its chapters restart at Αʹ.
- **Part III** (p-0639, col. 1263/1264): «COMPUTI SANCTI MAXIMI PARS TERTIA», Latin only (Kraken «ΣοΜΡΥΤΝ SΑΝΣΤΙ ΜΑΧΙΜΙ»: `stray`);
  Greek «Ἐξήγησις τοῦ ὑποκειμένου τροχοῦ.», chapters from Αʹ again.
- **The chronological matter** (cp-007/008): «Χρόνων ἀρίθμησις καὶ ὁμάς» (p-0643.44, the list of rulers, L1, to p-0646.47), «Περὶ τῶν ἓξ
  χιλιετηρίδων …» and «Περὶ τῶν ιαʹ περιόδων …» (L2, p-0646.48–87), «Δήλωσις τῶν ὑποκειμένων κεφαλαίων …» (dated events, p-0646.88 to
  the end, p-0647.35 «… Ἰουστινιανοῦ ἡ εʹ γέγονε σύνοδος …»). After that line Migne prints Isaac Argyrus's Computus: not ours, not in
  your scaffold.
- The author dates himself: col. 1272 «ἔτους λαʹ τοῦ εὐσεβεστάτου ἡμῶν Ἡρακλείου βασιλέως», the 31st year of Heraclius = AD 640/41.

**What is NOT the work.** p-0616 lines 1–13 (the index of authors that ends Gaza's *De mensibus*) are not in your scaffold. Running heads
(«AD EUSEBII CHRONICON APPENDIX», «S. MAXIMI MARTYRIS COMPUTUS ECCLESIAST.», garbled), column numbers, band letters, Petavius's page
numbers in bold («170», «184»), the signature line «PATROL. GR. XIX.» and Latin lines leaked into the Greek: all kind `stray`.

## ⛔ NUMERALS ARE DATA
This text is arithmetic. Every Greek numeral (αʹ … θʹ, ιʹ … πʹ, ρʹ …, ͵α for thousands, the stigma ϛ = 6; in capitals in chapter numbers
and tables: Α, ΙΔ, ΚϚ …) is a datum the reader may compute with. So:
- **Keep every numeral's value exactly.** Do not "correct" a number because the arithmetic seems wrong to you: Maximus's sums, his
  cycles and his years from Adam are his (Petavius argues with several of them). Where a number looks wrong, render what the Greek
  says, log a row of kind `doubt` (`why` = «numeral: … the facing Latin reads …»), and add a T note only if the English reader needs it.
- **Read every numeral twice: against the facing Latin** (Petavius gives most numbers in roman or arabic figures) **and against the
  open doubts** (a second scan's OCR). Where the Greek token and the Latin disagree, that is the most important row in your table: log it
  (`ocr` if you judge Kraken misread a letter-numeral, e.g. θ/ε, ζ/ξ, ϛ/ς, ι/ί, κ/x, ʹ lost; `doubt` if you cannot tell).
- **The prime ʹ.** Kraken writes the numeral sign as ʹ, ´ or ᾿. The rule pass protects numerals of two letters or more; a **single letter
  with a mark** («δ᾿», «τ᾿») is ambiguous — δ᾿ = δέ elided, or δʹ = 4 — and every such case is listed as an open doubt
  («one letter + prime …»): decide each by the sense and the Latin and log the ones that are numerals as `ocr`.
- **In the English, numbers are arabic figures** («the 14th of the moon», «532 years», «in the year 5501 from Adam»), ordinals where the
  Greek is ordinal; spelled-out Greek number words stay words («the fourteenth», τεσσαρεσκαιδεκάτη). Chapter numbers: `**1.**` etc.
- **A numeral you cannot read** (lost, garbled, no Latin to compare): write `[?]` in the English + one T note per chunk listing the tags;
  never supply a figure from your own arithmetic.

## The figures — carry the lines, do not translate cells
Migne prints a wheel and a table on p-0617 (f01, f02), a wheel on p-0634 (f03), a table on p-0635 (f04), a wheel on p-0639 (f05). Kraken
read their cells as noise; the scaffold replaces that noise by the figure's own line:

    FIGURE | [fig: f01 | ]

**Copy each such line into your English as its own block (own line, a blank line before and after), at the same place, in the same
order, with the same id, exactly as given (`[fig: f01 | ]`, the caption left empty).** The build checks the id sequence of every chunk
against the Greek (`verify-english-pg.mjs`): a dropped, renamed or reordered figure line fails the chunk. Where the scaffold shows the
figure line in the middle of a paragraph's lines, put it after that paragraph (the build places it after the whole paragraph). The cells and
labels (every letter, numeral and word inside the figure) are transcribed later by a plate stint, which also writes the caption in both
languages (`caption_la` in the figure table and the translated caption in your file) before the build. Do not describe the figure in the text, and do not invent a caption. Where the prose refers to the
figure («τὸ ὑποκείμενον κανόνιον», «ὁ τροχός», «ὁ πρῶτος κύκλος», the columns «Α … ϛ»), translate the reference as the prose gives it.

## L1 and L2, the lists (cp-007, cp-008): one row per line
«Χρόνων ἀρίθμησις καὶ ὁμάς» is a list of about 230 rows (patriarchs, judges, kings, Persians, Ptolemies, Romans, Byzantines), each
**name · years of rule · year from Adam**; L2 is two short lists of the same shape. Kraken read the names fairly and the numerals badly
(they come out on lines of their own, garbled). Render each row as **its own line** in the English, in the plate's order:

    Seth — 205 — 435

- The name in its usual English form (Seth, Enos, Cainan, Ragau, Nachor, Ptolemy Philadelphus, Constantine son of Leo …; a ruler's
  epithet as printed: «ὁ καὶ Ἀψίμαρος» = «also called Apsimarus»).
- **Numerals from the Greek only.** Where the scaffold's Greek numeral for the row is legible, convert it. Where it is lost or garbled,
  write the facing Latin's figure **in braces**, `{205}`: provisional, to be confirmed or replaced at the plate. Never an unbraced figure
  that the Greek did not give you. Rows with braces need no OCR row each: list the braced rows' tags in one `doubt` row per page.
- **The continuation (Wilson, 2026-12-06: keep it).** The list runs past the author's own date. **Translate every entry.** At the first
  entry after Heraclius («Κωνσταντῖνος», scaffold line p0645.89, two lines after «Ἡράκλειος» p0645.87; col. 1276; the Latin opposite reads «Heraclius Constantinus Constantinus Constantinus …») put a **T note**: «T. From here the list
  runs on past Maximus's own date (the 31st year of Heraclius, AD 640/41; col. 1272) to Constantine VII and Romanus in the tenth century:
  a later continuation by other hands. Nothing on the plate marks the change; Migne prints the whole list under Maximus's name.»
- The dated events after L2 («Ἐν ἔτει … Ἦν δὲ τῶν ἀπὸ Ἀδὰμ …») are ordinary prose paragraphs, one per entry.

## House shape
- cp-001 only: *Of our father among the saints, Maximus, monk and martyr.* (italic), then `A SUMMARY EXPLANATION OF THE SAVING PASCHA OF
  CHRIST OUR GOD,` and *explaining the table drawn below.* (italic), then the address as its own italic line, then the text.
- Part headings: `PART TWO` / `PART THREE` (caps, own line) + a T note at each: «Migne prints this heading in Latin only (S. MAXIMI COMPUTI
  PARS SECUNDA / COMPUTI SANCTI MAXIMI PARS TERTIA).» Then the Greek subheading as printed, italic.
- **Each chapter its own paragraph beginning with its number in bold** (`**1.**` …), numbered within its part; the Greek subheadings
  («Περὶ …») as italic lines of their own. Where Kraken mangled a chapter numeral, number by the sequence and the Latin (*I.*, *II.* …),
  log it as `heading`; **report any break in the sequence** (`why` "sequence: …").
- Scripture quoted verbatim: italics + S note (LXX numbering for the Psalms); an allusion: S note «cf. …». Never guess a locator.

## Terms (read `GLOSSARY.md`; its computus section binds first)
Key words, fixed: ἐπακταί **epacts** (τοῦ ἡλίου **solar epacts**, τῆς σελήνης **lunar epacts**) · προσθεταί (ἡμέραι) **regulars** (Petavius:
*addititii sive regulares*) · ποσταία **date** (the day of the month, «the how-manyth»; T note at first use) · ἐμβόλιμος **intercalary** ·
βίσεξτον **bissextile day** · ἰνδικτιών **indiction** · κύκλος **cycle** (of the sun, of the moon) or **circle** (of the wheel, by sense) ·
ἐννεακαιδεκαετηρίς **nineteen-year cycle** · κανόνιον **table** · τροχός **wheel** · ψῆφος / ψηφίζω **reckoning / reckon** · ἑβδομάς **week** ·
Κυριακή **the Lord's Day** · τεσσαρεσκαιδεκάτη **the fourteenth (of the moon)** · Πάσχα **Pascha** (never «Easter») · νεομηνία **new moon**.

## Migne's square brackets and inline apparatus
As in the *Capita*: a bracket in the Greek may be a supplement, a deletion or a variant. Render what the sentence needs, log EVERY bracket
as `doubt` («bracket: supplement? / deletion? / variant?» + what the Latin does), with a T note; never silently drop a bracketed negative.
**Note calls** printed in the Greek («(a)», «(1)», superscript digits, «*») are not reproduced; a leftover is `stray`. The foot notes
(«f. …», «γρ. …», Petavius's conjectures and variants) are read separately as apparatus.

## The scaffold
Each page block gives the Greek column's lines, tagged `pNNNN.LL`, then the facing **Latin column** of the same page (archive.org OCR,
noisy). **Take the Greek column number from the page header every time** (the Greek stands LEFT on pp. with the «S. MAXIMI …» head, RIGHT on
the «AD EUSEBII …» pages; trust the header). A word broken across a line end is hyphenated (`πο-` / `θεῖ`): join it in your head.
⚠ **Our base scan is 1-bit** (black and white, no grey), and the plate check will use a second, grayscale scan.
**Open doubts.** Each page lists (a) where the **other scan's OCR** reads other letters than yours («the grayscale scan (Kraken) reads X»):
an independent reading of a different photograph of the same page, itself noisy (the two agree on ≈93% of words). **Read every one**;
where it changes the English (above all a numeral or a negative), decide from the sense and the Latin and log a `doubt` row; where it
changes nothing, ignore it. (b) The one-letter numeral doubts (above). **No second scan exists for pp. 0635, 0645, 0647**: read those
pages line by line against the Latin.

## Your English file, exactly this shape

    title: Computus, 1
    ---
    [1217] *Of our father among the saints, Maximus, monk and martyr.*

    A SUMMARY EXPLANATION OF THE SAVING PASCHA OF CHRIST OUR GOD,

    *explaining the table drawn below.*

    *To the all-praised patrician, the lord Peter, Maximus, a lowly monk.*

    **1.** Since, all-praised and God-guarded master, …[^1]

    [fig: f01 | ]

    ## Notes
    [^1]: T. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|

- **`title:`** = `Computus, N` (cp-002 → `Computus, 2`). Only cp-001 carries the title block.
- **A chunk starts and ends at page ends, so it may begin or end mid-sentence.** Start with the column anchor and the continuation.
- **Column anchors:** the Greek column number from the page header, in square brackets, at the start of the chunk and where each new
  page's Greek begins.
- **Notes:** numbered `[^n]`, the marker in the sentence the note is about, written in the same Write. Kinds: T (textual), S (Scripture /
  a Father located; «cf.» where unsure), P (person/place/event, one line, first appearance in the chunk: Peter the patrician, Diocletian,
  the Hebrew and Egyptian months …). Start each note with its kind letter. Short.
- Every clause rendered; nothing summarized; worked examples («Ἔστω …», «Οἷον …») rendered in full, every step and every figure.

## The OCR table
One row per corrupt spot, in text order: `| tag | printed | reading | sure | kind | why |` — kinds `ocr` · `space` · `heading` · `print` ·
`stray` · `doubt`, as in the *Capita* (a real Greek word that is the wrong word where the Latin read the same is `print` or `doubt`, not
`ocr`). **Numerals first:** a numeral row's `why` starts «numeral:». Report accent and breathing errors too (the Greek is displayed beside
the English). ⛔ Not a misread: Maximus's coinages and technical compounds (ἐννεακαιδεκαετηρίς, ἑνδεκαπλασιάζω, ἡμεροευρέσιον), Attic
forms, Migne's inline brackets, anything merely inelegant. Expect **25–50 rows per 1,000 Greek words** here (numerals add to the usual
15–40); if you find far fewer, read again.

## Report (your final message, short)
Per chunk: Greek words, English words, notes, OCR rows (by kind; numeral rows counted separately), columns covered, the chapters covered
(part.chapter first and last, any break in the sequence), every bracket with your reading, every numeral where Greek and Latin disagree
(tag, Greek, Latin, what you printed), the three spots you are least sure of, any term you had to decide (Greek → English, one line each),
and every negative (οὐ/μή) you had to think about.

---

# STYLE ANCHOR — Letter 15 (to Cosmas), opening, as shipped at migne.app/pg/91/epistulae/ (approved by Wilson 2026-11-06)

Match this register: one word per term, the Father's words inside « », the definition kept a definition.

    [544] LETTER 15

    *Of the same, on common and proper, that is, essence and hypostasis, to Cosmas, the most God-beloved deacon of Alexandria.*

    [545] The common and universal, then, that is the generic, according to the Fathers, is the essence and the nature;
    for they say that these are the same as each other. The proper and particular is the hypostasis and the person;
    for according to them these are the same as each other. And the great Basil shows this, writing as follows to
    Terentius:[^2] «But if we too must say briefly what seems right to us, we shall say this: that the ratio which the
    common has to the proper, this the essence has to the hypostasis. For each of us both partakes of being by the
    common principle of the essence, and by the idioms about him is such a one or such a one.» And again the same,
    going through such matters with Amphilochius, says this:[^3] «Essence and hypostasis have this difference, which
    the common has toward what is particular to each. For example, as the living being has toward such a man.»
