# Maximus the Confessor, *Liber asceticus* (PG 90, cols 911–956): blind read brief (2026-11-28)

Adapted from `MAXIMUS-ORATIO-DOMINICA-BLIND-READ-BRIEF.md`. You are one of two blind readers: **R1 = chunks 0001–0003 (§1–29), R2 = 0004–0006 (§30–45 and the Photius excerpt)**.
Work key `maximus-confessor-liber-asceticus`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a witness only): `src/pg-latin/<key>/NNNN.md` ·
English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, lines restored from the plate, 358 doubtful readings looked up on the plate image; in six columns ink damage in our only scan
hides line openings or ends, supplied from the sense, the Septuagint and the facing Latin). Three Opus translators, a consistency sweep, then a fixer who brought the English back to the plate and to Migne's editor's notes.
The English passes every mechanical check. **Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: a dialogue in forty-five numbered sections. A brother asks an old man about the aim of the Lord's becoming man, how to keep the commandments (love of enemies; the one who imitates the Lord),
how to pray unceasingly, the war with the demons through the passions (pleasure and pain, the thoughts); then the old man's long lament over «us» and call to compunction, a catena of the prophets and Paul.
Traps: **who speaks** (brother / old man, and the prophets quoted inside the old man's speech: «I», «you», «they»); **commands vs prohibitions** in the quoted Scripture; the pairs (pleasure / pain, love / hatred,
the flesh / the Spirit, «we» who do not vs the saints who did); rhetorical questions in the lament (Greek ; is the question mark).

## The Latin is NOT the text
The facing Latin is learned and paraphrastic: it expands, supplies verbs, and sometimes reads a different word.
**A Greek/Latin disagreement is not a finding on its own**: the English follows the Greek. Report it only where the English
departs from the Greek.

## The Greek file is close to the plate, and differs from it in known ways
- Migne's misprints are KEPT in the text on purpose; the English follows the sense. No `[sic:]` marks are set; 17 of Migne's misprints are listed on the cruces page. Where the English reads a conjecture against Migne's text, its note says "Migne prints X (confirmed on the plate)": not a finding unless the conjecture itself reverses the sense. A Greek word that does not parse may be Migne's misprint: say so and propose the sense only if the sentence demands it.
- `[n: …]` in the Greek is Migne's variant (`[n: al. ins. γάρ.]`). Not a finding. `[b: X]` band letters, `[NNNN]`
  column anchors and ⟦p⟧/⟦s⟧ markers: not findings. ⟨…⟩ in the English = words supplied where the plate lost them; report
  one only if it reverses or distorts the sense. `[?]` = a doubtful reading the translator flagged.
- To check the plate: the chunk's pages are in `src/greek/<key>/manifest.json` (`pdfPages`). Page image:
  `raw/kraken/maximus-liber-asceticus/pages/p-NNNN.png` (pages 459–472 and 483–492 — pdf 473–482 are a duplicate scan, never used; 600 dpi; the Greek column is LEFT on even pdf pages, RIGHT on odd). Crop with
  `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/la-<R#>.png')"` and Read it.
  **One crop at a time; write your finding; move on.** A finding about the Greek text itself must be plate-read.

- **Ink-blotted columns (our only scan):** 912 (p0459, line ends), 941 (p0484, openings), 945 (p0486 top), 949 (p0488, openings, mostly legible), 953 (p0490, openings), 956 (p0491, line ends): the hidden letters are supplied. A finding there may not be plate-readable: say "file only (blotted)".

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your
  findings are written.** You may check a finding against `cruces.md` AFTER you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: ἀπάθεια dispassion / ἀπαθής dispassionate; λογισμός thought («reasoning» for the faculty, T-noted); κατάνυξις compunction; πένθος mourning; ἐγκράτεια self-control; ὑπομονή patience; ταπεινοφροσύνη humility;
  ἀκηδία listlessness; κενοδοξία vainglory; φιλαυτία self-love; ἐνανθρώπησις becoming man; σκοπός aim; ὁ γέρων the old man; ὁ ἀδελφός the brother («brothers», not «brethren»); νόημα concept; ἀνομία iniquity;
  ἀδικία unrighteousness; πολίτευμα citizenship; βασιλεία οὐρανῶν «the kingdom of the heavens»; thou for a Greek singular, you for a plural.
- **Migne's square brackets** are his apparatus set into the Greek, with sigla («[Fr. X]», «[al. X]», «[ἄλλ. X]», «[Fr. alterque M. X]», «[Sixt. X]» …): the English follows the printed word, the bracket is in a T note;
  «[al. τῷ Θεῷ]» is given in the English as «[God]». p0460: Migne brackets a whole doubled question-and-answer with no siglum (T note). Not findings unless the English follows a bracket elsewhere or a note misstates it.
- Known and noted: la-003 «receives nothing beyond the rod» (the editor's note (c) keeps ῥάβδον); p0484.44 printed ἀνοίσω followed; p0488.50 printed aorist «I declared» (LXX future, T); p0490.46 Migne σεαυτόν, English «himself» (T);
  p0488.40 Migne Ἰσραήλ, English «Jezreel» (T); p0487.54 Migne ἔτι, English «for» (ὅτι, T); the Latin's extra clause at p0485/0486 is not in the Greek (T); §15, §25, §37 numerals lost or blotted, numbered by sequence.
- Sections follow Migne's (1–45).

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

## Report: `data/briefs/MAXIMUS-LIBER-ASCETICUS-BLIND-READ-<R#>.md`
For each finding: **section and column (and band)**; **class (1–5)**; **the Greek** exact (say "plate-read" or "file only"); **the Latin**, if it bears on the point;
**the English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text; **why** (1–2 lines); **confidence** (certain / probable);
**already in the cruces?** (checked AFTER).

Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone
cannot be told apart from one whose writer never read. **If you open a page image and it does not display, say so; never report a plate reading you did not see.** Open plates
sparingly (only to settle a finding): the session's image budget is shared.

Read every chapter. Do not stop early. Write the report file progressively (header first, then each finding as you confirm it).

## Cases to judge for yourself (each either way: keep / change)
- **R1:** §1 the aim of the becoming man (what he did, and why: who is saved from what); §2–5 the commandments and the one who imitates the Lord; the love of enemies (§6–10: «it is impossible that they should not ward off»,
  «it is possible not to turn away», «able not to be worked upon»: the double negatives); §11–19 the passions, the thoughts and the demons; §19–24 unceasing prayer (how one who works and reads and serves can pray without ceasing);
  §25 the rod (editor's note); §26–29 the lament begins.
- **R2:** §30–35 the lament (who is accused of what: «we» vs the saints; the Isaiah, Jeremiah, Ezekiel quotations: speaker and addressee); §36–40 the Isaiah 1 catena (p0484: blotted openings); §41–44 the prayers of confession
  (Dan 3; «Μὴ οὐκ»; «οὐ παρόψει»); §45 the exhortation and the doxology; the Photius excerpt (who praises what, and for whom the discourse is useful; the one reservation about Attic diction: «ἔσθ᾿ ὅπη … οὐ προκρίνει»).
Everywhere else: **every negative** against the English.
