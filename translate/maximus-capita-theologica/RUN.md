# RUN — Maximus the Confessor, *Capita theologica et oeconomica* (two centuries, PG 90.1084–1173), queue R1

Opened 2026-12-06 (Opus coordinator) under **Wilson's go ("opus go for maximus")**; deploy / push / englishState each still wait for his OK. English exists (Palmer–Sherrard–Ware, *Philokalia* vol. 2, 1981, in part) → weak badge only unless the queue's own evidence says otherwise.
**Setup done by a Sonnet setup agent; no translation started, no agent launched, nothing pushed or deployed.**

## Setup 2026-12-06
- **Column map** `pg090.json` extended pp. 555–601 (47 pages, no duplicate leaves: text identity of every page against its next two neighbours, difflib ratio ≤ 0.24). Corners read: **p578 = 1129/1130 (clear)**, p590 = 1153/1154, p600 = 1173/1174, p601 = 1175/1176 → col = 2×page − 27 throughout.
  ⚠ **p555's corner numerals are INK-BLOTTED on our scan** (left «10·3», right «1084»-ish): p555 rests on the sequence p553 = 1079/1080, p554 = 1081/1082, and the clear p578 (23 leaves = 46 columns exactly); Greek right at p555, Latin left (plate-seen). `anchorsPlateVerified` += 578, 601 (not 555).
