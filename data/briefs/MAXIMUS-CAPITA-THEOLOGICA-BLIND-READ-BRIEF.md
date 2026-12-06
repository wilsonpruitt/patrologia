# Maximus the Confessor, *Capita theologica et oeconomica* (PG 90, cols 1083–1176): blind read brief (2026-12-06)

Adapted from `MAXIMUS-CAPITA-CARITATE-BLIND-READ-BRIEF.md`. You are one of three blind readers: **R1 = chunks 0001–0004 (title, I.1 → about I.75), R2 = 0005–0008 (about I.76 → about II.49), R3 = 0009–0012 (about II.49 → II.100, the twelve anonymous scholia)** — the exact seams are where the chunk files break.
Work key `maximus-confessor-capita-theologica`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a witness only): `src/pg-latin/<key>/NNNN.md` · English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, one line restored from the plate (II.63), 380 doubtful readings looked up on the plate image; one column of our only scan (1137, p0582) clips the line openings (supplied from the myriobiblos
transcription) and fifteen have ink along an edge). Four Opus translators, a consistency sweep, then a fixer who brought the English back to the plate, the witness and the editor's notes. The English passes every mechanical check.
**Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: two hundred chapters in two centuries ("gnostic chapters") on God and the Word's incarnate economy: God beyond being and intellection, the ages and the sabbaths, the ascent of the mind through practice and contemplation to theology, the Word's "becoming flesh" in the virtues and in Scripture, the Transfiguration,
the flesh and the letter vs the spirit; many chapters are Mark the Monk's (Migne's notes say so). Then twelve anonymous scholia keyed by the numbers (1)–(12) in the chapters (the call for scholion 4, at I.75, is misprinted «(3)»).
**Every chapter is a compressed antithesis or a paradox (God is "not" being, "beyond" intellection; the Word is "not" circumscribed): a single dropped or added negative, or a lost ὑπέρ / ἀ-privative, reverses it.** Traps: «οὐ … ἀλλά», «ὑπέρ» (beyond) vs «κατά», apophatic predicates (ἀνείδεος, ἀειδής, ἀπερίγραπτος…), «the one … the other», the letter / the spirit, flesh / Word, conditionals, rhetorical questions.

## The Latin is NOT the text
The facing Latin is learned and paraphrastic. **A Greek/Latin disagreement is not a finding on its own**: the English follows the Greek. Report it only where the English departs from the Greek.

## The Greek file is close to the plate, and differs from it in known ways
- Migne's misprints are KEPT in the text on purpose; the English follows the sense. No `[sic:]`. The sixteen M rows are listed on the cruces page. Where the English reads a conjecture against Migne's text, its note says "Migne prints X": not a finding unless the conjecture itself reverses the sense.
- `[b: X]` band letters, `[NNNN]` column anchors and ⟦p⟧/⟦s⟧ markers: not findings. `[?]` none expected.
- To check the plate: the chunk's pages are in `src/greek/<key>/manifest.json`. Page image: `raw/kraken/maximus-capita-theologica/pages/p-NNNN.png` (pages 555–601; Greek column LEFT on even pdf pages, RIGHT on odd). Crop with
  `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/claude-501/s/917484470022/scratchpad/ct-<R#>.png')"` and Read it. **One crop at a time; write your finding; move on.** A finding about the Greek text itself must be plate-read.
