# Maximus the Confessor, *Capita de caritate* (PG 90, cols 960–1080): blind read brief (2026-11-29)

Adapted from `MAXIMUS-LIBER-ASCETICUS-BLIND-READ-BRIEF.md`. You are one of three blind readers: **R1 = chunks 0001–0005 (prologue, I.1–100, II.1–41), R2 = 0006–0010 (II.41–100, III.1–71), R3 = 0011–0015 (III.72–100, IV.1–100, the fifty anonymous scholia)**.
Work key `maximus-confessor-capita-de-caritate`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a witness only): `src/pg-latin/<key>/NNNN.md` · English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, lines restored from the plate, 676 doubtful readings looked up on the plate image; four columns of our only scan clip the line openings (supplied from the myriobiblos
transcription) and many have ink along the right edge). Five Opus translators, a consistency sweep, then a fixer who brought the English back to the plate, the witness and the editor's notes. The English passes every mechanical check.
**Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: four hundred short chapters on love (agapē) in four centuries, with a prologue to Elpidius: love of God and neighbour, the passions and the thoughts, the demons, the three parts of the soul (rational / incensive / desiring), dispassion, pure prayer,
knowledge and contemplation, the use of things and of concepts; then fifty anonymous scholia keyed by the numbers (1)–(50) in the chapters. **Every chapter is a compressed antithesis: a single dropped or added negative reverses it.** Traps: the pairs (love / hatred, pleasure / pain,
things / concepts, the passionate / dispassionate, the practical / the contemplative, «the one … the other»), which part of the soul does what, «not … but», conditionals («if … not»), and rhetorical questions.

## The Latin is NOT the text
The facing Latin is learned and paraphrastic: it expands, supplies verbs, and sometimes reads a different word.
**A Greek/Latin disagreement is not a finding on its own**: the English follows the Greek. Report it only where the English
departs from the Greek.

## The Greek file is close to the plate, and differs from it in known ways
- Migne's misprints are KEPT in the text on purpose; the English follows the sense. No `[sic:]` marks are set; the M rows of Migne's misprints are listed on the cruces page. Where the English reads a conjecture against Migne's text, its note says "Migne prints X (confirmed on the plate)": not a finding unless the conjecture itself reverses the sense. A Greek word that does not parse may be Migne's misprint: say so and propose the sense only if the sentence demands it.
- `[n: …]` in the Greek is Migne's variant (`[n: al. ins. γάρ.]`). Not a finding. `[b: X]` band letters, `[NNNN]`
  column anchors and ⟦p⟧/⟦s⟧ markers: not findings. ⟨…⟩ in the English = words supplied where the plate lost them; report
  one only if it reverses or distorts the sense. `[?]` = a doubtful reading the translator flagged.
- To check the plate: the chunk's pages are in `src/greek/<key>/manifest.json` (`pdfPages`). Page image:
  `raw/kraken/maximus-capita-caritate/pages/p-NNNN.png` (pages 493–553; 600 dpi; the Greek column is LEFT on even pdf pages, RIGHT on odd). Crop with
  `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/cc-<R#>.png')"` and Read it.
  **One crop at a time; write your finding; move on.** A finding about the Greek text itself must be plate-read.

- **Clipped columns 977 (p0502), 1001 (p0514), 1005 (p0516), 1033 (p0530)**: line openings not on our scan (supplied from the witness). **Ink along the right edge** of many odd pages. A finding there may not be plate-readable: say "file only (clipped/blotted)".

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your
  findings are written.** You may check a finding against `cruces.md` AFTER you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: ἀγάπη love; ὀργή wrath / θυμός anger; τὸ λογιστικόν / τὸ λογικόν the rational part, τὸ θυμικόν the incensive part, τὸ ἐπιθυμητικόν the desiring part; φαντασία image; φιλία friendship; πόνος hardship / ὀδύνη pain; κακοπάθεια affliction;
  φιλαργυρία love of money / πλεονεξία covetousness; ἀκτημοσύνη non-possession; ταπείνωσις lowliness / ταπεινοφροσύνη humility; παρρησία boldness; ἡσυχία stillness; σωφροσύνη temperance (chastity at II.18, IV.96, T-noted); ἀπάθεια dispassion; λογισμός thought;
  νόημα concept / πρᾶγμα thing; ἔννοια notion; γνῶσις knowledge; θεωρία contemplation; thou for a Greek singular, you for a plural.
