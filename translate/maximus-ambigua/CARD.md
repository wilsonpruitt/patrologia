# TRANSLATOR CARD — one chunk of Maximus the Confessor, *Ambigua* (*Ad Thomam* 1–5 and *Ad Ioannem* 6–71 by sequence; PG 91.1031–1417)

Adapted 2026-12-06 by the Sonnet setup agent (part 1, structure) from `translate/maximus-ad-thalassium/CARD.md` (R3: same author, same printer, same method). **The coordinator's rulings bind you: first this CARD, then `GLOSSARY.md` § XII («RULED» and the ⬜ list; a ⬜ line is NOT yet a ruling: use the proposal, T-note it, report it), then the earlier sections.** Facts below come from the scan `raw/pg091/091.pdf` (pdf pages 564–771) only; see `STRUCTURE.tsv`, `CHUNKS-PLAN.tsv`, `COLMAP-PROPOSED.json`.
**The Greek you are given is a machine reading** of Migne's plate (Kraken, polytonic OCR), passed through the rule script. Nobody has checked it against the page. Two jobs, equally weighted: **translate**, and **report every place the Greek you were given is not what the plate must say** (the OCR table below).
**An English translation exists (Constas, DOML 2014): do not consult it, do not echo it.** This is a translation from Migne's Greek as printed (weak badge only, per the RUN).

## Work lean (each tool call re-sends your whole context)
1. One Read of your brief (card, glossary, style anchor, scaffolds).
2. Write each chunk's English file `~/patrologia/translate/maximus-ambigua/<id>.en.md` in **one** Write (shape below).
3. No image reading, no other files, no web. The coordinator does the page-image checks.

