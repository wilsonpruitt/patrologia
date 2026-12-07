# Maximus the Confessor, *Quaestiones ad Thalassium* + scholia (PG 90, cols 243–786): blind read brief (2026-12-06)

Adapted from `MAXIMUS-CAPITA-THEOLOGICA-BLIND-READ-BRIEF.md`. You are one of nine blind readers, each with a range of chunks:
**B1 0001–0008 · B2 0009–0016 · B3 0017–0024 · B4 0025–0032 · B5 0033–0040 · B6 0041–0048 · B7 0049–0055 · B8 0056–0062 · B9 0063–0068** — the exact seams are where the chunk files break.
Work key `maximus-confessor-quaestiones-ad-thalassium`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a witness only): `src/pg-latin/<key>/NNNN.md` · English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, ≈2,900 doubtful readings looked up on the plate image, lost lines and all 65 Question headings restored from the plate; three columns of our scan clip the
right edge (296, 464, 504: read on a second copy) and fifteen have ink damage; twenty pages come from other leaves or another copy). Twenty-three Opus translators, a consistency sweep, then three fixers who brought the English back to the plate and to the
editor's foot notes. The English passes every mechanical check. **Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: Thalassius's sixty-five questions on hard places of Scripture (Genesis, Kingdoms, Paralipomena, Esdras, the Gospels, Paul, James, Peter…), each answered by Maximus with an anagogical (spiritual) reading: the passions and nature, the principles (λόγοι)
of beings, the ages, the incarnation and deification, Hebrew names interpreted; after most answers come scholia (σχόλια), keyed by numerals (1), (2)… printed in the answer (the calls are stripped from the Greek on the site; the scholia keep their own numerals).
**Maximus argues in antitheses (not by nature but by grace; not the letter but the spirit; not to be X but to be Y): a single dropped or added negative, or a lost ὑπέρ / ἀ-privative, reverses it.** Traps: «οὐ … ἀλλά», «οὐ μόνον … ἀλλὰ καί», «μὴ … μηδέ»,
«ὑπέρ» vs «κατά» / «παρά», privatives (ἀπαθής, ἄναρχος, ἀγένητος, ἀκίνητος…), «the one … the other», conditionals, rhetorical questions, and the etymologies of Hebrew names (which name means what).

## The Latin is NOT the text
The facing Latin is learned and paraphrastic. **A Greek/Latin disagreement is not a finding on its own**: the English follows the Greek. Report it only where the English departs from the Greek.

