# HARMONISE H2: 11514 *Sequentiae*, chunks 0009–0017 (proses XIX–XXXVI, cols 1481B–1534A)

Harmoniser H2, 2026-12-15. Brief `HARMONISE-BRIEF.md`; bound by `TERMS-RULING.md`, `GLOSSARY.md`, `translation-style.md` LV1–LV11, LS1–LS12,
Patterns 7, 7a, 17; the reports S3, S4 and `cruces-S3.md`, `cruces-S4.md` read. Only `src/english/11514/0009.md`–`0017.md` were edited (Python,
one assert-once replacement per change, inside the named ⟦p⟧ line). No stamp, column marker or `[nt:]` position was touched: the stamp and
column-marker sequences of every row and the `[cl:]`/`[nt:]` pairing per row were re-checked against the Latin twins after the edits.
No Latin, data, cruces or H1 file was touched. Scratch: `/private/tmp/claude-501/s/143311969742/scratchpad/a7-H2/` (scripts, `edit-log-1.json`).

## Summary
- **74 changes** in 9 chunks (0009: 3, 0010: 5, 0011: 12, 0012: 12, 0013: 9, 0014: 8, 0015: 10, 0016: 9, 0017: 6).
  - Terms (TERMS-RULING): *virtus* "virtue" 22 (+1 shared with *vis*, XXIV:71), *potestas* "might" 3, *pietas* 2, *tutela* "safeguard" 2,
    *cautela* moved off "safeguard" 2, *militia* 3, *doctrina* 1.
  - Glossary: *poena* "pain" 5, *memoria* "remembrance" 2, *imperium* "dominion" 1, *insultare* "taunt" 1, G1 *clarus* kin "bright" 3.
  - LS4 one word per Latin word: *vis* "force" 3 (+XXIV:71), *cruciari* / *torqueo* split 4, *modulus* 1.
  - LS5 points 9 (5 commas inside a row where the plate has none; 4 plate full stops reweighted to commas) + 2 lemma copies (LS9).
  - Pattern 17: 1. Sense: 2 (XXIV 80 ablative absolute; XXXIV 22 read as a question). Note typography: 5.
- **Negations:** no negation added or dropped in any chunk (table below). **N1:** zero markers inside any `[nt:]` (120 notes).
- **LS9:** 120 `[nt:]` = 120 `[cl:]`; every note opens with its italic lemma; no key, no *VERS.* label; no note under 0.8× its Latin (lowest 1.20, XXIV:59).
- `node scripts/verify-english.mjs 11514`: **0009–0017 clean**. The run fails only on 0001 and 0003 (H1's range; S1's pending TEI patches).

## 1. Sweep method (every line of the range)
Every unit was parsed into verse rows, introductions and notes (each `[cl:]` paired with its `[nt:]`), and each rule was run over all of them:
- **LS1 / LV11:** block (stanza) sizes and ⟦p⟧ ids identical to the Latin twin in all 9 chunks; stamps and column markers identical row by row.
  All 1,221 verse rows were then read side by side with the Latin: no word moved more than two rows or out of its stanza (moves already
  cruxed by S3/S4 checked).
- **LS5:** every verse row's points compared positionally with the plate row: 5 rows had a comma inside the row where the plate has none
  (all S4: XXIX 10, 12; XXX 37; XXXII 19, 41), fixed. No exclamation mark, no dash, no added line-end stop in the range. Plate question marks,
  brackets and « » kept 1:1 in every verse row. Four plate full stops that English will not bear mid-sentence were reweighted to commas
  (XXVII 51, 53; XXVIII 13, 19).
- **LS2 / LS6:** rows of 9+ English words or 3× the Latin checked (28): all are articles and prepositions English needs; no gloss, no bracket,
  no Scripture reference in any verse row.
- **Terms:** each ruled or glossary Latin word was listed in every unit with its English (scripts `lst.py`, `units.py`) and conformed.
- **Locators:** every parenthesised locator in the English is identical to the Latin twin's (`(*Psal.* CL)`, *Psal.* 35 as printed, *Act. III*
  unitalicised as printed). S3-5 holds; no ANCHOR-derived row lies in this range.
- **Quotation marks:** « and » counted per unit (verse row, introduction, note): 1:1 everywhere, including Clichtove's unbalanced ones. " " only
  for our glosses of quoted Latin verse.
