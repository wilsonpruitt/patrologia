# Maximus the Confessor, *Acta* (PG 90, cols 109–222): blind read brief (2026-12-07)

Adapted from `MAXIMUS-CAPITA-THEOLOGICA-BLIND-READ-BRIEF.md`. You are one of four blind readers:
**R1 = chunks 0001–0005** (the account of the trial §§1–15, the letter to Anastasius, Anastasius's covering letter to the monks of Calaris [Latin], the Dispute at Bizya to about §10),
**R2 = 0006–0010** (the Dispute to its end, §33; the Latin doxology and the opening of the letter of Anastasius the apocrisiarius to Theodosius of Gangra [Latin]),
**R3 = 0011–0015** (the letter to Theodosius §§ ~V–XVI [Latin], the Greek fragments of Hippolytus 17.–24., §§ XXV–XXXII [Latin]),
**R4 = 0016–0020** (the *Hypomnesticon* of Theodosius of Gangra I–IX [Latin], the piece against the Constantinopolitans and the two liturgical offices [Greek]).
Work key `maximus-confessor-acta`. Source: `src/greek/<key>/NNNN.md` — **Greek in chunks 0001–0003, 0005–0009, 0013, 0019–0020; Migne's LATIN column (the text itself) in the Latin-only
chunks 0004, 0010, 0011, 0012, 0014, 0015, 0016, 0017, 0018** · the facing Latin of the Greek chunks (archive.org OCR, a witness only): `src/pg-latin/<key>/NNNN.md` · English:
`src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, 549 doubtful readings looked up on the plate image, twice where needed, against a
second copy); the Latin-only pieces are our OCR of Migne's Latin column, column tops and feet restored from the plate, 965 doubtful readings looked up on the plate; Migne's foot notes
were read off every page. Seven Opus translators, a consistency sweep, a fixer who brought the English back to the plate and the notes. The English passes every mechanical check.
**Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: the dossier of Maximus's trial and exile (655–662). **The trial and the Dispute are dialogue**: accusations, denials, oaths, threats, sarcasm and rhetorical
questions, turn by turn (speaker labels MAXIMUS. / THEODOSIUS. etc. in the Dispute; turns inside the narrative in the account of the trial). **Who says what to whom, and whether a
speaker affirms or denies, is the meaning.** Traps: «οὐ … ἀλλά»; a denial heard as an admission («I did not say …»); an oath formula; a rhetorical question («Is it not …?») made a
statement; «you» singular vs plural (thou/you); the one will / two wills, one operation / two operations (a single number reversed reverses the doctrine); the Typos / the Ekthesis;
who exiled whom, who was mutilated (tongue, right hand), where (Bizya, Perberis, Lazica, Schemaris), when (dates, indictions). The offices: paradoxes («burning, not consumed»).

## The Latin is the TEXT in the Latin-only chunks, a WITNESS in the Greek ones
- **Greek chunks:** the facing Latin is Anastasius's / the editor's version, learned and sometimes paraphrastic. A Greek/Latin disagreement is not a finding; the English follows the Greek.
- **Latin-only chunks:** the English follows Migne's Latin (src/greek file). Anastasius's Latin is a translation from a lost Greek and is often hard; the T notes say where the printed Latin
  does not construe or is Migne's misprint (the English then follows the sense). Not findings unless the English's choice reverses the sense.

## The source files are close to the plate, and differ from it in known ways
- Migne's misprints are KEPT in the text on purpose (Greek 48, Latin listed on the cruces page); the English follows the sense; its note says «Migne prints X». Not a finding unless the
  chosen sense reverses the meaning.
- `[b: X]` band letters, `[NNNN]` column anchors (some repeat where Greek and Latin pieces share a page: not findings) and ⟦p⟧/⟦s⟧ markers: not findings. `[?]` 1 expected (0015, «does
  not admit [?]», the *pene* passage).
- To check the plate: page image `raw/kraken/maximus-acta/pages/p-NNNN.png` (pages 58–114; **col(left) = 2·page − 7**; Greek column LEFT on even pages, RIGHT on odd; Latin-only pages
  have Latin in both columns). Crop with `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/claude-501/s/958591025633/scratchpad/ac-<R#>.png')"` and
  Read it. **One crop at a time; write your finding; move on.** A finding about the source text itself must be plate-read. Our copy is 1-bit and blotted at the left margin of pp. 82–88;
  a finding there may not be plate-readable: say «file only (blotted)».

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your findings are written.** You may check a finding against `cruces.md` AFTER
  you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: ἐνέργεια/*operatio* operation; θέλημα/*voluntas* will; θέλησις volition; ἔννοια notion; νόημα concept; ὑπόστασις/*subsistentia* hypostasis/subsistence; ὑπερούσιος supra-essential;
  the *homoousion*; οἰκονομία economy; Τύπος the Typos; Ἔκθεσις the Ekthesis; φαντασία by sense; ἄρχοντες magistrates; πατρίκιος patrician; ἀποκρισιάριος apocrisiarius;
  ὅσιος venerable / ἅγιος holy; Θεοτόκος Theotokos / *Dei Mater* Mother of God; **προσκυνέω «make obeisance» even with God as object (left for Wilson)**; thou for a singular, you for a plural.
- **Migne's square brackets** in the Greek («ὥρισεν [προώρισεν]», «ἀπέφηνε [ἐπέφηνε]», «Μακαρίου [Ἀναστασίου]», the bracketed exchange of the Dispute §~14 supplied from Anastasius
  (note «Ex Anast. petita»), «[Μάξιμον … Ἀναστασίου]» …): the English follows the printed word; the bracket is in a T note. Not findings unless the English follows a bracket wrongly.
- Known and noted: εὖτε/οὔτε (Dispute, p64: misprint; the second οὔτε is printed) — «neither … nor» stands; p94 μέν with Migne's note «Anast. legerit μή» (the English follows μέν);
  «[took away]» (no verb printed; from the Latin *tulit*); the *Hypomnesticon*'s *expertes* («without share in», printed, though the context wants «experienced in»: left for Wilson);
  *voluptate* / *voluntate* (the English follows «will»); *Juliano* (the English «Justinian»); «Macarius» as printed.
- Section numbers follow Migne's (the account §§1–15 and the Dispute §§1–33 by sequence; the letters' and the *Hypomnesticon*'s roman numerals as printed).

## What to hunt, in order of yield
1. **Polarity.** οὐ / οὐκ / οὐχ / μή / οὐδέ / μηδέ / οὐδείς / οὔτε / μήτε / χωρίς / ἄνευ / εἰ μή / πλήν; *non / nec / neque / nihil / nullus / nemo / sine / nisi* dropped or added; a negative moved to the wrong clause;
   οὐ μόνον… ἀλλὰ καί / *non solum … sed etiam* flattened; a privative rendered positively. **Check every negative in the source of your range against the English.** In the dialogue: every
   denial, every «I do not accept», every oath.
2. **Who does what:** which speaker; which party (the emperor, the patriarch, the magistrates, Maximus, the two Anastasii, Theodosius of Caesarea vs Theodosius of Gangra); active vs passive.
3. **Mis-parsed grammar:** participles and genitive absolutes / ablative absolutes attached to the wrong subject; questions rendered as statements or the reverse (Greek ; = ?).
4. **Missing or added text:** a clause or sentence present in one and not the other. Count sentences per paragraph.
5. **Numbers and wrong terms:** one will / two wills; one / two operations; dates, indictions, years of exile; a fixed term varied.

## Report: `data/briefs/MAXIMUS-ACTA-BLIND-READ-<R#>.md`
For each finding: **chunk, section and column (and band)**; **class (1–5)**; **the source** exact (say «plate-read» or «file only»); **the facing Latin**, if it bears (Greek chunks); **the
English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text; **why** (1–2 lines); **confidence** (certain / probable); **already in the cruces?**
(checked AFTER).

Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone cannot be told
apart from one whose writer never read. Open plates sparingly (only to settle a finding). Read every sentence. Do not stop early. Write the report file progressively (header first, then
each finding as you confirm it).
