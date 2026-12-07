# Maximus the Confessor, *Ambigua* (PG 91, cols 1031–1417): blind read brief (2026-12-07)

Adapted from `MAXIMUS-AD-THALASSIUM-BLIND-READ-BRIEF.md`. You are one of eight blind readers, each with a range of chunks:
**B1 0001–0006 · B2 0007–0012 · B3 0013–0018 · B4 0019–0024 · B5 0025–0030 · B6 0031–0036 · B7 0037–0042 · B8 0043–0047.**
Work key `maximus-confessor-ambigua`. Greek: `src/greek/<key>/NNNN.md` · the facing Latin (archive.org OCR, a witness only; Gale's version for chunks 0001–0004, Eriugena's from 0005): `src/pg-latin/<key>/NNNN.md` · English: `src/english/<key>/NNNN.md`. Repo root `~/patrologia`.

⛔ **If you open a page image and it does not display, say so and do not report a plate reading; never write a reading you did not see.**

**How the English was made.** The Greek is our own OCR of Migne's plates (Kraken, a rule pass, ≈2,000 doubtful readings looked up on the plate image and, where our scan fails, on two other copies of the volume; restored lines at p599, p672–673, p742). Sixteen Opus translators, a consistency sweep, then four fixers who brought the English back to the plate and to the editor's foot notes. The English passes every mechanical check. **Your job is the class the checks cannot see:** a meaning reversed, a clause lost, a who-did-what flipped, a question made a statement.

What the text is: Maximus's answers on hard passages of Gregory of Nazianzus (and Dionysius): five to Thomas (Amb 1–5, christological, with the letter to Thomas), then sixty-six to John of Cyzicus (Amb 6–71, with the letter to John): the soul and body, motion and rest (against the Origenist «henad»), the λόγοι of beings, the long Ambiguum 10 with its ~60 contemplations (the Transfiguration, Melchizedek, Moses, Elijah…), the five divisions of being (Amb 41), birth and baptism (Amb 42), the cross and the tomb, the «play» of God (Amb 71). Each Ambiguum opens with a lemma (Gregory's words, italic in the English) and its explanation.
**Maximus argues in antitheses (not by nature but by grace; not by essence but by participation; not the letter but the spirit): a single dropped or added negative, or a lost ὑπέρ / ἀ-privative, reverses it.** Traps: «οὐ … ἀλλά», «οὐ μόνον … ἀλλὰ καί», «μὴ … μηδέ», «ὑπέρ» vs «κατά» / «παρά», privatives (ἀπαθής, ἄναρχος, ἀγένητος, ἀκίνητος, ἀσύγχυτος, ἀδιαίρετος…), «the one … the other», conditionals, rhetorical questions, the lemma vs Maximus's gloss.

## The Latin is NOT the text
The facing Latin is learned and paraphrastic (Eriugena is often literal, Gale free). **A Greek/Latin disagreement is not a finding on its own**: the English follows the Greek. Report it only where the English departs from the Greek.

