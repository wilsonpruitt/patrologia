# Maximus the Confessor, *Expositio orationis dominicae* (PG 90, cols 872–909): blind read brief (2026-11-28)

Adapted from `MAXIMUS-QUAESTIONES-DUBIA-BLIND-READ-BRIEF.md`. You are one of two blind readers: **R1 = chunks 0001–0003 (prologue, the seven mysteries, «Our Father», «Hallowed», «Thy kingdom come»),
R2 = 0004–0006 (kingdom (cont.), «Thy will be done», «daily bread», «Forgive us», «Lead us not», the recapitulation, the eight scholia)**.
Work key `maximus-confessor-expositio-orationis-dominicae`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a witness only): `src/pg-latin/<key>/NNNN.md` ·
English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, two lost lines restored from the plate, 250 doubtful readings looked up on the plate
image; in two columns, 877 and 881, our only scan clips the line openings, which come from another transcription). Three Opus translators, a consistency sweep, then a fixer who brought the English back to the plate
and to Migne's editor's notes. The English passes every mechanical check. **Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: a brief exposition of the Our Father for a «lover of Christ»: the Prayer contains seven mysteries (theology, adoption by grace, equality of honour with the angels, participation in eternal life,
the restoration of nature, the abolition of the law of sin, the overthrow of the tyranny of the evil one), worked out petition by petition: the Father and the Son and the Spirit; hallowing the name by mortifying
desire; the kingdom as meekness (the Spirit) and dispassion; the Greek and Jewish accounts overcome; the will of God and the passions; the daily bread (the bread of life vs the bread for the day); forgiveness
of debts and the passions (God forgives as we forgive); temptation (voluntary / involuntary) and the evil one. Traps: **the pairs** (voluntary / involuntary temptation, pleasure / pain, anger / desire, nature / inclination,
the bread for the coming age / the bread for the day) — **a swap reverses the argument**; who prays and who is prayed to; the Trinitarian contrasts (monad / triad, unity without confusion, distinction without division);
rhetorical questions.

## The Latin is NOT the text
The facing Latin is learned and paraphrastic: it expands, supplies verbs, and sometimes reads a different word.
**A Greek/Latin disagreement is not a finding on its own**: the English follows the Greek. Report it only where the English
departs from the Greek.

## The Greek file is close to the plate, and differs from it in known ways
- Migne's misprints are KEPT in the text on purpose; the English follows the sense. No `[sic:]` marks are set; 21 of Migne's misprints are listed on the cruces page. Where the English reads a conjecture against Migne's text, its note says "Migne prints X (confirmed on the plate)": not a finding unless the conjecture itself reverses the sense. A Greek word that does not parse may be Migne's misprint: say so and propose the sense only if the sentence demands it.
- `[n: …]` in the Greek is Migne's variant (`[n: al. ins. γάρ.]`). Not a finding. `[b: X]` band letters, `[NNNN]`
  column anchors and ⟦p⟧/⟦s⟧ markers: not findings. ⟨…⟩ in the English = words supplied where the plate lost them; report
  one only if it reverses or distorts the sense. `[?]` = a doubtful reading the translator flagged.
- To check the plate: the chunk's pages are in `src/greek/<key>/manifest.json` (`pdfPages`). Page image:
  `raw/kraken/maximus-oratio-dominica/pages/p-NNNN.png` (pages 439–458; 600 dpi; the Greek column is LEFT on even pdf pages, RIGHT on odd). Crop with
  `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/od-<R#>.png')"` and Read it.
  **One crop at a time; write your finding; move on.** A finding about the Greek text itself must be plate-read.