## The work
Migne's title (p564, cols 1031/1032; Greek RIGHT, Latin left; the title stands in the lower half, after the end of Oehler's Latin preface): «ΜΑΞΙΜΟΥ ΠΕΡΙ ΔΙΑΦΟΡΩΝ ΑΠΟΡΙΩΝ ΤΩΝ ΑΓΙΩΝ ΔΙΟΝΥΣΙΟΥ ΚΑΙ ΓΡΗΓΟΡΙΟΥ ΠΡΟΣ ΘΩΜΑΝ ΤΟΝ ΗΓΙΑΣΜΕΝΟΝ» (Latin «Maximi de variis difficilibus locis sanctorum Dionysii et Gregorii ad Thomam virum sanctum»: «Of Maximus, on various difficulties in the writings of the saints Dionysius and Gregory, to Thomas, a holy man»). Then **the letter to Thomas** («Τῷ ἡγιασμένῳ δούλῳ τοῦ Θεοῦ, Πατρὶ πνευματικῷ καὶ διδασκάλῳ κυρίῳ Θωμᾷ, Μάξιμος ταπεινὸς καὶ ἁμαρτωλός …»), then **five Ambigua ad Thomam** (Constas 1–5: Gregory ×4, Dionysius ×1; to «Ἀμήν» p584, col 1060).
Then (p585, col 1061) **Eriugena's Latin dedicatory preface to King Charles: NOT the work** (Latin only, full width). Below it, **the letter to John, archbishop of Cyzicus** (Greek heading «ΕΚ ΤΟΥ ΑΥΤΟΥ. Πρὸς Ἰωάννην ἀρχιεπίσκοπον Κυζίκου Μάξιμος ἐν Κυρίῳ χαίρειν»; Latin «Ex eodem …»), cols 1061–1065, then **66 Ambigua ad Ioannem** (Constas 6–71), the long **Amb 10** (cols 1105–1205) being a treatise of its own with ~35 sub-headings («Θεωρία …», «Ἀπόδειξις …»).
**Migne prints NO Ambiguum numbers.** Each Ambiguum is an italic line «Ἐκ τοῦ … λόγου, εἰς τό· «lemma»» (Gregory's oration + the words in difficulty; «Ἐκ τοῦ αὐτοῦ λόγου» = the same oration as the heading above), then Maximus's answer. The English numbers them by SEQUENCE (STRUCTURE.tsv; 5 + 66 = 71): the number is a proposal (⬜ GLOSSARY § XII) and is NOT printed in Migne: never imply that it is.
**What is NOT the work.** p563 Oehler's Latin preface; the end of it at the top of col 1031; Eriugena's Latin version (the whole Latin column) and Gale's Latin notes on it; p771 col 1417 below «φιλανθρωπίαν.» (the Latin run-on, note (73), the note «S. Maximi Scholia in B. Dionysium …», then «S. MAXIMI CONFESSORIS HYMNI»): **the work ends at the end of the Greek epilogue «Ταῦτα περὶ ὧν τοῖς θειοτάτοις … φιλανθρωπίαν.» in col 1417**; pp. 772–775 (Hymni, Thalassius abbas, Notitiae) are other texts. Latin heads («AMBIGUORUM LIBER», «S. MAXIMI CONFESSORIS»), signature «PATROL. GR. XCI», column numbers and the margin letters leak into the Greek: kind `stray`.

⚠ **DUPLICATE LEAVES.** The scan repeats 14 leaves (pdf 568–573 = 562–567; 614–615 = 612–613; 702–705 = 698–701; 730–731 = 728–729). They are NOT in any chunk; your scaffold has each column once. The coordinator uses the copy as an alternate plate. Page numbers are therefore NOT a straight function of the column: use `COLMAP-PROPOSED.json` / the page header of your scaffold.
**Damage candidates** (130 dpi machine screen; confirm at the plate; full list in `STRUCTURE.tsv`): ink spots / faint headers pp. 672, 673, 676; smudge pp. 700, 701; speckled ghost at top left p706; heavy inking pp. 742, 743; faint top lines pp. 603, 605, 606; head clipped p598; edge-strip dark pp. 574, 598, 670, 672, 673, 717, 721. Where a letter is under a blot, **never write a reading you cannot support** (`[?]` plus a T note, log `doubt`, `why` «blotted scan»).

## House shape
- **Layout (PROPOSED, ⬜ coordinator):** `AMBIGUUM 7` (own line, caps, arabic numeral by sequence; T note once per chunk that Migne prints no number) → Migne's italic heading rendered as an italic paragraph («From the same oration, on the words: «…»») → Maximus's answer in the plate's paragraphs. Sub-headings («Θεωρία …», «Ἄλλη θεωρία εἰς τὸ αὐτό», «Ἀπόδειξις …») = own-line italic, as printed, no number. Letters: `LETTER TO THOMAS`, `LETTER TO JOHN` (own line caps; the Greek address line under it, italic). Numbered paragraphs inside the long Ambigua (Greek Α΄ Β΄ … ) keep their numeral in bold (`**1.**`).
- **Gregory's / Dionysius's words (the lemmata, and the long quotations inside the answers) are quotations:** «…» with the Father's words in italics where Migne sets them in italics; S note with the locator the Greek-side foot gives («Greg. Naz. Or. 29, cap. 2, p. 537»); never guess a locator (⬜ GLOSSARY § XII).
- Scripture quoted verbatim: italics + S note (LXX numbering for the Psalms: `Ps 79:14 LXX (80:13 Heb.)`); an allusion: «cf.». A Father named (Gregory, Dionysius, Athanasius, Evagrius, Origen): S note where you can locate it, else «cf.».
- **Gale's page markers** «(104 b)», «(105 a)» … (bold, in the Greek text, sometimes inside a heading): apparatus of the editor's source, **not the author**. Do not put them in the English; the build keeps them. Log kind `stray` only if they are garbled (⬜ final treatment: GLOSSARY § XII).

## Migne's square brackets (lesson of the *Capita alia*, 2026-11-21: read this)
A bracket in Migne's Greek can be **a word his editor SUPPLIES** (needed for the construal), **a word he would DELETE** (e.g. «[οὐ]» where the sense needs no
negative), or **a variant/conjecture** set after the printed word. You cannot see the editor's foot notes. So: **render what the sentence needs, and log EVERY
bracket as a row of kind `doubt`** (`why` = «bracket: supplement? / deletion? / variant?» with your reasoning and what the Latin does), with a T note saying what
Migne prints and what the English does: a supplied word in the English goes in [square brackets]; a deleted word is left out; a variant stays in the note. **Never
silently drop a bracketed NEGATIVE**: if you leave one out, the T note says so in its first words. The coordinator settles each against the editor's note.


