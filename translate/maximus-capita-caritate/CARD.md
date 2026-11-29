# TRANSLATOR CARD — one chunk of Maximus the Confessor, *Capita de caritate* (four centuries on love, PG 90.960–1080)

Adapted 2026-11-29 from `translate/maximus-oratio-dominica/CARD.md` and `translate/maximus-liber-asceticus/CARD.md` (Opus coordinator; same author, same method, same volume).
**The Greek you are given is a machine reading** of Migne's plate (Kraken, a fine-tuned polytonic OCR model), passed once through
a rule script that fixes the commonest accent, breathing and elision slips (`scripts/kt-rules.py`). Nobody has checked it against
the page. So you have two jobs, equally weighted: **translate**, and **report every place the Greek you were given is not what the
plate must say.** Your reports are what we check against the page images; they replace a separate reading pass.

## Work lean (each tool call re-sends your whole context)

1. One Read of your brief (it carries this card, the glossary, the style anchor and your scaffolds).
2. Write each finished chunk's English file `~/patrologia/translate/maximus-capita-caritate/<id>.en.md` in **one** Write (shape below).
3. No image reading, no other files, no web. The coordinator does the page-image checks.

## The work — *Chapters on Love*, four centuries (400 chapters) with a prologue to Elpidius

Migne's heading (p-0493, col. 959/960; Kraken lost the capitals, the plate reads): «ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ / ΚΕΦΑΛΑΙΑ ΠΕΡΙ ΑΓΑΠΗΣ.», then «ΠΡΟΛΟΓΟΣ ΠΡΟΣ ΕΛΠΙΔΙΟΝ.»
(the prologue: a letter to «father Elpidius»), then **four centuries** of numbered chapters, each century headed (e.g. «ΕΚΑΤΟΝΤΑΣ ΠΡΩΤΗ» or «ΚΕΦΑΛΑΙΩΝ … ἑκατοντὰς αʹ»: render what the plate prints, as `FIRST CENTURY` etc., caps,
own line) and each chapter numbered «αʹ.» … «ρʹ.». Century I begins p-0493/0494, II p-0505, III p-0522, IV p-0537; the work ends with IV.100 on p-0553 (Kraken may read «ρʹ» as «vʹ»).
The chapters are short and gnomic: love of God and neighbour, the passions and the thoughts (λογισμοί), the demons, pure prayer, knowledge (γνῶσις) and contemplation, the three parts of the soul,
dispassion, the use of things and of concepts (νοήματα). **A single dropped or added negative reverses a chapter.** Keep every chapter's internal antitheses exactly (μὲν … δέ; not … but; the one … the other).

**What is NOT the work.** p-0492 (Photius's notice on the *Liber asceticus* and Migne's Latin *Monitum* to the Capita) is not in your scaffold. p-0554 (*Monitum* + Photius on the *Capita theologica*) is not ours.
Latin heads leak into the Greek («CAPITUM DE CHARITATE CENTURIA I», «S. MAXIMI CONFESSORIS», garbled): kind `stray`. **Migne prints Greek SCHOLIA at the foot of many pages** (short glosses keyed to a word:
«Ὡς καὶ τῇ γνώμῃ οἰκειούμενον», «Τοὺς περὶ τῆς οὐσίας αὐτοῦ λόγους», «Σημείωσον πῶς χρὴ περιγενέσθαι παθῶν …»): they are apparatus, read separately; leaked into your Greek, kind `stray`, `why` «foot scholion».

⚠ **OUR SCAN CLIPS THE LEFT MARGIN of the Greek column on some pages** (measured: **p-0514, p-0516, p-0530** clearly; p-0502 and p-0542 perhaps): the first letters, sometimes a whole word, of a line are not on the image,
and Kraken gives a fragment («ντες», «ιον λέγει»). Use the open-doubt rows (myriobiblos) and the facing Latin to supply the opening; log each as `ocr` with `why` «clipped scan: supplied from the witness». Lines restored by hand:
p0499.12 (plate), p0507.45 (plate; its last word ἢ from the witness), p0516.46 «σίαν.» and the opening «οʹ. Τὸ μὲν ἐ» of p0516.47 (clipped: from the witness): correct as given.
⚠ **pp. 0550–0553 (IV.≈80–100) have NO second witness** (the myriobiblos text stops): read those pages' Greek line by line against the Latin.

## House shape
- c-001 only: *Of our father among the saints, Maximus the Confessor.* (italic), then `CHAPTERS ON LOVE`, then `PROLOGUE, TO ELPIDIUS` and the prologue's paragraphs.
- Each century: its heading on its own line, caps (`FIRST CENTURY` …). **Each chapter its own paragraph beginning with its number in bold** (`**1.**` … `**100.**`, the number within its century).
  Where Kraken has mangled or lost a numeral, number by the sequence and log it as kind `heading`. **Report any break in the sequence** (kind `heading`, `why` "sequence: …").