- **Columns 877 (p0442) and 881 (p0444): the line openings are not on our scan** (clipped); they come from the myriobiblos transcription. A finding there cannot be plate-read: say "file only (clipped column)".

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your
  findings are written.** You may check a finding against `cruces.md` AFTER you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: the seven mysteries' fixed English (above); κένωσις self-emptying; ἀπάθεια dispassion, ἀπαθής dispassionate (impassible of God), ἀπαθῶς dispassionately; ἐπιούσιος «daily» (the T note gives Maximus's reading),
  ἐφήμερος «day-to-day», ὁ πρὸς ἡμέραν ἄρτος «the bread for the day»; ἔννοια notion, νόημα concept; εὐχή vow / προσευχή prayer; ἁγιασμός hallowing; πρᾶος meek; γνώμη inclination; προαίρεσις choice; θυμός anger, ἐπιθυμία desire;
  λόγος «account» for the Greek / Jewish λόγος; δικαιοσύνη righteousness (Mt 6:33) / justice; ἀϊδίου ζωῆς «eternal life»; thou for a Greek singular.
- **Migne's square brackets** are his apparatus set into the Greek, with Latin sigla («[Cat. X]», «[Fr. X]», «[Venet. X]», «[Ven. et Fr. X]», «[alter codex X]», «[marg. X]» …): the English follows the printed word,
  the bracket is in a T note; two «[marg. … δηλονότι]» glosses are given in the English in [ ]. The two parentheses «(Marg. Ἑλληνικὸς λόγος)», «(Marg. ὁ Ἰουδαϊκὸς λόγος)» (col. 892) are marginal glosses kept out of the English. Not findings unless the English follows a bracket elsewhere or a note misstates it.
- Known and noted: p0442.02 «in God» (σὺν Θεῷ is a bracket variant); **p0449.29 Migne prints οὐχ ὃν, the English reads the participle ὂν** (T); ἀνθύπαρκτος (misprint for αὐθύπαρκτος); p0453.33 «the same acquisition» as printed;
  **p0454.11 μὴ φυλάττων: the μή is printed** (the Latin reads it positively); the editor's note (n): a passage on the daily bread (od-005) came from the Catena and he doubts it is Maximus's; the scholia carry their sources («Fr.» etc.).
- Paragraphs follow Migne's.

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

## Report: `data/briefs/MAXIMUS-ORATIO-DOMINICA-BLIND-READ-<R#>.md`
For each finding: **petition / passage and column (and band)**; **class (1–5)**; **the Greek** exact (say "plate-read" or "file only"); **the Latin**, if it bears on the point;
**the English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text; **why** (1–2 lines); **confidence** (certain / probable);
**already in the cruces?** (checked AFTER).

Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone
cannot be told apart from one whose writer never read. **If you open a page image and it does not display, say so; never report a plate reading you did not see.** Open plates
sparingly (only to settle a finding): the session's image budget is shared.

Read every chapter. Do not stop early. Write the report file progressively (header first, then each finding as you confirm it).

## Cases to judge for yourself (each either way: keep / change)
- **R1:** the seven mysteries in the prologue list and each later recall (none swapped or dropped); the Trinitarian paragraphs (od-002: the Monad and Triad, «Οὐ … οὔτε … Οὐκ ἦρκται … μήτε … μήτε», «ἀλλ᾿ οὐ μετ᾿ αὐτὸν … ὕστερον»);
  od-001 «μηδὲ … τὸ σύνολον» (not shaken at all, even toward his crucifiers); od-003 the meek inherit the earth (οὐκ ἐπηγγείλατο: God did not promise THIS earth); the kingdom as dispassion.
- **R2:** od-004 «οὐκ ὂν νοῦς καὶ Λόγος καὶ Πνεῦμα» (Migne ὃν); the Greek and Jewish accounts (polyarchy / monarchy); «Thy will be done» (anger and desire subjected to reason); od-005 the two loaves; **p0454.11 μὴ φυλάττων**;
  God forgives dispassionately as we forgive; od-006 voluntary vs involuntary temptation (which we pray to avoid, which we accept); «deliver us from the evil one»; p0456.26 οὐ βουλόμεθα; scholia 1–8 (scholion 7 on justice: as we to one another, God to us).
Everywhere else: **every negative** against the English.