- **Migne's square brackets** are the editor's apparatus set into the Greek, with Latin sigla naming witnesses («[Fr. X]», «[edit. X]», «[Duo Regii X]», «[unus Reg. X]», «[Calecas X]» …): the English follows the printed word, the bracket is in a T note. Not findings unless the English follows a bracket elsewhere or a note misstates it.
- The numerals (1)–(50) in the Greek key the anonymous scholia (T note at the scholia heading): not note calls to report.
- Known and noted: II.3 Migne παραφρονεῖν, English «despise» (T); III.48 Migne τόπον, English «hardship» (πόνον, T); IV.35 Migne «οὐ οὐράνιος», English «heavenly» (ὁ, T) and «your» (Matthew; Migne ἡμῶν, T); III.28 ἀλλήλαις «on others» (T); IV.3 «when» (letter under ink, T);
  the clipped-page negatives II.49, II.50, II.63, II.66 confirmed by the witness, II.62 «cannot» required by the Greek; scholion 49 «Cedonius» (blotted first letter, T).
- Chapters follow Migne's numbering (lost numerals restored by sequence).

## What to hunt, in order of yield
1. **Polarity.** οὐ / οὐκ / οὐχ / μή / οὐδέ / μηδέ / οὐδείς / μηδείς / οὔτε / μήτε / χωρίς / ἄνευ / εἰ μή / πλήν dropped or
   added; a negative moved to the wrong clause; οὐ μόνον… ἀλλὰ καί flattened; a privative (ἀ-) word rendered positively.
   **Check every negative in the Greek of your range against the English.**
2. **Who does what:** speaker and addressee in every nested speech; which person a pronoun or a participle belongs to;
   active vs passive; who gives, who takes, who is cured, who dies.
3. **Mis-parsed grammar:** participles and genitive absolutes attached to the wrong subject; ὡς / ἵνα / ὥστε / ὅτι / εἰ
   clauses inverted; a question rendered as a statement or the reverse (Greek ; is the question mark).
4. **Missing or added text:** a clause or sentence present in one and not the other. Count sentences per paragraph.
5. **Numbers and wrong terms:** a figure changed; a fixed term varied; a place or office rendered so as to change the story.

## Report: `data/briefs/MAXIMUS-CAPITA-CARITATE-BLIND-READ-<R#>.md`
For each finding: **century.chapter and column (and band)**; **class (1–5)**; **the Greek** exact (say "plate-read" or "file only"); **the Latin**, if it bears on the point;
**the English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text; **why** (1–2 lines); **confidence** (certain / probable);
**already in the cruces?** (checked AFTER).

Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone
cannot be told apart from one whose writer never read. **If you open a page image and it does not display, say so; never report a plate reading you did not see.** Open plates
sparingly (only to settle a finding): the session's image budget is shared.

Read every chapter. Do not stop early. Write the report file progressively (header first, then each finding as you confirm it).

## Cases to judge for yourself (each either way: keep / change)
- **R1:** I.1–4 (the definition of love and its chain of causes: which begets which); I.13 «cannot but love»; I.25 (γνώμη, the editor's preference); I.35 «blameworthy passion»; I.56 οὐ (witness ὁ); I.68 «μή ποτε μὴ φέρων»; I.71; I.88; II.3; II.7 (no article).
- **R2:** II.49–50 (not loving ≠ hating: the middle position), II.62–66 (clipped page: the negatives), II.69; II.78 (the misuse of concepts); III.24 (a lost ἀλλ᾿? the Latin); III.28; III.37 μή (witness omits); III.48 τόπον/πόνον; III.54; III.60 αὐτόν.
- **R3:** III.88 «both manners alike refuse to let the thoughts linger»; III.91 ἀμυνόμενον; IV.3; IV.17 statement vs question; IV.30; IV.35; IV.67 οὐ (witness omits); IV.82; IV.92 «Οὐκ ἄρα οὖν οὐδέ»; the scholia: 17, 24, 30 («bare knowledge does not lead away … but that which has suffered love does»), 34, 40.
Everywhere else: **every negative** against the English.
