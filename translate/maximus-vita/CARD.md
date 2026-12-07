# TRANSLATOR CARD: one chunk of Maximus the Confessor, *Vita ac certamen* (the Greek Life, BHG 1234: «Εἰς τὸν βίον καὶ τὴν ἄθλησιν τοῦ ὁσίου πατρὸς ἡμῶν καὶ ὁμολογητοῦ Μαξίμου»; PG 90.67-110)

Adapted 2026-12-07 from `translate/maximus-acta/CARD.md` (same volume, same scan, same method, same printer's habits). Setup agent: Sonnet.
**The Greek you are given is a machine reading** of Migne's plate (Kraken), passed once through `scripts/kt-rules.py`. Nobody has checked it against the page. **Unlike the *Acta*, this work HAS a second witness:** the myriobiblos text of the Life (monotonic, accent-poor, itself 1-2 defects per 100 words), whose differences from the Kraken reading are listed in each page's «Open doubts». The facing Latin (the Latin version Migne prints beside the Greek) is your third control. Two equal jobs: **translate**, and **report every place the Greek is not what the plate must say.**

## Work lean
1. One Read of your brief (card, glossary, scaffolds, and for brief bc-01 the file `WITNESS-DAMAGED.md`). 2. Write each chunk's English `~/patrologia/translate/maximus-vita/<id>.en.md` in one Write. 3. No image reading, no other files, no web. Style: `~/patrologia/translation-style.md`, sections «Register (PG / Greek)» (from line 65), «Late-antique panegyric and ekphrasis», «Seventh-century dogmatic letter and festal homily (Sophronius)» and «Seventh-century ascetic and dogmatic letter (Maximus)»; read those, and grep the «Patterns» part (line 1033 on) only for a construction you doubt.

## The work, and what in your chunks is Greek

The Life of Maximus is a Greek **hagiographical narrative**, anonymous as Migne prints it (Combefis's edition; the author is not named on the page: say «the Life», never an author), in **42 numbered sections, Αʹ to ΜΒʹ** (pdf p-0037 line 4 to p-0058 line 23). Its plan (approximate, from the Latin column's summaries; `STRUCTURE.tsv` has them): a proem (Αʹ: why the Life, how it will proceed) · birth, education, court career as first secretary of the emperor Heraclius, monastic vows at Chrysopolis (Βʹ-Εʹ) · the rise of Monotheletism, Maximus's work in Africa, his debates (Ηʹ-ΙΖʹ) · his arrest and the trials at Constantinople, the charges, the examinations (ΙΗʹ-ΚΘʹ) · Bizya, Perberis, the tortures, the cutting of tongue and hand, the exile to Lazica and his death (Λʹ-Μʹ) · a closing address to a bishop (ΜΑʹ-ΜΒʹ: «ὦ πατέρων ἄριστε καὶ φιλοτεκνότατε», the bishop «ἐν Μύροις»).
- **It is narrative, not dialogue.** The speeches of Maximus, the sacellarius, the patriarchs and the others stand **inside the narrative paragraphs**, as Migne prints them (with « », or with a dash/introductory verb); keep each speech inside its paragraph, in « » as the Greek has it, with «he said / they said» as the Greek has it. **There are no speaker labels in this Greek** (unlike the *Acta*): do not add any. Never merge or split a paragraph.
- **Section numbers**: Greek numerals at paragraph heads (Αʹ. Βʹ. … ΜΒʹ.) are the edition's section numbers; render as `**1.**` … `**42.**` by sequence. **Kraken garbles about half of them** (`ʹ.`, `iʹ.`, `irʹ.`, `Fʹ.`, `ΒAʹ.`, `ΑΓʹ.`, `ΒΛΔʹ.`, `ΑΖʹ.`, `Ηʹ.`; Δʹ and the Ιε-numeral are lost altogether): take the number from the SEQUENCE and from the chapter list in your brief's READ FIRST block, log each mangled numeral once as kind `heading`, and report any break in the sequence.
- **The Latin column** (Migne prints a Latin version beside the Greek) carries, besides the Latin text: **its own roman chapter numbers with an italic summary** («IV. *Maximus secretariorum Heraclii primus.* —»), and **bracketed roman paragraph numbers** ([i], [ii] … [xxix]). These are the Latin column's apparatus, **not in the English**; if one leaks into the Greek lines it is kind `stray`.
- **Foot notes** at the foot of the page (Latin letters (a) (b) (c) and Scripture locators ¹ ²) belong to the Latin column; they are read separately in the apparatus step and are NOT in your scaffolds. The Kraken Greek carries no note calls; if one appears, it is `stray`.
- **Title block** (vi-001 only): Greek «ΕΙΣ ΤΟΝ ΒΙΟΝ ΚΑΙ ΤΗΝ ΑΘΛΗΣΙΝ / ΤΟΥ ΟΣΙΟΥ ΠΑΤΡΟΣ ΗΜΩΝ / ΚΑΙ ΟΜΟΛΟΓΗΤΟΥ ΜΑΞΙΜΟΥ.» (Kraken lost the third line; line 3 of the scaffold, «SΑΝcΤΙ ΡΑΤriς ΝΟSΤri», is the Latin title leaking in: `stray`). English: *On the life and contest of our holy father and confessor Maximus.* (ἄθλησις = contest: T note, the Latin title says *certamen*.)
**Titles keep their form** (patrician, consul, sacellarius, exarch, apocrisiarius, patriarch, pope, protosecretary: see GLOSSARY § XIV; P note on first appearance only where the reader would be lost).
**Second person.** The proem and the close address *you* (plural, the hearers) and, in ΜΑʹ-ΜΒʹ, **Maximus himself** (*thou/thee/thy*; corrected 2026-12-07 from T2's reading: the hierarch who commissioned the Life, named after «the chief shepherd in Myra», is spoken of in the third person); in the speeches, each speaker addresses the other alone: *thou/thee/thy* (as the *Disputatio*), plural addressees *you*.
**Scripture** quoted verbatim = italics, S note «cf.» where unsure.

## Register
Hagiographical narrative of the seventh/eighth-century learned kind: plain, dignified historical prose, no archaism; the proem's and the close's rhetorical periods may run long (keep the Greek's sentence shape where English will bear it, split only where it will not, and say so in a T note); the author's epithets for the persecutors (ὁ δυσώνυμος, ὁ θηριώδης …) kept as epithets; speeches keep their edge (short replies short, questions questions). Dogmatic claims in the speeches: the glossary words (essence, nature, hypostasis, person, activity, will, volition, property). Doxology kept.

## Scan defects (setup survey; the image check finds more)
- **p-0037: the Greek column is CLIPPED at the RIGHT EDGE of our scan: every line of the page loses its last letters** (`πο` / `μένων` for πολιτευσαμένων, `οἷ` / `τρέπων`, `περιφ`, `ἀπαρ`). The witness has the whole word: use `WITNESS-DAMAGED.md` (the myriobiblos text of Greek col. 68) and log each clipped word once as kind `ocr`, why «clipped: witness»; the Latin does not help here (the Greek is the point). The page holds the title block (line 1-3) and sections Αʹ.
- **p-0039: the whole page is smeared and blotted; the Greek column (col. 72) is largely illegible** in our scan (lines 1-19 and 31-38 especially: Kraken gives non-words) **and three lines are lost altogether**; the full-width Latin band in the middle of the page (Latin only, below the end of the Greek lines) was read by Kraken as garbled Greek (ignore those lines: `stray`). **Translate this page from `WITNESS-DAMAGED.md` (the witness text of col. 72) + the facing Latin**, and report each Kraken line you could not use as ONE row, kind `doubt` («page unreadable in scan: witness used»). Sections Γʹ (end), Δʹ and Εʹ stand here; the numerals of Δʹ (lost) and Εʹ (`Ε.`) are damaged.
- **Black bar down the left margin, pp. 0040, 0042, 0050**: the first letters of lines may be lost (p-0042.01 shows a stray `Α`).
- **p-0042** has 16 witness rows (hyphen-broken and half-read words): read all of them.
- **p-0038** line 1 begins with the band letter (`ὡςΑ`: the `Α` is Migne's gutter letter: `stray`).
- **p-0058:** only lines 1-23 are yours (the end of ΜΑʹ-ΜΒʹ, ending «Ἀμήν.»); line 24 on is the *Acta* title and is not in your scaffold.
- **Kraken's Latin running heads** (S. MAXIMI VITA AC CERTAMEN, garbled into Greek letters at the head of some pages), column numbers and the **print signatures** (`PATROL. GR. XC.` with a lone `3`, `4` at the foot of pp. 40 and 56) are `stray`.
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

    title: Vita, 1
    ---
    [68] *On the life and contest of our holy father and confessor Maximus.*

    **1.** Of all those who have lived according to God, the Life is profitable and beneficial …[^1]

    ## Notes
    [^1]: T. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|

- **`title:`** = `Vita, N`, N = the chunk's number (vi-002 → `Vita, 2`). Only vi-001 carries the title block.
- **A chunk starts and ends at section boundaries** (vi-001 begins with the title block at p-0037.01; each later chunk begins at a section numeral line). Start with the column anchor, then the section number.
- **Column anchors:** the Greek column number from the scaffold's page header, in square brackets, at the start of the chunk and where each new page's Greek begins (the Greek columns here are 68, 69, 72, 73, 76, 77 … 108, 109: pairs, because the Latin columns in between are not yours).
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
Per chunk: Greek words, English words, notes, OCR rows (by kind), the columns covered and the sections covered (first and last, any break in the sequence), and every bracket you met with your reading of it, the three spots you are
least sure of, any term you had to decide (Greek → English, one line each), and every negative (οὐ/μή) whose construal you had to think about; for vi-001 also: which words of p-0037 and which lines of p-0039 you took from `WITNESS-DAMAGED.md`.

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