- Scripture quoted verbatim: italics + S note (LXX numbering for the Psalms: `Ps 79:14 LXX (80:13 Heb.)`); an allusion: S note «cf. …». A Father named or quoted (Evagrius above all, Dionysius, Gregory): S note where you can locate it, else «cf.»; never guess a locator.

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
- **The Chapters on Love in particular:** ἀγάπη love; ἀγαπητικὴ διάθεσις loving disposition; γνῶσις knowledge; θεωρία contemplation; θεολογία theology; προσευχή prayer, καθαρὰ προσευχή pure prayer;
  νοῦς mind; λογισμός thought; νόημα concept; πρᾶγμα thing (νοήματα / πράγματα: concepts / things, kept apart); τὸ λογιστικόν the rational part, τὸ θυμικόν the incensive part, τὸ ἐπιθυμητικόν the desiring part;
  ἀπάθεια dispassion; πάθος passion; ἐμπαθής passionate; φιλαυτία self-love; μνησικακία rancour; κενοδοξία vainglory; ἀκηδία listlessness; σωφροσύνη temperance; ἐγκράτεια self-control; ὑπομονή patience; πραότης meekness.
- **The Christological and Trinitarian vocabulary of the Epistulae glossary binds**: οὐσία essence, φύσις nature, ὑπόστασις hypostasis, πρόσωπον person, ἐνέργεια
  activity (operation only where Christological, T note), θέλημα will / θέλησις volition, ἕνωσις union, θέωσις deification, οἰκονομία economy (the divine plan; «dispensation» never).
- **λόγος**: «principle» for the λόγοι of beings (οἱ λόγοι τῶν ὄντων «the principles of beings»), «reason», «word» by sense; **Λόγος** the Word. **τρόπος** mode (λόγος/τρόπος = principle/mode: the pair kept).
- **πρόνοια** providence; **κρίσις** judgement; **αἰών** age; **αἰώνιος** everlasting; **ἀΐδιος** eternal; **χρόνος** time; **κίνησις/στάσις** motion/rest; **γένεσις** coming-to-be;
  **φθορά** corruption; **ἀφθαρσία** incorruption; **σάρκωσις/ἐνανθρώπησις** incarnation/becoming man.
- **πρακτική, θεωρία, γνῶσις, μυσταγωγία** practice, contemplation, knowledge, mystagogy; **ἀναγωγή** ascent / anagogy; **τύπος** type; **σκιά** shadow; **ἀλήθεια** truth.

## Migne's inline apparatus (new in this work; read carefully)
The Greek may carry the editor's own bracketed readings inside the text (`[…]`, `[Fr. …]`, `[erat …]`, as in Ps 59). **These are the edition's apparatus, not OCR damage and not the author.** Keep them
out of the English running text: translate the main reading, and put the bracket in a **T note** ("Migne prints [Fr. X] after Y: …"). In the OCR table report them only if Kraken has garbled the bracket itself. Do NOT name the editor (the facing Latin's author and
the sigla are not yet identified; say "Migne prints", "the edition marked Fr.", "the facing Latin").

**Note calls** are printed inside the Greek as `(a)`, `(b)` … and `(1)`, `(2)` …, sometimes read as superscript digits: **do not
reproduce them**; the foot-of-page apparatus is read separately. A leftover is kind `stray`. **Running heads** (`S. MAXIMI CONFESSORIS`,
`CAPITUM DE CHARITATE`, often garbled into Greek letters), column numbers and Latin lines leaked into the
Greek are kind `stray`. **Band letters** (Migne's A/B/C/D in the gutter, e.g. a lone `Β` at a line start) are not yours: kind `stray`,
the build places them. Do not write `[b: X]`.

## The scaffold
Each page block gives the Greek column's lines, tagged `pNNNN.LL` (page file + line in the Kraken text), then the facing **Latin
column** of the same page (archive.org OCR of the facing Latin, noisy). The Latin's whole page is shown, so it can start earlier or run
later than your Greek lines. **Take the Greek column number from the scaffold's page header every time** (in this stretch of the volume the Greek
stands LEFT on even pdf pages, RIGHT on odd: trust the header, not a rule). A word broken across a line end is hyphenated
(`πο-` / `θεῖ`); join it in your head, and never report a correct hyphenation.

**Open doubts.** On every page the scaffold lists the words where a second digital witness (the myriobiblos text, monotonic,
itself 1–2 defects per 100 words) reads other letters than the Kraken ("myriobiblos reads X"). **Read every one.** The witness is a
pointer, never an authority: it eye-skips and modernizes. Where the choice changes the English, decide from the sense and the Latin,
use your choice, and log it as a row of kind `doubt` (printed = the kept form, reading = the form you used, why = "plate doubt: …");
where it changes nothing in the English (a breathing, an accent, κ/χ where both construe), ignore it — do not log. (But a plain
Kraken misread that the witness happens to expose IS an `ocr` row: the table is the list of what the plate must say.)

## Your English file, exactly this shape

    title: Chapters on Love, 1
    ---
    [960] *Of our father among the saints, Maximus the Confessor.*

    CHAPTERS ON LOVE

    PROLOGUE, TO ELPIDIUS

    Behold, besides the discourse on the ascetic life, I have sent thee also the discourse on love, father Elpidius, …[^1]

    FIRST CENTURY

    **1.** Love is a good disposition of the soul …

    ## Notes
    [^1]: T. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|

- **`title:`** = `Chapters on Love, N`, N = the chunk's number (c-002 → `Chapters on Love, 2`). Only c-001 carries the title block.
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
