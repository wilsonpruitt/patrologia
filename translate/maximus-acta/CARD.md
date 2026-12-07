# TRANSLATOR CARD: one chunk of Maximus the Confessor, *Acta* (the Relatio motionis, the Disputation at Bizya, the letter to Anastasius, the Hippolytus fragments, hymnography; PG 90.109-222)

Adapted 2026-12-07 from `translate/maximus-capita-theologica/CARD.md` (same volume, same method, same printer's habits). Setup agent: Sonnet.
**The Greek you are given is a machine reading** of Migne's plate (Kraken), passed once through `scripts/kt-rules.py`. Nobody has checked it against the page, and **there is NO second witness for this work** (myriobiblos has no Acta): the facing Latin (Anastasius Bibliothecarius's translation) is your only control. Two equal jobs: **translate**, and **report every place the Greek is not what the plate must say.**

## Work lean
1. One Read of your brief (card, glossary, scaffolds). 2. Write each chunk's English `~/patrologia/translate/maximus-acta/<id>.en.md` in one Write. 3. No image reading, no other files, no web.

## The work, and what in your chunks is Greek

Migne prints Combefis's edition (1675) of the dossier of Maximus's trial and exile, mostly in Anastasius Bibliothecarius's Latin facing the Greek. Greek is preserved for:
- **Relatio motionis** (the record of Maximus's first examination at Constantinople, 655: «ἐξήγησις τῆς κινήσεως», pdf p-0058 line 24 to p-0070 line 1): a narrative with dialogue; **section numbers in Greek numerals** at paragraph heads (Αʹ. …).
- **Epistola ad Anastasium monachum** (Maximus's letter, from p-0069 to p-0070 line 1; title «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΑΒΒΑ ΜΑΞΙΜΟΥ … ΠΡΟΣ ΑΝΑΣΤΑΣΙΟΝ ΜΟΝΑΖΟΝΤΑ»).
- **Disputatio Bizyae** (Maximus with Theodosius of Caesarea and others, 656; p-0071 to p-0089 line 25): a dialogue, speakers marked ΜΑΞ. / ΘΕΟΔ. / and others (below).
- **Hippolytus fragments** (p-0093 to p-0097 line 22): Greek fragments of Hippolytus, *Against Beron and Helicon*, as testimonia within the Ep. ad Theodosium; the fragments are the Greek of this chunk, Maximus's letter itself survives only in Latin there.
- **Adversus Constantinopolitanos** (p-0104 onward) and the **Officium** (hymnography for Maximus's feast), the **canon of John**, **Exapostilaria**, **Synaxarion** (p-0104 to p-0114 line 27).
Everything else in Migne's range (pp. 90-92, 98-103 entirely, and Latin runs inside pp. 70, 71, 89, 93, 97, 100, 104) is **Latin only**: not in your scaffolds, not yours. If a chunk starts or ends where Latin-only text intervenes, the chunk's English simply starts or stops there; the coordinator joins.

**Speakers (Relatio, Disputatio).** Each turn its own paragraph opening with the speaker in capitals and a period: `MAXIMUS. …`, `THEODOSIUS. …`; labels in the Relatio's reported speech follow the Greek (the sacellarius, Troilus, Epiphanius speak inside the narrative: keep them inside the narrative paragraphs, with «they said» as the Greek has it; where Migne prints a bare speaker name before a turn, use the capitalised label). Kraken reads labels badly (ΜΑΞ. as ΜΑΣ., ΘΕΟΔ. as ΘΕΟΛ., ΜΑΞ. lost): take the speaker from the sense and the facing Latin; log a damaged label once, kind `heading`. Never merge or split turns.
**Second person.** In the Disputatio each speaker addresses the other alone: *thou/thee/thy* both ways; honorific abstracts (ἡ σὴ ἐνδοξότης «thy glory») as printed with a T note first time; plural addressees *you*.
**Titles keep their form** (patrician, consul, sacellarius, abba, excubitor, mandator; P note on first appearance only where the reader would be lost).
**Section numbers**: Greek numerals at paragraph heads (Αʹ., ΚGϛςʹ garbled) are Combefis's; render as `**1.**` etc. by sequence; log a mangled numeral as `heading`; report any break in sequence.
**Hymnography** (p-0104 on): troparia, canons, exapostilaria are verse: keep line-breaks, render as plain verse lines (no rhyme), headings in italics (*Troparion*, *Exapostilarion*); acrostic and ode numbers kept; Scripture only «cf.».
**Hippolytus fragments**: quotation inside « », S note naming the fragment; speaker is Hippolytus (Migne prints his fragments as testimonia inside the letter).

## Register
Narrative: plain historical prose, no archaism; dialogue: short turns stay short, questions stay questions, objections keep their edge. Dogmatic claims in the dialogue: the Opuscula/Disputatio glossary words (essence, nature, hypostasis, person, activity, will, volition, property). Hymnography: reverent, concrete, literal; the doxology kept.

## Scan defects (coordinator survey; the image check finds more)
- **p-0083: damage at the right foot of the Greek column** (the last lines of the page may be clipped or blotted): where letters are under the damage, the Latin decides and `doubt` + `[?]` + T note.
- **Left-margin stripe, pp. 0082-0087** (dark vertical stripe at the left edge): first letters of lines may be lost.
- **p-0058 italic sub-title** (below «ἘΞΗΓΗΣΙΣ ΤΗΣ ΚΙΝΗΣΕΩΣ») lost by Kraken; p-0058 lines 24-25 are the printed title, garbled.
- **p-0070 lines 1-2:** two lines lost in the Kraken segmentation (kt-lost); read what the page and Latin give; report `doubt` "a line seems lost".
- **p-0085:** one garbled line («ΚGϛςʹ» numeral; «τυνονος» for τὰ συντεθέντα or similar): report.
- **p-0093:** the heading of the Hippolytus fragments is partly lost.
- **p-0110:** the heading «Ἐξαποστειλάριον» line is garbled with a stray «Ις ιυνια».
- Lost lines found by kt-lost are listed in the brief's READ FIRST block.

## Migne's square brackets (lesson of the *Capita alia*, 2026-11-21: read this)
A bracket in Migne's Greek can be **a word his editor SUPPLIES** (needed for the construal), **a word he would DELETE** (e.g. «[οὐ]» where the sense needs no
negative), or **a variant/conjecture** set after the printed word. You cannot see the editor's foot notes. So: **render what the sentence needs, and log EVERY
bracket as a row of kind `doubt`** (`why` = «bracket: supplement? / deletion? / variant?» with your reasoning and what the Latin does), with a T note saying what
Migne prints and what the English does: a supplied word in the English goes in [square brackets]; a deleted word is left out; a variant stays in the note. **Never
silently drop a bracketed NEGATIVE**: if you leave one out, the T note says so in its first words. The coordinator settles each against the editor's note.

## Terms (read `GLOSSARY.md`; the rulings at its head bind)
- **Ascetic vocabulary:** ἀπάθεια dispassion / ἀπαθής dispassionate (impassible of God) · πάθος passion · ἡδονή pleasure / ὀδύνη pain · λογισμός thought (the tempting thought; «reasoning» only for the faculty) ·
  νῆψις watchfulness · κατάνυξις compunction · πένθος mourning · ἐγκράτεια self-control · ὑπομονή patience · ταπεινοφροσύνη humility · ἀγάπη love · σκοπός aim · ἐνανθρώπησις becoming man ·
  ἀδιάλειπτος προσευχή unceasing prayer · ἀκηδία listlessness · κενοδοξία vainglory · ὑπερηφανία pride · φιλαυτία self-love · δαίμονες demons · ὁ διάβολος the devil · ὁ γέρων the old man · ὁ ἀδελφός the brother ·
  θυμός anger / ἐπιθυμία desire (τὸ θυμικόν the incensive power, τὸ ἐπιθυμητικόν the desiring power) · γνώμη inclination · προαίρεσις choice · κένωσις self-emptying.
- **The Capita theologica in particular (new here; the *Capita de caritate* sweep's rulings bind, see the end of `GLOSSARY.md`):** θεολογία theology; οἰκονομία economy (the divine plan; of the Incarnation: «the incarnate economy»); μονάς monad / τριάς triad (unit, trinity by sense, one form kept); οὐσία essence; φύσις nature; λόγος principle (of beings) / Λόγος the Word; τρόπος mode; δύναμις power; ἐνέργεια activity; θέωσις deification; ἀποκατάστασις restoration; πρόνοια providence; κρίσις judgement; θεοποιός deifying; ὑπερούσιος supra-essential; ἄναρχος without beginning; ἀκατάληπτος incomprehensible; ἔννοια notion.
- **The Chapters on Love, carried over (ascetic and gnostic vocabulary):** ἀγάπη love; ἀγαπητικὴ διάθεσις loving disposition; γνῶσις knowledge; θεωρία contemplation; θεολογία theology; προσευχή prayer, καθαρὰ προσευχή pure prayer;
  νοῦς mind; λογισμός thought; νόημα concept; πρᾶγμα thing (νοήματα / πράγματα: concepts / things, kept apart); τὸ λογιστικόν the rational part, τὸ θυμικόν the incensive part, τὸ ἐπιθυμητικόν the desiring part;
  ἀπάθεια dispassion; πάθος passion; ἐμπαθής passionate; φιλαυτία self-love; μνησικακία rancour; κενοδοξία vainglory; ἀκηδία listlessness; σωφροσύνη temperance; ἐγκράτεια self-control; ὑπομονή patience; πραότης meekness.
- **The Christological and Trinitarian vocabulary of the Epistulae glossary binds**: οὐσία essence, φύσις nature, ὑπόστασις hypostasis, πρόσωπον person, ἐνέργεια
  activity (operation only where Christological, T note), θέλημα will / θέλησις volition, ἕνωσις union, θέωσις deification, οἰκονομία economy (the divine plan; «dispensation» never).
- **λόγος**: «principle» for the λόγοι of beings (οἱ λόγοι τῶν ὄντων «the principles of beings»), «reason», «word» by sense; **Λόγος** the Word. **τρόπος** mode (λόγος/τρόπος = principle/mode: the pair kept).
- **πρόνοια** providence; **κρίσις** judgement; **αἰών** age; **αἰώνιος** everlasting; **ἀΐδιος** eternal; **χρόνος** time; **κίνησις/στάσις** motion/rest; **γένεσις** coming-to-be;
  **φθορά** corruption; **ἀφθαρσία** incorruption; **σάρκωσις/ἐνανθρώπησις** incarnation/becoming man.
- **πρακτική, θεωρία, γνῶσις, μυσταγωγία** practice, contemplation, knowledge, mystagogy; **ἀναγωγή** ascent / anagogy; **τύπος** type; **σκιά** shadow; **ἀλήθεια** truth.

## Migne's inline apparatus (new in this work; read carefully)
The Greek may carry the editor's own bracketed readings inside the text (`[…]`, `[Reg. …]`, `[Er. …]`, `[r. …]`, `[unus Reg. …]`, and the Latin word *deest* inside a bracket, e.g. II.1 «[*deest* τὸ, μονὰς …]»). **These are the edition's apparatus, not OCR damage and not the author.** Keep them
out of the English running text: translate the main reading, and put the bracket in a **T note** ("Migne prints [Fr. X] after Y: …"). In the OCR table report them only if Kraken has garbled the bracket itself. Do NOT name the editor (the facing Latin's author and
the sigla are not yet identified; say "Migne prints", "the edition marked Fr.", "the facing Latin").

**Note calls** are printed inside the Greek as `(a)`, `(b)` … and `(1)`, `(2)` …, sometimes read as superscript digits: **do not
reproduce them**; the foot-of-page apparatus is read separately. A leftover is kind `stray`. **Running heads** (`S. MAXIMI CONFESSORIS`,
`CAPITUM THEOL. ET ŒCON.`, often garbled into Greek letters), column numbers and Latin lines leaked into the
Greek are kind `stray`. **Band letters** (Migne's A/B/C/D in the gutter, e.g. a lone `Β` at a line start) are not yours: kind `stray`,
the build places them. Do not write `[b: X]`.

## The scaffold
Each page block gives the Greek column's lines, tagged `pNNNN.LL` (page file + line in the Kraken text), then the facing **Latin
column** of the same page (archive.org OCR of the facing Latin, noisy). The Latin's whole page is shown, so it can start earlier or run
later than your Greek lines. **Take the Greek column number from the scaffold's page header every time** (in this stretch of the volume the Greek
stands RIGHT on odd pdf pages, LEFT on even: trust the header, not a rule). A word broken across a line end is hyphenated
(`πο-` / `θεῖ`); join it in your head, and never report a correct hyphenation.

**Open doubts.** On every page the scaffold lists the words where a second digital witness (the myriobiblos text, monotonic,
itself 1–2 defects per 100 words) reads other letters than the Kraken ("myriobiblos reads X"). **Read every one.** The witness is a
pointer, never an authority: it eye-skips and modernizes. Where the choice changes the English, decide from the sense and the Latin,
use your choice, and log it as a row of kind `doubt` (printed = the kept form, reading = the form you used, why = "plate doubt: …");
where it changes nothing in the English (a breathing, an accent, κ/χ where both construe), ignore it — do not log. (But a plain
Kraken misread that the witness happens to expose IS an `ocr` row: the table is the list of what the plate must say.)

## Your English file, exactly this shape

    title: Acta, 1
    ---
    [1084] *Of our father among the saints, Maximus the Confessor.*

    TWO HUNDRED CHAPTERS

    *On theology and the incarnate economy of the Son of God.*

    FIRST CENTURY

    **1.** One God, without beginning, incomprehensible, having wholly the power of being …[^1]

    ## Notes
    [^1]: T. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|

- **`title:`** = `Acta, N`, N = the chunk's number (ac-002 → `Chapters on Theology and the Economy, 2`). Only ac-001 carries the title block.
- **A chunk starts and ends at page ends, so it may begin or end mid-chapter.** Start with the column anchor and the continuation (no heading); end mid-sentence if the Greek does. The next brief picks it up.
- **Column anchors:** the Greek column number from the scaffold's page header, in square brackets, at the start of the chunk and where each new page's Greek begins.
- **Notes:** numbered `[^n]`, the marker placed in the sentence the note is about, in the same Write. Kinds: T (textual), S (Scripture or a Father located; "cf." where unsure), P (person/place/event, one line, only where a reader
  would be lost; first appearance in the chunk). Start each note with its kind letter. Keep them short. No note for an ordinary OCR fix you logged in the table.
- Every clause rendered; nothing summarized; no sentence of the Greek made two by preference; a doublet never collapsed to one word.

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
- Expect roughly **15–40 rows per 1,000 Greek words** (the *Mystagogia* ran ≈25). If you find far fewer, read the Greek again, line by
  line, accents included.

## Report (your final message, short)
Per chunk: Greek words, English words, notes, OCR rows (by kind), the columns covered and the chapters covered (century.chapter first and last, any break in the sequence), and every bracket you met with your reading of it, the three spots you are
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