## The Greek file is close to the plate, and differs from it in known ways
- Migne's misprints are KEPT in the text on purpose; the English follows the sense. No `[sic:]`. The 97 print-error rows are on the cruces page. Where the English reads a conjecture against Migne's text, its note says "Migne prints X": not a finding unless the conjecture itself reverses the sense.
- `[b: X]` band letters, `[NNNN]` column anchors and ⟦p⟧/⟦s⟧ markers: not findings. Two `[?]` stand by decision (am-006 «the [?] perfect end», am-012 «through the [?] of God»): not findings unless you can construe the printed Greek — then propose.
- Ambiguum headings: Migne prints no numbers; the English numbers by sequence (Amb 26 at the new lemma p689.29 is ruled). The Greek heading lines may still show OCR garble (being re-read at the plate in parallel): NOT a finding.
- To check the plate: the chunk's pages are in `src/greek/<key>/manifest.json`. Page image: `raw/kraken/maximus-ambigua/pages/p-NNNN.png` (pages 564–771; **Greek column LEFT on ODD pages, RIGHT on EVEN**; colLeft = 2(p − d) − 97, d = 0 (≤567), 6 (574–613), 8 (616–701), 12 (706–729), 14 (732–771); check the corner numbers). Second copy where ours is blotted: `raw/pg-alt/091--bim-1860.pdf`, page = (colLeft+1)/2 (`pdftoppm -r 400 -f N -l N -png`). Crop with
  `python3 -c "from PIL import Image; Image.open('<path>').crop((x0,y0,x1,y1)).save('/private/tmp/claude-501/s/917484470022/scratchpad/br-<B#>.png')"` (use YOUR B# in the file name) and Read it. **One crop at a time; write your finding; move on.** A finding about the Greek text itself must be plate-read.
- **Ink damage (our scan)**: cols 1073, 1088, 1089, 1104, 1112, 1356, 1409, 1412: check BIM before saying "file only (blotted)".

## Rules of the read
- **Do NOT open `src/english/<key>/cruces.md`, anything under `translate/`, or any brief but this one before your findings are written.** You may check a finding against `cruces.md` AFTER you form it and say whether it was logged.
- **Edit nothing except your report.**
- Read `translation-style.md`: the **"Register (PG / Greek)"** section, Patterns 7/7a, 8, 12, 16, 17.

## Fixed by ruling or convention. Do NOT report
- Terms (SWEEP): λόγος / τρόπος principle / mode, ὁ Λόγος the Word; ἐνέργεια activity («operation» only of Christ's natural energy; «theandric operation»); κατ᾿ ἐνέργειαν «in act» against potency / «according to operation» of Christ / «by activity» otherwise; Μονάς / Τριάς as titles Monad / Trinity, μονάς / δυάς as numbers lower case, ἑνάς henad; διάστημα interval / διάστασις extension; ἀποδιάθεσις detachment; κρᾶσις mixture; κατάληψις comprehension; ἀρρεπής unswerving; ὅρος definition / limit; πέρας bound; προσβολή encounter / assault; ὑπόστασις hypostasis / subsistence; περιχώρησις interpenetration; θέσις position / positing, «adoption» in κατὰ θέσιν; γένεσις genesis / γέννησις birth; ἐπίνοια conception; δικαιοσύνη justice; κένωσις emptying; ἀσύνθετος incomposite; ῥοπή leaning / γνώμη inclination; φορά being borne / κίνησις motion; πεῖσις passivity; λῆξις repose; αἰών age / αἰώνιος everlasting; ἀΐδιος eternal; μεθόριον borderland; ἀπάθεια dispassion; θεωρία contemplation / θεώρημα object of contemplation; φαντασία image; thou for a Greek singular, you for a plural.
- Proper names in English Bible forms, Migne's Greek form in a P note; Ἰησοῦς for Joshua stays «Jesus».
- **Migne's square brackets** («[leg. θεῖον]», «[οὐσίας]») and his VARIAE LECTIONES: the English follows the printed word, the bracket/note in a T note.
- Known and noted, left for Wilson: am-034 ἀτιμιώτατα read as «most honoured» (M; Eriugena *vilissima* agrees with the print); am-045 ἐξουσίας «of authority»; am-040 «whole, and by the whole»; am-033 ἐπίσκηψον «lean closely upon»; am-016 «this light, God»; am-010 «raised up by practice» and am-009 «the member» (follow the print against the argument); am-008 λογίσαι «reckon» vs am-006 «make rational»; am-025 φανταστόν; am-018/019 Οὐδείς rendered once; Son-or-Scripture places with T notes (am-009 n7, am-011 n18, am-012 n39, am-030, am-031, am-032 n19). Report on these only if the Greek makes the English impossible.

## What to hunt, in order of yield
1. **Polarity.** οὐ / οὐκ / οὐχ / μή / οὐδέ / μηδέ / οὐδείς / μηδείς / οὔτε / μήτε / χωρίς / ἄνευ / εἰ μή / πλήν dropped or added; a negative moved to the wrong clause; οὐ μόνον … ἀλλὰ καί flattened; **a privative (ἀ-) word or ὑπέρ rendered positively**.
   **Check every negative and every privative in the Greek of your range against the English.**
2. **Who does what:** God / the Word / the mind / the soul / the devil as subject; which noun a pronoun or a participle belongs to; active vs passive; which Father (Gregory, Dionysius) says what and which is Maximus.
3. **Mis-parsed grammar:** participles and genitive absolutes attached to the wrong subject; ὡς / ἵνα / ὥστε / ὅτι / εἰ clauses inverted; a question rendered as a statement or the reverse (Greek ; is the question mark).
4. **Missing or added text:** a clause or sentence present in one and not the other. Count sentences per paragraph; check every sub-heading and lemma is there, in order.
5. **Numbers and wrong terms:** a figure changed (days, ages, years, the number of an Ambiguum); a fixed term varied.

## Report: `data/briefs/MAXIMUS-AMBIGUA-BLIND-READ-<B#>.md`
For each finding: **Ambiguum and column (and band)**; **class (1–5)**; **the Greek** exact (say "plate-read" or "file only"); **the Latin**, if it bears; **the English as it stands**, exact and unique in the chunk; **the proposed English**, exact replacement text;
**why** (1–2 lines); **confidence** (certain / probable); **already in the cruces?** (checked AFTER).
Then name the chunks you found clean, list every plate page you opened, and list the candidates you considered and rejected, with reasons. A report of findings alone cannot be told apart from one whose writer never read. Open plates sparingly (only to settle a finding).
Read every paragraph of your range. Do not stop early. Write the report file progressively (header first, then each finding as you confirm it).
