# TRANSLATOR CARD — one chunk of Maximus the Confessor, *Quaestiones ad Thalassium* (65 Questions on difficulties of Scripture, with Migne's scholia; PG 90.244–785)

Adapted 2026-12-06 by the Sonnet setup agent (part 1, structure) from `translate/maximus-capita-theologica/CARD.md` (same author, same method, same printer's habits). **The coordinator's rulings (2026-12-06) are in `GLOSSARY.md` § XI «RULED»: they bind you.** Facts below come from the scan `raw/pg-pdf/090.pdf` only (see `STRUCTURE.tsv`).
**The Greek you are given is a machine reading** of Migne's plate (Kraken, polytonic OCR), passed through the rule script. Nobody has checked it against the page. Two jobs, equally weighted: **translate**, and **report every place the Greek you were given is not what the plate must say** (the OCR table below).

## Work lean (each tool call re-sends your whole context)
1. One Read of your brief (card, glossary, style anchor, scaffolds).
2. Write each chunk's English file `~/patrologia/translate/maximus-ad-thalassium/<id>.en.md` in **one** Write (shape below).
3. No image reading, no other files, no web. The coordinator does the page-image checks.

## The work
Migne's title (p125, cols 243/244; Greek right, Latin left): «ΜΑΞΙΜΟΥ ΤΑΠΕΙΝΟΥ ΜΟΝΑΧΟΥ ΠΡΟΣ ΘΑΛΑΣΣΙΟΝ ΤΟΝ ΟΣΙΩΤΑΤΟΝ ΠΡΕΣΒΥΤΕΡΟΝ ΚΑΙ ΗΓΟΥΜΕΝΟΝ ΠΕΡΙ ΔΙΑΦΟΡΩΝ ΑΠΟΡΩΝ ΤΗΣ ΘΕΙΑΣ ΓΡΑΦΗΣ» (Latin «Maximi humilis monachi ad sanctissimum presbyterum ac praepositum Thalassium de variis Scripturae sacrae quaestionibus ac dubiis»: «Of Maximus, humble monk, to the most holy presbyter and abbot Thalassius, on various difficulties of Holy Scripture»). Before it, the end of Migne's Latin *Monitum* (not the work).
Then **Maximus's address and prologue** («Τῷ ὁσιωτάτῳ δούλῳ τοῦ Θεοῦ, κυρίῳ Θαλασσίῳ πρεσβυτέρῳ … Μάξιμος ταπεινὸς μονάχων χαίρειν»; Latin «Sanctissimo Dei servo, domino Thalassio presbytero ac praeposito, Maximus humilis monachus, salutem») to about p136. **There is no separate letter from Thalassius in this scan; the prologue is Maximus's.**
Then **65 Questions**, each printed: heading «ΕΡΩΤΗΣΙΣ Αʹ» … «ΕΡΩΤΗΣΙΣ ΞΕʹ» (Greek numerals), then the Scripture lemma (italic, the difficulty put by Thalassius), then «Ἀπόκρισις» (Maximus's answer). **Thalassius is addressed «thou/thee»** throughout the answers; Maximus is his «humble» respondent.
**Scholia.** After the Answer of many (not all) Questions Migne prints **«ΣΧΟΛΙΑ»** (or «ΣΧΟΛΙΟΝ» for one), Greek, numbered αʹ βʹ γʹ …, with a parallel Latin version (*SCHOLIA 1, 2 …*). They are in the Greek column, directly after the Answer they belong to, never collected at the end (Q22: αʹ–θʹ; Q55: to about νβʹ; Q54 to λβʹ; the last set, Q65's, ends on p396 at «οʹ»). They are **part of the work as Migne prints it: translate every one**, under the heading `SCHOLIA` (`SCHOLION` where the plate prints the singular; GLOSSARY § XI), each its own paragraph beginning with its number in bold, with a T note at the first set: Migne's head for them is «ΠΡΟΛΟΓΟΣ Τῶν παρακειμένων τοῖς μετωπίοις σχολίων» (p134, G262: «prologue of the scholia set beside the headings») and the Latin «PROLOGUS AD SCHOLIA, Quae in sequentibus habentur». **No author's name is on the plate: the T note at the first heading is the one in GLOSSARY § XI, word for word; never «Maximus's scholia», never «anonymous».**
**Also in the range:** the prologue's own scholia (pp. 136–137), and Migne's excerpt «Ἐκ τῶν Φωτίου» (p137, Photius on the work; Latin «ex ipso Photio teste»): translate as printed under its heading.
**A single dropped or added negative reverses an argument.** Keep every antithesis (μὲν … δέ; not … but). A Question may run over many pages: a chunk then begins or ends mid-answer. Q54 and Q55 and Q63–65 are very long.

**What is NOT the work.** p125's Latin *Monitum* (left column, before the title). p396 below the scholia's last item («οʹ», about 42% down the Greek column): the rule, then «ΤΟΥ ΑΥΤΟΥ ΕΡΩΤΗΣΕΙΣ ΚΑΙ ΑΠΟΚΡΙΣΕΙΣ» / *Quaestiones et dubia* (Q «ΕΡΩΤΗΣΙΣ Αʹ» there) is a different work and is not in your scaffold. Latin heads («QUAESTIONES AD THALASSIUM», «CONFESSORIS», signature «PATROL. GR. XC», margins numerals) leak into the Greek: kind `stray`.

⚠ **SPLICED LEAVES (setup part 2, 2026-12-06).** Our scan (`raw/pg-pdf/090.pdf`) lacked ten leaves and repeated others: pdf pp. 147–148 were duplicates of 137–138 (cols 287–290 absent: the heading «ΕΡΩΤΗΣΙΣ Ιʹ» and Q10's answer) and pp. 299–316 were a scrambled cluster (Q58 «ΝΗʹ», Q60 «Ξʹ», Q61's heading). **These are now repaired**: the page numbers p = (col+7)/2 are true for every page 125–396, and the leaves come from a second physical copy (Thomas Merton's own PG 90, `raw/pg-alt/090--merton-bellarmine-1.pdf`) or from elsewhere in our scan; the table is `SPLICE.tsv`. The Kraken text of every spliced page is in your scaffold like any other; the page header says «SPLICED leaf: image = …» where the plate to be read is not our pdf page of the same number. **Pencil marks on the Merton leaves (underlines, ticks, marginal words, a bold «204» on p309) are Merton's, never Migne's: ignore them; if one has leaked into the Greek, kind `stray`.** The Merton leaves are a bitonal scan with shaded gutters: a faint letter there is a scan effect, not a different reading. (The image check, done by the coordinator, reads the Merton pdf page for those leaves.)

- Headings blurred: Q23 prints «ΚΒʹ» (by sequence ΚΓʹ) and Q48 looks like «ΜΚʹ» (by sequence ΜΗʹ). Number by the sequence and log kind `heading`; no T note claiming a misprint (the image check decides that).
- Damage candidates (80 dpi screen, not yet confirmed at the plate; full list in RUN.md): dark smears/streaks on pp. 229, 274–283, 298, 342–346; skew on p266; smears at the right edge of pp. 330, 331. Where a letter is under a blot, **never write a reading you cannot support** (`[?]` plus a T note, log `doubt`, `why` «blotted scan»).
- The second witness (myriobiblos `prosthalassion1–4`) was located against our Kraken throughout, **scholia included** (blocks of 500 words, mostly 94–99 % letter agreement, nine blocks lower: RUN.md); the gaps at cols 481–488, 516–524, 565–572 reported earlier were NOT found in the copy we hold. Where a page has no witness rows that proves nothing: read it. **Never supply a NEGATIVE from the Latin alone without a T note.**
- **Third witness for the image check (coordinator only): Google Books PG 90, `raw/pg-alt/wilson-dl/090--content.pdf`, page = (col+11)/2.** It is complete where our p151 (col 296) is clipped at the right edge.
- The witness interleaves its own page-head words and writes numerals as «ιστ΄»: ignore both.

## House shape
- **Layout (RULED, GLOSSARY § XI):** `QUESTION 1` (own line, caps, arabic) → Thalassius's question as its own paragraph(s) → `ANSWER` (own line, caps) → the body in the plate's paragraphs; scholia: `SCHOLIA` (own line) then `**1.**` `**2.**` … one paragraph each. Scholiast's prologue: `PROLOGUE TO THE SCHOLIA SET BESIDE THE HEADINGS`; «Ἐκ τῶν Φωτίου»: `FROM PHOTIUS`. Colophons (p256, p282): own line, italic, T note as § XI. p364 «Τὸ λεῖπον …»: translate what your Greek has, own line, italic, T note «reading and placement to be checked at the plate», log kind `doubt`.
- Scripture quoted verbatim: italics + S note (LXX numbering for the Psalms: `Ps 79:14 LXX (80:13 Heb.)`); an allusion: S note «cf. …». A Father named (Gregory, Dionysius, Evagrius, Origen): S note where you can locate it, else «cf.»; never guess a locator.
- Every Question number is the plate's Greek numeral (αʹ=1 … ξεʹ=65); a break in the sequence, or a misread numeral, is kind `heading`.

## Migne's square brackets (lesson of the *Capita alia*, 2026-11-21: read this)
A bracket in Migne's Greek can be **a word his editor SUPPLIES** (needed for the construal), **a word he would DELETE** (e.g. «[οὐ]» where the sense needs no
negative), or **a variant/conjecture** set after the printed word. You cannot see the editor's foot notes. So: **render what the sentence needs, and log EVERY
bracket as a row of kind `doubt`** (`why` = «bracket: supplement? / deletion? / variant?» with your reasoning and what the Latin does), with a T note saying what
Migne prints and what the English does: a supplied word in the English goes in [square brackets]; a deleted word is left out; a variant stays in the note. **Never
silently drop a bracketed NEGATIVE**: if you leave one out, the T note says so in its first words. The coordinator settles each against the editor's note.

## Terms (read `GLOSSARY.md`; the rulings at its head bind)
- The Christological, Trinitarian and ascetic vocabulary of the Epistulae / Opuscula / *Capita* glossaries binds (οὐσία essence, φύσις nature, ὑπόστασις hypostasis, πρόσωπον person, ἐνέργεια activity, θέλημα will, ἕνωσις union, θέωσις deification, οἰκονομία economy, ἀπάθεια dispassion, πάθος passion, λογισμός thought, γνῶσις knowledge, θεωρία contemplation, πρακτική practice).
- **Exegetical vocabulary (new weight here):** ἱστορία history (the literal narrative) · γράμμα letter / πνεῦμα spirit · τύπος type · σκιά shadow · ἀλήθεια truth · ἀλληγορία allegory · ἀναγωγή ascent · ἀνάγω «to lead up» · θεωρία contemplation · νοῦς mind · νοητά intelligibles / αἰσθητά sensibles · ὁ φυσικὸς / γραπτὸς νόμος the natural / the written law. One word per term; where a term is not in the glossary, use the nearest and **do not list it as settled: report it** (⬜ coordinator).
- λόγος: «principle» for the λόγοι of beings, «reason», «word» by sense; Λόγος the Word. τρόπος mode (the pair kept).

## Migne's inline apparatus (read carefully)
The Greek carries the editor's own bracketed readings inside the text: `[Fr. …]`, `[Reg. …]`, `[Reg. et Fr. non habent …]`, `[marg. …]`, `[al. …]`, `[Seg. 1, …]`, `[fort. add. …]`, `[Phot. al. …]`. **These are the edition's apparatus, not OCR damage and not the author.** Translate the main reading; put the bracket in a **T note** («Migne prints [Fr. X] after Y»). Do not name the editor (say «Migne prints», «the edition marked Fr.»). Log a bracket in the OCR table only if Kraken garbled it.
**Greek-column calls** `(1)`, `(2)` … run inside the Greek of the answers (e.g. 1–15 in the prologue, to (48) in Q54, to (70) in Q64) and key **Migne's Latin foot notes** (textual notes: «Al. γνώσεως», «Ex Regio cod. emendato ex duplici Seguierano», Latin glosses on Hebrew words); the scholia are keyed by their own αʹ βʹ …, not by these calls. **Do not reproduce the calls**; leftovers are kind `stray`. Latin foot notes with Scripture refs («Gen. iii, 14», «Psal. xlvii, 13», marked with a raised ** ) are apparatus, read separately; leaked into your Greek, kind `stray`, `why` «foot note».
**Band letters** (Migne's A/B/C/D in the gutter) are not yours: `stray`; the build places them. Do not write `[b: X]`.
**Running heads**, column numbers and Latin lines leaked into the Greek: `stray`.

## The scaffold
Each page block gives the Greek column's lines tagged `pNNNN.LL`, then the facing Latin column (noisy). **Take the Greek column number from the scaffold's page header every time:** in this range the Greek stands on the LEFT of even pdf pages (col = 2p−7, odd) and on the RIGHT of odd pdf pages (col = 2p−6, even), so the Greek sequence runs 245, 248, 249, 252, 253 … Where a chunk begins mid-word on a new page, join across the hyphen (`πο-` / `θεῖ`); never report a correct hyphenation.
**Open doubts.** On every page the scaffold lists words where a second witness (myriobiblos, monotonic, 1–2 defects per 100 words) reads other letters than Kraken. **Read every one.** The witness is a pointer, never an authority. Where the choice changes the English, decide from the sense and the Latin, use your choice, log a `doubt` row; where it changes nothing, ignore it.

## Your English file, exactly this shape

    title: Questions to Thalassius, N
    ---
    [245] (the Greek column anchor at the start, and where each new page's Greek begins)

    QUESTION 1

    (Thalassius's question)

    ANSWER

    (the answer, in the plate's paragraphs)

    SCHOLIA

    **1.** …

    ## Notes
    [^1]: T. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|

- **`title:`** = `Questions to Thalassius, N`, N = the chunk's number (tq-004 → 4). Only tq-001 carries the title block.
- **A chunk starts and ends at page ends**, so it may begin or end mid-answer. Start with the column anchor and the continuation.
- **Notes:** `[^n]`, the marker in the sentence the note is about, written in the same Write as the note. Kinds: T (textual), S (Scripture / Father located; «cf.» where unsure), P (person / place, one line, first appearance in the chunk). Short. No note for an ordinary OCR fix you logged.
- Every clause rendered; nothing summarized; no sentence made two by preference; a doublet never collapsed to one word.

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
- Expect roughly **15–40 rows per 1,000 Greek words** (the *Mystagogia* ran ≈25; the scholia are set smaller and denser). If you find far fewer, read the Greek again, line by
  line, accents included.

## Report (your final message, short)
Per chunk: Greek words, English words, notes, OCR rows (by kind), the columns covered and the chapters covered (Question number first and last, any break in the sequence), and every bracket you met with your reading of it, the three spots you are
least sure of, any term you had to decide (Greek → English, one line each), and every negative (οὐ/μή) whose construal you had to think about.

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