- **Clipped column 1137 (p0582)**; **ink along an edge**: 1088, 1097, 1100, 1108, 1121, 1124, 1128, 1140, 1148, 1160, 1161, 1164, 1165, 1168, 1172. A finding there may not be plate-readable: say "file only (clipped/blotted)".

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your findings are written.** You may check a finding against `cruces.md` AFTER you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: ἔννοια notion / νόημα concept; νόησις intellection; προσβολή encounter (knowing) / assault (ascetic); λόγος/λόγοι principle(s) (of beings etc.), ὁ Λόγος the Word; ὀντότης true being; ἐπιστήμη science; σύνεσις intelligence; ἀπάθεια dispassion; γνῶσις knowledge; θεωρία contemplation; νοῦς mind; λογισμός thought; δικαιώματα statutes; λῆξις lot; μονάς monad; Τριάς Triad; ἀειδής invisible; ἀνείδεος formless; σαββατισμός sabbath-rest; ὑπόστασις hypostasis; δυνάμει / ἐνεργείᾳ in potency / in act; thou for a Greek singular, you for a plural.
- **Migne's square brackets** are the editor's apparatus set into the Greek, with Latin sigla («[Fr. X]», «[unus Reg. X]», «[deest τό, μονάς, in tribus Regiis]», «[lego κατέσπευσεν ut est in Sixt.]» …): the English follows the printed word, the bracket is in a T note. Not findings unless the English follows a bracket or a note misstates it.
- The numerals (1)–(12) in the Greek key the scholia: not note calls to report.
- Known and noted: I.74 «rested» (printed κατέπαυσεν; the bracket prefers κατέσπευσεν; T); I.91 «will not miss the truth» (Migne prints οὖν, a misprint for οὐχ; T); II.22 γεννητῶν read as γενητῶν (T); II.27 «God raised us up together» (fixed); II.63 the restored line; II.64 λογισθέν/λογωθέν (T); II.99 ἀυδῇ (T); I.89 πνευματικῶς (T); **I.100 and II.10 «the word of God» lower case** — left for Wilson: report only if the Greek makes one reading impossible.
- Chapters follow Migne's numbering.

## What to hunt, in order of yield
1. **Polarity.** οὐ / οὐκ / οὐχ / μή / οὐδέ / μηδέ / οὐδείς / μηδείς / οὔτε / μήτε / χωρίς / ἄνευ / εἰ μή / πλήν dropped or added; a negative moved to the wrong clause; οὐ μόνον… ἀλλὰ καί flattened; **a privative (ἀ-) word or ὑπέρ rendered positively**. **Check every negative and every privative in the Greek of your range against the English.**
2. **Who does what:** God / the Word / the mind / the soul as subject; which noun a pronoun or a participle belongs to; active vs passive.
3. **Mis-parsed grammar:** participles and genitive absolutes attached to the wrong subject; ὡς / ἵνα / ὥστε / ὅτι / εἰ clauses inverted; a question rendered as a statement or the reverse (Greek ; is the question mark).
4. **Missing or added text:** a clause or sentence present in one and not the other. Count sentences per paragraph.
5. **Numbers and wrong terms:** a figure changed (the ages, the sabbaths, sixth / seventh / eighth day); a fixed term varied.

## Report: `data/briefs/MAXIMUS-CAPITA-THEOLOGICA-BLIND-READ-<R#>.md`
For each finding: **century.chapter and column (and band)**; **class (1–5)**; **the Greek** exact (say "plate-read" or "file only"); **the Latin**, if it bears; **the English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text; **why** (1–2 lines); **confidence** (certain / probable); **already in the cruces?** (checked AFTER).

Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone cannot be told apart from one whose writer never read. Open plates sparingly (only to settle a finding).
Read every chapter. Do not stop early. Write the report file progressively (header first, then each finding as you confirm it).

## Cases to judge for yourself (each either way: keep / change)
- **R1:** I.1–10 (God "not" being / "beyond": every apophatic predicate); I.6 «οὔτε … οὔτε»; I.20 (scholion 1's chapter); I.35 ὑπόστασις (the editor's gloss σύστασις); I.47; I.51–60 (the sabbaths); I.67 «the Word living from the dead»; I.74 «rested».
- **R2:** I.81 ἀξίωμα (scholion 5); I.84 ἀειδῆ; I.91 (the οὖν/οὐχ: does the English follow the sense the T note claims?); I.97–100 (I.100 «the word of God»); II.10; II.13; II.22; II.26–30 (the clipped page: II.26 ἀψευδής rests on the witness alone); II.31 περιγραφόμενον; II.37–39 «the word becomes flesh».
- **R3:** II.54 («the word acts as priest»); II.60 («The Word of God is called flesh»); II.63–64; II.66 vs II.67–69 (lower-case «word» vs «Word»); II.80 οὐ μόνον (blotted p0594, Latin *nedum*); II.90 οὐ (under a smear); II.95 (Migne's «;»: statement); II.99; the scholia 1–12 (who glosses what).
Everywhere else: **every negative** against the English.