- **Range** p-0555:1 (title block + Century I) – p-0601:10. Century I «ΕΚΑΤΟΝΤΑΣ Αʹ» p555.04; **Century II «ΕΚΑΤΟΝΤΑΣ Βʹ ΓΝΩΣΤΙΚΩΝ ΚΕΦΑΛΑΙΩΝ» at the foot of p575 (line 51; plate-seen)**; II.100 ends p600.06; **«ἈΝΕΠΙΓΡΑΦΟΥ ΣΧΟΛΙΑ» (Latin *Incerti auctoris scholia*) p600.07 – p601.10** (12 scholia αʹ–ιβʹ; KEPT, as caritate's); p601 line 11 onward = Migne's Latin *Monitum ad Maximi quinquies centena capita* (Kraken read it as Greek capitals; the *Diversa capita*'s, not ours).
- **Witness**: myriobiblos `theology1.html` + `theology2.html`; blocks located p555 → p599:44 (86–99 % match per 500-word block; 86.4 % worst, theology2#4 at p581); the witness stops at II.100 (p600 line 1), so **the scholia (p600.07–p601) have NO witness**.
  `kt-witness.py` → **371 doubt rows** (304 replace, 35 delete, 32 insert; 79 «large blocks» skipped by the script; 99 split/join only) → `checked/WITNESS.tsv` + `checked/DOUBTS.tsv`.
- `kt-rules.py` 518 changes (glyph 315, accent 135, lexical 68). `kt-lost.py`: 20 BODY lines, **all Latin running heads (CAPITUM THEOL. ET ŒCON. …) except the two title lines of p555 (ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ / ΜΑΞΙΜΟΥ ΤΟΥ ΟΜΟΛΟΓΗΤΟΥ: the CARD gives them, plate-seen)**; one Latin heading at p575 y 5705 (CENTENA ITERUM GNOSTICA CAPITA, whose Greek half Kraken kept at p575.51). No body line restored by hand (RESTORED-LINES not needed).
  FOOT? lines (p563, p571, p573 ×2, p595) = Greek manuscript glosses / sigla (apparatus), as caritate's.
- ⚠ **Scan defects found (plate-seen on the pages I opened: p555, 574, 575 foot, 578, 582, 593, 594, 596, 597, 598, 599, 600, 601; the rest judged only by witness mismatch counts and an ink-density screen — the image check will find more):**
  **p0582 (col. 1137) CLIPPED at the left margin: line openings of lines 1–52 damaged (53 witness rows, 10 clear fragments; the Greek column box is also ≈320 px narrower than its neighbours)** → `WITNESS-CLIPPED.md` (myriobiblos «(1137)»–«(1140)»), **appended to brief ct-007_009**; p0594 heavy ink / blotted left edge, lines ≈36–52 (25 witness rows); p0596 ink smear across the Greek column (19 rows); p0555 corner numerals and title heavy ink;
  right-edge smears probable on p0593, p0597, p0599 (not confirmed). p0574 and p0598 read clean on the plate (their witness rows are the witness's own page-head words and numerals).
- **Kraken artefacts to expect in the Greek:** first numeral of a century «αʹ.» read «ʹ.» (p555.05) or «[ʹ.» (p573.43, p575.13); inline editor's brackets `[r. …]`, `[Er. …]`, `[Re. …]`, `[unus Reg. …]` (24 brackets in the Greek; II.1 «[*deest* τὸ, μονὰς …]» with the Latin word *deest* inside); lone band letters A–D; Greek-column calls `(n)` that may key the 12 scholia.
- **Scaffolds** `kt-scaffold.py` WORKS entry added; `--checked`. **Chunks (12, page ends, ≈4 pages)** in `CHUNKS.tsv`: ct-001 555–558 (1,165 words) · 002 559–562 (1,297) · 003 563–566 (1,456) · 004 567–570 (1,364) · 005 571–574 (1,142) · 006 575–578 (1,582; Century II opens at its first page's foot) · 007 579–582 (1,418; **p582 clipped**) ·
  008 583–586 (1,467) · 009 587–590 (1,354) · 010 591–594 (1,549; p594 blotted) · 011 595–598 (1,528; p596 smeared) · 012 599–601:10 (845; II.100 end + the 12 scholia, no witness) = **16,167 Greek words**.
- **CARD** adapted from caritate's (two centuries, Century II heading, scholia, scan defects, bracket sigla); **GLOSSARY** = caritate's glossary file **plus a new § X with the caritate sweep rulings** (φαντασία image, ὀργή wrath / θυμός anger, πόνος hardship, φιλία friendship, ταπείνωσις lowliness, …): the caritate file itself never carried them (they live in that run's `SWEEP.md`).
- **Briefs** (3 chunks each, 4 briefs): `_briefs/ct-001_003.md` · `ct-004_006.md` · `ct-007_009.md` (+ the p0582 witness text) · `ct-010_012.md`.

## Burn
**≈16,170 Greek words × ≈340K tokens / 1,000 words (caritate's measured all-in) ≈ 5.5M tokens**, of which translation ≈0.8M (4 Opus briefs ≈0.2M each), sweep ≈0.2M, image check ≈0.9–1.0M (≈24 sheets, readers one at a time), apparatus ≈0.9M (5 Sonnet readers of ≈10 pages), English fixer ≈0.3M, build ≈0.4M, blind read ≈0.4M, plus coordinator work. Fewer Greek words than caritate (20,718 → ≈7M), same per-word cost.

## Step 1 — translation (Opus, 4 briefs, THREE AT A TIME). NOT LAUNCHED. Awaiting coordinator.

## Coordinator 2026-12-06 — launch
- Go: Wilson "opus go for maximus" on R1 + R2 (≈9–11M stated); this work's revised ≈5.5M sits inside it.
- Setup agent's calls ACCEPTED: GLOSSARY § X (caritate sweep rulings), p582 witness extract in ct-007_009, «SECOND CENTURY, OF GNOSTIC CHAPTERS» + T note.
- Step 1 (Opus, three at a time incl. the Computus scoping agent): ct-001_003 + ct-004_006 LAUNCHED; ct-007_009, ct-010_012 as slots free.
- ✅ ct-001_003 DONE: ct-001 1,165 → ≈1,424, 15 notes, 46 rows, cols 1084–1089, title + I.1–19; ct-002 1,297 → ≈1,686, 30 notes, 43 rows, cols 1092–1097, I.20–42 (mid); ct-003 1,456 → ≈1,744, 24 notes, 27 rows, cols 1100–1105, I.42–65 (mid).
  Numerals lost I.1, I.15, I.20 (by sequence); I.18 «τηʹ». Brackets: p0558.22 [τὴν αἰσθητὸν] (variant, T); p0563.30 [r. ἐνεργουμένοις] (variant, T). Least sure: I.7 «οὐκ ἤρνηται» construal; I.47 καταπαύει; I.20 «ὡς προστέτακται» (S unlocated).
  Negatives: I.48 Latin lacks «non», Greek kept (ἄναρχος); I.19 «μὴ μόνον» rests on «ψόνον» = μόνον; I.21 «μὴ φαινομένων» rests on φαινομένῳ» → -ων. None supplied, none dropped.
  SWEEP: ἔννοια notion / νόημα concept (card § Terms vs GLOSSARY § VIII conflict); ἔμφασις reflection, διάστασις interval, ὀντότης true being, ἵδρυσις establishment, λόγος «reason» in the triad, ὁ λόγος = Scripture «the word».
  Seam 002/003: κατ᾿ ἀρετὴν (foot of col. 1097) rendered at the head of ct-003 (T note).
- ct-007_009 LAUNCHED (sibling terms passed on; p0582 negatives: witness only).
- ✅ ct-004_006 DONE: ct-004 1,364 → ≈1,667, 21 notes, 41 rows, cols 1108–1113, I.65 (tail)–80 (mid); ct-005 1,142 → ≈1,415, 20 notes, 54 rows, cols 1116–1121, I.80–97 (mid); ct-006 1,582 → ≈1,927, 23 notes, 36 rows, cols 1124–1129, I.97–100 + SECOND CENTURY + II.1–13 (mid).
  Numerals: koppa (90s) systematically misread; 70, 71, 75, 85, 90–99 numbered by sequence, logged. Brackets ×8 (I.74 κατέσπευσεν followed; I.74 «[ , πτοήσεως. ν. πτήσεως]» unconstrued; I.85, 86, 87 [ἴσ. κτηθέντες], 91, 99 [Reg. θεωρητικῆς], II.1 [τὸ, μονὰς, i]).
  Foot note p0567.49 «Marg. Fr. τοῦ πρὸ τούτου κεφαλαίου σχόλιον…» (I.69 = scholion of I.68) → apparatus step.
  ⚑ **I.91 PLATE-READ by coordinator (p0574.01–02, col. 1121): Migne PRINTS «τῆς ἀληθείας οὖν ἁμαρτήσεται»; facing Latin «is a veritate nihil aberraverit».** οὖν = misprint for οὐχ (sense + Latin). English «will not miss the truth» + T note STANDS (caritate II.3 precedent); row = M (print), no [sic:] on a single scan.
  Least sure: I.100 ἁρμῶν «suited» (witness agrees; ἁρμόζων?); I.78 apposition. SWEEP: ἐνσωμάτωσις embodiment; ἀειδής invisible / ἀνείδεος formless; ὁ κατὰ Κύριον Λόγος «the Word, as Lord»; ὁ τοῦ Θεοῦ λόγος case (Scripture lower-case vs the Son).
- ct-010_012 LAUNCHED (told: never flip a negative in the English on sense alone; translate as given + row + T).
- ✅ ct-007_009 DONE: ct-007 1,418 → ≈1,832, 36 notes, 84 rows (52 p0582 openings from the witness), cols 1132–1137, II.13–30; ct-008 1,467 → ≈1,763, 31 notes, 39 rows, cols 1140–1145, II.30–49; ct-009 1,354 → ≈1,629, 34 notes, 37 rows, cols 1148–1153, II.49–67 (mid-word ὀρ-).
  p0582 (clipped): every negative stands on the visible plate; witness-only supplies to watch: **p0582.01 ἀψευδής** (privative; Latin starts at *Deus ostendit*) and p0582.07 Οὐκοῦν (= *igitur*). Numerals κζʹ–λʹ clipped (witness + Latin).
  ⚑ **II.63 PLATE-READ by coordinator (p0589, col. 1151): Kraken DROPPED a whole line after p0589.34: «φημι, καὶ τὸ πνεῦμα, καὶ τὸ πῦρ, καὶ τὸ πνεῦμα».** English de-bracketed («the water, I mean, and the spirit, and the fire, and the Holy Spirit»), note 24 + row rewritten; line in `raw/kraken/maximus-capita-theologica/RESTORED-LINES.tsv`. Build must restore it in the Greek.
  Brackets: p0579.28 [παρ᾿ αὐτῷ]; p0580.09 [ποιεῖσθαι, Er.]; p0580.35 [Er. συνετὸς]; p0589.50 «[ἀναγκαζόμενον» unclosed; p0590.35 φρυσσομένοις [r. φυσσωμένοις]. Least sure: II.64 λογισθὲν (Latin *ratione imbutum* → λογωθέν?); II.22 γεννητῶν read γενητῶν (Latin *creatum*); II.33 αὐτῷ for αὐτῇ; II.45 προσερχόμενον for προερχόμενον.
  SWEEP: λόγοι of law/prophets «principles» vs «words» (II.29); προσβολή «encounter» (knowing) vs glossary «assault»; περίστασις circumstance/distress; ἐνδημέω/ἀποδημέω/ἐκδημέω at home/abroad/away; θέσις/ἀφαίρεσις positions/removals; ἄγγελος «messenger» II.22–23.
- ✅ ct-010_012 DONE: ct-010 1,549 → ≈1,848, 30 notes, 55 rows (18 doubt = p0594 blot, witness + Latin), cols 1156–1161, II.67–80; ct-011 1,528 → ≈1,807, 26 notes, 78 rows, cols 1164–1169, II.80–95; ct-012 845 → ≈982, 21 notes, 59 rows, cols 1172–1176, II.95–100 + 12 ANONYMOUS SCHOLIA (sch. 3, 6 attack «Iconomachs» → post-Maximus; T note).
  Numerals: II.71, 77, 78, 90–99 by sequence. Brackets: p0592.32 [τεθεᾶσθαι]; p0593.09 νέῳ = νέωμα (Latin *novale*) + [νόημα]; p0596.44 «[κατὰ» unclosed. Calls (digits lost) at II.73, 89, 91. Sch. 9 siglum «Er.».
  Least sure: II.67 ποιότητα vs πιότητα (Latin *pinguedinem*); sch. 4 «Ἰρυδαϊός» → Ἰουδαῖός (or Ἰούδας); II.99 «ἀυδῇ» → αὐδᾷ. No negative supplied or dropped.
- **Translation total ≈0.90M** (0.207 + 0.251 + 0.239 + 0.202). 200 chapters + 12 scholia, in order.

## Step 2 — sweep (Sonnet, `SWEEP.md`: coordinator term rulings) LAUNCHED 2026-12-06
## Step 3 — image check: `kt-sheet` → **380 rows, 16 sheets** (316 word, 63 line, 1 MISSING). Brief `IMAGE-CHECK-BRIEF.md`. Readers ONE AT A TIME (Opus): A 001–005 LAUNCHED (beside the sweep); then B 006–010, C 011–016.
- ✅ Reader A (sheets 001–005, 120 slots): **R 70 · P 5 · M 6 · ? 39** (18 blotted, 9 breathing, 5 worn, 4 diaeresis-or-circumflex bars, 2 blot, 1 subscript).
  M: p0574.02 οὖν (= coordinator's I.91 read, confirmed); p0573.34 «πνευματικῶς» (Rom 7:14 -ός); p0571.14 εἶνυι; p0570.46 ὤμοῖς; p0558.02 ἀραδιούργητον; p0563.16 ἀπὺ.
  I.19 μόνον R; I.21 φαινομένων `?:worn_sort` (not -ῳ; Latin *minime conspicuis* agrees with the English: stands). p0569.14 numeral 76 «ος᾿» P (print convention). p0572.27 raised asterisk after καθαρὸν = note key → apparatus.
  **Sigla:** p0558.22 [unus Reg. τὴν αἰσθητὸν] (P: αἰσθητόν printed); p0563.30 [Fr. ἐνεργουμένοις]; p0569.02 [lego κατέσπευσεν ut est in Sixt.]; p0569.04–05 [alii Regii, πτοήσεως. Fr. πτήσεως]; p0573.06 [unus Reg. εὐμίμητον]; p0573.16 [unus Reg. γενναιότητος] (u); p0573.20 [ἴσ. κτηθέντες, primam nacti incorruptionem]; p0574.03 [unus Reg. ὅλως].
  **New damaged pages:** right-edge smears p0557, p0563, p0567 (heavy); left-edge blots p0562, p0574. Diaeresis can print as a circumflex-like bar on this scan → `?`, never M.
  Reader B (006–010) LAUNCHED with these additions.
- ✅ Sweep DONE (Sonnet): ≈40 edits — thou/thee for Greek singulars (I.17, 30, 65, 72, 79; II.35, 36, 40, 55, 64, 66, 98, 99); προσβολή «encounter» throughout (all instances are the knowing sense; no «assault» occurs); κατανόησις, ἵδρυσις, λῆξις «lot», δικαιώματα «statutes», μονάς lower case, πόνος hardship (sch. 1); 7 duplicate S/P notes → cross-references; I.91 n14 rewritten (Migne prints οὖν, plate-settled); bracket notes open «Migne prints …».
  **Seam 009/010 fixed:** «right» (ὀρ-|θήν) was rendered twice and the verb προχέουσι nowhere → «pour forth the pious and right» once, end of ct-009.
  Left for Wilson/coordinator: I.100 and II.10 ὁ τοῦ Θεοῦ λόγος lower case «the word of God» (Son or Scripture: ambiguous, translators' lower case kept); I.97 «the Word» for lower-case λόγου (context). No [?] in any English.
- ✅ Reader B (sheets 006–010, 120 slots): **R 54 · P 3 · M 1 · ? 62** (44 `?:clipped_scan` on p0582; p0582.01 ἀψευδής: only «-ὴς» visible, privative in the cut margin → witness only).
  II.45 προσερχόμενον R. II.22 γεννητῶν printed (P; coordinator: Byzantine spelling for γενητῶν, English «things that have come to be» stands). I.100 ἁρμῶν printed (P, participle of ἁρμόω). II.33 αὐτῇ/αὐτῷ `?:blotted`. M: p0585.10 Πίνε (accent only).
  **Sigla:** p0575.27 [unus Reg. θεωρητικῆς]; p0575.52 [deest τὸ, μονὰς, in tribus Regiis]; p0579.28 [unus Reg. παρ᾿ αὐτῷ]; p0580.09 [duo Regii, ποιεῖσθαι, ut et Fr.]; p0580.35 [Regii quidam et Fr. συνετὸς] («Er.» = Fr.).
  Asterisk note p0575.26 συνεχῶς* → foot: «* Unus Reg. σαφῶς· alter, συχνῶς, quæ et videatur melior lectio.» Note keys seen: (b) p0579, (8) (a) p0581, (9) p0582.29, (10) p0586.39, (11) p0587 → apparatus. p0586.29 «Σ» = band letter C.
  New blots: p0574 l.46, p0575 l.37, p0576 l.46–56, p0577 l.35–41, p0583 l.39.
  Reader C (011–016) LAUNCHED.
## R2 Computus — scoping DONE (bfaf5370), BLOCKED on figures: 3 decisions put to Wilson 2026-12-06 (PG figure port; continuation list labelled; go ≈5.1–5.6M). See translate/maximus-computus/RUN.md.
