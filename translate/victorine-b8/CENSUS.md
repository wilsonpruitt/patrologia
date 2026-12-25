# CENSUS: B17 = idno 11529, Richard of St Victor, De Emmanuele libri duo (PL 196 cols 601-666A), setup 2026-12-25

Control: s262 (1855). Hand-made sections (1-4) come first, then the mechanical regex census (a, b, d, g; script `sweep/census17.py`, re-runnable; `CENSUS-SHARED.tsv` is its run list). Persons (e) and etymologies (f) of the older template are replaced by section 1.

## 1. Who speaks, who is quoted, by column

Richard (the author) answers Master Andrew of St Victor's exposition of Is 7:14-16 and the objections of the Jews. A reader must never take an opinion Richard attacks for his own. Marking on the plate (read on the enlarged crops, not from OCR):

| col band | voice | how the plate marks it | notes for the translator |
|---|---|---|---|
| 601-602 | title, Richard's own address | plain roman | no author's name printed; the title block `DE EMMANUELE LIBRI DUO.` is ours (patch), from the running head |
| 602-604 | Richard's own argument, Book I; the Jews' reading (alma = adolescentula/puella; Isaiah speaks of Hezekiah's wife) is stated by Richard in his own voice and refuted | roman, no marks | opinions are the Jews' or the judaizing readers' (`dicunt`, `aiunt`, `Judaei`) |
| 604D-606B | **Jerome** on alma/bethula/adolescentula (with Hebrew and Greek words) | introduced by Jerome's name and set in smaller type; the Hebrew words are in Hebrew letters | small type is Jerome; 605A-B Hebrew sorts (see section 2) |
| 606-613 | Richard against the Jews; Isaiah, Matthew, Luke quoted | Scripture in italic, with locator in parentheses (see section 3) | `Jerome` named again at 612B-613A (alma = hidden/virgin) |
| 612C-D | Jerome quoted | in angle quotes (guillemets) | the only guillemets in the work |
| 613B-C | contentious (judaizing) Christian objectors | in Richard's voice, a rhetorical question (`Cur ... ?`); no marks | not Richard's opinion |
| 625A, 627A | contentious objectors again | Richard's voice, no marks | idem |
| 633C-634D | **Master Andrew (`magister`)** introduced; the disciple `Hugo` addressed | `magister tuus dicit`, `ait`; the disciple is Hugo | Richard speaks as RICH. |
| 634B-666A | Book II dialogue: HUGO. (disciple, objector, voicing Andrew's view) and RICH. (Richard, teacher) | run-in small capitals `HUGO.` / `RICH.`; each speech its own paragraph (TURNS-11529.tsv, 173 turns: 91 RICH., 82 HUGO.) | all 173 labels checked on the plate; the Hugo-in-Book-II is a dialogue persona, not Hugh of St Victor's text |
| 639A-640D | **Andrew's own text quoted by Richard** | roman, NO quotation marks or italics; opens `ait`, `adjungit, et dicit`, `magister tuus dicit` | the passage Richard refutes; it is not Richard's |
| 636A | the evangelist (Mt 1:22-23) | Scripture italic; `inquit evangelista` roman | |
| 642A | the enemy kings (Is 7:6) | italic, with `inquiunt` | words of Rezin and Pekah, not Richard's |
| 648D | `Cum venerit Sanctus sanctorum, cessabit unctio` (liturgical, `Dan. IX`) | italic | not Vulgate verbatim |
| 664D-666A | Hugo speaks last | label HUGO. | end of work |

Chapter openings with no label (the speaker of the previous chapter continues): Book II Caput XXII, XXVII, XXVIII, XXIX, XXX, XXXI (Richard). Turns by chunk: 0014 H5/R3, 0015 H17/R19, 0016 H7/R10, 0017 H5/R4, 0018 H7/R7, 0019 H12/R11, 0020 H6/R10, 0021 H3/R3, 0022 H9/R8, 0023 H10/R12, 0024 R1, 0025 R2, 0026 R1, 0027 H1 (so the dialogue thins to near monologue in cols 656-664).

Counts of persons by column (regexp, forms as printed): magister/Andr- 14 (0601 [title block]:4, 0633C-D:4, 0634D:2, 0638D:2, 0639A, 0640D); Hieronym- 11 (0601, 0604D, 0612B:4, 0612C, 0613A:2, 0636D); `Hugo` as address 5 (0634B, 0634C, 0641C, 0651C, 0664D); Judae- 72, mainly 0601-0613, 0622-0628, 0635-0641; Christian- 20; evangelista 21; propheta 30 (the full table is in the mechanical part).

## 2. Hebrew and Greek sorts (transcribed from the plate; restored where the TEI lacked them)

| col | plate | TEI before | patch (and policy) |
|---|---|---|---|
| 605A | Hebrew word for bethula, Migne's own corrupt printing | lacking in TEI | restored as printed: `כחילא` (Migne's letters kept, not corrected) |
| 605A | Hebrew `alma` twice | lacking in TEI | restored `עלמה` x2 |
| 605B | 2 Kgs 4:27 Hebrew words | `.` only | `העלים פמני.` (Migne prints pe for mem; kept, crux) |
| 605A | Greek `ἡ παρθένος`, `ἀποκρυφή` | present | agree with plate |
| 605B | `ἐπιτάσει` | present | agrees |
| 606A | `φορεῖον,` | present | agrees |

The chunker strips the `foreign` tag with a warning (Hebrew); the Hebrew letters stay in the text.

## 3. Scripture quotations, collated with sources/vulgate/clementine-flat.txt

153 italic segments of 3 or more words, 121 with a printed locator (121 `<note>` locators in the TEI). Method: `tools/scrip.py`, `tools/scrip2.py`; every segment matched by n-gram to the Clementine text; `(ibid.)` resolved to its antecedent.

Locators that are WRONG or doubtful as printed (kept as printed, crux; not patched):

| col | printed | what the quotation is |
|---|---|---|
| 623B | (Isa. LXXXVIII.) | `Quis est homo qui vivet...` = Ps 88:49 |
| 626D | (Gen. II) | `Quacunque die comederitis ... sicut dii` = Gn 3:5 (618D `Gen. II` for Gn 2:17 is right) |
| 646D | (Ezech. IV) | Ez 14:14 |
| 661C | (Matth. VII) | `Nubes lucida obumbravit eos` = Mt 17:5 |
| 660A | (Luc. I) | composite of Lc 1:28 + 31 (locator acceptable) |
| 632B | (Apoc. XXI; Isa. XXV) | Apc 21:4 with Is 25:8/35:10 (`laetitia sempiterna super capita eorum`, Is 35:10/51:11); composite, acceptable |
| 631A | (Isa. XXVI) | `Tollatur impius ne videat gloriam Dei` = Vetus Latina/LXX of Is 26:10, not the Vulgate wording |
| 648D | (Dan. IX) | liturgical text, not Vulgate wording |
| 629D | (Joan. IV) | paraphrase of Jo 4:35 |
| 638C | (IV Reg. XVI) | the quoted verses are 4Rg 16:5 and 16:7-8 (ibid. at 638C checked); locator right |

All other locators agree with the Clementine reference. Differences of wording from the Vulgate (Migne's text, not patched): 605D `procidens` for cadens; 607B/622C `nascetur` order; 624C `dicetur eis` (Os 1:10 `dictum est`); 626D `ac` for et; 628C `aduersus principem`; 634A `in mulieribus` for `inter mulieres`; 642D `inferni` for inferi; 652C Lc 2:52 word order; 664C Rom 6:12 `amplius`. The Isaiah 7:14-16 verse recurs about 40 times with `quam tu detestaris` added or omitted in different places: a collation table by column is in the `scrip-rows.json` scratch output and in FLAGS where it touches a flag. The translator must not harmonise.

## 4. Shared runs (summary of section (d))

149 runs of 8 or more words, 1,561 words in them, against 30 other Victorine works (PL Hugh 11052-11093, Richard 11526-11556): all of them Scripture or liturgical quotations (Is 7:14, 7:15, 7:16, Lc 1:35, Ps 44:8, Ps 48:21, Jo 1:1, Apc 20:2, Ps 67:19) or the commonplace `Qui solem suum oriri facit...`. The longest are Apc 20:2 (23 words, 11552), Ps 48:21 `Homo cum in honore esset` (17, 11535/11540), Is 56:5 `Dabo eis in domo mea` (16, 11085), Gn 49:10 (15, 11063). NO shared run is Richard-or-other prose: no sign of excerpting or borrowing. Works among the 30 whose English is live in src/english: 11054, 11062, 11063, 11065, 11066, 11081, 11083, 11085, 11528, 11535, 11536, 11537, 11538, 11540, 11544, 11547, 11549, 11550, 11554, 11556 (column `other_live_in_english` of the TSV). Any of those quotations already translated there are KJV-type renderings of Scripture and should be checked against our own convention, not copied.

## (a) Negatives per chunk

Counted: *non, nec, neque, nisi, nihil, nunquam/numquam, haud, ne* (the bare word) and the forms of *nullus*. Not counted: *nemo, ullus, nequaquam, nondum, necdum, nonne, neve*, and *non* inside *non solum ... sed etiam* is counted like any other. The reading stint must hold every negative (a dropped or added *non* is the classic slip in this series; the s262 and 1880 copies differ in the marks they print).

| chunk | work | words | non | nec | neque | nisi | nihil | nunquam | haud | ne | nullus-forms | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11529/0000 | B17 | 176 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 11529/0001 | B17 | 1197 | 6 | 5 | 0 | 1 | 1 | 1 | 0 | 3 | 0 | 17 |
| 11529/0002 | B17 | 948 | 20 | 2 | 0 | 0 | 1 | 4 | 0 | 2 | 0 | 29 |
| 11529/0003 | B17 | 1041 | 8 | 0 | 0 | 1 | 0 | 4 | 0 | 1 | 2 | 16 |
| 11529/0004 | B17 | 954 | 20 | 7 | 0 | 2 | 4 | 2 | 0 | 1 | 2 | 38 |
| 11529/0005 | B17 | 795 | 18 | 4 | 0 | 2 | 0 | 2 | 0 | 0 | 3 | 29 |
| 11529/0006 | B17 | 1203 | 22 | 4 | 0 | 5 | 0 | 2 | 0 | 2 | 1 | 36 |
| 11529/0007 | B17 | 963 | 8 | 2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 13 |
| 11529/0008 | B17 | 951 | 16 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 19 |
| 11529/0009 | B17 | 1160 | 11 | 1 | 0 | 8 | 1 | 0 | 0 | 0 | 0 | 21 |
| 11529/0010 | B17 | 614 | 10 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 11 |
| 11529/0011 | B17 | 721 | 10 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 12 |
| 11529/0012 | B17 | 735 | 11 | 7 | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 22 |
| 11529/0013 | B17 | 1186 | 13 | 3 | 2 | 1 | 0 | 0 | 0 | 2 | 0 | 21 |
| 11529/0014 | B17 | 951 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 10 |
| 11529/0015 | B17 | 1221 | 23 | 5 | 0 | 6 | 0 | 2 | 0 | 1 | 0 | 37 |
| 11529/0016 | B17 | 814 | 19 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 21 |
| 11529/0017 | B17 | 581 | 6 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | 0 | 12 |
| 11529/0018 | B17 | 700 | 15 | 1 | 1 | 3 | 0 | 0 | 0 | 1 | 4 | 25 |
| 11529/0019 | B17 | 1143 | 13 | 4 | 0 | 1 | 0 | 4 | 0 | 0 | 5 | 27 |
| 11529/0020 | B17 | 958 | 12 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 1 | 21 |
| 11529/0021 | B17 | 731 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 5 |
| 11529/0022 | B17 | 1054 | 15 | 4 | 1 | 0 | 2 | 1 | 0 | 1 | 1 | 25 |
| 11529/0023 | B17 | 1025 | 9 | 5 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 18 |
| 11529/0024 | B17 | 1038 | 3 | 4 | 0 | 2 | 10 | 0 | 0 | 0 | 5 | 24 |
| 11529/0025 | B17 | 915 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 5 |
| 11529/0026 | B17 | 1113 | 8 | 1 | 0 | 3 | 1 | 0 | 0 | 0 | 1 | 14 |
| 11529/0027 | B17 | 911 | 19 | 2 | 0 | 1 | 4 | 2 | 0 | 1 | 5 | 34 |

The work: non 327, nec 70, nisi 49, nullus 33, nihil 30, nunquam 28, ne 22, neque 6 (total 565).

## (b) Love words by column (amor/amare; dilectio/diligere and *dilectus*; charitas)

Rendering decided by the coordinator: *amor, amare* = love, *dilectio* = dilection, *charitas* = charity, *diligere* = cherish. Each row gives the column band as the chunk prints it and the counts A (amor/amare family) / D (dilectio, diligere, dilectus family) / C (charitas). Columns with no love word are omitted. *dilectissime/dilecte* as plain address are in D and flagged in the totals note, because the stint must not render them with the doctrinal word.

**B17 (11529)** — A 5, D 9, C 1; of D, 0 are *dilectus/dilectissime* forms (partly address/"beloved").  
`0619B:0/1/0  0626A:0/0/1  0634A:0/1/0  0644D:0/1/0  0658C:1/0/0  0658D:1/0/0  0659A:0/4/0  0659B:0/1/0  0663C:1/0/0  0663D:2/1/0`

Summary: | work | A | D | C |
|---|---|---|---|---|
| B17 11529 | 5 | 9 | 1 |

## (d) Passages shared with other Victorine TEI on disk

Method: shared runs of 8 or more consecutive words (folded ae/e, j/i, u/v; punctuation and `<note>` text ignored) between the TEI of 11529 (as downloaded; the patches are letter changes and do not touch a run of this kind) and ALL other Victorine TEI on disk (Hugh 11052-11093, Richard 11526-11556, 11529 itself excluded). Overlapping 8-grams are merged into one run. The full run list with columns on both sides is in `CENSUS-SHARED.tsv`; here the totals and the longest runs per pair. A shared run can be (i) a Scripture or Fathers quotation both authors use, (ii) one work borrowing from or excerpting another, (iii) a real parallel passage that bears on attribution.

Total runs of 8+ words: **149**, in 30 (work, other) pairs. Words in those runs per work:

| work | runs | words in runs | pairs with the other of the two | pairs with other Victorine TEI |
|---|---|---|---|---|
| B17 11529 | 149 | 1561 | 0 | 30 |

Pairs, with run count, words and the longest run (13 or more words shown in full only in the TSV):

| this | other | runs | words | longest | col here / col there | opening of longest |
|---|---|---|---|---|---|---|
| B17 11529 | 11552 | 6 | 73 | 23 | 0630A / 0853B | draconem serpentem antiquum qui est diabolus et Satanas et ligavit eum per annos |
| B17 11529 | 11535 | 6 | 79 | 17 | 0618D / 1282D | Homo inquit cum in honore esset non intellexit comparatus est jumentis insipient |
| B17 11529 | 11540 | 2 | 32 | 17 | 0618D / 1175B | Homo inquit cum in honore esset non intellexit comparatus est jumentis insipient |
| B17 11529 | 11085 | 13 | 132 | 16 | 0619B / 0867D | Dabo eis in domo mea et in muris meis locum et nomen melius a filiis et |
| B17 11529 | 11092 | 11 | 122 | 16 | 0631B / 0058C | Homo cum in honore esset non intellexit comparatus est jumentis insipientibus et |
| B17 11529 | 11093 | 32 | 339 | 16 | 0631B / 0684B | Homo cum in honore esset non intellexit comparatus est jumentis insipientibus et |
| B17 11529 | 11063 | 2 | 23 | 15 | 0648C / 0393A | Non auferetur sceptrum de Juda et dux de femore ejus donec veniat qui mittendus  |
| B17 11529 | 11065 | 3 | 32 | 14 | 0635C / 0202D | solem suum oriri facit super bonos et malos et pluit super justos et injustos |
| B17 11529 | 11526 | 13 | 140 | 14 | 0635C / 0307D | solem suum oriri facit super bonos et malos et pluit super justos et injustos |
| B17 11529 | 11066 | 1 | 13 | 13 | 0663D / 0450A | Diliges Dominum Deum tuum ex toto corde tuo et ex tota anima tua |
| B17 11529 | 11082 | 8 | 81 | 13 | 0627A / 0338D | oportuit Christum pati et resurgere a mortuis et ita intrare in gloriam suam |
| B17 11529 | 11087 | 8 | 85 | 12 | 0606C / 0805D | Ecce virgo concipiet et pariet filium et vocabitur nomen ejus Emmanuel Et |
| B17 11529 | 11536 | 3 | 33 | 12 | 0663D / 1083B | Dominum Deum tuum ex toto corde tuo et ex tota anima tua |
| B17 11529 | 11538 | 1 | 12 | 12 | 0663D / 1199D | Dominum Deum tuum ex toto corde tuo et ex tota anima tua |
| B17 11529 | 11554 | 8 | 86 | 12 | 0607B / 0525A | virgo concipiet et pariet filium et vocabitur nomen ejus Emmanuel Hoc est |
| B17 11529 | 11052 | 5 | 44 | 11 | 0664C / 0887C | jam non ego operor illud sed quod habitat in me peccatum |
| B17 11529 | 11091 | 1 | 11 | 11 | 0622D / 0051A | erat Verbum et Verbum erat apud Deum et Deus erat Verbum |
| B17 11529 | 11527 | 1 | 11 | 11 | 0624C / 0155D | Inebriabuntur ab ubertate domus tuae et torrente voluptatis tuae potabis eos |
| B17 11529 | 11537 | 3 | 27 | 10 | 0624B / 1066A | Oportet corruptibile hoc induere incorruptionem et mortale hoc induere immortali |
| B17 11529 | 11544 | 3 | 29 | 10 | 0657B / 1157D | unxit te Deus Deus tuus oleo laetitiae prae consortibus tuis |
| B17 11529 | 11556 | 1 | 10 | 10 | 0627A / 1026D | et resurgere a mortuis et ita intrare in gloriam suam |
| B17 11529 | 11528 | 1 | 9 | 9 | 0663D / 0006C | Deum tuum ex toto corde tuo et ex tota |
| B17 11529 | 11547 | 1 | 9 | 9 | 0624B / 0262D | corruptibile hoc induere incorruptionem et mortale hoc induere immortalitatem |
| B17 11529 | 11550 | 2 | 17 | 9 | 0663A / 0410D | arcum conteret et confringet arma et scuta comburet igni |
| B17 11529 | 11054 | 5 | 40 | 8 | 0617C / 0041C | et eritis sicut dii scientes bonum et malum |
| B17 11529 | 11062 | 2 | 16 | 8 | 0661B / 0415B | superveniet in te et virtus Altissimi obumbrabit tibi |
| B17 11529 | 11070 | 3 | 24 | 8 | 0618D / 1066C | comparatus est jumentis insipientibus et similis factus est |
| B17 11529 | 11081 | 1 | 8 | 8 | 0617C / 0025B | et eritis sicut dii scientes bonum et malum |
| B17 11529 | 11083 | 2 | 16 | 8 | 0607B / 0847D | Verbum caro factum est et habitavit in nobis |
| B17 11529 | 11549 | 1 | 8 | 8 | 0663B / 0675A | in verba malitiae ad excusandas excusationes in peccatis |

(Pairs whose longest run is under 8 words are not listed.)

## (g) The terms by column

Stem counts over the chunks (case-folded, ae/oe folded), `col:n` by column band as the chunks print it; the stems are broader than the lemma in places and the stint reads each in context. Rendering matters here: Jerome/Andrew/the Jews argue about alma/bethula, virgo/puella/adolescentula.

| term (stem) | total | by column |
|---|---|---|
| virgo (virgo, virgin-) (`^virgo$|^virgin`) | 160 | 0601:1  0601A:4  0601B:1  0602A:2  0602B:1  0603A:1  0603B:1  0603C:1  0604A:1  0604D:1  0605A:1  0605B:2  0606A:7  0606B:1  0605C:1  0606C:1  0606D:2  0607A:3  0607B:1  0608A:1  0608B:1  0609A:1  0609B:3  0610A:1  0612B:5  0612C:4  0612D:3  0613A:1  0613C:1  0613D:1  0614D:1  0615C:2  0617B:1  0617D:2  0619C:2  0619D:7  0620B:2  0620C:1  0621C:1  0621D:1  0624B:1  0624C:1  0631A:1  0632C:2  0634A:1  0633B:1  0635B:1  0635C:1  0635D:6  0636A:4  0636B:1  0636C:4  0636D:3  0637A:4  0637C:2  0637D:10  0638A:2  0639A:3  0639B:1  0639C:3  0639D:1  0640A:1  0643A:1  0643B:2  0648B:3  0648D:1  0652A:1  0659B:2  0659C:6  0660A:1  0660B:3  0661C:2  0661D:1  0662A:1  0662B:1  0663C:1  0664A:1  0664B:1  0664C:2  0664D:1 |
| puella (`^puell`) | 8 | 0604D:1  0605A:1  0605B:1  0606A:2  0606B:3 |
| adolescentula / adolescentia (`^adolescent`) | 8 | 0603A:1  0605A:4  0606A:1  0606B:2 |
| juvencula (`^juvencul`) | 28 | 0601A:1  0601B:1  0602B:2  0603A:3  0604A:1  0604D:1  0608B:1  0608C:3  0610A:1  0610B:5  0611C:1  0612A:3  0612C:1  0615C:1  0615D:1  0639B:1  0640A:1 |
| signum (`^sign(um|i|o|a|orum|is)$`) | 193 | 0601A:1  0601B:4  0602A:4  0603A:3  0603B:5  0603C:2  0604A:3  0604C:1  0603D:1  0604D:1  0607D:4  0608A:9  0608B:1  0608D:2  0609A:1  0609B:1  0610C:3  0610D:4  0611A:4  0611B:3  0611C:3  0612A:2  0612B:1  0613B:1  0614B:2  0614D:2  0615A:7  0615B:1  0615D:2  0616A:5  0616B:3  0616C:3  0616D:2  0617A:4  0617B:2  0618B:3  0618C:1  0618D:1  0619C:6  0621D:7  0622D:3  0623A:2  0623B:3  0623C:4  0624B:4  0624C:2  0624D:2  0628A:1  0629D:1  0630D:4  0631A:1  0635A:1  0635B:3  0635C:3  0636D:1  0637B:1  0637C:1  0638A:1  0638B:2  0638C:1  0638D:1  0640A:1  0640B:1  0640C:4  0640D:1  0641B:2  0641C:2  0641D:4  0643A:2  0643B:3  0643C:2  0643D:5  0644A:1  0644B:2  0647D:1  0648A:1  0651D:2  0652A:1  0652B:1 |
| signare / significare (`^signa[rt]|^signific`) | 10 | 0601A:1  0604A:2  0610D:1  0612C:1  0614C:1  0639B:1  0641D:1  0643B:1  0644D:1 |
| littera / litteralis (`^litter`) | 18 | 0602A:1  0603C:1  0604A:1  0606C:1  0606D:1  0608D:1  0614B:2  0614C:1  0614D:1  0615D:1  0628C:1  0629B:1  0635A:1  0639B:2  0641C:1  0645B:1 |
| historia / historicus (`^histor`) | 5 | 0628D:1  0645B:1  0652C:1  0652D:1  0653C:1 |
| sensus (`^sensu|^sensi`) | 19 | 0604A:1  0606A:1  0606D:2  0607A:1  0614D:1  0624D:1  0629A:1  0637A:1  0639B:2  0643A:1  0651A:2  0652C:1  0652D:1  0655C:1  0656B:1  0662B:1 |
| prophetia (`^prophet(i|a)`) | 125 | 0601:2  0601A:1  0601B:1  0602A:2  0602B:3  0603A:1  0603B:2  0603C:2  0604C:1  0605B:1  0605C:2  0605D:1  0606C:2  0606D:4  0607A:2  0607B:3  0608B:2  0608C:3  0609A:2  0609B:2  0609D:2  0610A:2  0610B:1  0611A:1  0611C:3  0612A:1  0613B:1  0613C:3  0613D:2  0614C:1  0615C:1  0617A:1  0622A:1  0624D:2  0628B:2  0628C:1  0629B:1  0634A:1  0635B:2  0635D:2  0636A:3  0636B:1  0636C:2  0636D:3  0637A:5  0637B:1  0639A:1  0639B:1  0639C:4  0639D:2  0640B:1  0641B:1  0641C:2  0642A:1  0643B:1  0643C:1  0646C:3  0646D:1  0647C:1  0648B:1  0648D:2  0649A:1  0650B:1  0651B:1  0651C:1  0651D:1  0652B:1  0659D:2  0660B:1  0661D:1  0662D:1  0663A:1  0663B:1  0663D:1  0664A:2  0664D:1 |
| propheta (`^propheta$|^prophet(ae|am|arum)$`) | 61 | 0601B:1  0602A:2  0602B:1  0603B:1  0605B:1  0605C:2  0605D:1  0606D:2  0607A:1  0607B:3  0609A:1  0609B:1  0609D:1  0610A:1  0612A:1  0613B:1  0613C:3  0613D:1  0614C:1  0617A:1  0624D:1  0628B:2  0628C:1  0634A:1  0635B:1  0636A:2  0636C:2  0636D:1  0637A:2  0641B:1  0642A:1  0643B:1  0643C:1  0646C:3  0646D:1  0648B:1  0648D:1  0649A:1  0650B:1  0651B:1  0651C:1  0652B:1  0659D:2  0660B:1  0662D:1  0663A:1  0663B:1 |
| prophetissa (`^prophetiss`) | 28 | 0601:1  0602B:2  0603A:1  0603B:1  0603C:2  0604C:1  0608B:2  0608C:3  0609A:1  0609B:1  0609D:1  0610B:1  0611C:1  0615C:1  0635D:2  0636D:1  0637A:1  0639C:2  0639D:2  0640B:1 |
| conceptio / concipere (`^concept|^concip|^concep`) | 141 | 0601:1  0601A:3  0601B:5  0602A:2  0602B:1  0603A:4  0603B:1  0603C:1  0604A:3  0605C:1  0606C:1  0606D:2  0607A:3  0607B:1  0608A:2  0608C:2  0608D:4  0609A:2  0609B:1  0610A:2  0610B:5  0611C:1  0612A:2  0613C:1  0613D:1  0614D:1  0615C:2  0617B:1  0617D:4  0618A:3  0619C:2  0619D:4  0620A:3  0620B:3  0620C:2  0632A:1  0634B:1  0635D:2  0636C:2  0636D:1  0637A:6  0637B:2  0637C:3  0637D:9  0638A:1  0639A:2  0639B:2  0639C:1  0643A:1  0650A:1  0650B:2  0650D:3  0651B:2  0651C:1  0652A:1  0652B:2  0652C:1  0653A:1  0656D:2  0657B:2  0657C:1  0658B:1  0659C:2  0660A:1  0660B:1  0661B:1  0661C:1  0661D:1  0662A:2  0664A:1 |
| partus / parere (`^part(us|um|u)$|^partu|^par(it|iet|ere|eret|iat|iens|ientem)$|^peper|^pariendi`) | 80 | 0601:1  0601A:2  0601B:2  0602B:1  0603A:2  0603B:2  0603C:2  0604A:2  0604D:1  0605C:1  0606C:1  0606D:1  0607B:1  0608A:1  0608C:1  0608D:2  0609A:3  0610B:2  0611D:1  0612A:2  0613C:1  0613D:1  0615C:1  0617B:1  0617D:2  0618A:4  0619C:2  0619D:3  0632A:1  0633B:1  0634C:1  0635C:1  0635D:2  0636A:1  0637A:2  0637B:1  0637D:4  0638A:2  0639A:1  0639B:2  0640B:1  0641B:1  0643A:1  0643B:2  0648B:1  0648D:1  0659B:2  0659C:4  0660B:1  0661C:1 |
| mater (`^mater$|^matr(is|i|em|e)$`) | 44 | 0601A:1  0601B:2  0603C:3  0604A:1  0608C:1  0608D:1  0609D:1  0611B:1  0615C:1  0619C:3  0620A:1  0620C:1  0621B:1  0621C:2  0621D:3  0624B:1  0631A:1  0634A:1  0639A:1  0639C:2  0639D:2  0640B:3  0640D:2  0646B:2  0659C:1  0661C:1  0662A:1  0662C:1  0664A:1  0664D:1 |
| alma / almah (Hebrew sort) (`^alma`) | 20 | 0601A:1  0605A:2  0605B:1  0606A:3  0608B:1  0612B:2  0612C:3  0613A:4  0636C:2  0636D:1 |
| bethula (`^bethul`) | 0 | - |
| Emmanuel (`^emmanuel`) | 105 | 0601:2  0601A:1  0601B:1  0604A:1  0605C:1  0606D:2  0607B:4  0608B:1  0608D:1  0610B:1  0611A:2  0612A:3  0612B:1  0614B:1  0615A:1  0615B:1  0615C:2  0617A:1  0617B:2  0617C:2  0618B:1  0618C:1  0619C:1  0620C:1  0622A:4  0622B:2  0622C:1  0623A:1  0623B:1  0624A:1  0625A:1  0625D:1  0626C:1  0627A:1  0627B:1  0628A:1  0628B:1  0631A:2  0631C:1  0632A:1  0633B:1  0634B:1  0638D:1  0639C:2  0640B:2  0640C:1  0641B:1  0644C:1  0645D:1  0647C:1  0648A:1  0648B:1  0648D:1  0649A:1  0650B:2  0650C:1  0651D:1  0652A:1  0652B:2  0654B:1  0654D:1  0655D:3  0656A:1  0656B:2  0656C:1  0656D:1  0657A:3  0657B:1  0657C:2  0657D:1  0658B:1  0658D:1  0659B:1  0661B:1  0662A:1  0662D:1  0663C:1  0664A:2 |
| Judaeus / Judaicus (`^judae|^judaic`) | 66 | 0601:4  0601A:1  0603C:1  0604D:1  0605A:1  0606A:1  0606B:1  0605D:3  0607B:1  0607C:2  0608B:1  0608D:1  0609B:1  0610A:2  0611A:1  0611C:1  0611D:1  0612C:1  0613A:2  0613B:3  0613C:1  0615D:1  0622A:1  0623C:1  0624A:1  0624B:1  0624C:2  0625A:1  0625B:1  0627D:1  0628B:1  0628C:1  0636D:2  0637B:5  0637C:2  0637D:3  0638D:1  0639A:1  0639B:2  0639D:2  0640A:1  0641B:1  0646A:1  0647C:1  0652A:1 |
| Christianus (`^christian`) | 20 | 0606B:1  0605D:3  0613B:2  0613C:1  0622C:1  0624A:1  0624B:1  0624C:2  0625A:3  0628C:1  0637A:1  0637B:2  0641B:1 |
| Hebraeus / Hebraicus (`^hebrae|^hebraic`) | 16 | 0601A:1  0604C:1  0605A:2  0605B:1  0606A:4  0608B:2  0613A:1  0635D:2  0636C:2 |