- **Pattern 17:** every *you/your* checked against *vos/vester* and plural verbs, every *thou* in prose against *tu*: one fix (XXXIII:1 *dixeris*).

## 2. Changes (chunk, ⟦p⟧, before → after, reason)
Verse line numbers in the reasons are Migne's marginal count; notes by key.

| chunk | ⟦p⟧ | before | after | reason |
|---|---|---|---|---|
| 0009 | ⟦p15⟧ | [1482B]Deep-hearted in pity, | [1482B]With tender loving-kindness, | TERMS pietas (XIX 15, the ruling's own example) |
| 0009 | ⟦p68⟧ | and its power shown in the new law | and its virtue shown in the new law | TERMS virtus "virtue" (XX intro *virtutem*) |
| 0009 | ⟦p105⟧ | so by the power of the saving cross | so by the virtue of the saving cross | TERMS virtus (XX:37 *virtute crucis*) |
| 0010 | ⟦p28⟧ | attesting the divine power | attesting the divine virtue | TERMS virtus (XXI:27 *divinam virtutem*) |
| 0010 | ⟦p78⟧ | From the memory of Peter. | From the remembrance of Peter. | GLOSSARY memoria "remembrance" (XXII 6) |
| 0010 | ⟦p97⟧ | Peter the present power of God | Peter the present virtue of God | TERMS virtus (XXII 25) |
| 0010 | ⟦p101⟧ | With free power. | With free might. | TERMS potestas "might" (XXII 29 *Potestate*) |
| 0010 | ⟦p135⟧ | Nero, whose empire the world | Nero, whose dominion the world | GLOSSARY imperium "dominion" (XXII 63-64) |
| 0011 | ⟦p29⟧ | and their power of enlightening minds | and their virtue of enlightening minds | TERMS virtus (XXIII:27 *virtutem illuminatricem*) |
| 0011 | ⟦p32⟧ | Wondrous is their power: | Wondrous is their virtue: | TERMS virtus (XXIII 30 *Mira virtus*) |
| 0011 | ⟦p50⟧ | yet of all those grains the strength is one and the same | yet of all those grains the virtue is one and the same | TERMS virtus (XXIII:48 *una est et eadem virtus*) |
| 0011 | ⟦p50⟧ | the compass of his divine power comprehends | the compass of his divine virtue comprehends | TERMS virtus (XXIII:48 *divinae virtutis*) |
| 0011 | ⟦p50⟧ | Yet of all of them the strength is equal and the same | Yet of all of them the virtue is equal and the same | TERMS virtus (XXIII:48 *par est et eadem virtus*) |
| 0011 | ⟦p51⟧ | But also one the strength of many | But also one the force of many | LS4 *vis* "force" as everywhere else in range (XXIII 49) |
| 0011 | ⟦p80⟧ | Bears inverted the penalty of the cross, [nt: *Bears inverted the penalty of the cross.* | Bears inverted the pain of the cross, [nt: *Bears inverted the pain of the cross.* | GLOSSARY poena "pain" (XXIII 78, row + lemma) |
| 0011 | ⟦p87⟧ | Let your power's | Let your might's | TERMS potestas "might" (XXIII 85 *potestatis*) |
| 0011 | ⟦p98⟧ | tortured and harried by the frequent | tormented and harried by the frequent | LS4 *cruciari* "to be tormented" (XXIV:9 *cruciatus*; = XXVI 13, XXXVI 52); *torqueo* family is "torture" |
| 0011 | ⟦p160⟧ | its strength and power is by no means known | the force of its virtue is by no means known | TERMS virtus + *vis* "force" (XXIV:71 *vis virtutis ejus*; the doublet was two words rendered as a pair) |
| 0011 | ⟦p169⟧ | The king conquered a sublime king, | The king being conquered a sublime king, | XXIV 80 *Rege victo* is an ablative absolute; the row read as "the king conquered [a king]" |
| 0011 | ⟦p175⟧ | Make us mock at evils | Make us taunt evils | GLOSSARY insultare (+dat.) "to taunt" (XXIV 85) |
| 0012 | ⟦p58⟧ | Hail, mother of pity, | Hail, mother of loving-kindness, | TERMS pietas (XXV 57 *mater pietatis*, the ruling's own example) |
| 0012 | ⟦p75⟧ | Let the force yield to thy power, | Let the force yield to thy virtue, | TERMS virtus (XXV 74 *virtuti*) |
| 0012 | ⟦p84⟧ | keeping the measures of consonance | keeping the modules of consonance | LS8: "measure" is *mensura* (same paragraph) and "mode" is *modus* (XXXVI intro); *modulos* "modules" (XXVI intro) |
| 0012 | ⟦p85⟧ | the power of restraining demons | the force of restraining demons | LS4 *vis* "force" (XXVI intro *vim coercendi*) |
| 0012 | ⟦p101⟧ | this deluding fallacy and crafty power was repressed | this deluding fallacy and crafty virtue was repressed | TERMS virtus (XXVI:16 *virtusque subdola*) |
| 0012 | ⟦p103⟧ | He is tortured by burning, | He is tormented by burning, | LS4 *cruciari* "to be tormented" (XXVI 18; = XXXVI 52) |
| 0012 | ⟦p104⟧ | How great his torment is, | How great his torture is, | LS4 *tortio* (torqueo) "torture"; "torment" is *tormentum* (glossary) |
| 0012 | ⟦p106⟧ | Through the powers of the Apostle | Through the virtues of the Apostle | TERMS virtus (XXVI 21 *virtutes*) |
| 0012 | ⟦p119⟧ | Who scarcely breathing am tormented | Who scarcely breathing am tortured | LS4 *torqueor* with *tortio* (XXVI 34) |
| 0012 | ⟦p121⟧ | Bearing the penalty of burning. » | Bearing the pain of burning. » | GLOSSARY poena "pain" (XXVI 36) |
| 0012 | ⟦p125⟧ | For the power of the cross was there. | For the virtue of the cross was there. | TERMS virtus (XXVI 40) |
| 0012 | ⟦p129⟧ | With wondrous power. | With wondrous might. | TERMS potestas "might" (XXVI 44 *Potestate*) |
| 0013 | ⟦p27⟧ | gird them with immortal power | gird them with immortal virtue | TERMS virtus (XXVII:25 *immortali virtute*) |
| 0013 | ⟦p32⟧ | [1509A]Life, power, knowledge, | [1509A]Life, virtue, knowledge, | TERMS virtus (XXVII 30) |
| 0013 | ⟦p53⟧ | With which Augustine shines forth. | With which Augustine shines forth, | LS5 weight: the plate stop falls mid-sentence (XXVII 51); English will not bear a full stop |
| 0013 | ⟦p55⟧ | By whose abundance of books. | By whose abundance of books, | LS5 weight (XXVII 53), as above |
| 0013 | ⟦p77⟧ | It is not for our littleness. | It is not for our littleness, | LS5 weight (XXVIII 13): *laudare* (15) completes the sentence |
| 0013 | ⟦p82⟧ | From his memory. | From his remembrance. | GLOSSARY memoria "remembrance" (XXVIII 18) |
| 0013 | ⟦p83⟧ | [1511A] No reed of lightness. | [1511A] No reed of lightness, | LS5 weight (XXVIII 19): the stanza is one sentence (*Sed columna … palpat*) |
| 0013 | ⟦p92⟧ | The just man bears an unjust penalty, | The just man bears an unjust pain, | GLOSSARY poena "pain" (XXVIII 28) |
| 0013 | ⟦p102⟧ | With capital punishment to be struck | With capital pain to be struck | GLOSSARY poena "pain" (XXVIII 38 *Capitali … poena*); *supplicium* keeps "punishment" |
| 0014 | ⟦p1⟧ | and its wonderful power. | and its wonderful virtue. | TERMS virtus (XXIX intro *miram virtutem*) |
| 0014 | ⟦p3⟧ | had the power of keeping the life | had the force of keeping the life | LS4 *vis* "force" (XXIX:1-2 *vim habuit*) |
| 0014 | ⟦p9⟧ | Art divine power, | Art divine virtue, | TERMS virtus (XXIX 8) |
| 0014 | ⟦p11⟧ | Thou, of him who hastened | Thou of him who hastened | LS5: comma inside a row where the plate has none (XXIX 10) |
| 0014 | ⟦p13⟧ | Thou, of him who fought | Thou of him who fought | LS5 (XXIX 12) |
| 0014 | ⟦p14⟧ | [nt: *Thou, of him who fought beside the Danube.* | [nt: *Thou of him who fought beside the Danube.* | LS9 lemma follows the row (XXIX:12-13) |
| 0014 | ⟦p87⟧ | But John, with twofold wing | But John with twofold wing | LS5 (XXX 37) |
| 0014 | ⟦p88⟧ | [nt: *But John, with twofold wing of charity.* | [nt: *But John with twofold wing of charity.* | LS9 lemma follows the row (XXX:37-38) |
| 0015 | ⟦p1⟧ | and his guardianship, by which he guards our souls | and his safeguard, by which he guards our souls | TERMS tutela "safeguard" (XXXI intro *tutelam*) |
| 0015 | ⟦p20⟧ | Under the guardianship of Michael | Under the safeguard of Michael | TERMS tutela "safeguard" (XXXI 19) |
| 0015 | ⟦p23⟧ | Since this one is mighty in power | Since this one is mighty in virtue | TERMS virtus (XXXI 22 *potens … virtute*) |
| 0015 | ⟦p78⟧ | that work of the most renowned man Baptist of Mantua | that work of the most bright man Baptist of Mantua | GLOSSARY G1 clarus and kin "bright" (XXXII intro *clarissimi*, listed in G1) |
| 0015 | ⟦p97⟧ | [1522A]This one, by the highest prelate | [1522A]This one by the highest prelate | LS5 (XXXII 19) |
| 0015 | ⟦p119⟧ | These things heard, there grows mad, | Hearing these things grows mad, | LS5 (XXXII 41: no point inside the row on the plate) |
| 0015 | ⟦p125⟧ | Penalties are inflicted on the old man. | Pains are inflicted on the old man. | GLOSSARY poena "pain" (XXXII 47 *poenae*) |
| 0015 | ⟦p146⟧ | inutile lignum.*, "once | inutile lignum*, "once | note typography as S3 (quoted Latin verse closes before the gloss) |
| 0015 | ⟦p146⟧ | sine nomine corpus.*, "a huge | sine nomine corpus*, "a huge | note typography as S3 |
| 0015 | ⟦p146⟧ | vulnere nares.*, "and the | vulnere nares*, "and the | note typography as S3 |
| 0016 | ⟦p2⟧ | For whether you say it in this way | For whether thou say it in this way | Pattern 17: *dixeris* is singular (XXXIII:1) |
| 0016 | ⟦p10⟧ | the safeguard of living well | the caution of living well | *cautela* "caution", as XXXIII 12 (XXXIII:9 note) |
| 0016 | ⟦p12⟧ | The form of right and the safeguard, | The form of right and the caution, | TERMS: "safeguard" is *tutela*; *cautela* "caution" (XXXIII 12) |
| 0016 | ⟦p28⟧ | By which shines out the power. [nt: *Of the rising one by which shines out the power.* | By which is bright the power. [nt: *Of the rising one by which is bright the power.* | GLOSSARY G1 *claret* "is bright" (XXXIII 27, listed in G1; row + lemma) |
| 0016 | ⟦p28⟧ | Christ rose by power (*II Cor.* XIII) | Christ rose by virtue (*II Cor.* XIII) | TERMS virtus (XXXIII:26-27 *ex virtute*) |
| 0016 | ⟦p28⟧ | the voice of power) and by his nod and power, | the voice of virtue) and by his nod and virtue, | TERMS virtus (XXXIII:26-27 *vocem virtutis*, *nutu ac virtute*) |
| 0016 | ⟦p65⟧ | is a warfare (*Job.* VII) | is a military service (*Job.* VII) | TERMS militia "military service" (XXXIV:9, Job 7:1) |
| 0016 | ⟦p76⟧ | Is there silence in heaven. | There is silence in heaven. | XXXIV 22 *Fit … silentium*: the inverted order read as a question |
| 0016 | ⟦p97⟧ | Regem cernit in gloria.*, "this saint | Regem cernit in gloria*, "this saint | note typography as S3 |
| 0017 | ⟦p1⟧ | his power and efficacy in the showing of miracles | his virtue and efficacy in the showing of miracles | TERMS virtus (XXXV intro *virtutem ipsius*) |
| 0017 | ⟦p14⟧ | This Martin spurning soldiering, | This Martin spurning military service, | TERMS militia (XXXV 14, named in the ruling) |
| 0017 | ⟦p43⟧ | O sharer in the heavenly soldiery, | O sharer in the heavenly host, | TERMS militia caelestis "host" (XXXV 43) |
| 0017 | ⟦p50⟧ | the splendour of her learning | the splendour of her doctrine | TERMS doctrina "doctrine": no *doctus* play in the XXXVI intro |
| 0017 | ⟦p59⟧ | / Femina.*, "a thing | / Femina*, "a thing | note typography as S3 |
| 0017 | ⟦p67⟧ | She shone bright through sacred ways | Was bright through sacred ways | GLOSSARY G1 *Claruit* "was bright"; LS4 *Clara … Claruit* one stem (XXXVI 17) |

## 3. Negation table (after harmonising)
Latin list: *non, nonne, ne, nec, neque, neu, neve, necdum, nequaquam, null-, nihil, nil, nunquam/numquam, nondum, nusquam, nequ-* (verb), *nesci-,
nol-/noli, haud, minime, sine, nemo, nisi, absque, ignor-, annihil-, immun-*. English: *not, no, nor, neither, never, none, nothing, nobody, cannot,
unless, lest, without, nowhere, n't, ignorant*. Counted per unit and summed (verse / introductions / notes).

| chunk | verse LA/EN | intro LA/EN | notes LA/EN |
|---|---|---|---|
| 0009 | 21/21 | 0/0 | 31/30 |
| 0010 | 9/9 | 1/1 | 17/16 |
| 0011 | 17/17 | 1/1 | 23/21 |
| 0012 | 16/16 | 0/0 | 26/24 |
| 0013 | 13/13 | 4/4 | 39/39 |
| 0014 | 1/1 | 0/0 | 3/3 |
| 0015 | 5/5 | 0/0 | 11/11 |
| 0016 | 8/8 | 2/2 | 17/18 |
| 0017 | 8/8 | 0/0 | 13/14 |

Every unit whose two counts differ was read (20 units); each difference is a counting artefact, none an added or dropped negation:
- **0009** XX:30 *nisi* "what else … but" (no English negator needed).
- **0010** XXI:54 *haud dubie* "beyond doubt" (idiom, S3).
- **0011** XXIV:71 *non nisi* "except", *non contritum* "uncrushed" (lexical); every other negator rendered (*nesciunt* "cannot", *nequaquam*
  "by no means").
- **0012** XXV:8 *immunis* "free"; XXVI:25 *immundo* (regex false hit).
- **0013** verse: XXVII 26 *nescit nisi* "knows nothing but" (−1) and XXVII 25–26 one *nec* as "neither … nor" (+1; S3's crux); notes: XXVII:25
  the same correlative, XXVII:41 *immunia* "free", XXVIII:11 *Nulli* inside italic Latin cited as a word, XXVIII:19 *citra omnem adulationem*
  "without any flattery" (+1).
- **0014** XXIX:18 *nisi* "save"; XXX:37-38 *irreverberata* "not beaten back" (lexical).
- **0016** XXXIV:9 *quin* "without" (+1).
- **0017** XXXV:19 the plate's *nee* (= *nec*, outside the regex; S4).
- Verse: XXXI 32 *annihilat* "brings to nothing", XXXI 60 *nondum* "not yet", XXXIV 24 *nescia* "ignorant": counted on both sides, equal.

## 4. N1 sweep
`[sic:]`, `[cj:]`, `[var:]` or any bracket inside an `[nt:]`: **none in 0009–0017** (all 120 notes parsed bracket-balanced). Nothing to remove.
The eight markers S3 and S4 held for N1 are already in their cruces (S3 "Markers owed inside `[nt:]`": XX:82, XXIV:42, XXV:8; S4: XXXI:33,
XXXI:55, XXXIII:9, XXXIII:46, XXXIV:9). Nothing new for the cruces from the N1 sweep.

## 5. Ruled reversions and decisions
- **S2-1 *Huc* (XIII 34)** is in chunk 0006, H1's range: not judged here.
- **S3-2 reverts (XIX 21 *virorum*, XX 31 *sacramento*):** the English of 0009 already renders the TEI (s262) readings ("Nor harmed its greenness",
  "The sacraments are not new"); the Latin column shows the plate until integration reverts the prep patches. No English change needed.
- Every other ruled reversion in range (T6-1, T6-2, T7-2, T8-3, S4's class-1 rows) is rendered as ruled; nothing changed.

## 6. For integration
- **Cruces text quoting renderings that changed** (the cruces are not mine to edit):
  - `cruces-S3.md` VERSE XXIII 78: "the penalty of the cross" → "the pain of the cross".
  - `cruces-S3.md` VERSE XXIII 84–85: "Let your power's" → "Let your might's".
  - `cruces-S3.md` TERMS row *pietas*: now loving-kindness (XIX 15 "With tender loving-kindness", XXV 57 "Hail, mother of loving-kindness"), piety
    (XX:30, XXVIII:11), per TERMS-RULING.
  - `cruces-S4.md` VERSE XXIX 11–15: "Thou, of him who …" → "Thou of him who …" (both rows and the XXIX:12-13 lemma; no comma on the plate).
  - `cruces-S4.md` VERSE XXXII 41: "These things heard, there grows mad," → "Hearing these things grows mad," (the inner comma was not the plate's).
  - `cruces-S4.md` VERSE XXXIII 27 and NOTES: "By which shines out the power" → "By which is bright the power" (G1, *claret*).
  - `cruces-S4.md` NOTES XXXIII:9: "the safeguard of living well" → "the caution of living well" (*cautela*; "safeguard" is *tutela*).
  - `cruces-S4.md` TERMS *militia*: now "host" (XXXII 63, XXXV 43) and "military service" (XXXV 14; XXXIV:9 Job 7:1), per TERMS-RULING.
  - `cruces-S4.md` VERSE XXX 37: "But John, with twofold wing" (if quoted) → no comma.
- **LS5 crux owed:** none. No line-end full stop was added anywhere in 0009–0017.
- **Patch rows:** none new from H2.

## 7. Needing a RULING
1. **R-H2-1 *virtus* = "virtue" everywhere.** TERMS-RULING's *Dominus virtutum* row says "*virtus* otherwise 'virtue'". The stints had "power"
   or "strength" at 23 places in this range (verse XXII 25, XXIII 30, XXV 74, XXVI 21, 40, XXVII 30, XXIX 8, XXXI 22; introductions XX, XXIX,
   XXXV; notes incl. Scripture: 2 Cor 13:4 *ex virtute* "by virtue", Ps 67:34 *vocem virtutis* "the voice of virtue"). I conformed all of them,
   which also keeps *potentia* "power" one-to-one. If the ruling meant only the psalm's phrase, these revert from `edit-log-1.json`; H1 should match
   whichever way it goes.
2. **R-H2-2 *militia* inside a Scripture quotation.** Job 7:1 (XXXIV:9) *Militia est vita hominis* now reads "is a military service", by the
   ruling's two senses; Douay has "warfare". Confirm, or allow the Douay echo there.
3. **R-H2-3 the torture words** (not in the glossary): I set *tormentum* "torment" (glossary), *cruciari* "to be tormented" (XXVI 18, XXXVI 52,
   XXIV:9), *torqueo / tortio / tortor* "torture / torturer" (XXVI 19, 34; XXXVI 49). Before: "tortured / torment / tormented" crossed between
   the stems inside one prose (XXVI).
4. **R-H2-4 *clarissimus vir* (XXXII intro):** G1 lists this intro among the *clarus* forms, so "the most bright man Baptist of Mantua" (was
   "most renowned"). An honorific; confirm G1 reaches it.
5. **R-H2-5 *gaudia* plural:** LS3 names *gaudia* as a rhyme plural that takes English number, but the ANCHOR renders *Nova parit gaudia*
   "Brings forth new joys", and S3/S4 follow the ANCHOR ("Everlasting joys", "Breathe joys into us", "Scenting the true joys" …). Left as the
   ANCHOR; a ruling either way is one sweep.
6. **Noted, not changed:** XIX 44–46 repeat "conquer" in each row for the one *vincunt* (47), as S3 cruxed (English grammar; the alternative
   gapped rows do not read); *illustris* (XXXII 33) and *praeclarus* share "illustrious"; *concio* and *coetus* share "assembly".