## The Greek file is close to the plate, and differs from it in known ways
- Migne's misprints are KEPT in the text on purpose; the English follows the sense. No `[sic:]`. The 187 print-error rows are on the cruces page. Where the English reads a conjecture against Migne's text, its note says "Migne prints X": not a finding unless the conjecture itself reverses the sense.
- `[b: X]` band letters, `[NNN]` column anchors and ⟦p⟧/⟦s⟧ markers: not findings. Sixteen `[?]` stand by decision (the printed Greek does not construe there): not findings unless you can construe the printed Greek — then propose.
- To check the plate: the chunk's pages are in `src/greek/<key>/manifest.json`. Page image: `raw/kraken/maximus-ad-thalassium/pages/p-NNNN.png` (pages 125–396; Greek column LEFT on even pages, RIGHT on odd; col = 2×page − 7 for the left column). Crop with
  `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/claude-501/s/917484470022/scratchpad/br-<B#>.png')"` (use YOUR B# in the file name) and Read it. **One crop at a time; write your finding; move on.** A finding about the Greek text itself must be plate-read.
- **Clipped** right edge: cols 296, 464, 504. **Ink damage**: cols 257, 276, 281, 292, 317, 321, 345, 472, 473, 517, 548, 557, 597, 645, 677. A finding there may not be plate-readable: say "file only (clipped/blotted)".

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your findings are written.** You may check a finding against `cruces.md` AFTER you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms: ἔννοια notion / νόημα concept; κίνησις motion / κίνημα movement; ἀεικινησία ever-motion; ἐνέργεια activity («operation» only of Christ's natural energy); κατ᾿ ἐνέργειαν in act; εἰκών image; θέωσις / ἐκθέωσις deification; ἔκστασις ecstasy; προσβολή encounter (knowing) / assault (ascetic);
  ὅρος definition / limit; πέρας bound; ἀγνώμων ungrateful; ὑπόστασις hypostasis / subsistence; ἐπίνοια conception; λόγος/λόγοι principle(s) (of beings, providence, the law), ὁ Λόγος the Word, Scripture «the word»; δικαιοσύνη justice («righteousness» in scriptural phrases);
  ἀπάθεια dispassion; ἐγκράτεια self-control; ταπεινοφροσύνη humility; θεωρία contemplation; νοῦς mind; λογισμοί thoughts; φαντασία image; προαιρετικός elective; περιχώρησις interpenetration; thou for a Greek singular, you for a plural; «judgement».
- Proper names in English Bible forms (Zerubbabel, Mephibosheth, Rizpah, Hezekiah…), Migne's Greek form in a P note; Ἰησοῦς for Joshua stays «Jesus». The Hebrew etymologies are Maximus's: render them as he gives them, even where the editor's notes dispute them.
- **Migne's square brackets** are the editor's apparatus set into the Greek, with Latin sigla («[Fr. X]», «[al. X]», «[marg. X δηλονότι]», «[leg. …]» …): the English follows the printed word, the bracket is in a T note. Not findings unless the English follows a bracket or a note misstates it.
- Known and noted, left for Wilson: Q52 «For it is not that … Hezekiah alone …» (μή, construed with scholion 9); p0129 «nocturnal» (the plate prints κατὰ νοῦν νυκτικῆς, the Latin «compunction»); Q42 «expectation of the judgement» (Migne prints ἀποδοχήν, misprint for ἐκδοχήν); Q59 «what or what manner of time» (πόσον misprint for ποῖον);
  Q65 the editor's supplied μή («ὡς μὴ οἰκειότατον»); «shame of their body» / «shame of the mouth» (both printed); Q57 head «[prayer]» supplied (δέησις omitted). Report on these only if the Greek makes the English impossible.

## What to hunt, in order of yield
1. **Polarity.** οὐ / οὐκ / οὐχ / μή / οὐδέ / μηδέ / οὐδείς / μηδείς / οὔτε / μήτε / χωρίς / ἄνευ / εἰ μή / πλήν dropped or added; a negative moved to the wrong clause; οὐ μόνον … ἀλλὰ καί flattened; **a privative (ἀ-) word or ὑπέρ rendered positively**.
   **Check every negative and every privative in the Greek of your range against the English.**
2. **Who does what:** God / the Word / the mind / the soul / the devil as subject; which noun a pronoun or a participle belongs to; active vs passive; which Hebrew name means what.
3. **Mis-parsed grammar:** participles and genitive absolutes attached to the wrong subject; ὡς / ἵνα / ὥστε / ὅτι / εἰ clauses inverted; a question rendered as a statement or the reverse (Greek ; is the question mark).
4. **Missing or added text:** a clause or sentence present in one and not the other. Count sentences per paragraph; check every scholion is there, in order, and says what its Greek says.
5. **Numbers and wrong terms:** a figure changed (days, ages, years, the number of a scholion); a fixed term varied.

## Report: `data/briefs/MAXIMUS-AD-THALASSIUM-BLIND-READ-<B#>.md`
For each finding: **Question (and scholion) and column (and band)**; **class (1–5)**; **the Greek** exact (say "plate-read" or "file only"); **the Latin**, if it bears; **the English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text;
**why** (1–2 lines); **confidence** (certain / probable); **already in the cruces?** (checked AFTER).
Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone cannot be told apart from one whose writer never read. Open plates sparingly (only to settle a finding).
Read every paragraph of your range. Do not stop early. Write the report file progressively (header first, then each finding as you confirm it).
