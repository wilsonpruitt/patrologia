# Maximus the Confessor, *Vita* (PG 90, cols 67–109): blind read brief (2026-12-07)

Adapted from `MAXIMUS-ACTA-BLIND-READ-BRIEF.md`. You are one of two blind readers: **R1 = chunks 0001–0003** (§§1–18: birth, the court, the monastery, the rise of
Monothelitism, Africa, Rome), **R2 = 0004–0006** (§§19–42: the arrest, the trial, Bizya, the second trial, mutilation, Lazica, death, the closing address).
Work key `maximus-confessor-vita`. Source: `src/greek/<key>/NNNN.md` (Greek) · facing Latin (Combefis's version; a witness): `src/pg-latin/<key>/NNNN.md` · English:
`src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, a collation with the myriobiblos transcription, 289 doubtful readings looked up on the
plate, twice where needed, against a second copy of the volume; pp. 37 and 39 are damaged in our copy and were read on the second copy). Migne's foot notes were read off every page.
Two Opus translators, a consistency sweep, a fixer. The English passes every mechanical check. **Your job is the class the checks cannot see:** a meaning reversed, a clause lost,
a who-did-what flipped, a question made a statement.

What the text is: an anonymous Greek Life (BHG 1234, «recension 3»), a hagiographical narrative with long speeches, invective against the Monothelites, and a closing address to
Maximus himself (§§41–42, «thou»). Traps: «οὐ … ἀλλά»; a denial heard as an admission; rhetorical questions; one will / two wills, one / two operations (a single number
reversed reverses the doctrine); the Typos / the Ekthesis; who exiled whom, who was mutilated, where (Bizya, Perberis, Schemaris, Lazica, Alania), when.

## The Latin is a WITNESS, not the text
The facing Latin is Combefis's version, learned and sometimes paraphrastic. A Greek/Latin disagreement is not a finding; the English follows the Greek.

## The source files are close to the plate, and differ from it in known ways
- Migne's misprints are KEPT in the Greek on purpose (11, listed on the cruces page); the English follows the sense and its note says «Migne prints X». Not a finding unless the
  chosen sense reverses the meaning. One press variant (col. 108, ἀπάγομένους) is listed.
- `[b: X]` band letters, `[NNNN]` column anchors: not findings.
- To check the plate: `raw/kraken/maximus-vita/pages/p-NNNN.png` (pages 37–58; **col(left) = 2·page − 7**; Greek column RIGHT on odd pages, LEFT on even). Crop with PIL into
  `/private/tmp/claude-501/s/958591025633/scratchpad/blind-<R#>/` and Read it. One crop at a time. pp. 37 and 39 are unreadable on our copy: say «file only (damaged)».

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your findings are written.** You may check a finding against `cruces.md` AFTER
  you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: ἐνέργεια operation; θέλημα will; θέλησις volition; ὑπόστασις hypostasis; οἰκονομία economy; Τύπος the Typos; Ἔκθεσις the Ekthesis; ὅσιος venerable / ἅγιος holy /
  ὁ ἱερὸς ἀνήρ the sacred man; θεῖος divine; ἄθλησις contest; ὑπογραφεύς secretary; πρόεδρος president; thou for a singular, you for a plural.
- Known and noted: Migne prints NO bracket at col. 76 «ᾜδει γὰρ … Ἡράκλειος» (plain text); printed brackets col. 81 [ὑποθάλποντα καὶ αὐτόν] (the English follows the printed
  plural), col. 96 «πίλοις [f πτίλοις]» (the English follows the editor's conjecture); μίαν is NOT printed at col. 101 («the operation»); ἐν ἡμῖν printed (col. 101);
  the Latin's Mesembria (col. 100) is not in the Greek; διέστρεψε and πράξοιεν as printed (the English follows the sense, noted).
- Section numbers follow the sequence 1–42.

## What to hunt, in order of yield
1. **Polarity.** οὐ / οὐκ / οὐχ / μή / οὐδέ / μηδέ / οὐδείς / οὔτε / μήτε / χωρίς / ἄνευ / εἰ μή / πλήν; *non / nec / neque / nihil / nullus / nemo / sine / nisi* dropped or added; a negative moved to the wrong clause;
   οὐ μόνον… ἀλλὰ καί / *non solum … sed etiam* flattened; a privative rendered positively. **Check every negative in the source of your range against the English.** In the dialogue: every
   denial, every «I do not accept», every oath.
2. **Who does what:** which speaker; which party (the emperor, the patriarch, the magistrates, Maximus, the two Anastasii, Theodosius of Caesarea vs Theodosius of Gangra); active vs passive.
3. **Mis-parsed grammar:** participles and genitive absolutes / ablative absolutes attached to the wrong subject; questions rendered as statements or the reverse (Greek ; = ?).
4. **Missing or added text:** a clause or sentence present in one and not the other. Count sentences per paragraph.
5. **Numbers and wrong terms:** one will / two wills; one / two operations; dates, indictions, years of exile; a fixed term varied.

## Report: `data/briefs/MAXIMUS-VITA-BLIND-READ-<R#>.md`
For each finding: **chunk, section and column (and band)**; **class (1–5)**; **the source** exact (say «plate-read» or «file only»); **the facing Latin**, if it bears (Greek chunks); **the
English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text; **why** (1–2 lines); **confidence** (certain / probable); **already in the cruces?**
(checked AFTER).

Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone cannot be told
apart from one whose writer never read. Open plates sparingly (only to settle a finding). Read every sentence. Do not stop early. Write the report file progressively (header first, then
each finding as you confirm it).