## Terms (read `GLOSSARY.md` § XII first; the rulings of the *Ad Thalassium* sweep carry over and are NOT re-opened)
- The Christological, Trinitarian and ascetic vocabulary of the Epistulae / Opuscula / *Capita* / *Ad Thalassium* glossaries binds: οὐσία essence, φύσις nature, ὑπόστασις hypostasis, πρόσωπον person, ἐνέργεια activity («operation» only for Christ's natural energy, T note), θέλημα will, ἕνωσις union, θέωσις deification, οἰκονομία economy, ἀπάθεια dispassion, πάθος passion, λογισμός thought, γνῶσις knowledge, θεωρία contemplation, πρακτική practice, κίνησις motion / στάσις rest / γένεσις genesis (the Origenist triad), ἀρχή / τέλος.
- **εἰκών = image; φαντασία = image (T note names which Greek word is which); where the two stand as a PAIR, φαντασία is «mental image»** (Wilson 2026-12-06). **Unsigned brackets** (no siglum) are the editor's own correction: where the printed word does not construe and the Latin agrees with the bracket, the English may follow it, with a T note; signed brackets keep the printed word (Wilson 2026-12-06).
- λόγος: «principle» for the λόγοι of beings, «reason», «word» by sense; Λόγος the Word. τρόπος mode (the pair kept: ⬜ for the Ambigua's weight).
- Where a term is not in the glossary, use the nearest and **do not list it as settled: report it** (⬜ coordinator).

## Migne's inline apparatus (read carefully)
- **Foot blocks «VARIAE LECTIONES»** (Greek variants: «ed. Gal.», «cod. Gud.», «apogr.», «ed. Galland.», «Apographum habet …») key to **superscript numerals** inside the Greek; **do not reproduce the numerals**; leftovers are kind `stray`.
- **Greek-side numbered notes** (1)(2)… give a locator or a short Latin note («Greg. Naz. Or. theol. 3, De Filio, cap. 18, p. 537», «Idem ibid.»): apparatus, read separately; they supply your S notes. Numbering restarts (e.g. col 1173, col 1229). The call «(n)» in the Greek line is `stray`.
- **Latin foot notes keyed by letters** (a)(b)… «(Gale.)» belong to the Latin side: not yours.
- **Band letters** A–D in the gutter: `stray`. Do not write `[b: X]`.
- Migne's square brackets: as the section above (this printing has few; signed ones go in a T note).

## The scaffold
Each page block gives the Greek column's lines tagged `pNNNN.LL`, then the facing Latin column (noisy). **Take the Greek column number from the scaffold's page header every time:** in this range the Greek stands on the LEFT of ODD pdf pages (col = colLeft, odd) and on the RIGHT of EVEN pdf pages (col = colLeft+1, even), so the Greek sequence runs 1032, 1033, 1036, 1037, 1040 …; colLeft is NOT 2p−97 after the duplicate leaves (`COLMAP-PROPOSED.json`). Where a chunk begins mid-word on a new page, join across the hyphen; never report a correct hyphenation.
**Open doubts.** The second witness (myriobiblos, monotonic) is listed per page where the setup has located it: read every listed doubt; the witness is a pointer, never an authority. **Never supply a NEGATIVE from the Latin alone without a T note.** The Latin here is Eriugena's *Versio*, a free Latin of a Greek of its own: a weaker detector than Migne's own Latin elsewhere (it follows the Greek closely but is sometimes a paraphrase).

## Your English file, exactly this shape

    title: Ambigua, N
    ---
    [1033] (the Greek column anchor at the start, and where each new page's Greek begins)

    AMBIGUUM 1

    *(Migne's heading, rendered)*

    (the answer, in the plate's paragraphs)

    ## Notes
    [^1]: T. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|

- **`title:`** = `Ambigua, N`, N = the chunk's number (am-004 → 4). Only am-001 carries the title block and the letter to Thomas; only am-005 the letter to John.
- **A chunk starts and ends at page ends**, so it may begin or end mid-answer. Start with the column anchor and the continuation.
- **Notes:** `[^n]`, the marker in the sentence the note is about, written in the same Write as the note. Kinds: T (textual), S (Scripture / Father located; «cf.» where unsure), P (person / place, one line, first appearance in the chunk). Short. No note for an ordinary OCR fix you logged.
- Every clause rendered; nothing summarized; no sentence made two by preference; a doublet never collapsed to one word. **A single dropped or added negative reverses an argument.**

## The OCR table (the half of the job that replaces a second plate read)
One row per corrupt spot, in text order: `| tag | printed | reading | sure | kind | why |`
- **printed** = the token(s) exactly as in your scaffold; **reading** = what the plate must have; **sure** = `high` / `medium` / `low`.
- **kind**: `ocr` (a wrong letter, accent, breathing, iota subscript or punctuation, where you judge the machine misread a correctly
  printed page) · `space` (words wrongly joined or split) · `heading` (a mangled title or section mark) · `print` (Migne's own misprint,
  or a reading the plate really has though it is wrong: the English follows your correction with a T note) · `stray` (a note call,
  running head, column number, band letter or Latin line leaked into the text) · `doubt` (an open doubt you settled because the English
  depends on it, or something wrong you cannot name — then the English has `[?]` plus a T note).
- ⚠ **`ocr` or `print`?** A non-word, a Latin letter inside a Greek word, a lost space is `ocr`; **a real Greek word that is simply the
  wrong word, where the facing Latin read the same wrong word, is `print` or `doubt`, not `ocr`.**
- **Report accent and breathing errors too.** The Greek is displayed beside the English. Kraken's known residue after the rule pass:
  breathings (ἣ/ἢ, οὗ/οὐ, on capitals), acute/grave/circumflex, a missing iota subscript, κ/χ, ε/ο, ν/υ, ρ/ς at a line end, β/δ
  (Δαβίδ read Λαβίδ), a dropped short word, a whole line lost (report `doubt`: "a line seems lost"). `why` = "accent" / "breathing" /
  "subscript" where that is the class.
- ⛔ **Not a misread:** Maximus's compounds and coinages, Scripture's own words in a quotation, Attic forms, Migne's comma before a quotation,
  Migne's inline brackets, and anything you merely find inelegant. Do not correct the author's grammar, logic or theology.
- **Use the Latin as your best detector.** Where the Greek and the Latin disagree on a word, a name, a number or a negative, look hard at
  the Greek. Where the Latin agrees with a surprising Greek reading, the reading is probably real (and if it is wrong, it is `print`).
- Expect roughly **15–40 rows per 1,000 Greek words** (the *Mystagogia* ran ≈25; the foot blocks and the Gale page markers add noise here). If you find far fewer, read the Greek again, line by
  line, accents included.


## Report (your final message, short)
Per chunk: Greek words, English words, notes, OCR rows (by kind), the columns covered and the Ambigua covered (number by sequence first and last, any break in the sequence), and every bracket you met with your reading of it, the three spots you are least sure of, any term you had to decide (Greek → English, one line each), and every negative (οὐ/μή) whose construal you had to think about.

---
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

