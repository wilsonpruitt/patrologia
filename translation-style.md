# Translation style — register rules and recurring patterns

The scalable half of Wilson's read-throughs. A read-through flag on one sentence
is an instance; what gets recorded here is the **construction class** it belongs
to, so every future agent renders the class right and nothing needs a
retroactive polish pass. (There are a million *quoniam*s in 85M words — fix the
pattern, not the sentence.)

**Every translation-agent prompt points here** alongside the style anchor
(`src/english/9741/0000.md`). When a new pattern is added: (1) number it below,
(2) grep the existing English for other instances of the class and fix them,
(3) note the sweep in the commit message.

## Register (Tier-2, locked)

Literal, not paraphrase — every clause rendered, nothing summarized, corrupt
printed Latin rendered literally rather than emended (log it as a crux).
Dignified but readable English; literal means faithful to the *content and
weight*, not to Latin word order (see the patterns below). Expect ~1.5× the
Latin word count (Abbo pilot actual). Scripture is translated from the Vulgate
Latin as printed; a familiar verse may echo traditional wording where the Latin
matches it. Technical institution-words without a clean English equivalent stay
in italic Latin (*precaria*, *emphyteusis*, *archisterium*); working
equivalents stay English (coloni → tenants, usufruct, prescription).

Markers are sacred and pass through verbatim: `[0473A]` column anchors,
`[n: …]` citations (Latin abbreviations unanglicized), `[ *al.,* …]` variants
untranslated, « » guillemets kept, *italics* kept. Heads keep their Roman
numeral and `.-- ` punctuation.

## Scripture (locked, Wilson 2026-07-03)

**Translate the scripture Migne prints — never substitute a conventional
English version.** Authors quote the Vulgate loosely, from memory, from Old
Latin versions, or adapt wording deliberately, then build the argument on the
wording quoted; a conventional translation silently corrects the quote out
from under the argument (Abbo's Joel 1:4 runs *eruca → locusta → bruchus*,
not the KJV's palmerworm → locust → cankerworm). Where the quoted Latin
matches the standard text, the rendering may echo traditional wording ("Thou
art Peter, and upon this rock I will build my Church"). Douay-Rheims-as-base
was considered and rejected — the divergences are the scholarly payload. The
reader-facing rationale (with what Migne himself did editorially) lives in
`content/editorial-method.md`.

## ⭐⭐ What the English translates — THE PLATE WHERE READ (locked, Wilson 2026-09-04)

**Where a translator has opened the column at the plate and Migne's type differs from our TEI
twin, the English renders WHAT MIGNE PRINTED.** Where no leaf has been read, the twin is all
there is and the twin is translated. Every such divergence MUST be filed in
`data/briefs/<idno>-PENDING-TEI-PATCHES.md`, so that the Latin converges on the English when the
patch pass lands.

**The case that forced the ruling** (8967, col 0973B): our twin prints the non-word `ominus`
(*qui non ominus jaculatur*); the plate reads `eminus`. Translating the twin would have meant
either rendering garble or firing a `[sic:]` that **publicly accuses Migne of the digitization's
defect**. Neither is acceptable, and the doctrine was already implicit in the patch discipline —
**on a collated work the plate is the text and our TEI is a witness to it.** This makes it govern
the English as well as the apparatus.

⛔ **The gate is a recorded plate read, never the translator's confidence.** This is not a licence
to emend from the Latin alone — that is precisely the failure `plate-gate.mjs` exists to stop. And
a site rendered from the plate with **no pending patch filed** is the drift this rule prevents: an
English that has silently outrun its own Latin, with nothing downstream able to see it.

## Register (PG / Greek) — pilot-era, calibrating

Codified 2026-07-30 from the Joel pilot (chronicle prose, the only shipped PG
work); the paired-pilot `0000` anchors (dialogue, homily, lemma-and-gloss —
see `pg-paired-pilot.md`) extend it. Everything in the Latin register that is
not Latin-specific carries over: Tier-2 literalism, every clause rendered,
markers sacred, corrupt print rendered literally and logged.

- **Translate the Greek; the Latin column is a verifier, never a source**
  (PLAN.md rule 4). Allatius's phrasing must not leak into the English — he is
  a witness to the sense, not a model for the sentence. Consulting him leaves a
  trace: a crux line quoting the Latin with its column.
- **Expect EN ≈ 1.25× the Greek words** (chronicle actual; per-genre ratios are
  a pilot output — do not quote 1.25× for a homily).
- **Names:** established English forms where they exist (Cyrus, Nebuchadnezzar,
  Alexander); otherwise transliterate what the Greek prints, keeping Byzantine
  forms as printed (Azoura, Thyrras, Tharra — never normalized to their
  biblical/classical shapes; the deviation is data). Greek divine names stay
  Greek (Kronos, Zeus, Ares — not Saturn, Jupiter, Mars), even where the Latin
  column latinizes them.
- **Greek letter-numerals** (λβʹ) render as English words ("thirty-two") — Joel
  precedent. They are the most OCR-fragile class in Calfa AND the commonest
  real Greek-vs-Latin divergence class: never smooth a numeral in either
  direction; a suspected divergence needs the Greek plate-verified before a
  `[lat: …]` (Pattern 16).
- **Scripture: translate what Migne's Greek prints** — LXX and NT quotations as
  printed, however loose, conflated, or non-standard (Joel's Isaiah 45
  conflation ships as printed). Familiar-verse echo allowed where the Greek
  matches the traditional text. Never substitute a conventional English
  version; the LXX's own forms and names stand as printed.
- **Particles** (μὲν…δέ, καί-paratax, γάρ, οὖν): render by English connective
  weight, not by formula — no mechanical "on the one hand." Byzantine paratax
  may keep its "And…" chains where the genre is annalistic (Joel precedent).
- **Calfa OCR damage** is far denser than PL transcription damage and is
  handled differently: a certain correction (from context, the Latin twin, or
  a scriptural parallel) is made **silently in the English and logged in
  `cruces.md`** — itemized inline it would drown the text. Pattern 12
  `[sic: …]` is reserved for plate-verified carried type only; **a defect in
  our files is never attributed to Migne's plate** (the standing PG rule — see
  the attribution ladder, `pg-paired-pilot.md` §4).
- **Inline edition apparatus** the plate prints — Paris-edition page markers
  (`[P. 150]`), marginal years — kept verbatim in the English (Joel precedent).

### Dialogue (from the Nicetas anchor, 2026-07-31 — Fable)

Extends the section above for the dialogue/polemic genre; calibrated on
`nicetas-maroneia-dialogi` 0000 (the anchor pair — read it with these rules).

- **Speaker sigla as printed:** ΓΡ. → GR., ΛΑΤ. → LAT.; every turn is its own
  paragraph, however short (stichomythia stays stichomythia).
- **Section letter-numerals** used as section MARKS (αʹ, βʹ before a speaker
  tag) render as arabic numerals with a period ("1.", "2."), matching the
  plate's own Latin column. In-prose letter-numerals remain English words
  (Joel rule, unchanged).
- **Fixed technical equivalences, never varied within a work:** οὐσία =
  essence · φύσις = nature · ὑπόστασις = hypostasis · πρόσωπον = person ·
  ἐκπόρευσις = procession. In a doctrinal dialogue the argument IS these
  distinctions; elegant variation is a doctrinal error, the dialogue analogue
  of 7a″'s lemma-conformation.
- **Dionysian ὑπερ- compounds take "super-"** (super-divine, super-existence),
  after the traditional English "superessential."
- **Mention vs use:** where the text discusses a particle or word AS a word
  (τῆς ἐξ προθέσεως… καὶ τῆς διά), keep it in Greek script as printed; a quoted
  credal CLAUSE is translated inside quotation marks ("from the Son"). Never
  silently English a mentioned particle into "from"/"through" — the dispute is
  about the particles.
- **A heading the plate carries but Calfa drops** is restored as an inline
  `[ed: …]` quoting the plate (ΛΟΓΟΣ ΠΡΩΤΟΣ case, col 0173) — never as a
  `## ` head the Greek chunk lacks (marker parity).
- **The plate's own apparatus can settle a would-be `[lat:]`.** Where the Latin
  column diverges but a Migne note on that column corrects Allatius (note (c)
  at 0171: *concordassent*), the divergence is already adjudicated on the page:
  log the crux, fire no marker. (Pilot §8 Q3 calibration datum.)

### High rhetorical homily (from the Glabas anchor, 2026-07-31 — Fable)

Calibrated on `isidore-glabas-sermo-1` 0000 (the anchor pair). The ornate pole
of the Byzantine register — the opposite of chronicle paratax.

- **Epithet fidelity is this genre's lemma rule.** A panegyric builds on the
  DIFFERENCES between near-synonymous epithets; fix one English equivalent per
  Greek epithet at first occurrence and never interchange them (the anchor's
  cruces file carries the work's Marian table: πάναγνος = all-pure ·
  Πανάχραντος = All-immaculate · Πάντιμος = All-honored, etc.). Same for the
  maker-words: Κτίστης = Creator · Δημιουργός = Maker · πλάστης = Fashioner.
  Collapsing two epithets into one English word is the homily analogue of
  7a″'s lemma-conformation.
- **Bold coinages render boldly.** Late-Byzantine homilists coin compounds
  (ταφόζωος, βρεφουργέω, ἔξαλμα); render them as the coinages they are
  (tomb-bound, wrought as babes, outleaping), never normalized to plain prose.
  **Allatius flattens these routinely — his paraphrase is not a license.**
- **Rhetorical structure is content:** doublets/triplets 1:1, exclamations
  kept, rhetorical questions stay questions, the long periodic sentence stays
  one sentence where English can bear it (em-dashes are the pressure valve).
- **ΛΟΓΟΣ as division-head** renders by the work's established English term
  (here "Sermon," after the registry and the plate's SERMO), fixed per work.
- **Liturgical formulas** render by their received English (Εὐλόγησον, Πάτερ =
  "Give the blessing, Father").
- **Scripture arrives woven, not quoted:** the homilist adapts LXX word order
  and case to his sentence (Ἀόρατος ἦν ἡ γῆ… ἐν ἀρχῇ); translate the weave as
  printed (Joel scripture rule, unchanged) — the familiar English verse is
  exactly the pressure to resist.
- **Expect EN high:** the anchor ran 1.49× (vs chronicle 1.25×, dialogue
  1.37×) — genre ratios are a pilot output, per-genre.

### Greek lemma-and-gloss / catena (from the Oecumenius anchor, 2026-07-31 — Fable)

Calibrated on `oecumenius-philippians` 0000 (the anchor pair). The majority
genre of the eventual PG queue (Theophylact, Oecumenius, Cyril).

- **Catena attribution sigla are sacred structure.** The plate opens each
  attributed scholion with **— [ΦΩΤ.]**, **— [ΧΡΥΣ.]** etc. (em-dash +
  bracketed source). Reproduce verbatim, untranslated, in place — the [n:]
  principle; no colon, so no collision with our marker namespace. Calfa
  mangles them; restore from the plate/scan form, verify each NEW siglum
  against the scan before fixing its form, log every restoration.
- **7a″ applies at double strength** and the divergence list is a deliverable:
  the block lemma AND every «short lemma» re-quoted in the gloss must follow
  Migne's printed Greek against both the received Greek text and familiar
  English (anchor's worked cases: 2 Cor 2:4 without πολλῆς; Phil 1:9 single
  μᾶλλον).
- **The Latin column quotes scripture from the Vulgate — convention, not
  divergence.** Never fire a `[lat:]` on a scripture quotation the Latin has
  conformed to the Vulgate; log if notable.
- **Pronoun itacism pairs (ἡμεῖς/ὑμεῖς) are the prose analogue of the numeral
  class** — the commonest real Greek-vs-Latin divergence in prose, and
  Calfa's most confusable letters. Like numerals: plate-verify the Greek
  before firing a `[lat:]` (the anchor's τὰ καθ᾽ ἡμᾶς vs *apud vos*, leaf
  ~647, is the worked case — first live [lat:] of the paired pilots).
- **Greek question marks:** Calfa prints · or nothing where the plate's ;
  belongs; restore the question from sense + the Latin column, silently,
  logged as a class.
- **Guillemets as printed:** «short lemmata» keep Migne's guillemets
  (Pattern 6); block lemmata are unguilleted in Calfa and stay so.
- **Gloss formulas fixed within the work:** ἤγουν = "that is" · τουτέστι =
  "that is" (interchangeable in Greek, keep one English form) · Ἢ opening an
  alternative construal = "Or:" · ἀντὶ τοῦ = "stands for".
- **Cross-column bleed is a Calfa artifact class:** the Latin running title
  misread in Greek lookalike glyphs (ΡΑΙΙΙ ΑΡΟΘΤΟΙΙ…) — not the Greek
  column's text; translate the Greek column's own head (scan-verified) and
  log the bleed.
- **Ratio:** the anchor ran 1.35× (chronicle 1.25 · lemma-gloss 1.35 ·
  dialogue 1.37 · homily 1.49).

### Catechetical-liturgical exposition (from the Symeon of Thessalonica anchor, 2026-10-05 — Fable)

Extends the Greek register for the genre of Symeon's *Περὶ τῶν ἱερῶν τελετῶν* (PG 155): a
bishop teaching clergy, in short numbered chapters inside a running dialogue — doctrine and
rite in one voice. Calibrated on `symeon-thessalonica-de-sacramentis` 0000 (the anchor pair;
read it with these rules). The Dialogue rules above apply where the form is dialogue.

- **μυστήριον = "mystery," never "sacrament."** "Sacrament" is the LATIN column's word
  (*sacramentum*) and importing it is Allatius leaking into the English. The work's own
  title calls them τελεταί — **τελετή = "rite."** So the English title is *On the Sacred
  Rites*; the Latin *De sacramentis* is cited beside it, not translated as the title.
- **The seven, fixed for the whole work:** βάπτισμα baptism · χρίσμα chrism · κοινωνία
  communion · χειροτονία ordination · γάμος marriage · μετάνοια repentance · ἔλαιον ἅγιον
  holy oil. One word each, never varied (the dialogue rule's logic: the exposition IS these
  terms). μετάνοια is "repentance," not "penance" — *poenitentia* is the Latin column again.
- **Two sanctifying verbs, two English words:** ἁγιάζειν = sanctify · καθαγιάζειν = hallow.
  ἐξομολόγησις = confession · ἐξαγόρευσις / ἐξαγορεύειν = declaration / declare (Wilson,
  2026-10-06). Rubrical τρίτον = "three times"; "a third time" only for the third of a counted
  series (Wilson, 2026-10-06). μύρον = myron, distinct from χρίσμα chrism (confirmed same day).
  σφραγίς = seal · χάρισμα = gift · ἱερωσύνη = priesthood · κατ᾽ εἰκόνα = "according to the
  image" · διπλοῦς = twofold · ἀναγεννᾶν = regenerate.
- **Speaker tags, italic, one paragraph per turn:** Ἀρχιερεύς. → ***Bishop.*** · Κληρικός. →
  *Cleric.* **Ruled by Wilson 2026-10-05:** the speaker is the archbishop of Thessalonica, so
  Symeon's ἀρχιερεύς is "bishop" — this OVERRIDES, for this work and genre, the 2026-09-24
  "high priest" ruling on 7091 (where ἀρχιερεύς named Christ/the Levitical office). Where
  ἀρχιερεύς in running text means the officiating bishop, "bishop" too; where it means
  Christ or the Aaronic priest, "high priest." Δεσπότης of Christ = "Master"; δέσποτα
  addressed to the bishop = "master" (lower case).
- **Chapter heads inline, arabic:** ΚΕΦΑΛ. ΛΓʹ. → **CHAPTER 33.** (Oecumenius precedent); an
  Ὅτι-subtitle renders "That …", a Περὶ-subtitle "On …". A subtitle the plate prints and
  Calfa drops is restored as `[ed:]` quoting the Greek, never silently supplied — Calfa
  dropped two of nine in the anchor chunk alone.
- **Migne's bold Iassy-edition page numbers** (`62`, `63` … in the Greek column) are kept
  verbatim in bold at the plate position (Wolbero/Gravius precedent). Calfa loses or garbles
  them (`ΚΘ` for 63): read them off the plate.
- **The Latin column's marginal CAPUT numbers are NOT text.** Calfa OCRs them into the Greek
  stream as capital junk (ΟΛΡΟΤ ΧΙΧ. = CAPUT XIX); they are dropped at chunking by exact-line
  list (`dropCalfaLines`) and any residue inside a line is dropped silently and logged.
- **Pattern 17 inside one speech:** the bishop shifts between ὑμεῖς (the clergy) and σύ (the
  one asking) in consecutive sentences — carry both as printed (you / thou); never level.
- **Scripture as printed in « »**, LXX forms kept (ἐκίσσησεν = "conceive," Ps 50:7 as Symeon
  quotes it). No `[n:]` layer: these PG pages print no apparatus at all.
- **EN/Greek ≈ 1.39** (anchor actual) — budget by that, not by the chronicle's 1.25.

## The Song of Songs — each commentary stands on its own (locked, Wilson 2026-07-30)

Sixteen PL commentaries expound the same book, quoting the same lemmata. When two
of them print the *same* Latin and neither glosses the word, do the two Englishes
have to agree?

**No. Each commentary stands on its own. Do NOT harmonize a lemma across works.**

Wilson's reason, and the whole of it: harmonizing would be **"editorializing Migne
too much."** Sixteen commentaries are sixteen separate acts of transmission, and
one English imposed across them is our editorial hand pretending they are one
edition. The divergence a reader meets is real — it is what the corpus actually
contains — and a smoothed corpus would be telling him something untrue about it.

This is not a new principle. It is the same one Pattern 9 already applies inside a
volume: **each work is faithful to its own plate.** 11057 keeps adverbial sense
labels (ALLEGORICALLY.) because *its* plate prints adverbs, while 11063 uses the
adjective, and the two shipped that way deliberately.

The complete rule, three cases:
1. **Printed Latin DIFFERS** → the Englishes must differ. Scripture policy, locked:
   translate what Migne prints, never substitute.
2. **A gloss depends on the word** → the Latin stands in italic, divergence noted.
   The *stylus*/*epistylium* precedent (11551) and *murenulae*/*ferculum* (10804):
   where the gloss IS the etymology, an English word sharing no root makes the
   gloss explain nothing.
3. **Printed Latin identical, no gloss depends on it** → **each stands.** No
   cross-work harmonization, no sweep, no reconciliation pass between commentaries.

**⚠ THE BOUNDARY — this ruling is about ACROSS works, never WITHIN one.**
Merge-time reconciliation inside a single work remains a **required** pipeline step
(runbook step 4), not a tidy-up. A work split across agents that renders one term
two ways is incoherent on its own page — that is drift, and it has needed fixing in
every multi-agent work so far (11551's *stylus*, 11063's sense labels, 10804's
*amica mea*, 11536's *turba*). Do not read "let each stand" as licence to skip it.
Within a work: one voice. Across works: as many voices as Migne printed.

**Worked instance, and it needs no action:** 10804 keeps *murenulae* in italic
Latin; 10379 (Robert of Tombelaine, live since earlier) renders the same lemma
"chains of gold". **Both are correct as they stand.** Neither is swept.

## Liturgical ordines — register rules (Fable mini-pilot on 9637, 2026-08-15)

The first liturgical work in the corpus. Calibrated on the *Ordo ad regem
benedicendum* (PL 138, a 12th/13th-c. Vienna codex of an earlier coronation rite) —
a genre whose page is not prose but a SCRIPT: alternating stage directions and
performed text, chant cues, truncated formula cues, dialogue with sigla. These rules
extend the Tier-2 register; nothing here relaxes Patterns 7–18.

### L1. The italic boundary is STRUCTURE — rubric vs. performed text

Migne's italics divide the page into two voices: *italic* = the rubric (stage
direction, in jussive subjunctive), roman = the performed text (prayer, formula,
dialogue). **Preserve every italic boundary exactly where the plate has it** — a word
on the wrong side of the boundary changes speaker. Rubric jussives render as English
jussives: *imponat orationem* → "let him intone the oration," never a flattened
indicative ("he says the oration").

### L2. Liturgical technical vocabulary keeps its TECHNICAL sense

*imponere* (of a chant or oration) = **intone**, not "impose" · *decantare* =
**chant** · *oratio* as a proper-prayer label = **Oration** (never "collect," which
is an identification, not a translation) · *Secretum* = **Secret** · *Ad
Complendum* = **At the Completion** · *letania* = **litany** · *Responsorium* =
**Responsory**. The proper-prayer labels (*Oratio.*, *Alia.*, *Secretum.*,
*Benedictio episcopalis.*, *Ad Complendum.*) are rendered, in their printed italics.

### L3. Chant incipits are CUES — render the printed words, never the whole chant

*canentes antiphonam istam* Ecce mitto Angelum — the roman words are the opening of
a chant every singer knew; the plate prints only the cue. **Render exactly the words
printed and stop where they stop.** Completing the antiphon (or psalm, or hymn)
supplies text the plate does not carry — Pattern 8's "never supply," at the scale of
a formula. The Latin twin keeps the incipit findable.

⚠ **Pattern 14 does NOT fire on chant texts.** An antiphon that shadows a psalm is a
liturgical composition with its own received text, not a scripture citation — *Ecce
mitto Angelum* differing from Mal. 3:1 is not a variant, it is the antiphon. `[var:]`
stays reserved for scripture quoted AS scripture.

### L4. Truncated formula cues — stop where the plate stops

*Per.* · *Qui tecum.* · *Quod ipse praestare.* · *Te rogamus.* — a one- or two-word
cue standing for a close every celebrant knew by heart. Two cases:

- **The cue ends on whole words → translate the printed words and keep the
  truncation, period and all.** *Per.* → "Through." *Qui tecum.* → "Who with thee."
  *Quod ipse praestare.* → "Which he himself to grant." The English is abrupt because
  the plate is abrupt; when the formula also appears in full somewhere in the work
  (9637 prints *Quod ipse praestare dignetur, qui tecum vivit* whole at 1114C), the
  full occurrence anchors the reader and the cruces note says so.
- **The cue truncates MID-WORD → carry the cue as printed, untranslated.** *Te rog.*
  cannot be translated without completing *rogamus*; a word-fragment is carried like
  a non-word (Pattern 7), in italics where the plate is roman.

### L5. Contraction ≠ truncation — nomina sacra expand, cues do not

*Dns nr Ihs Xps*, *Dnm nrm*, *Ihu Xpo* are scribal CONTRACTIONS of words that are
grammatically complete in their sentence: render the full word normally ("our Lord
Jesus Christ"). **The test: does the sentence's grammar contain the whole word
(contraction → translate it) or does the formula stop short (truncation → stop with
it)?**

### L6. Dialogue and sigla

`R\.` (*responsum*) stays **R.** — a siglum is structure, not prose (Pattern 9
family). Interrogations that Migne prints with a period keep the period (Pattern 8):
"Wilt thou hold the holy faith… and observe it with just works. R. I will."
Pattern 17 governs person and number unchanged — and note that the ordo interrogates
the assembled PEOPLE in the grammatical singular (*Vis tali principi… te subiicere*):
**thou preserves that singular**; do not pluralize the people into "you."

### L7. The performative present

*Unguo te in regem* = "I anoint thee king" — the sacramental performative keeps the
simple present. Never progressive, never a future.

### L8. The editor's queries ride as printed

This codex's editor queries his own transcript in parentheses — *coaluus ( an
coalitus?)*, *pata (patria)*, *illi (illius)*. Preserve the parentheses verbatim,
contents untranslated (they are variant Latin, same family as the bracketed-variant
convention). The printed word outside the parenthesis is what gets rendered — or
carried, if it is not a word.

## Eriugena — register rules (Fable mini-pilot on 9176, 2026-09-16)

Calibrated on the *Commentarius in Evangelium secundum Joannem* (PL 122, Floss 1853, from the
single Laon codex 81), with 9175/9178/9181 read alongside. The genre is lemma-and-gloss
commentary, which the corpus knows — but Eriugena glosses with a Greek-trained ear and a fixed
Dionysian vocabulary, and his arguments move BY those words. These rules extend Tier-2; nothing
here relaxes Patterns 7–19. ⚠ The resume note's guess at his vocabulary (*processio,
superessentialis, causae primordiales*) is *Periphyseon* vocabulary and occurs **zero** times in
9176; the rules below are calibrated on what the work actually prints. Anchor pair:
`src/latin/9176/0000.md` + `src/english/9176/0000.md`.

### E1. *hoc est* is the spine — "that is," every time

118 instances in 20K words: italic lemma, then *hoc est*, then the gloss. Render **"that is,"**
uniformly — never "i.e.", "in other words", "meaning", and never dropped or fused into the
lemma. *id est* (35) is also "that is,"; the twin keeps the distinction. The formula is what
makes a sentence readable as commentary rather than prose, so its shape must be invariant.
*subauditur / ut subaudiatur* → "it is to be understood:" / "so that it be understood:".

### E2. *Ac si diceret* — the evangelist ventriloquised, no quotation marks

*Ac si diceret* / *dixisset* / *aperte diceret* → "As if he said:" / "As if he had said:" /
"As if he openly said:", colon as printed, and the paraphrase that follows takes **no
quotation marks** unless Migne prints them (Pattern 6). It is Eriugena's voice standing in for
the evangelist's; supplying " " would turn a paraphrase into a citation.

### E3. Greek stays Greek, and his Latin gloss of it is what gets rendered

Eriugena quotes the Greek himself (23 sites: ἐρχόμενος, ἔμπροσθέν μου, ἄνωθεν, ἔρημος,
Πρόδρομος, ἀκριδομελιτροφός…). **Carry the Greek verbatim in the English, in Greek script,
never transliterated, never translated away**; render his Latin gloss beside it. *sicut in
Graeco legitur / habetur / scriptum est* → "as is read in the Greek" / "as the Greek has it" /
"as is written in the Greek". Where the argument turns on the Greek against the Latin lemma
(ἄνωθεν *desursum* "from above" against *denuo* "anew", 0315A), **both renderings must stay
distinct in the English** — the whole point is that they differ. Etymologies keep their form:
*Judaea confessio interpretatur* → "Judaea is interpreted *confession*"; *Ἀκρὶς quippe
interpretatur locusta* → "for Ἀκρὶς is interpreted *locust*" — italics where printed.

### E4. The fixed vocabulary — one English word per term, for the whole work

| Latin | English | note |
|---|---|---|
| *natura* (110) | **nature** | never "being", "creation"; *humana natura* "human nature" |
| *theoria* (8; 9178 heads) | ***theoria***, italic | *contemplatio* (19) takes "contemplation", so *theoria* cannot; it is his term for the spiritual reading. Glossed ONCE per work in the cruces "standing decisions" |
| *theophania* | **theophany** | his own gloss *divinis apparitionibus* "divine appearances" carries it |
| *deificatio / deificari* | **deification / are deified** | never "divinization", never "theosis" |
| *inhumanatio / inhumanatus* | **inhumanation / inhumanated** | his calque of ἐνανθρώπησις, used BESIDE *incarnatio* (→ "incarnation") in the same work; the two must stay apart |
| *ierarchia / ierarcha* | **hierarchy / hierarch** | Floss's spelling stays in the Latin (Pattern 7) |
| *symbolum · sacramentum · mysterium · figura* | **symbol · sacrament · mystery · figure** | Dionysian set; never "sign" for *symbolum* |
| *littera · spiritualis intellectus* | **the letter · spiritual understanding** | |
| *intellectus* | **intellect** where it names the mind (*intellectus omnium*, the Son); **understanding / sense** where it names a reading (*alius intellectus in his verbis*) | |
| *species* (vs *fides*) | **sight** | *per speciem in altera* "by sight in the other [life]" |
| *virtus* | **virtue** (moral) · **power** (*virtus baptismatis*) · **heavenly powers** (*caelestes virtutes*, the angelic orders) | context decides; say which in a crux only if it was a real call |
| *substantia / persona* | **substance / person** | he flags his own usage (*in unitatem substantiae, vel, ut usitatius dicam, personae*, 0299C) — render it literally, it is a doctrinal marker |
| *Verbum / Dei Verbum* | **the Word / the Word of God** | |
| *praecursor* | **forerunner** | never "precursor" |
| *Gregorius theologus* | **Gregory the Theologian** | never expanded to Nazianzen (identification, not translation); *Maximus* as printed |
| *sanctus / beatus* + name | **saint Dionysius / blessed Augustine**, lower-case | corpus habit (17 *blessed Augustine*) |
| *perfidi Judaei* | **the faithless Jews** | as printed; Pattern 7, no softening |
| *theorica scientia* | **theoric knowledge** | ratified Wilson 2026-09-16 |
| *humanatio* | **humanation** | ratified 2026-09-16; kept apart from *inhumanatio* "inhumanation" and *incarnatio* "incarnation" |

### E5. The scholastic question forms keep their impersonal passive

*Quaeritur, cur…* → "It is asked why…"; *Sed respondendum / Sed ad hoc dicendum* → "But it
must be answered:" / "But to this it must be said:"; *Potest et sic intelligi* → "It can also be
understood thus:"; *Notandum, quod* → "It is to be noted that"; *Sciendum quoque* → "It is
also to be known"; *Ubi datur intelligi* → "Where it is given to understand". These recur in
every chunk; one form each.

### E6. The lemma is the Laon codex's John, not the Vulgate's — render it as printed

Eriugena's italic lemma is his codex's text and he says so (*vel, sicut in aliis codicibus
scribitur*, 0299A). Old Latin readings are expected. Render the lemma as printed, echoing
Douay/KJV wording only where the Latin matches it (Scripture policy); where his gloss exploits
a literal reading, keep the literal — *habitavit in nobis* is "dwelt **in** us" (0298A), because
the gloss *naturam nostram possedit* needs it. Pattern 14 `[var:]` applies but **only on a
plate-read column** (the ratchet): the collation stint fires it, the pilot logs candidates in
the cruces. The Vulgate/Old Latin question is never argued in the marker.

### E7. Fragments and lacunae — Floss's leader dots are carried, dot for dot

9176 survives as three fragments and 9178/9175 as scraps; Floss marks the codex's lacunae with
runs of spaced dots (39 runs in 9176) and rubrics like *Cetera desunt.* **Carry every dot run
exactly as printed** (Pattern 8 — never supply, never delete), in italics where Floss sets it
so; render the rubric (*Cetera desunt.* → *The rest is lacking.*). Heads keep their form:
*FRAGMENTUM I. CAP. I, 11-29* → *FRAGMENT I. CHAP. I, 11-29*.

### E8. Pattern 17 is load-bearing here, not decorative

Christ's *dico tibi* → "I say to thee", then *Oportet vos nasci denuo* → "you must be born
anew" — and Eriugena comments on the switch. Thou/you by NUMBER, without exception.

### E9. The Floss apparatus — the printed text is his emendation, the note is the manuscript

PL 122 is an edition, not a reprint. Floss's *Variae lectiones* at the foot record the codex's
reading against the text he printed (*notitiam ejus¹* … `¹ Cod. ei.`). The English renders
Floss's text (what Migne prints); it never adopts the codex reading; a crux may cite it. Marker
`[vl: key | note]`, Latin-only — ✅ approved 2026-09-16, `data/briefs/PL122-VARIAE-LECTIONES-RULING.md`.

### E10. Floss's NOTAE — his prose notes take `[fn:]` in the Latin and `[nt:]` in the English (Wilson, 2026-09-16)

Below the *Variae lectiones* Floss prints a second foot layer headed **NOTAE**, keyed by raised
letters restarting per page: sentences, often doctrinal (*J. Scotus pessime omnino docet…*) or
Jerome's etymologies with Hebrew. Found independently by all three 0001–0009 stints. **They are
Floss's, not Migne's** (inside Floss's edition, unsigned, never *EDIT.*), so they do NOT take `[cn:]`,
which would print Floss's words in Migne's voice. Latin: **`[fn: a | …]`** at the key; English: a
**translated `[nt: …]`** at the same point (Pattern 15 content test: they say something). Page label
**"Floss, notae"**. Hebrew is carried only where letter-certain; otherwise `[Hebrew]` and a crux.
⚑ **What a stint meets (implemented 2026-09-16):** the Latin chunk already carries `[vl: 1 | Cod. *…*.]`
(Floss's variant: Latin-only, write NOTHING for it in the English, and the English follows Floss's
printed text, never the codex) and `[fn: a | …]` (write a translated `[nt: …]` at the same point, in
the same order as any `[n:]`). Inside a marker, write `(Hebrew)`, not `[Hebrew]`: markers can't nest brackets.

### E11. Two printings of PL 122 — the English follows the reading that CONSTRUES (Wilson, 2026-09-16)

Our TEI follows the scanned plates line for line yet sometimes carries the better reading, including a
whole line the Harvard and Princeton copies omit (0306D): Corpus Corporum's copy-text was a different
printing of Migne with the same layout (cf. PL 114). **Both printings are Migne.** Where they differ,
the English follows the one that construes, the cruces record the other, and **no TEI patch is filed
toward the defective printing.** Where the plate is the sound one, patch toward the plate as before.
⚠ This overrides "What the English translates — THE PLATE WHERE READ" for PL 122 only, and only
where the two readings are a printing difference, never on a guess: the scanned reading must be read
at the plate, and the construing one must be printed somewhere (TEI or a copy), not conjectured.

**E11 EXTENDED to PL 63 and PL 64 (Wilson, 2026-12-02).** The same rule governs the Boethius works (A5 *Ars geometriae et arithmeticae*,
PL 63; A6 *De disciplina scholarium*, PL 64): our scan and the TEI's copy-text are two printings of Migne (PL 63: the TEI follows the second
printing; PL 64: the TEI mostly follows our scan), and the English follows the reading that construes, printed in one of them and never
conjectured. ⚠ **One difference from PL 122, because the TEI can side with the DEFECTIVE printing here: the TEI is patched TOWARD the construing printing**
(`data/tei-patches/<idno>.json`, `why` naming both printings and pages), so the Latin pane and the English agree. A printing difference never takes
`[sic:]`/`[var:]` (it accuses no one); the crux records the other printing. It applies only where the TEI's/our-scan's reading does NOT construe:
where it construes and only the other printing differs, nothing changes. Dropped or split type that the TEI copied (*es et* for *esset*) is the
commonest case. Worked sites: A5 1355B *ratione finis*; A6 1226D *Debet*. Unchanged: the plate is the sound one, patch toward the plate as before.

### E12. A single-letter non-word with an obvious reading — sense plus crux, no marker (Wilson, 2026-09-16)

PL 122 bars a `[sic:]` resting on one letter (the witnesses can't settle letters), and Pattern 7 allows
a sense rendering only beside a `[sic:]`. **For PL 122 the collision resolves this way:** where the
non-word differs by one letter from the only word the sentence can be (*quonium* for *quoniam*,
0319D), render the sense ("that") and log a crux naming the printed form. Where more than one reading
is possible, carry the non-word literally as Pattern 7 says.

### E13. A transposition takes `[cj:]`; a sentence-length variant note takes an English twin (Wilson, 2026-09-17)

- **Transposition.** Pattern 18's `[cj:]` covers two words the page prints in swapped order, not only a
  single wrong word, **when the author's own text settles it**. Worked case, 9176 @0347A: the page (both copies)
  prints *quas sola allegoria facti, non autem dicti, tradit*, while Eriugena defines the same allegory the
  other way three times nearby (0345A, 0345B, 0346D) and the very next sentence agrees with him. The printed
  words stay in the text; the marker reads `[cj: *facti, non autem dicti*; read *dicti, non autem facti*, …]`.
  A swap argued only from sense, with no such internal control, stays a crux.
- **Prose `[vl:]`.** A *Variae lectiones* note that is a SENTENCE, not a bare reading, keys `[vl: 5+ | …]` (TSV
  layer `vl-prose`) and gets a translated `[nt: …]` at the same point, by the content test that governs the
  asterisk and letter layers. First three: 9175 ⁵, 9178 ¹, 9181 ¹⁸. A bare `Cod. *ei*.` stays Latin-only.
- **Heads.** Floss's title and source block, and a sigla table, are restored as `<head type="book-title">`
  lines (one per line, in plate order) and render as the banner above the work. The title is translated in
  the English banner; shelfmarks, sigla and the bibliographic citation are carried verbatim.

### E14–E28. Eriugena's Latin VERSIONS (class C: E6 *Versio Ambiguorum*, E8 *Versio Dionysii*) — his Latin as Latin, `[gr:]` (Wilson, 2026-12-08: "All as recommended")

Adopted from the Fable convention pilot `translate/eriugena-versio-ambiguorum/PILOT.md` (§2 shows the rejected "window on his Greek" convention on the same lines). They extend E1–E13; nothing relaxes Patterns 7–19. They bind E6 (web and print) and E8 (with a 300-word check slice at E8 setup). Wilson's answers to the pilot's 13 questions, all as recommended: *pueris* "children"; *animus*/*mens* both "mind" (the one logged exception), *intellectus* "intellect"; *Sermo* of the Son "the Speech" (settle at the plate); print reuses the web English for cols 1062–1117 noting PG's differing readings; print apparatus = Gale's notes, web = Floss's; Ambiguum numbers = page furniture only; each chapter links its Ambiguum in the Maximus English; *resolutio* = crux only; PG 91 cited by the GREEK column, saying "Greek"; `[gr:]` written from day one, no ship until the builders handle it.

**E14. Latin as Latin.** The English renders what Eriugena's Latin says to a reader of the Latin, never what the Greek behind it says.
*Worked:* 1197C *gravatus pueris* → "weighed down by children"; not "fetters" (πέδαις). Floss's note carries the Greek.

**E15. Smoothing stops at what English requires.** Word order, articles, a pronoun object, a resolved participle are English's; a repaired agreement, a supplied verb, a connective of sense are not. A word the Latin lacks and English cannot do without goes in [square brackets].
*Worked:* 1199A *sensibus conferendo, quam ad Deum ferendo* → "carrying it along with the senses [rather] than carrying it toward God"; 1218D *principali animae* → "the principal [part] of the soul".

**E16. The Greek may choose, never supply.** Where the Latin word or construction honestly bears two senses, the Greek decides between them; it never gives the English a sense the Latin words cannot bear.
*Worked:* 1200C *virtutem … naturalem* → "a natural power" (δύναμιν chooses between *virtue* and *power*). 1198A *relinqueretur* stays "were left"; it does not become "be supposed" (ὑποληφθῇ).

**E17. Latin that will not construe is rendered as it stands, with a `[gr:]`, and takes no `[sic:]`.** The words are put into English in the order English allows and left unrepaired; the note gives Migne's Greek. A calque is not a printer's fault and accuses no one. (A one-letter printing fault is E12 and E26, not this.)
*Worked:* 1198D *possibili hominibus … in divina summitate* (no verb) → "on the divine summit possible to men", with note 10. For *de potestatis* (PG 91 col. 1400, print edition): both words rendered, "from … of power", never silently "of essence"; the note gives ἐξ οὐσίας / ἐξουσίας. That passage is outside this pilot and was not read at the plate.

**E18. His additions, omissions and other Greek are his text.** They are rendered in the running English without brackets and without correction; a note says Migne's Greek lacks or differs.
*Worked:* 1200C *qui sacram divinorum nobis mysteriorum scientiam sacre introduxerunt* is translated in line; Floss's note c says the Greek lacks it.

**E19. `[gr: …]`, a new English-only marker, the mirror of Pattern 16.** Form: `[gr: Migne's Greek ‹Greek words›, "gloss"]`, at the point of divergence, the Greek verbatim from `src/greek` checked at the PG plate, the gloss in the wording of our Maximus English. **It fires on two tests only:** (1) the Latin asserts something a reader of the Greek would not take away (a different fact, doctrine, polarity, name, an added or missing clause); (2) the Latin does not construe and the Greek shows why. It does **not** fire on his habitual equivalents (those go in the GLOSSARY), nor where a Floss or Gale note on that word already gives the Greek. Each `[gr:]` gets a `cruces.md` line with the PG column.
*Worked:* 1198B "changing the latter into charity and the former into joy `[gr: Migne's Greek τὸν μὲν εἰς ἀγάπην, τὴν δὲ εἰς χαράν, "the one (anger) into love and the other (desire) into joy"]`". Not fired: 1219B *famulari* for οἰκειῶσαι.

**E20. Name whose Greek, and never state a misreading as a fact.** A note says "Migne's Greek", never "the Greek". It says his Latin "answers" or "would answer" a word, never "he misread". Before writing any such note the stint reads PG 91's *Variae lectiones* for that line; where ed. Gal., cod. Gud. or the *apographum* carries the reading his Latin implies, the note says so.
*Worked:* 1199D *habitum*: "answers ἕξιν, which Migne records as the reading of ed. Gal." Not: "he mistook ἕξειν for ἕξιν".

**E21. Floss's NOTAE are carried whole, as he wrote them (E10 applied to notes that argue from the Greek).** Translated in full, abuse included (Pattern 7); his Greek verbatim as he prints it, even where it is not Migne's; his Latin gloss of it translated; his corrections never enter the English text. The Greek letters are controlled against PG 91's Greek column and *Variae lectiones* (the archive copy of PL 122 is 1-bit and cannot settle an accent). Where his Greek is not Migne's, the `[nt:]` is followed by a `[gr:]` saying so.
*Worked:* n638 b → "In the Greek, περικινηθέντα. Perhaps he had read προκινηθέντα. J. Scotus saw nothing at all here …" then `[gr: Migne prints παρακινηθέντα and records περικινηθέντα as the reading of ed. Gal.]`.

**E22. Vocabulary is chosen from the Latin word; the Maximus English is shared where it is also a natural English for that Latin.** The test: *would a translator with no Greek in view accept the ruled Maximus word for this Latin word?* Yes: use it, so the two Englishes can be laid side by side. No: his word wins and the GLOSSARY records the pair. Two Latin words for one Greek word stay two English words.
*Worked:* shared: *motus* motion, *passio* passion, *habitus* habit, *concupiscentia* desire. His: *furor* fury (θυμός, ours "anger"), *actio* action (πρᾶξις, ours "practice"), *caritas* charity (ἀγάπη, ours "love"), *operatio* operation (ἐνέργεια, ours "activity"). Two for one: *voluptas* pleasure in the head of Cap. VII, *delectatio* delight in its text (ἡδονή both times).

**E23. λόγος: render the word he chose.** *Verbum* the Word; *verbum* word; *sermo* speech, or discourse where it is an oration; *ratio* reason, *rationes* reasons, "account" only in *rationem reddere*; *Scriptura* Scripture. Never "principle", and never harmonised to the choice our Maximus English made at the same place. His choice is a reading of the passage and is the thing being translated.
*Worked:* 1198A *sermonem excelsum excelsus supereminet intellectus* → "a lofty intellect rises above lofty speech". 1196B *in aeternis suis rationibus* → "in his eternal reasons".

**E24. A Greek word he left untranslated stays untranslated.** In Greek script it follows E3, in the case he wrote. Declined in Latin letters and not glossed (*archetypiam*), it is carried in italics in its nominative (*archetypia*) with one note at first use, unless E4 already fixes an English (theophany, hierarchy, *theoria*).
*Worked:* 1196A "What shall I say of the καταφατικὴν and ἀποφατικὴν θεολογίαν". Print edition: "the *archetypia*".

**E25. The lemma is Eriugena's Latin of Gregory, and the heads are PL 122's.** The lemma is rendered as printed, italic as printed, with no quotation marks (Pattern 6) and never corrected toward Gregory. *CAPITULUM n* → "CHAPTER n" with its rubric as printed. The Ambiguum number is not put in the text; it belongs to the page furniture (crosswalk).
*Worked:* "CHAPTER I. FROM THE DISCOURSE ON HOSPITALITY. On this: *I spare it as a fellow-worker …*"

**E26. E11 extended to PG 91's Latin column.** PG 91 reprints this version from Gale, collated with Floss: it is a second printing. Where PL 122 fails to construe by a letter or two and PG 91 prints the construing form, the English follows the construing form and the crux records both; no `[sic:]`. It never runs the other way for sense, and it applies only to forms read at both plates.
*Worked:* 1219B PL *ipse* (plate) against PG *ipsi*, with *sancti … intellexerunt*: English "themselves". (PG's reading here is from OCR; the stint reads the plate before relying on it.)

**E27. Our Maximus English is cited, not borrowed.** No sentence is lifted from it: it translates another text. The gloss inside a `[gr:]` uses its wording, so the two editions agree about what the Greek says. Each chapter is cross-referenced to its Ambiguum in the Maximus English; the Maximus text is linked, never re-hosted.
*Worked:* note 8's gloss "having made myself simple toward God by an undivided identity of inclination" is `maximus-confessor-ambigua/0006` ⟦p1⟧⟦s1⟧ verbatim.

**E28. Address follows Pattern 17 and the printed capitals.** Charles is *Vos*: "You / Your" where PL capitalises, "you / your" where it does not. John of Cyzicus is *vos*: "you". A singular (*arbitreris, probatissime*) is "thou". The superlatives of address are kept at full weight; *Εὐσεβέστατε Regum* keeps its Greek (E3; Floss's note a on n636 says he "affects Greek, as elsewhere").
*Worked:* 1195A *orthodoxissime Regum, servulo vestro* → "most orthodox of Kings … your little servant".

## Martyrologies — calendar headings (Wilson, 2026-09-21)

Set for the Usuardus pilot (9198 + 9215, one work split across PL 123/124) and binding on every
martyrology or saints'-calendar work after it (Ado, Wandalbertus, the anonymous one). Migne heads
each day with the Roman date plus an editor's day number, under a month head:
`MENSIS MAIUS HABET DIES XXXI.` / `VI Non. Die 2.`

**M0. Scope: the martyrology's text only (Wilson, 2026-09-21).** In PL 123/124 each day's entry is
set full width, and under it runs Solier's two-column *Observatio* (1714): his collation of the
entry against Antwerp, Brussels, Greven, Molanus and the rest. Corpus Corporum carries only the
full-width band. **The Observationes are not translated.** The About page says they are present in
Migne and left out. They are commentary on the text, not Migne's foot-note apparatus, so the `[cn:]`
recovery rule does not reach them. The plate spot check reads the full-width band for notes keyed
INSIDE it. Map for PL 123 `patrologiaecurs29goog`: **leaf = (col + 29)/2** (n310 = cols 591/592,
n317 = 605/606, corners read 2026-09-21).

**M1. Both dates, ROMAN FIRST, then the modern date after a middle dot.** The Roman reckoning is
part of the text and keeps the source's order. The modern date comes from Migne's own `Die n` and
the month head, so it is a reading of the page, not a conversion of ours.

    MAY HAS 31 DAYS.
    On the Kalends · 1 May
    The sixth day before the Nones · 2 May
    The day before the Nones · 6 May
    On the Nones · 7 May
    The eighth day before the Ides · 8 May
    On the Ides · 15 May
    The seventeenth day before the Kalends · 16 May

- Kalendis / Nonis / Idibus → **On the Kalends / On the Nones / On the Ides**.
- A numeral n → **The nth day before the …** (inclusive Roman count, as printed; never recompute).
- II (or *pridie*) → **The day before the …**, never "the second day before".
- **Don't supply the month the Roman form leaves out.** After the Ides, *Kal.* means the NEXT
  month's Kalends. The modern date already disambiguates, so the English adds no "of June".
- Month head: *Mensis Maius habet dies XXXI* → **MAY HAS 31 DAYS.** (Arabic numerals, caps kept).
- If `Die n` and the Roman date disagree, print the Roman date as printed, take the modern date
  from `Die n`, and raise a crux. Never silently reconcile them.

**M2. The inline Bouillart brackets are the EDITOR'S apparatus. Translate them in place, never mark
them as ours.** Corpus Corporum keeps 93 of them in the running text (40 in 9198, 53 in 9215):
`[Bouillart., Augendi]`, `[Bouillart. om. natalis]`, `[Interserit Bouillart.: In Mauritania
Caesariensi, sanctae Martianae virginis et martyris]`. They give the 1718 Saint-Germain edition's
readings, and several add whole commemorations, so an English-only reader needs them. Same class as
the inline bracketed *Forte* (CLAUDE.md, 9004): Migne's page, not our marker.
- Keep the square brackets and the name. Render the verb: *Bouillart., X* → **[Bouillart: X]** ·
  *om.* → **[Bouillart omits *natalis*]** · *add.* / *Addit* → **[Bouillart adds: …]** ·
  *Interserit* → **[Bouillart inserts: …]** · *Apud Bouillart.:* → **[In Bouillart: …]**.
- A bare VARIANT WORD stays Latin, italic, in the case printed (*[Bouillart: Augendi]*), because it is a
  reading, like *Forte earum*. An added CLAUSE or entry is translated in full, because it says something.
- Leader dots inside a bracket (`. . . . .`) are carried dot for dot (E7).
- ⛔ No `[sic:]`, `[var:]` or `[cj:]` on a Bouillart reading. It is a witness, not a defect.

## Papal letters — Innocent I, PL 20 (Wilson, 2026-09-23)

Set for 7089 *Decreta*, 7090 *Epistolae et decreta* and 7091 *Epistolae* (the letters Coustant
rejects), and binding on any later PL decretal collection printed from Coustant's *Epistolae
Romanorum Pontificum* (1721). Scan: `raw/scans/pl020/pl020.pdf` (archive.org `PatrologiaLatina`,
*Patrologia Latina Vol. 20.pdf*). **PDF page = (col + 11)/2**, calibrated at the printed corners on
p. 250 (489/490) and p. 319 (627/628). ⚠ The `patrologiaecurs75unkngoog` item listed for PL 20 in
`volumes.json` is an Augustine volume, so don't use it.

**P0. Coustant's lettered foot notes are IN SCOPE, in full, and every one gets an English twin
(Wilson, 2026-09-23).** Every page of 7090 carries about 12 notes keyed a, b, c… under both
columns, around 40% of the page: variant readings from the manuscripts and editions (Colb., Crab.,
Merl., Isid., Quesn., Rom., Garn.…) plus explanatory notes. Corpus Corporum carries none of them,
not even the keys. It's the same class as Bouillart on Usuardus and the CLAUDE.md asterisk and
letter layer, and unlike Solier's Observationes (M0) because these notes are KEYED INTO the text.
- Latin: `[cn: a | …]` at the printed key, via `data/plate-notes/<idno>.tsv` and a re-chunk.
- English: an `[nt: …]` opposite every note. Inside the twin, M2's rule applies: **a bare variant
  word stays Latin, italic, in the case printed** (*Merl., sive; Crab., saevae* → *Merlin: sive;
  Crabbe: saevae*). A note that says something is translated in full.
- Sigla: expand an editor's or edition's name the first time it appears in each note (Merl. →
  Merlin, Crab. → Crabbe, Quesn. → Quesnel, Garn. → Garnier, Isid. → the Isidorian collection, Rom. →
  the Roman edition). A manuscript siglum stays as printed (*Colb.*, *Corb.*, *Thuan.*).
- ⛔ No `[sic:]`, `[var:]` or `[cj:]` on a Coustant reading. It's a witness, not a defect.
- The key letters restart on every page. The sequence check runs per page: a gap in a–m on one
  page is the detector for a crop that came up short.

**P1. 7091: translate the GREEK where Migne prints it, and use the Latin only as a check
(Wilson, 2026-09-23).** The forged letters to Arcadius and others were composed in Greek and come
down through Nicephorus Callistus and Glycas. Migne sets the Greek facing his Latin. The PG register
rules apply to those letters (above: "Translate the Greek; the Latin column is a verifier"). The one
letter that Coustant says survives only in Latin is translated from the Latin. Where the Latin
departs from the Greek, the English follows the Greek and the difference goes in the cruces file.

**P2. Byline: 7091 is Ps.-Innocent I (Wilson, 2026-09-23).** Migne heads it *Epistolae S.
Innocentio I attributae*, and Coustant's Monitum argues they're forgeries (Eudoxia is assumed alive
after Chrysostom's death, which she did not live to see). Same treatment as Ps.-Eriugena on 21405.
7089 and 7090 are bylined Innocent I. Where 7089's *Monitum* or Labbe's *Observatio* doubts a
particular canon, that doubt goes in the About text, not the byline.

**P3. Badge: 7090 ships "New English translation" (Wilson, 2026-09-23).** Triage judged the
collection as a whole ("no complete English"). But single letters have long been in English (Ep.
XXV to Decentius, Ep. VI to Exuperius, and Epp. XXIX–XXXI, which are Augustine Epp. 181–183).
Recorded as `translation.priorEnglishKnown` on the work, which `scripts/lib/first-english.mjs`
reads. `workStatus` stays as triage wrote it (CLAUDE.md rule 8). 7089 and 7091 keep "First".

## Late-antique panegyric and ekphrasis — register rules (Fable mini-pilot on Procopius of Gaza, PG 87.3, 2026-11-05)

Calibrated on the *Panegyric on the Emperor Anastasius* §§ 1–2 (cols 2793–2797, Villoison's text from cod.
Marc. gr. 428), with the *Buildings* I.1 excerpt and the *Monody on Hagia Sophia* that Migne prints after it
read alongside. The genre is new to the corpus: classicizing Attic epideictic of the Gaza school (Procopius,
Choricius), periodic, figured, allusive, with almost no Scripture. Everything in the PG register above carries
over (Tier-2 literalism, every clause rendered, markers sacred, the Latin a witness never a source); nothing
here relaxes Patterns 7–19. Anchor: the foot of `translate/procopius-rhetorica/CARD.md` (English + T/S/P notes +
OCR rows for p-0011:6 – p-0013:22).

### R1. The period is the unit

Procopius builds in balanced periods: a μέν clause answered by δέ three lines later, a γάρ that explains the
whole preceding sentence, a figure that occupies a full stop. **Carry the period whole wherever English can
bear it**; split only where the Greek already has a colon (·) or a full stop. Never paraphrase a figure into
the statement it stands for (the meadow, the hand held out to the sea, the lover rising to the sight, the
seer who knew the future): the image *is* the argument. English sentence length in the anchor runs to 60
words without strain; that is the ceiling, not a target.

### R2. *thou* for the emperor, by number not by rank

The Panegyric addresses Anastasius in the singular from the first line (ὦ κράτιστε βασιλεῦ … ἐπὶ σοὶ … τοῖς
σοῖς τροπαίοις) to the last, so it is **thou/thee/thy** throughout — the standing PG rule that the second
person is a number marker, applied to a 30-section speech. It happens to give the English its ceremonial
height, but that is a by-product; never *thou* for reverence where the Greek is plural, never *you* to soften.
The orator's own plural (τολμήσομεν, "we shall dare") stays "we".

### R3. One word for βασιλεύς per referent

**emperor** for the Roman ruler (Anastasius, Justinian), **king** for the ancients the panegyric measures him
against (Cyrus, Agesilaus, Philip, Alexander) and for myth (Eumolpus). βασιλεία = *empire* (realm/office) or
*reign* (time); ἡγεμονία = *rule*; ἀρχή by sense. The comparison sections (XXV–XXVII) turn on the same Greek
word for both, and the English keeps the two apart deliberately: it is an emperor outdoing kings.

### R4. Allusion stays allusion; the note carries the learning

Epidamnus, the Phaeacians, the earth-born Athenians, Eumolpus taking the priesthood, Aristides and
Pisistratus on taxes — **render the name and the predicate as printed, never expand them in the text**, and
give a one-line P or S note on first occurrence where a reader would be lost (Thucydides I.24 for Epidamnus;
Corcyra = Phaeacia). The Latin column's *me Hercule* for μὰ Δία is Villoison's idiom: the English keeps Zeus.
Greek divine and heroic names stay Greek (Zeus, Ares, Heracles, Pythian Apollo) — the PG rule, against the
Latin's Jupiter/Hercules.

### R5. Villoison smooths; the English does not

His Latin is a careful translation that quietly repairs the manuscript's rough places (τῷ μὲν θατέρου ψιλῶς
ἀπολαύειν, a μέν with no δέ, becomes *quae bona, iis plane frui*). **Translate the Greek as printed, and put
the Latin's reading in a T note** (anchor n. 4). Where the Latin and the Greek disagree on a name, number or
negative, suspect the OCR first (card rule); where they agree on a surprising reading, it is real, and if
wrong it is `print`, not `ocr`.

### R6. Section marks and the three-work seam

Letter-numerals used as section MARKS (Αʹ … Λʹ) render as arabic numerals with a period opening their own
paragraph (the Nicetas rule); in-prose numerals are English words. The Kraken misreads the marks (Πʹ for Ηʹ,
Αʹ for Ιʹ/Λʹ, stigma lost in 6/16/26): **number by sequence against the Latin column's Roman numerals.** The
*Buildings* excerpt and the *Monody* carry no marks. Each of the three pieces opens with its title in capitals
on its own line; the Gaza/Caesarea attribution is site about-text, never a translator's gloss.

### R7. Fixed vocabulary (full table: `translate/procopius-rhetorica/GLOSSARY.md`)

ἀρετή virtue · εὐεργέτης benefactor · ἀμοιβή requital · δωρεά gift · φιλανθρωπία humanity (kindness to
strangers of the Phaeacians) · φιλοτιμία ambition · τύχη fortune · τὸ Κρεῖττον the Higher Power · λόγος
speech / λόγοι words · ὑπήκοοι subjects · τρόπαιον trophy · τὸ χρυσάργυρον the chrysargyron. Hagia Sophia:
νεώς church · θόλος dome · ἀψίς arch · πεσσός pier · μηχανικός master-builder · λῶροι the so-called *loroi*
(transliterated, one T note).

- **EN/Greek ≈ 1.35** on the anchor (≈700 Greek words → ≈950 English) — budget by that for epideictic prose.

## Seventh-century dogmatic letter and festal homily (Sophronius) — register rules (Fable mini-pilot on PG 87.3, 2026-11-05)

Calibrated on the Synodical Letter to Sergius, opening (cols 3148–3149) and *On the Annunciation* §§ 1–2
(cols 3217–3220), Mai's and Ballerini's texts with their facing Latin. The genre pair is new to the corpus and
will recur at once: the monothelete controversy (Maximus, *Epistulae*, PG 91, queued next; the *Disputatio cum
Pyrrho*; the Lateran *acta*) is written in exactly this technical vocabulary, and the Marian and sanctoral
homilies of the seventh and eighth centuries (Andrew of Crete, Germanus, John of Damascus) in exactly this
festal one. Everything in the PG register above carries over (Tier-2 literalism, every clause rendered, markers
sacred, the Latin a witness never a source); nothing here relaxes Patterns 7–19; the fixed equivalences already
ruled above (οὐσία essence · φύσις nature · ὑπόστασις hypostasis · πρόσωπον person) are extended, not
reopened. Anchors: `translate/sophronius-orationes/ANCHOR-synodica.en.md` and `ANCHOR-or2.en.md`, repeated at
the foot of that work's `CARD.md`.

### R1. The technical vocabulary is a closed table, held across the whole controversy

A dogmatic letter argues with about forty words, and the argument *is* the words: Sophronius's case against one
operation rests on keeping ἐνέργεια apart from ἐνεργῶν, φύσις from ὑπόστασις, διαίρεσις from μερισμός, and
θέλημα from θέλησις. **One English word per term, the same word in every chunk and every later work of the
controversy** — the table is `translate/sophronius-orationes/GLOSSARY.md`, first section, and Maximus inherits
it. The choices that bind: ἐνέργεια = *operation* (never "energy", never "activity"); θέλημα = *will*,
θέλησις = *volition*; ἰδιότης = *property*, ἰδίωμα = *idiom*; ἕνωσις = *union*, συνάφεια = *conjunction*;
Chalcedon's four adverbs = *without confusion, without change, without division, without separation*;
μεριστός/ἀμέριστος = *partible/impartible* (so that διαίρεσις can keep *division*); οἰκονομία = *economy*;
θεανδρικὴ ἐνέργεια = *theandric operation*; ὁμοούσιος = *consubstantial* (the creed's word, the one οὐσία-root
not rendered on the "essence" stem); Θεοτόκος = *Theotokos*, because Θεομήτωρ = *Mother of God* stands beside
it in the same homilies and the two must stay distinguishable. **A synonym for elegance is an error, and a
doublet (ἄτρεπτος καὶ ἀναλλοίωτος) is two glossary words, never one word and a flourish.**

### R2. The honorific plural is a plural: *you* to a patriarch, *thou* to the Virgin

Pattern 17 applied without exception. The Letter addresses Sergius in the plural from its first vocative to its
last (παμμακάριστοι, θεοτίμητοι, μακαριώτατοι, σοφώτατοι, πανιέρους ὑμᾶς, ὑμετέραις; no singular σύ in 10,500
words), so Sergius is **you**, and the plural vocatives stay plural ("all-blessed ones", "most wise ones"). The
English loses nothing: the plural is the letter's ceremony, and the reader sees it. Gabriel and the Virgin
address each other in the singular (χαῖρε, σοι, σύ) and are **thou** in every speech; so are God, Christ, the
Cross and the Forerunner when apostrophized; "brethren" and every ὑμεῖς are **you**. The congregation's
"brethren" and the Virgin's "thou" can stand three lines apart; that is the Greek, and the number rule is what
makes it visible.

### R3. The period is the unit; the doublet is a member, not padding

The Letter's sentences run to eighty words with their μέν … δέ balances, participial chains and οὐ μὴν ἀλλὰ
καί climaxes; **carry them whole wherever English can bear it**, splitting only at Migne's colon (·) or full
stop. Sophronius argues by near-synonym pairs and triple comparatives (ἀγαθῶν ἁπάντων ἀγαθώτερα, καὶ χρηστῶν
ἁπάντων χρηστότερα, καὶ πάντων θαυμασίων θαυμασιώτερα): **every member rendered**, each with its own English
word; the English may be ungainly, and that is the register. The anchor ratio is ≈ 1.4 English words per Greek
on the figured pages (the lament, the triple good tidings), lower on the dogmatic body.

### R4. The anathema catalogue keeps its form

"I anathematize X, and Y, and Z, and all who …" — first person, one verb (*anathematize*), the names in their
standard English forms whatever the Greek's spelling (Ἀπολλινάριος / Ἀπολινάριος both print), each party-name
as the English has it (Arians, Nestorians, Eutychians, Acephali, Jacobites). The catalogue is a text with a
reception history and a reader will look names up in it: **no expansion in the text, a one-line P note where the
bearer is ambiguous** (two Peters, two Theodosii, two Julians). The five synods are "the holy synods" with their
cities; "council" only in a note.

### R5. Festal figures are the homily: anaphora, apostrophe, dialogue

The festal homily works by repetition — εὐαγγέλια said three times, Χαῖρε opening nine clauses in a row, ὅτε …
ὅτε … through twenty cola — and by apostrophe (to the Virgin, the Cross, the Forerunner) and staged dialogue
(Gabriel and the Virgin, speech answering speech). **Keep every repetition at its full count and in its place**
(the anchor's "good tidings, brethren, good tidings, and again I will say, good tidings"); never vary the
repeated word; never merge two cola; keep the speeches inside Migne's « ». The preacher's own frame ("brethren",
"I will say", "what then does that athlete say?") stays in his voice and number.

### R6. Scripture as printed; the pastiche is the author's

The homilies quote the LXX and the New Testament as printed and then **rewrite the quotation in the author's own
words** (the Synodical Letter's second Job 29, every clause after "in darkness" Sophronius's own; Or. II's
Luke 1 re-sung in Gabriel's mouth). Translate what is printed; a familiar verse may echo traditional English
where the Greek matches it; an S note gives the reference and, once, says the pastiche is his. The LXX's own
forms stand (ηὔγει, ὑλώδης, ἁδροί) and are not misreads.

### R7. Section marks; a letter has none; a fragment is marked where it starts

Or. II's Αʹ … Νʹ and Or. VII's lower-case αʹ … κʹ render as arabic numerals with a period opening their own
paragraph, numbered by sequence with the Latin's Roman numerals as witness (the Kraken garbles and drops them).
**The Synodical Letter has no marks in the Greek and no numerals in the Latin**: paragraph by sense, nothing
numbered. Where Migne prints a fragment beginning mid-sentence (Or. V at col. 3309), the English carries the
title line at that point and a T note on the first sentence saying so; the sentence is rendered as it stands,
with no supplied beginning.

### R8. Titles, headings, liturgical formulas

Each piece opens with its fixed English title in capitals on its own line, then the printed heading's
attribution clause in italics as printed. Εὐλόγησον, Πάτερ = "Give the blessing, Father." (the liturgical
received-English rule above); δεσπότης = *master* (capital for Christ), συλλειτουργός = *fellow-minister*,
ἱεράρχης = *hierarch*.

- **EN/Greek ≈ 1.4** on the anchors (720 → ≈1,010; 390 → ≈560) — budget by that for both registers' figured
  pages; the plain dogmatic body runs nearer 1.25.


## Seventh-century ascetic and dogmatic letter (Maximus) — register rules (Fable mini-pilot on PG 91, 2026-11-06)

Calibrated on Letter 1 to George, prefect of Africa, opening (cols 364–365), Combefis's text with his facing Latin.
The Sophronius section above carries over whole (R1–R8: the closed technical table, number-marked second person, the
period as unit, scripture as printed); the dogmatic letters (12–15, 19) are that register and inherit that glossary.
What is new is Maximus's paraenetic prose, which no shipped work had. Anchor:
`translate/maximus-epistulae/ANCHOR-ep1.en.md`, repeated at the foot of that work's `CARD.md`.

### M1. A noun for his noun

Maximus thinks in substantivized adjectives and verbal nouns — τὸ ὡσαύτως ἔχειν, τὸ εὐέμπτωτον καὶ εὐσκέδαστον, τῆς
γνώμης τὸ βάσιμον, τῆς διαθέσεως τὸ στάσιμον, τοῦ τρόπου τὸ ἥμερον — and the sentence is built on them (the
threat "shifts the stability of thy disposition", not "unsettles thee"). **The English keeps a noun phrase where the
Greek has one**: "the holding ever the same", "the proneness to fall", "the firm footing", "the stability", "the
gentleness of thy manner", "the soul's good tension". Turning these into verbs reads better and loses the thing he is
talking about, which is a state of the soul, not an event.

### M2. The inference is spoken

γάρ, ἄρα, τοίνυν, εἰ γάρ … , πῶς; — Maximus argues out loud, in the paraenesis as much as in the dogmatic letters
("For if what is longed for by him is one … then he too … has become one"). Every connective is rendered at its
weight ("for", "then", "therefore", "if … then"), and a rhetorical question stays a question. In the dogmatic letters
the dilemma (ἤτοι γενικὴ … ἢ μοναδική) and the reductio (εἰ δὲ … πῶς …) keep their form, step by step, and a definition
is rendered as a definition.

### M3. The ascetic table is closed too

γνώμη = inclination (never "opinion", "mind", "judgement"; κρίσις = judgement) · διάθεσις = disposition · ἕξις =
habit · σχέσις = relation · κίνησις = movement, στάσις = rest · λόγος/τρόπος = principle/mode in the technical pair,
by sense elsewhere · ἔρως = yearning, πόθος = longing, ἔφεσις = aspiration, ἐπιθυμία = desire, θυμός = anger, ὄρεξις =
appetite · ἡδονή/ὀδύνη = pleasure/pain · ἀπάθεια = dispassion · φιλαυτία = self-love · θέωσις = deification · πρᾶξις /
θεωρία / γνῶσις = practice / contemplation / knowledge · μοναδικός = singular (never "monadic"). The full table:
`translate/maximus-epistulae/GLOSSARY.md` § II.

### M4. Anaphora at full count

μὴ χρόνος … μὴ ἀπειλή … μὴ λόγος … μὴ ὄρεξις … μὴ πόθος; μὴ νόσος, μὴ ὑγεία, μὴ πλοῦτος, μὴ πενία, μὴ ψόγος, μὴ
ἔπαινος, μὴ θάνατος, μὴ ζωή, μὴ τὸ παρόν, μὴ τὸ μέλλον: every member, in order, each with its own "not"; the
English list is as long as the Greek one.

### M5. The addressee's number is the Greek's

Most letters are to one man and run in the singular: *thou* throughout (δέσποτά μου εὐλογημένε = "my blessed master",
σε = thee). Maximus can turn to the plural inside the same sentence (καθ᾿ ὑμᾶς εὐλογημένοις = "blessed ones such as
you") and back; the English follows each pronoun. His own "we the lowly" is plural and stays so.

### M6. Combefis's apparatus is not the text

The note calls (a), (b), (1), (2) printed inside the Greek are stripped (kind `stray`); Combefis's Latin notes at the
foot are read separately and go to the cruces. His Latin version paraphrases freely (κατὰ γνώμην → *mentis proposito
ac voluntate*) and is a witness to the sense only.

- **EN/Greek ≈ 1.4** on the paraenetic anchor (590 → ≈820); the dogmatic letters run nearer 1.25.

## Greek verse (anacreontics, hemiambs) — register rules (Fable mini-pilot on the *Hymni*, PG 91.1417–1424, 2026-11-15)

The first verse work in the corpus, and the rulebook Sophronius's *Anacreontica* (PG 87.3733–3839) inherits. Anchor:
`translate/maximus-hymni/ANCHOR.en.md` (Hymn III entire, Hymn I lines 1–33), read it before translating a line. Everything in
"Register (PG / Greek)" and the Patterns still holds (Pattern 7 above all: literal; Pattern 17: thou is the singular). What
verse adds is the LINE, and every rule below is about what the line may and may not do.

### V1. The sentence is the unit of sense; the line is the unit of the page
Migne prints the verse in lines (8a: so do we, one for one), and prints a Latin verse rendering beside it that keeps the
line COUNT while moving words between lines inside a sentence. That is the model, and it is on the plate. **For each Greek
sentence, the English has exactly as many lines as the Greek, and the whole hymn therefore has the same line count as the
Greek.** Never merge two lines, never split one, never carry words across a sentence boundary. Inside the sentence, put in
each English line what its Greek line holds wherever English order bears it; where it does not, move the fewest words the
shortest distance (a genitive up one line, a verb down one) and never further than the sentence. A reader's eye goes
straight across the row: he should usually find there what he was looking for.

### V2. No metre, no rhyme, no padding
The English is plain, literal lines in a prose rhythm. Do not count syllables, do not reach for an iambic fall, do not add
a word to fill a short line or drop one to trim a long one. A Greek line of two words gives an English line of two or
three. English that scans by accident is fine; English bent to scan is a Pattern 7 defect, the same as any other
embellishment.

### V3. What the metre made the poet do is not rendered
Epic and Ionic forms (ἔην, Θεοῖο, ὑδάτεσσιν, τεόν, Μαρίης, -ῃσι) are metrical dress: render the plain word, with no
archaism beyond the house *thou*. Filler particles (τε … τε, γε, ῥα, a second δέ) are rendered only where they carry
logic; M2 ("the inference is spoken") applies to γάρ, οὖν, ἐπεί, ἀλλά, never to a τε that only fills the foot.
Interjections (οἴμοι, φεῦ) are words, not filler: each is rendered, in its own line (*alas*, *ah*), one English word per
Greek word across the work.

### V4. A compound epithet stays an epithet
παγκάκιστος, παντεχνήμων, ἀπειρολέκτρου, τρισήλιος: one English epithet each, a hyphenated compound where English has or
will take one (*all-wicked*, *three-sunned*), otherwise the shortest phrase (*skilled in every art*, *unwedded*). Never a
relative clause where a phrase will do, and the same English every time the epithet returns (glossary). Poets coin; a coinage
that is transparent in Greek may be as new in English as it is in Greek.

### V5. Every line begins with a capital; punctuation is the plate's
Migne capitalises each line of the Greek and of the Latin; the English does the same (it is the plate's layout, Pattern 8).
Punctuation follows the Greek at the corresponding point of sense, with · rendered ; or : as in prose. No dashes, no
exclamation marks the plate does not print.

### V6. Acrostics are noted, never imitated
Hymn III's line initials spell ΜΑΞΙΜΟΣ ΤΑΔΕ ΓΡΑΨΕΝ ("Maximus wrote these"); Sophronius's anacreontics run alphabetic
acrostics by stanza. The English never bends a word to reproduce one. The acrostic is stated once: a T note at the first
line of the poem, and in the "On this text" note. Where the plate prints the stanza letter or a refrain (the *koukoulion*)
as a line of its own, it is a line of the text and is carried as printed.

### V7. The facing Latin is a paraphrase in verse: a witness at one further remove
It reorders lines, expands, and sometimes simply misses (Hymn I line 1: τλήμονα, *wretched*, is *beatum* in the Latin).
The English follows the Greek. `[lat: …]` (Pattern 16) is for a departure of SENSE that a reader comparing columns would
take for ours (the *beatum* case); never for reordering, expansion or a looser word, which is every line. Expect a handful
of `[lat:]` per hymn, not dozens. A Latin line that renders two Greek lines (1423, G19–20) is not a defect of either.

### V8. Metre is evidence about the base, never a licence to emend
Hemiambs run seven syllables (x – ⏑ – ⏑ – –), anacreontics eight (⏑ ⏑ – ⏑ – ⏑ – –). A line of our Greek that will not
scan is a lead: look at the plate. If the plate prints it, it is Migne's (or his poet's) and stays; the crux says the line
does not scan. Never restore a reading because the metre wants it.

### V9. Headings, divisions, the unit of display
A hymn's printed title is prose and is translated as prose (*Hymn of thanksgiving and supplication to God*). A blank line
stands only where Migne prints a division: between hymns, at a stanza break he sets, at a refrain he sets apart. The
*Hymni* have none inside a hymn, so each hymn is one unbroken run of lines. Column anchors `[1419]` and band letters
`[b: B]` open the line they fall on. In the chunk files one printed line is one line of the file, in the Greek, the Latin
and the English alike; the builder must keep the line break and may align by line number within the sentence (V1 is what
makes that possible), so the sentence aligner is not run on verse.

### V10. Fixed vocabulary (full table: `translate/maximus-hymni/GLOSSARY.md`)
ξένος / ξένως *strange / strangely* (never *wondrous*, never *as a stranger*); πλάστης *Moulder*, πλασθείς *moulded*; νόες
*minds* (the angels); τρυφή *delight* (Eden's); μόρος *doom*; πρόνοια *providence*; ἄφραστος *unspeakable*, ἄῤῥητος
*ineffable* (two words, kept apart); ἀρχή said of the Father *source*, γόνος *offspring*, ἄημα *breath*; σπλάγχνα
*compassion*; ὄφις *serpent*, δράκων *dragon* (kept apart); ψάλλειν *to sing*, ὑμνεῖν *to hymn*; κράτος *might*.

## Latin verse (Boethius, PL 63–64): register rules (Fable pilot, 2026-12-02)

The first Latin verse translated as verse in the corpus, and the rulebook the *Consolatio*'s 39 metra (text 7747, PL
63.580D–870A, 908 lines) inherit. Anchor: `translate/boethius-verse/ANCHOR.en.md` (*Consolatio* I m.1 in elegiacs, I m.7
in adonics, III m.9 in hexameters, and the eight lines that close *De disciplina scholarium*, 1238D); read it before
translating a line. Everything in the Latin register and the Patterns still holds (Pattern 7 above all: literal; Pattern
17: thou is the singular). The rules are numbered LV, not L (the liturgical ordines hold L1–L8) and not V (Greek verse,
above). Where an LV rule says the same as its V twin it says so, so that neither is read without the other.

### LV1. The sentence is the unit of sense; the line is the unit of the page
As V1. **For each Latin sentence the English has exactly as many lines as the Latin**, and a sentence is what the PLATE
closes with a full stop (not our TEI: at I m.1 line 1 and I m.7 line 28 the TEI prints a full stop where the plate has a
comma, and each would cut a sentence in two). Never merge two lines, never split one, never carry a word across a
sentence boundary. Inside the sentence each English line holds what its Latin line holds wherever English order bears
it; where it does not, move the fewest words the shortest distance. Latin hyperbaton is longer than the Greek hymns':
a subject may wait four lines for its verb (I m.7 lines 1–4), and there the English may move a word two rows, never
further and never out of the sentence. Every move is footnoted in the anchor; a translating stint records its moves in
the cruces only where a row ends up holding nothing of its own Latin line.

### LV2. No metre, no rhyme, no padding; plain English order
As V2. A two-word adonic gives an English line of two to four words. Inversion is not kept for its own sake: *Vos
precor* is "I pray you", not "You I pray"; "Soon, with loosened / Mud befouled" keeps the rows and is not English. A row
kept at the cost of plain English is a Pattern 7 defect.

### LV3. What the metre made the poet do is not rendered; what he chose is
- **Poetic plurals of nouns** (*ora*, *fata*, *fletibus*, *frigora*, *visus*) take the number English bears: *face*,
  *fate*, *weeping*, *cold*, *sight*. A plural that is not dress stays plural (*terrarum* beside *terram* in III m.9:
  *the lands*, *earth*; *pondera*, *weights*).
- **The number of a PRONOUN or a verb is kept as printed.** *nostrum iter* is *our journey* even where the poem says
  *mihi* and *mea* around it and the editor glosses *meam viam*; *jactastis* and *Vos* are plural and are *you*
  (Pattern 17).
- **Syncopated and archaic forms** (*jactastis*, *gnatorum*) are the plain word, with no archaism beyond the house *thou*.
- **Interjections are words:** *heu* is *alas*, *eheu* is *ah me*, the same every time, in the row where they stand.
- **Anaphora is the poet's and is kept** (*Da … da … da*; *Tu … Tu … Tu*; *pelle, / Pelle*). **Chiasmus is not forced:**
  the repeated word is kept, the crossed order is not.
- *-que … -que* and a second *et* are rendered where they join, never doubled to fill a row.

### LV4. Names stay names; an epithet stays an epithet
*Camenae* is *Camenae*, never "Muses" (that is *Musae*, and the editor's paraphrase uses it). *fortuna* and *mors* are
lower case where the plate has them lower case and take *it*; the English personifies only where the Latin does (the
prose's *Philosophia*; *Fortuna* where the plate capitalises her). Compound and coined epithets as V4: one English
epithet, hyphenated where English will take it (*rumiferos*, *rumour-bearing*), the same every time (glossary).

### LV5. Every line begins with a capital; the points fall where the plate's fall
As V5. A point stands where the plate sets one and nowhere else; its WEIGHT is English's (a comma that closes a clause
before a new main verb may be a semicolon: I m.7 line 28). The plate's own exclamation marks are kept (*heu!*, *Eheu!*);
none is added, and no dash.

### LV6. What is layout and what is text
- **Turnovers.** Where a hexameter overruns the column Migne turns the last word up or down behind a bracket (`[mans,`
  `[partes.`). A turnover is the end of its line, not a line.
- **The pentameter indent** and the indents of lyric cola are layout: the Latin keeps them where the TEI has
  `rend="indent"`, the English mirrors the Latin line for line, and nothing is said about them.
- **Marginal line numbers** (every fifth line) are not text and are not carried; the builder may number lines.
- **Verse printed run-in is prose** (Pattern 8a): a couplet quoted inside a prose sentence without lineation, as at
  7783 col. 1229D, stays in the sentence. Lineate only where the plate lineates.
- A blank line stands only where the plate divides (between a metrum and the prose that follows; at a stanza break the
  plate sets), as V9.

### LV7. The INTERPRETATIO is a witness to the editor's construal, never the base
The *Consolatio* is printed in three tiers: the text, a prose INTERPRETATIO under it (Callyus's Delphin paraphrase,
italic for the words that restate the poet's, roman for the words supplied), and the NOTAE. Neither lower tier is in
our TEI. The INTERPRETATIO stands to the verse as the facing Latin stands to Greek verse in V7, one further remove
again: it is a seventeenth-century editor's reading in prose.
- **Use it to choose between two construals the Latin allows** (I m.1 line 14, *moestis* with *annis* and not "to the
  sorrowful"; line 19, the subject is still *fortuna*), and cite it in the crux when it decides one.
- **Never take an English word from it that the verse does not have.** It names what the verse leaves unnamed (III m.9
  line 13: *inter mentes insensiles et corpora sensilia*), swaps the poet's figure for its meaning (*levibus curribus*
  becomes *corporibus levibus*) and sometimes departs in sense (*mentem profundam* becomes *animam infimam*). The
  English follows the verse every time; a departure of sense is recorded in the crux, and no marker is fired, because
  the tier is not on our page.
- Whether the INTERPRETATIO and the NOTAE are themselves recovered and translated is a scoping decision for the work
  (Wilson's), not a register rule.

### LV8. Metre is evidence about the base, never a licence to emend; and verse that will not construe is rendered as it stands
As V8. A line that will not scan is a lead: look at the plate, in both printings where there are two (E11). If the plate
prints it, it stays, and the crux says the line does not scan (the closing verse of 7783: *sato*, *Aderat*, *capite*,
*lyra*, all four printed by both printings). The same holds for sense: enigmatic or corrupt verse is rendered line by
line as each line construes, nothing is supplied to join the lines, and every line that yields no secure sense is in the
cruces. Do not make a riddle clearer than its Latin.

### LV9. What stands around a metrum
- **The head** (*METRUM PRIMUM.*) is translated as a head.
- **The ARGUMENTUM** printed before each metrum and each prosa is the editor's prose and is translated as prose, with
  its numbered points (*1º … 2º …*) as *first … second …*.
- **The asterisk at the head** (*METRUM \* IX.*) keys a foot note naming the metre. It takes the asterisk-layer
  treatment (project `CLAUDE.md`): `[cn: * | …]` in the Latin, a translated `[nt:]` opposite. Metre names in it are
  given in their English forms (*dactylic hexameter*, *adonic*), feet named, nothing scanned out.

### LV10. The bold page numerals are text
Migne reprints the pages of the earlier edition as bold numerals inside the text (I m.1: **4** beside line 7), and the
VARIAE LECTIONES (cols 863–870, *Prior numerus paginam, posterior lineam notat*) are keyed to them: "4, 2, *Solantur*"
is page 4, line 2. They are kept verbatim in bold at the plate position in the Latin and the English alike (the
Iassy-edition precedent above, Wolbero and Gravius), at the head of the line they stand beside, and they never count as
a word of the line.

### LV11. Mechanism and vocabulary
- In the chunk files **one printed line is one line of the file**, Latin and English alike, and `mark-sentences`
  stamps each as its own `⟦p⟧`. The English must have the same number of lines in the same order (LV1 makes that
  possible), so the alignment is by line, not by sentence.
- **Lineated display is opt-in per work, after the plate confirms the lineation** (TEI `<l>` also tags lemma lines in
  commentaries, and the completed corpus is not retrofitted). **The list is `data/pl-verse.json`** (built 2026-12-02;
  spec `data/briefs/PL-VERSE-MODE-BRIEF.md`; 7783 is the first entry). A listed work breaks a line at `<l>` AND `</l>`
  (unlisted works keep the old behaviour, where the first `<l>` after prose is glued to that prose), its TEI indents are
  carried in the manifest (`verseIndent`), never in the text, and the builder renders each line as a row with the
  English indented to match the Latin. `"boldNumerals": true` turns the reprint's page numerals (`<emph>N</emph>`) into
  bold (LV10). **List a work BEFORE it is chunked for translation**: listing it afterwards is a re-chunk, a
  `mark-sentences --force`, and a renumbering of the English `⟦p⟧` ids (done for 7783, see its cruces Convention 5).
- **Fixed vocabulary:** `translate/boethius-verse/GLOSSARY.md`. One English word per Latin word, the same each time;
  two rows are OPEN (*aevum*, *animus*) and must be settled against the prose before the *Consolatio* is translated.
  The words for sorrow are kept apart (*moestus* sorrowful, *tristis* sad, *flebilis* tearful, *miser* wretched), and so
  are *finis* end and *terminus* limit.

## Latin rhymed sequences (Adam of St Victor, PL 196): register rules (Fable pilot, 2026-12-15)

The first rhymed accentual verse in the corpus: the 36 *prosae* of text 11514 (PL 196.1423A–1534A, 2,373 lines), which
Migne reprints from Clichtove's *Elucidatorium ecclesiasticum* (Basel 1517) with Clichtove's prose introduction before
each and his commentary under each. Anchor: `translate/victorine-a7/ANCHOR.en.md` (I *Heri mundus exsultavit* entire,
IV *Mundi renovatio* entire, XII *Jerusalem et Sion filiae* lines 1–28, one introduction, two commentary notes); read
it before translating a line. Glossary and scope: `GLOSSARY.md` and `PILOT.md` beside it. **LV1–LV11 hold except where
an LS rule says otherwise** (LS1 replaces LV1's unit; LS5 replaces LV5's rule for points). The *Epitaphium* (11328) is
four elegiac couplets and is plain LV; only its glossary row *clarus* is shared.

### LS1. The stanza is the unit of sense; the line is the unit of the page
The plate's full stop is not a sentence end here (LS5), so LV1's unit cannot be used. **The unit is the stanza,
Clichtove's *versus*: the lines from one indented line to the next.** The plate's indent defines it, never the TEI's
`<p>` (IV runs 28 lines as one paragraph in the TEI; the plate has four stanzas of seven), and Clichtove's
introduction, which counts the stanzas and their lines, is the check. For each stanza the English has exactly as many
lines as the Latin. A word may move within its stanza, the fewest words the shortest distance, never more than two
rows (LV1). **A word never crosses into another stanza**, even where one sentence spans the pair (I lines 7–12: the
subject fills stanza 3 and its verbs stanza 4, and each stays where it is). The stint records in the cruces only a row
left holding nothing of its own Latin line.

### LS2. No rhyme, no metre, no padding
As LV2, and said again because every earlier English of these texts rhymes. A seven-syllable line gives an English
line of three to seven words. Nothing is added to fill a row and no word is chosen for its sound.

### LS3. What the rhyme made the poet do is not rendered
- **Plurals taken for the rhyme** (*natalitia* with *laetitia*, *primordia* with *victoria*, *gaudia*) take the number
  English bears. A plural that is plural in prose stays plural (*solemnia*, *praemia*).
- **A subject or a name held to the last line for the rhyme** (*Stephanus* at I 12 and I 39) comes up to its verb, one
  row, inside the stanza.
- **A run of rhyming adjectives or comparatives** (IV 8–11 *mobilis, volubilis, labilis, stabilis*; IV 15–17) is a list
  the poet chose and stays a list, each item in its row. The English does not hunt matching endings.
- The number of a pronoun or verb is kept as printed, and *thou* is the singular (LV3, Pattern 17).

### LS4. What the poet chose is kept: the repeated word, the figure, the name
- **A word the poem repeats is repeated**, the same English word each time: *Clarus … clarus … Clarus*; *Testis*
  three times; *exsultavit … exsultans*; *triumphavit … triumphans*; *Tibi … Tibi*; *lux* at I 10 answered by *Lucis*
  at I 15 (so *sub hac luce* is "under this light", never "on this day").
- **The same stem in two forms keeps one English stem** (*lapidantium … Lapidans … lapidatur*: stoning, stoning,
  stoned; *corona … coronati*).
- **A play between two different words that sound alike is not manufactured** (*Certa certus*: "Contend, certain").
  Nothing is noted.
- **Greek words in Latin dress stay** (*Agonista*, "Agonist"; *Protomartyr*; *melos*, "melody" is the one exception,
  being English already). Names stay names (LV4).

### LS5. The plate's points are chant pointing; the English is pointed by sense
Clichtove's colon marks the pause inside a stanza and his full stop the close of a line of melody; both fall in the
middle of sentences (*Quod sex suscitaverit / Mortuos in Africa. / Augustinus asserit*; *Homo jam recuperat. / (Quod
prius amiserat) / Paradisi gaudium.*). So:
- **The Latin column keeps every point as the plate prints it.**
- **In the English a point may stand only where the plate has one, and its weight is English's**: a plate full stop or
  colon may be a comma, a semicolon, a colon or a full stop.
- **A point English will not bear is dropped**: between a verb and its object, a subject and its complement
  (*Tibi fiet mors, natalis.*).
- **One addition is allowed: a full stop at the END of a line where a sentence closes and the plate has nothing**
  (IV 25). Each is in the cruces. No point is added inside a line, no exclamation mark, no dash.
- The plate's own brackets and question marks are kept.

### LS6. The English adds no gloss
The sequences work by naming a figure and leaving it (*Puer nostri forma risus*; *Nomen habes coronati*). The English
names what the poem names and stops: no supplied proper name, no Scripture reference, no bracketed explanation, no
translator's note in the verse. A pronoun English grammar needs (*tenere … In quo*, "to hold him in whom") is not a
gloss. Allusions to Scripture are not quotations: no `[var:]` is fired on a verse line.

### LS7. Clichtove's commentary is a witness to the construal, never the base
As LV7, one tier closer: his notes stand under the text and quote it.
- **Where the Latin allows two construals and his note takes one, follow him and cite the note in the crux**
  (IV 21 *Post quae*, relative not copulative; I 54 *in omnibus*, "in them all"; I 68 *Revelato*, "revealed").
- **Where his construal needs a word the verse does not have, the English takes the construal that needs none** and
  the crux records his (IV 33–36: he makes Christ the subject and *Cherubim* a genitive).
- **His lemma is evidence for the text.** Where the lemma and the TEI agree against the plate's verse line (*intepuit*,
  *Jordanis*), that is a plate misprint in the line (LS10).
- Never take an English word from him that the verse does not have.

### LS8. Clichtove's introductions: his terms of art, one word each
The introduction before each prose is his and is translated as prose (LV9). His vocabulary is technical and fixed
(glossary): *prosa* "prose" (never "sequence"), ***versus* "verse" (he means the stanza)**, *clausula* "clause" (the
line), *consonantia* "consonance" (never "rhyme"), *cadentia* "cadence", *responsum* "answer". His ordinals count
stanzas ("in the sixth and the eighth verse"), and they are checked against the text before the stint moves on: a
count that fails is a crux, not a correction. ⚑ **The *VERS. N.* keys of the commentary count LINES** (they are
Migne's marginal numerals), while the commentary's own sentences still count stanzas (*Versus iste et quinque
sequentes*). Both are "verse" in English, because both are *versus* in the Latin; one sentence in the About text
explains the two counts. The stint never renumbers either.

### LS9. The commentary tier, if the run recovers it (`PILOT.md` § 1: Wilson's scope decision)
- Form: `VERSE 28. — *Thou hast the name of one crowned.*` then the note as prose. Small capitals and the dash as the
  plate; a range as printed (*VERS. 11-12.*).
- **The lemma is the English verse row, word for word**, when the lemma is one whole line. When the lemma is part of a
  line, two lines, or a line whose English row has lent a word to its neighbour, the lemma is the lemma's own words in
  the same English vocabulary, and nothing more.
- His italics for a word under discussion (*coronam*, *stephano*) are kept as italics, and a Latin or Greek word he
  discusses as a word stays in its own language, glossed by his own gloss.
- His Scripture is quoted as he quotes it; `[var:]` against the on-disk Clementine applies here as in any prose (R4),
  under the plate gate.

### LS10. The plate, the TEI and the misprints
Amended by the A7 setup (ruling W2, `translate/victorine-a7/RUN.md`): **the three complete copies of PL 196 are ONE printing**
(same line breaks, same misprints), so tier A's "two printings" ruling R2 does not apply here. In the piloted pages the plate
prints five words the TEI corrects (*Penetra*, *pluvit*, *imtepuit*, *Jordana*, *Haec qui*). A misprint in every copy is
Migne's type: **patch the TEI to the plate, and fire the marker R5 gives** (`[sic:]` for a non-word or a word with no
grammatical slot, `[cj:]` for a real word that misleads), each only after a 600 dpi read on two copies. Where the plate is
clean and differs, patch the TEI. A line that will not rhyme or will not count is a
lead to look at the plate, never a licence to emend (LV8). Nothing stands on one witness: the run finds a second copy
of PL 196 cols 1423–1534 before any `[sic:]` is fired, and the right column of every recto is clipped at the gutter
in ours.

### LS11. Mechanism (owed by the run's setup, before chunking)
- **List 11514 and 11328 in `data/pl-verse.json` before chunking** (LV11). One printed line is one line of the file
  and its own `⟦p⟧`; the English mirrors it line for line.
- **Stanza division and indents come from the plate.** The TEI marks the first line of a stanza three ways
  (`rend="indent"`, `indent="1"` on a numbered line, a leading space) and sometimes not at all; setup normalises them
  by patch against the plate. **Two indent levels are needed**: the stanza's first line, and the deeper-set short
  close of the stanzas of XII and its kind. The builder has one level today.
- **The marginal numerals are kept as printed** (TEI `n=`), every fifth line, and shown: the commentary cites by them.
  They are Migne's and they slip (IV prints 30 beside the 31st line); a slip is a crux and is never recounted. This
  departs from LV6, which drops marginal numbers where nothing cites them.
- No blank line between stanzas in the files: the plate has none and the indent is the division (LV6). Whether the
  page opens a small gap before an indented line is a display option in `pl-verse.json`.
- The banner of col. 1423 is recovered by patch and translated: "SEQUENCES OF ADAM OF SAINT VICTOR. (Clichtove,
  *Elucidatorium ecclesiasticum*, Basel 1517, folio.)" The plate prints *Elucidarium*; that is carried as printed in
  the Latin, and the crux says so.

### LS12. Fixed vocabulary
`translate/victorine-a7/GLOSSARY.md`. Kept apart: *laetitia* gladness and *gaudium* joy; *natalitia* birth-feast and
*natalis* birthday; *odor* odour and *fragrantia* fragrance; *figura*, *typus*, *praesignare*. OPEN rows (*clarus*
across both works, *merces* and *praemium*, *praeconium*) are settled by setup against the whole text.

## Patterns

### 1. Partitive genitive fronted — never "of Xs some"

- **Latin:** `X-orum alia … alia … alia …` (also *quorum alii*, *horum pars*)
- **Wrong reflex:** mirroring the word order — "Since of testaments some are
  made under the name of dowry…"
- **Right:** promote the partitive to subject — "Since some testaments are made
  under the name of dowry, others by donation of inheritance, and others…"
- **Worked instance:** Abbo *Canones* ch. VII (9741/0002, col 480C), flagged by
  Wilson 2026-07-03; corpus swept, no other instances.

### 2. Attribution headnotes are citations, not prose

Canon collections and florilegia open extracts with an attribution line
(*Augustinus, de verbis Domini, homilia 19:* — there will be tens of thousands
of these). Render them as citations:

- **Work titles** italic and title-cased, in English — *On the Words of the
  Lord*, not "on the words of the Lord" run into the sentence.
- **Genre word + number** capitalized — Homily 19, Epistle 12, Book II —
  wherever it functions as a locator, in headnotes or in prose references to a
  numbered unit (*Gregorius in homilia 37 Evangeliorum* → "Gregory, in Homily
  37 on the Gospels").
- Descriptive prose stays lowercase — "in another epistle, after some other
  matters" (*in alia epistola*) is narrative, not a locator.
- `[n: …]` markers are unaffected (verbatim rule).

**Worked instances:** Abbo *Canones* ch. XLIX and L (9741/0010, cols 505D,
506A), flagged by Wilson 2026-07-03; corpus swept, one descriptive-prose case
(9741/0003, col 485D) correctly left lowercase.

### 3. "Holy Scripture" — capitalize both words (the Bible as a whole)

The standing English name for the Bible as a body is **Holy Scripture** (also
**the Scriptures**, **Holy Writ**) — both words capitalized — wherever the
Latin is *sacra / sancta Scriptura*, *Scriptura sancta*, *divina Scriptura*, or
*Scripturae* meaning the canon. Capital *S* alone is not enough: it is *Holy
Scripture*, not "holy Scripture."

- This is a fixed proper name, **not** the general pattern "*holy* + noun." So
  *sancta Ecclesia* stays "holy Church," *sancta praedicatio* stays "holy
  preaching," *sancta anima* "holy soul" — only *Scriptura* as the canon is
  promoted.
- **Worked instance:** Robert of Tombelaine *Commentaria in Cantica* (10379/0001
  col 1366C; 10379/0002 col 1370A, *Murenulae aureae, sacra Scriptura*), flagged
  by Wilson 2026-07-04. Corpus swept: 4 instances in Robert corrected; Abbo and
  Joel had none.

### 4. Inline citation tails (florilegia) — locators tagged `[f: …]`, comments translated

**Trigger:** the work cites its sources as inline italic tails *following* each
sentence or extract, instead of `[n: …]` notes. Florilegia and *sententiae* /
*flores* / *excerpta* collections are the usual carriers, but the typography is
the test, not the genre label: if source citations survive into the chunk body
as running text, this pattern applies. Distinguish from Pattern 2 by position
and function — an attribution that *opens* an extract is prose (Pattern 2:
translated, title-cased); a citation that *follows* its unit is apparatus
(this pattern: verbatim Latin).

Each tail splits into at most two parts:

- **Locator** — the pointer into the source corpus (*De convers. ad cler.,
  num.* 37; IV, *De consid., c.* 3; *Ibid.,* 33). Kept verbatim Latin,
  unanglicized (same footing as `[n: …]` contents — expanding *De consid.* into
  an English title would invent text Migne does not print), and wrapped in an
  **`[f: …]` marker** in the English chunk: `[f: *De convers. ad cler., num.* 37]`.
  Tag content is exactly what Migne prints: internal italics asterisks kept,
  book numerals inside or outside the italics as printed, addressees kept
  (*Epist. 27 ad Ardut.*), the locator's own terminal punctuation included.
  One source cited eight ways in one work is evidence of Migne's citing
  practice — preserve the variance per occurrence; the controlled source-name
  vocabulary is derived later from the accumulated raws (CLAUDE.md rule 9),
  never normalized in the prose, never expanded from memory.
- **Editorial comment** — Migne's prose in the same tail (*Nam vitia identidem
  repullulant*; *Nempe amorem comparis*; cross-references like *Vid. notas,
  ibid.* or *nunc tomo V*). Translated, italic structure kept, left OUTSIDE
  the `[f: …]` marker. When locator and comment share one italic run, close
  the tag after the locator and rebalance the asterisks:
  `[f: *Epist. 126:*] *For it turns to violent means.*`

Rules:

1. **`[f: …]` goes in the English chunks only** — the Latin chunks stay the
   faithful TEI transform, untouched. Renderers strip the wrapper and render
   the content as ordinary markdown, so the page shows exactly what Migne
   prints. The indexer harvests every tag and validates its content (asterisks
   stripped, whitespace normalized) as a verbatim substring of the Latin twin
   chunk — a mismatch is an error, not a warning.
2. **`Ibid.` is a locator.** Tag it as printed (`[f: *Ibid.*]`,
   `[f: *Ibid.,* 33]`); never expand it in the text. The indexer resolves the
   chain (CLAUDE.md rule 9) — resolution is mandatory at index time, because
   it is deterministic there and impossible later from the display string
   alone.
3. **Segmentation guard.** A tag may contain only locator matter: work-title
   abbreviations, *lib./cap./c./num./n./serm./epist./ep./tract./tr./hom.*
   tokens, numerals, *Ibid.*, *ad* + addressee. An italic run containing a
   finite verb, or more than ~8 words, is not all locator — split it: locator
   into the tag; the remainder is either editorial comment (translate) or a
   sentence of real content Migne's italic run has swallowed (translate — it
   is text, not apparatus; 11208 at 1197B traps *Hinc consuetudo consuetudine
   vincitur* after *De consid., c. 3*). Keep the printed italics either way;
   log the comment-vs-content judgment in `cruces.md` when uncertain.
4. **The gate:** these locators MUST land in the index as fontes. A
   florilegium whose index reports 0 fontes is a pipeline failure, not a
   verbatim-policy outcome.

**Worked instance:** 11208 *Flores seu sententiae ex S. Bernardo* (PL 183),
translated 2026-07-18, convention set by the 2026-07-18 Fable session,
sweep EXECUTED 2026-07-19: both chunks tagged, the 1197B swallowed sentence
fixed, `index-work.mjs` extended per rule 9. **Indexed result: 167 inline
locators, 48 resolved *Ibid.*** — an earlier draft of this file estimated
~207, which was an over-count (the work has 171 sentence paragraphs, four of
them sharing a citation). 167 is the verified figure; do not re-derive it.

### 5. *Inquit* interruptions stay INSIDE the guillemets

**Trigger:** Migne prints a quotation whose attribution verb (*inquit*, *inquam*,
*ait*, *dicit*) sits *inside* the quotation marks, interrupting the quoted words:
`« Ego sum, inquit, via et veritas. »` English convention would break the quote
around the speech tag (`"I am," he says, "the way…"`). **Do not re-punctuate.**

Rule: **guillemets open and close exactly where Migne opens and closes them,
1:1.** The interrupting verb is translated in place and stays within the quote:
`« I am, he says, the way and the truth. »` Never split one printed quotation
into two, never insert a closing-then-reopening pair the plate does not have.
The quotation is a typographic fact of the page, on the same footing as a column
anchor; English comma habits do not outrank it.

Corollary — **unclosed quotations stay unclosed.** Migne sometimes opens `«`
and never closes it. Mirror the plate: do not supply the missing `»`. Log it as
a crux (column + reading) so the defect is attributed to Migne, not to us.

Mechanical consequence: the indexer's quotation-count parity check (la vs en)
only holds if this rule holds — "quotation count differs" warnings are almost
always this pattern, not a real omission.

**Worked instance:** found by post-hoc sweep 2026-07-24 — five English
quotations had been broken around "he says": 10103 (Peter Damian, *De picturis
principum apostolorum*) ×3 and 11436 (*Vita et passio S. Thomae Cantuariensis*)
×2. All rejoined 1:1, which also cleared both index parity warnings. 10103's
Romans quotation at 0594B–C is **unclosed in Migne**; the supplied `»` was
removed so the English mirrors the plate, and it is logged as a crux there.

### 6. Which quotation mark: « » is Migne's, " " is ours

Wilson's ruling, 2026-07-28: *consistency is the requirement.* The corpus already
had two quotation marks in play; this fixes which does what, and the division is
**provenance**, not taste:

- **« »** — reproduces a quotation mark **Migne prints**. Placed 1:1 with the
  Latin twin, per Pattern 5. Never supplied where the plate has none, never
  omitted where it has one.
- **" "** — a quotation mark **we supply** because English needs one and Migne
  marks the quotation some other way (italics, a bare *inquit*, or nothing at
  all). Legitimate and common: 219 chunks carry these.

The payoff is that a reader can tell the plate from the edition by eye, with no
apparatus — the same instinct as `refDisplay` keeping what Migne prints while
`refKey` resolves the truth. It also makes the rule mechanically checkable:
**guillemet counts must equal the Latin twin's** (`verify-english.mjs` check 7),
while straight quotes are free.

Corollary for lemma-and-gloss commentary (the hard case): where the commentator
quotes a lemma and then glosses it, only the lemma marks Migne actually prints
become « ». A gloss-internal quotation the translator adds for readability takes
" ". Do not "tidy" a commentary into uniform guillemets — that erases the
distinction the rule exists to preserve.

**State at adoption (2026-07-28):** 42 chunks drifted from the Latin twin, 65
instances in all once each mismatch is localized to its column-anchored segment
(column anchors are verified 1:1 between the twins, so they partition both texts
identically — that localization is what makes this checkable at all).

15 of the 65 were mechanical and were fixed the same day by script, behind a gate
asserting that nothing but quotation characters changed: 2 where the English had
supplied marks Migne prints nowhere (demoted to " "), and 13 Pattern 5 breaks
where an isolated *inquit* interruption had been lifted out of the quotation.

**50 instances remain, in 29 chunks of 3 works** — 11064 Hugh of St Victor *In
hierarchiam coelestem* (22 chunks), 9076 Haimo (6), 21413 Alcuin (1). They split
34 "English carries marks Migne does not" and 16 "English is missing marks Migne
prints," and each needs its Latin segment read, so they are judgment, not script
work. Tracked in `next-session-resume.md`.

*Correction of record:* an earlier draft of this paragraph said 94 chunks. That
figure came from a scan comparing the Latin's whole FILE against the English
BODY — and Latin frontmatter carries guillemets in its `incipit:` field, which
inflated every Latin count. Compare body to body.

### 7. Render the printed Latin literally — the hardest rule

**Wilson, 2026-07-28: "render Latin literally. that is the hardest rule of all."**
This **supersedes** the precedent set in `src/english/10103/cruces.md` and followed
by several later works, which rendered "the intended reading" wherever a printed
form looked like a slip. That precedent is withdrawn.

The rule: **the English renders what Migne's plate prints, not what it ought to
have printed.** This holds even when the printed reading is odd, ungrammatical,
or says the opposite of what the argument requires. Conjecture belongs in
`cruces.md`, never in the running text.

Why it is the hardest rule and not merely a strict one: the corruptions are
frequently the most interesting thing on the page, and every silent correction
destroys evidence a later scholar cannot recover from our English. A dropped
negative that makes Richard of St Victor assert the opposite of his own argument
(11534 col. 1054A; 11537 col. 1069D) is exactly the kind of thing an edition
exists to expose. Emending it produces smooth prose and a worthless witness. The
same logic already governs scripture (translate Migne's quoted wording, never a
conventional version) and citations (`refDisplay` keeps the printed reference
while `refKey` resolves the true one) — this pattern simply says the principle
has no exception for the body text.

What to do instead, always:
1. Render the printed reading as literally as it can be put into English.
2. Log the crux: column, printed form, the reading you believe was intended, and
   the evidence for it.
3. Never silently smooth. If a sentence is unconstruable, say so in the crux and
   render it as closely as the printed words allow.

**The non-word class — RULED (Wilson, 2026-07-28): carry it through.** Type that
is not a word at all (`bonorem` for *honorem*, `clastibus` for *classibus*, `vul`
for *vult*, `Canetenim` for *canet enim*) cannot be rendered literally, because
there is nothing to render. It is **carried into the English untranslated, in
italics, with a crux** — "that great *bonorem*" — exactly as untranslatable
technical Latin is already handled. Reading the typo was considered and rejected:
it is the same silent correction this pattern exists to forbid, merely applied to
a smaller class, and it leaves the reader no way to know the plate is defective.

The page will occasionally look strange. That is the intended cost: a reader who
meets *bonorem* in italics learns something true about Migne's plate, and the
conjecture (*honorem*, near-certain) is one click away in the crux. Pattern 7 has
no exceptions.

#### ⭐⭐ AMENDED BY WILSON, 2026-09-05 — the marker now does the disclosing, so the SENSE may be rendered

**The clause above is superseded for any non-word that carries a `[sic:]`.** Where the
marker stands, the English **renders the sense the printed form is defective for**, and
Migne's type sits inside the marker: `Whatsoever [sic: *Quaecunquae*]`, `a people not
receiving [sic: *sucipientis*]`, `God is said to harm [sic: *Nocere*]`.

**Why the rule moved.** Pattern 7's untranslated-carry was ruled on 2026-07-28 and its
whole argument was disclosure — *"it leaves the reader no way to know the plate is
defective."* Pattern 12 was ruled **the same day** and does exactly that job: a `[sic:]`
tells the reader, in as many words, that the defect is Migne's and not ours. Once the
marker exists, leaving a hole in the sentence buys no information and costs the reader a
readable page. Practice had already moved — ~60 markers across two merged bands of 8967
render the sense — and the ruling ratifies the practice rather than retrofitting it.

⛔ **What did NOT change.** The `[sic:]` still wraps **Migne's type verbatim**, and
`verify-english` still checks that string against the Latin twin — that guard is what makes
it impossible to accuse the plate of a defect it does not carry, and it is untouched.
Split type still carries the **whole run** (Pattern 10). And this amendment reaches only
the non-word clause: a printed form that is a real Latin word is still rendered literally
under Pattern 7's main rule, marked `[sic:]` if the type is defective and `[cj:]` if the
type is sound but the faithful English misleads (Pattern 18).

#### 7a⁗. The marker that quarantines the SENSE — measured as a class, 2026-08-14

7a′ ruled this once, on one site, in 2026-07-30: *quarantining a fragment does not
quarantine what it governs.* The blind read of 6963 (Ambrose on the Song) turned it
from a worked case into **a measured defect class — three sites, three chunks far
apart, three independent readers, one mechanism**:

| column | marker | what it swallowed | what the page then said |
|---|---|---|---|
| 1893B | `[sic: *nex*]` | the negative in *nex exuta est pallio* | that the soul **was** stripped of her cloak — while §8 of the same passage prints *et non exutus est pallio* and chunk 0028 asks *qui castae animae pallium tollunt?* The whole crux Ambrose is worrying is that **she kept it**. |
| 1899A | `[sic: *car*]` | *cur* | a reproach ("why does he **not** take away…?") became an assertion that he does — in a paragraph closing *Non potest igitur haec dici justa misericordia*. |
| 1917A | `[sic: *eccidit*]` | the clause's only verb | "which … the prophets" — a relative clause with no predicate at all. |

**The rule, stated so it can be checked rather than admired: a `[sic: …]` isolates
the defective TYPE. It never isolates the FORCE that type carries.** Before closing
any marker, read the English clause with the marker's contents deleted and ask three
questions:

1. **Does the clause still have a verb?** If the marked run was the only predicate,
   the English must supply the sense in plain words beside the marker — `which
   slays [sic: *eccidit*] the prophets`.
2. **Does the clause still carry its negation?** If the marked run contained
   `non`/`nec`/`ne`/`nex`-for-*nec*, the English must be negative. The marker is not
   a place to park a negative and let the sentence go affirmative.
3. **Does the clause still carry its interrogative or its conjunction?** *cur*, *num*,
   *nonne*, *sed*, *nisi* govern the mood of everything after them. A swallowed *cur*
   silently converts a question into a claim — and a claim the author is refuting.

**The tell is the same one 7a always gives**: the next clause denies what the English
just asserted. In all three sites the contradicting neighbour was on the same plate.

**✅ THE CORPUS-WIDE SWEEP RAN AND IS CLOSED (2026-08-14, commits `ff529ff` →
`7521a31`).** Final tally: **112 sites restored across 31 works, out of 416 markers
in 44 works** — so roughly one marker in four was swallowing force. Twelve works in
the tail returned zero, which is the number that makes the other 31 credible. Three
tail findings were *actively* un-repaired rather than merely un-repaired: 11031 and
10727 record in their own cruces that a correct rendering existed and was
**withdrawn** in favour of the bare marker, and 7508's crux records a repair as done
that is not in the shipped text. **A crux file cannot catch that class; only
re-reading the English can** — which is why the "withdrawn" net was opened after the
marker sweep closed. ✅ **THE NET IS NOW CLOSED (2026-08-15): all 44 remaining invisible
mentions read, ZERO 7a⁗ defects.** Together with the first five works that is the whole
population, and it settles the class negatively: **7a⁗ is a marker phenomenon.** Where
nothing quarantines, a Pattern 7 rendering keeps its verb, its negation and its
conjunction by construction. The net's real yield was Pattern 18 (`WITHDRAWN-NET.md`).

##### 7a⁗-b. Word division is the dangerous defect shape — Pattern 10 ↔ force

Two independent readers observed this in the sweep and it was not written down.
**A word-division defect is disproportionately dangerous under Pattern 10, because
quarantining a split run takes the WHOLE word out of the English rather than one
letter of it.** An ordinary broken letter leaves a word that is still visibly a
word; a split or fused run leaves a hole exactly the size of a lexeme — and lexemes
are what carry verbs, negatives and prepositions.

Pattern 10 is right to quarantine the whole run: the run is what the compositor set,
and carrying half of it would be our own conjecture. **7a⁗ is what keeps the sense
outside the quarantine.** The two rules work as a pair, and neither is safe alone.

Attested, all from the sweep: *hain domo* (11088) · *demo liuntur*, *in luta*,
*Et.haec* (9033) · *ac his* (11055) · *vovistvirum*, *in elligi* (11085) · *interra*
(11542) · *informen t* (11632, ⚠ possibly our own italic markup rather than Migne's
type — see the open plate reads). The most dangerous site in the whole sweep is of
the neighbouring class, a single wrong letter that yields a *confident wrong reading*
instead of a visible hole: 11064 @1141B's *carons* for *carens*, where the
quarantined English read "because, weight, it seeks the highest things" and a reader
repairs it to "because of weight" — the exact inversion, since fire rises **because
it has no weight**.

⚠ **Only half the class is greppable.** Measured 2026-08-15 across all shipped
English: **436 `[sic: …]` markers, of which 52 (12%) contain a space or an internal
period** — the *split* direction, which a grep finds. The *fused* direction
(*interra* for *in terra*, *vovistvirum* for *vovisti virum*) is a single
well-formed-looking token and no mechanical test sees it at all. It is found by
reading, or not at all.

#### 7a″. The lemma quietly conformed — the dominant failure in SCRIPTURE COMMENTARY

Measured, 2026-07-30. The blind polarity read of 7914 (ps.-Cassiodorus on the Song
of Songs, a verse-by-verse commentary) returned **seven defects on our side, and not
one was a dropped negation**: five were lemmata conformed to familiar English and two
were mis-bound references. The same day's read of 11065, a homily collection, produced
the opposite profile — negations and scope errors, no conformations. **The genre
predicts the failure mode, and prompts should say so.**

The mechanism: a commentary quotes a verse and then expounds *the words it quoted*.
The translator meets a verse he knows, and the remembered English arrives before the
printed Latin is read. Nothing looks wrong afterwards — the sentence is smooth, the
citation is right, `verify-english` passes — but **the exposition now rests on a word
that is no longer on the page.**

Worked cases, all found blind and all fixed:
- **7914 @1079C** — Migne prints Heb 12:14 as *et **castimoniam**, sine qua nemo
  videbit Deum*; our English gave the Vulgate's "holiness" (*sanctimoniam*). Nine
  words earlier our own English rendered *castimonia* correctly as "chastity", and
  the proof-text is adduced **precisely for chastity of the flesh**. The argument's
  keyword had vanished from its own proof-text.
- **7914 @1094A** — Heb 11:10 printed *Exspectabat enim **manentem** civitatem*; our
  English gave "a city that hath **foundations**" (*fundamenta habentem*), importing
  a word the printed text does not contain at all.
- **7914 @1103A** — Matt 7:25 printed *fuit enim **aedificata** supra petram*; our
  English gave "**founded**" (*fundata*), six words after correctly rendering
  *aedificavit* as "built".
- **7914 @1071D** *Vidimus* → "We see" (Vulgate present restored over Migne's
  perfect) · **@1079B** *cinis et pulvis* → "dust and ashes", reversing the printed
  order in a gloss that turns on ashes (*cinericeum colorem*).

**How to catch it.** For every scripture lemma, read the printed Latin word by word
against the English *before* trusting either. The tell is a familiar cadence: if the
English sounds like the verse you already know, that is the moment to check the plate,
not the moment to relax. Where Migne's wording diverges, the English must diverge too,
and the divergence gets a `[var: …]` (Pattern 14) when it is material.

**Never conform a lemma to make it recognizable.** Recognizability is precisely the
loss: the reader who spots the familiar verse learns nothing, while the reader who
meets *castimoniam* learns what this author was actually arguing from.

#### 7a′. A crux that DESCRIBES a repair does not make the repair honest

Worked case, found 2026-07-30 by a blind polarity read — the subtlest instance of
7a so far, and the one an audit is least likely to catch. 11058 @0270C prints
*Quomodo obtexit, texitne superiora, hoc est coelestia videre posset.* The run
*texitne* is garbled, but `ne` + subjunctive *posset* is a **negative purpose
clause**. The English put *texitne* inside a `[sic:]` marker and then translated
everything it governs **affirmatively**: "…the higher things, that is, the
heavenly, it might be able to see." Hugh's own preceding clause says the light of
reason was *darkened by sin, not taken away*, and the frame leaves man *in the
darkness of ignorance*. The page stated the opposite of his argument.

**The column was already logged as a crux**, and the crux even conjectured the
right reading — then justified the affirmative English on the ground that "the
negative is visibly present in the carried Latin." It was not: only two letters
were inside the marker, and a reader meets the translated clause, not the marked
fragment.

Two rules follow, both general:
1. **Quarantining a fragment does not quarantine what it governs.** If a marked
   run carries a negation, particle, or conjunction that governs translated text,
   the translated text must carry its force. Otherwise the marker becomes a place
   to hide a repair.
2. **A logged column is not a checked column.** A crux file records what a
   translator noticed, not that the rendering is right — so a defect-hunt must
   form findings blind and reconcile after (the rule already in the runbook's
   step 4a), and an entry defending an unusual rendering deserves *more* scrutiny
   than an unlogged passage, not less.

Supplying the negative here is not an emendation. It renders the `ne` Migne
prints, which was being dropped.

#### 7a. The silent repair — the failure mode this rule actually has

Pattern 7 is broken far more often by **quiet repair than by open emendation**,
and quiet repair is the more dangerous of the two because nothing on the page
looks wrong afterward. An open emendation at least announces itself; a repair
made *inside the translation* leaves a smooth English sentence, a clean
`verify-english` run, and no trace that the plate was ever defective.

**The worked case (found by the PL 196 polarity sweep, 2026-07-28):** at
11547 col. 0260D Migne prints

> *Utrobique **nolebat** eos **azyma** habere, utrobique sine corruptione esse.*

His own preceding sentence supplies the right verb — *eos fieri **volebat**
conspersionem absque fermento* — so `nolebat` is a plate defect. Faced with a
sentence that now said the Apostle did not want them to have *unleavened bread*,
the translator rendered *azyma* as "**leaven**": the opposite word, chosen so the
English would make sense. The defect was not corrected, it was **concealed**, and
it survived a verifier pass and a corpus-wide emendation sweep because that sweep
read `cruces.md` files and this repair had never been logged as a crux.

**The rule that follows:**
- **A word may not be translated as its opposite, or as anything other than what
  it means, in order to rescue a sentence.** If the printed sentence is
  self-contradictory, the English is self-contradictory, and the crux explains
  why.
- **Every negation the Latin prints appears in the English, and no negation
  appears that the Latin does not print.** `non`, `nec`, `neque`, `nisi`, `haud`,
  `nunquam`, `nullus`, `nihil` — carry each one, including when carrying it makes
  the sentence contradict itself. (At 11536 col. 1085D a printed `haud` was simply
  dropped, so our English asserted that the Dead Sea *is* worthily so called, in a
  sentence whose next clause denies it.)
- **A repair is not made honest by a crux that describes it.** Several cruces have
  correctly identified a defect and then under-rendered it anyway. The crux
  records; the text reproduces. Both, or the entry is incomplete.
- **If you cannot make the printed reading say anything at all**, render it as
  closely as the words allow and say so in the crux — never substitute a word that
  works.

**The corpus sweep of 2026-07-28 confirmed this is a CLASS, not a lapse — and that
it has five mechanisms, only two of which the rule above described.** 68 works,
454 chunks, 178 sites; 26 were our own. The purest specimen is **8625 col. 0940B**:
Migne prints *ibi homo Adae de peccato **fuscatur*** — "is darkened" — and our
English read "**is cleansed**." The exact opposite verb, chosen because baptism is
the subject and *ex baptismo remissio peccatorum largitur* follows a few lines
later. Different volume, different century, different translator's stint from the
11547 case above. It now reads "is darkened from sin," with the crux carrying the
conjecture.

**Watch for all five. Only the first two leave a word you could search for:**
1. **Opposite word substituted** to rescue a broken sentence (8625, 11547).
2. **Printed negation dropped** (11536 @1085D).
3. **Connective smoothed** — 8777 @0191B, where a dropped negative was papered over
   by rendering the second `sed` as "yet". *No lexical trace at all.* Nothing to
   grep, nothing that looks wrong in the English.
4. **Comparative reversed** — 11083 @0855A; 11088 @0896C turned *minus egere*
   ("to need less") into "to lack more", flipping the one word the maxim turns on.
5. **Reference or agency mis-bound** — the Latin's morphology fixes who does what
   to whom and English word order has to reconstruct it. `qui`/`cui` (8708 @0659D,
   reversing who is salvation to whom); a pronoun binding a negation to the wrong
   subject (11086 @1016A); an ablative agent inverted so that we are covered by the
   Noahs instead of they by us (11208 @1199B). These are not negation errors at
   all, and no negation-aware check will ever see them.

**Undoing a silent repair is a fix, not a regression.** When a sweep finds one, the
English goes back to the printed reading and the crux carries the conjecture. The
plate's contradiction is the edition's evidence; concealing it is the only way to
actually lose it.

**Two boundaries the same sweep drew, both worth keeping:**
- **Already-literal is not an error.** At 10083 @0493D Migne prints *requiescere
  faciam* where Hosea 1:4 has *quiescere*. Our "make to rest" is the faithful
  rendering of what is printed; changing it to "cause to cease" would be a silent
  emendation — the very thing this rule forbids. Crux, no edit.
- **When the plate is corrupt past construing**, neither our reading nor the
  conjecture is defensible (9604 @1347D). Do not quietly pick one. Mark it and
  escalate.

**Why no mechanical check catches this.** Counting negation particles across the
Latin/English pair was tried and fails in both directions: it flags faithful
paragraphs (Latin `nisi` → English "save"; `non moritur` → "dies no more") and it
missed the confirmed 11536 case outright, because other negations in the paragraph
balanced the count. There is no substitute for reading the pair. That is why the
polarity check is a pipeline step (`translation-runbook.md` step 4a) and not a
verifier rule.

### 8. Punctuation follows the plate too — preserve, never supply, never delete

**Wilson, 2026-07-28.** Pattern 7's worked examples are all word-level, which left
punctuation as a second silent-correction channel. It is closed: **the printed
marks are carried through exactly as the printed words are.**

- **Preserve** what Migne prints, however wrong: a `!` closing a question (11537
  col. 1060C), a `?` closing a statement (11537 1063D–1064A), a full stop breaking
  a conditional in the middle of a scripture quotation (11534 1050D).
- **Never supply** a mark the plate lacks — including a terminal stop. A sentence
  that simply stops (11542 col. 1036D) stops in the English too.
- **Never delete** a mark the plate prints. This was the live defect: 11542
  col. 1041D (`juxta superiorem modum. quaeritur cur…`) and 11436 col. 0349A had
  been silently merged into single sentences.

Migne's punctuation is his 19th-century editors' work, not the medieval author's —
that is an argument for recording it faithfully, not for feeling free to improve
it. Where a printed mark makes the English genuinely unreadable, render it as
printed and log a crux; do not adjudicate in the text.

#### 8b. The indirect question takes a colon, not a lost mark (Wilson, 2026-08-17)

**Migne routinely closes an indirect question with `?`** — *Quaeritur quid sit
gratia Dei?*, *Quaeritur an homo assumptus sit mendax?*, *Nescitur vero an die, an
nocte venturus sit?* — and English has no way to end an indirect construction with a
question mark: "It is asked what the grace of God is?" is not English, it is a typo.
So the mark got dropped, silently, and Pattern 8's "never delete" was broken by the
one class of sentence where obeying it looks like a mistake.

**The ruling: keep the mark by moving the question into direct form behind a colon.**

> *Quaeritur quid sit gratia Dei?* → **It is asked: what is the grace of God?**

The colon carries the *quaeritur* frame, the direct question carries the mark, and
nothing is supplied or deleted — the plate's sentence type survives in a sentence
that can hold it. This is Pattern 8 obeyed, not softened: the alternative readings
were the bare mark (literal, and it reads as an error to every reader we have) and
leaving the period (a deleted mark, which is the defect).

**Bounded to the case.** It applies where the Latin's own mark falls on an indirect
question and English syntax cannot take it. A direct question keeps its mark with no
recasting, and a `?` Migne prints on a plain statement (11537 1063D–1064A) still
rides as printed under Pattern 8 — that one is HIS oddity, and recording it is the
point. **The test: is the English refusing the mark because of English grammar, or
because we quietly improved his sentence?** Only the first earns the colon.

**Found by census, not by reading**: 29 chunks corpus-wide delete a printed mark, and
about half were this one class, concentrated in 11066 (Hugo's *Quaestiones*, where
every article opens *Quaeritur*). See `scripts/sentence-mark-sites.mjs`.

### 8a. Verse is lineated ONLY where Migne lineates it (Wilson, 2026-08-17)

**The rule, and it is the whole of it: if Migne printed it as verse lines, we print
verse lines; if Migne printed it as continuous prose, so do we — however plainly it
rhymes and scans.** Layout follows the plate exactly as punctuation does (Pattern 8),
and for the same reason: the lineation on the page is his 19th-century editors' work,
which is an argument for recording it faithfully, not for improving it.

**The case that forced it: 11550's CAPUT XLII** (PL 196, 0522B–0524A), a rhymed
Marian *laus* — *operta · portendit · referta* · *Holoferni · spernis · sternis* ·
*ferus · Assuerus* — which **Migne prints as continuous prose with no line breaks.**
Shipped unlineated. Recognizing the rhyme is a scholarly observation and it belongs in
the apparatus and the "On this text" note, where it explains what would otherwise look
like defects: the chapter's ellipses, and its *Ave Maria … **tecum sit Deus*** for
*Dominus tecum*, a **rhyme-driven** divergence that correctly took no `[var:]` because a
rhyme line is not a proof-text.

- **Do not lineate on the strength of hearing the metre.** A verse layout we impose is a
  claim about the text's form that the page does not make, and it is invisible to the
  reader as ours. Where the rhyme matters to the sense, say so in the cruces.
- **Turning lineation on later is a REBUILD, not a re-translation** — the English is
  unaffected, so nothing is lost by shipping the plate's layout now.
- Corollary for verse whose lines Migne *does* print: keep them, one for one, and do not
  reflow them to fit the measure.
- **Paragraphing is the same question and got the same answer, with one ratified exception.**
  Checked corpus-wide 2026-08-17: **1,012 of 1,013 chunks already match their Latin twin's
  line structure exactly**, so "paragraphs follow the plate" is the corpus's de facto rule.
  ✅ The single deviation — **11632/0033, which splits one 10,399-character Migne paragraph
  into four English ones — STANDS (Wilson, 2026-08-17)**: rejoining it would make an
  unreadable wall of text, and no sense is at stake. **Do not "fix" it, and do not read it
  as licence to split paragraphs elsewhere.**

### 9. What is NOT a Pattern 7 defect

Two classes look like corruptions and are not. Both were being "fixed" by agents.

**Attested medieval spellings are correct Latin** (Wilson, 2026-07-28). The test is
whether the form is attested in medieval Latin lexica, not whether it is classical.
*aquiescas* for *acquiescas* (8195 col. 1248C) and 7508's Merovingian orthography
are conventions of their period: translate them normally, no italics, no crux.
Carrying every non-classical spelling through would italicize a large share of the
corpus and bury the real defects in noise. Reserve carry-through for forms unique
to this plate.

**Latin grammatical gender has no English exponent.** A gender mismatch (9436 col.
0899A *vocati*/*sacri*; 8715 col. 1170B *manum meum*; 11436 col. 0351B *futurus*)
cannot be rendered either way in English — participles, adjectives and possessives
carry no gender. There is no emendation to undo and none to make. Log it as a
crux, leave the English alone, and mark the entry so a later sweep does not churn
it.

**Section labels normalize in English** (Wilson, 2026-07-28). 11066 prints its
label four ways (`QUAESTIP`, `QUESTIO`, `QAEESTIO`, `QUAESTIO.`); the English head
reads QUESTION throughout. The English head translates a structural label and
there is no English exponent for a Latin typo — and the Latin side of the parallel
page preserves the misprint verbatim, so nothing is concealed from the reader.
This is the one place normalization is right, and it is right *because* the defect
stays visible in the facing column.

### 10. Split type is non-word type — carry the whole broken run

Migne's word-division defects run both ways, and both are the same defect:

- **Run together** — `Canetenim` for *canet enim*, `sedet` for *sed et*,
  `vitulaeaspersus`, `diligitamicum`, `quidemcarnis`.
- **Split apart** — `ur sam` for *ursam*, `Ad dam` for *ad damam*,
  `supernatur alis` for *supernaturalis*, `ves ere` for *vespere*,
  `provincio lae`, `Xis tus`, `I otetur`.

Both are carried through untranslated in italics under Pattern 7, **spacing
included**: `*ur sam*`, `*supernatur alis*`. An earlier draft in 11064's cruces
justified rendering the split cases by sense on the ground that "the source
spacing is not otherwise reproducible in running prose." That is not true — it
reproduces exactly.

**Carry the WHOLE broken run, even when one fragment is a real word.** `Ad dam`
keeps `Ad` inside the carried run: the defect is the division, not either
fragment, and rendering half of it ("But to *dam*") would misrepresent the plate
while looking like a considered reading. This is the one place the Pattern 7
boundary between real words and non-words does NOT apply — the unit is the run.

Where a broken run sits inside an already-italic scripture lemma it takes no
second italic marker (nested italics are not expressible), same as every other
carried non-word. Say so in the crux.

⚠ **Carrying the whole run is right, and it is also the shape most likely to take
the sense down with it — see 7a⁗-b.** The quarantine is the size of a whole lexeme,
so whatever that lexeme governed (a verb, a negation, a preposition) leaves the
English with it. Pattern 10 decides what is carried; 7a⁗ decides what must still be
said in plain words beside it. Applying this one without that one is how the sweep's
112 sites were made.

### 11. Dittography — print it twice, mark it `[d: …]`

**Wilson, 2026-07-28.** Migne's plate sometimes sets the same run twice
(*puro pura* at 11064 col. 0941D; `potentiores` twice at 11542 col. 1042B;
*juxta … juxta* at 11534 col. 1051B). Pattern 7 governs: **both occurrences are
rendered.** But an unmarked repetition in the English reads as OUR error, not
Migne's — "by pure by pure and naked revelation" looks like a build defect on a
reading page, and invites a correction we would have to decline.

So the repetition is **printed and marked**:

`[d: by pure] by pure and naked revelation`

- The marker wraps **the intrusive copy only**, never both. Where the two runs are
  identical that is the second one; **where they differ it is whichever is the eye-skip,
  and it is often the FIRST** — see 11a. ⚠ **The example above is itself such a case:**
  *pura* agrees with *revelatione* and is the true text, while *puro* is a false start
  with no grammatical slot, so the marker sits on the first copy. This illustration was
  corrected on 2026-08-18 when 11a was written — it had modelled the marking 11a forbids.
- It renders as ordinary text with a dotted underline and the tooltip "Repeated
  in Migne's plate" (`.dittog`). The words are **not** dimmed, shrunk, bracketed
  or set as apparatus — they are the author's text, printed twice because the
  plate prints them twice. Only their *provenance* is annotated.
- Like `[f: …]`, the marker is **English-only**. The Latin chunk stays the
  faithful TEI transform and carries the repetition unmarked; a `[d: …]` in a
  Latin chunk is a hard verifier error (check 8).
- Log the crux as always: column, the repeated run, and whether it looks like a
  compositor's doubling or a genuine textual doubling.

#### 11a. When the two copies DIFFER, mark the INTRUSIVE one — not the second (Wilson, 2026-08-18)

**Pattern 11 above says the marker wraps "the repeated occurrence only, not the original."
That is a rule about POSITION, and it is correct only while the two runs are IDENTICAL.**
Migne's plate also doubles a run *with variation*: the compositor's eye slips back, re-sets
the clause, and one of the two copies ends differently from the other. **Then position tells
you nothing, and marking the second copy can quarantine the true text and leave the intrusion
standing.**

**The rule: mark the copy that is the INTRUSION, wherever it stands.** Identify it by what it
does to the argument, not by where it sits — the intrusive copy is the one whose tail
duplicates a NEIGHBOURING phrase (the eye-skip's source) and whose removal leaves the passage
saying what the author is plainly arguing.

**The case that forced it — 11613 col. 1230D.** Migne prints:

> *manifeste bonos et malos videns **per fenestram**; hos vero qui se occultant, intuens **per
> fenestram**; hos vero qui se occultant, intuens **per cancellos**.*

The whole column argues that the manifest are seen through the WINDOWS and the concealed
through the LATTICES (*Qui ergo sunt quos sic conspicit? qui vel mala non male agunt…*). The
second copy ends *per cancellos* and is the true text; **the first ends *per fenestram*,
copied from the clause immediately before it, and is the eye-skip.** Marking "the repeated
occurrence" mechanically quarantined the true clause, so the English asserted that **the
hidden are beheld through the window** and left "through the lattices" dangling with no
clause of its own — **the exact reverse of the argument**, printed on a reading page, passing
every automated check.

⭐ **It was caught twice, independently, and the second time is the lesson.** The translating
agent saw it, said in its own report that "Pattern 11 is written for identical runs and does
not decide a doubling that varies in one word", **and followed the rule's letter anyway** —
filing the analysis in the cruces instead of the text. A blind reader then found it from the
sense alone. **A rule that an agent can see is wrong and applies regardless is a rule with a
missing clause, not an agent with poor judgement.**

**Where the two copies are genuinely identical, nothing changes**: wrap the second, exactly as
Pattern 11 says. **Where they differ, say WHY you marked the copy you marked** in the cruces
line — the reasoning is the part a later reader cannot reconstruct.

**Why not brackets.** Square brackets were the obvious candidate and are already
overloaded in this corpus: they carry BOTH Migne's own bracketed matter
(`[ *al.,* hujus]`, `[securitas]`, `[charta]` — his, untranslated) AND our
supplied English words (`[it]`, `[them]`, `[and]` — ~95 instances). A third
meaning would have made an ambiguous convention worse. The `[x: …]` marker family
is unambiguously ours and already understood by the pipeline.

*(Open, related: the bracket overload above is itself worth resolving — a reader
cannot currently tell Migne's brackets from our supplied words. Not urgent, but
it is the same "reader must tell plate from edition" principle that Patterns 6
and 7 exist to serve.)*

### 12. Carried type is marked `[sic: …]` — the defect is not ours, say so

**Wilson, 2026-07-28: "put notes for defects that aren't ours, like sic."**

Pattern 7 settled *what* to do with broken type: carry it through untranslated,
in italics. It did not settle how the reader is meant to know. And italic Latin
in the English already means something else entirely — a technical term with no
clean English equivalent, deliberately left in Latin (*precaria*, *emphyteusis*,
*archisterium*, register section above). So the page gives one signal for two
opposite situations:

- *precaria* — correct Latin, our editorial choice, nothing wrong with it;
- *bonorem* — Migne's broken type, carried because there is nothing to render.

A reader meeting either one sees the same italics and cannot tell an editorial
decision from a printer's error. That is the exact failure Pattern 6 was written
to prevent for quotation marks and Pattern 11 for dittography; this closes it for
carried type.

**The rule:** type carried through under Pattern 7 or Pattern 10 is wrapped in a
`[sic: …]` marker.

`that great [sic: *bonorem*]` · `the [sic: *ur sam*] which came` · `[sic: *Ad dam*]`

- The marker wraps **only** the carried run — the whole broken run per Pattern 10,
  including a fragment that is a real word (`Ad` stays inside `Ad dam`).
- It renders as the words themselves under a wavy gilt rule, with the tooltip
  *"Printed thus in the source text — see the notes on this work"* (`.sic`). The words
  are **not** dimmed, bracketed, shrunk, or set as apparatus. Only their
  **provenance** is annotated — the same principle as `.dittog`, and distinguished
  from it by rule shape so a doubled run and broken type are tellable apart
  without hovering.
- **English-only**, like `[f: …]`, `[d: …]` and `[nt: …]`. The Latin chunk stays
  the faithful TEI transform and carries the defect unmarked; a `[sic: …]` in a
  Latin chunk is a hard verifier error.
- **Content must be verbatim in the Latin twin** — checked as a substring
  (asterisks stripped, whitespace normalized), exactly as `[f: …]` is. This is
  what makes the convention safe rather than merely tidy: a `[sic: …]` can never
  be wrapped round *English* words, which would silently blame the source for our
  prose. A mismatch is an error, not a warning.
- The crux is still required, and is still where the conjecture lives. The marker
  says *this is not ours*; the crux says *and here is what it was probably
  meant to be.* Neither replaces the other.

**What does NOT take a `[sic: …]`:** everything Pattern 9 exempts. Attested
medieval spellings are correct Latin for their period (*aquiescas*), gender
mismatches have no English exponent, and normalized section labels are already
handled by the facing Latin column. Marking those would bury the real defects in
noise — which is the same argument Pattern 9 makes for not italicizing them.

Nor does it apply to a **real word that is merely wrong** (`fuges` for `sugas`,
`munde` for `mundo`): those are rendered as ordinary English under Pattern 7,
because they *can* be rendered, and the English word on the page is ours even
though the reading is Migne's. Only carried, untranslated type is marked. (This
boundary is worth watching — 11081 col. 0030B, where the literal rendering is
actively misleading, is the case that would reopen it.)

**The test is "does it render IN PLACE?", not "is it a Latin word?"** (ruled
2026-08-09 on 11632, where a marker audit proposed stripping four `[sic:]` for
sitting on real words and the answer was that all four keep it). Two ways a real
word fails the test:

1. **It has no grammatical slot.** A form in the wrong person or mood cannot be
   carried by any English: 11632 prints *Pecte* for *Recte* @0202C — an imperative
   "comb!" stranded in a declarative clause governed by *dicit* — *ama* for
   *amat* @0350A, an imperative among third-person finite verbs, and *sternis*
   for *sterilis* @0369A, "thou strewest" where the clause needs a predicate
   nominative. `fuges`/`munde` are not like these: they occupy their slot and
   merely mean the wrong thing.
2. ⭐ **It renders only by HIDING the defect.** 11632 @0304A prints *ut **signa**
   prius ardeat* — a plural noun against singular *ardeat*. "That signs may burn"
   is perfectly good English, and that is the problem: English *may burn* is
   number-neutral, so the rendering silently repairs the disagreement and leaves
   the reader nothing to see. **Where the English has no exponent for the defect,
   rendering it is a silent repair, and the marker is the only honest treatment.**

⚑ Note that (2) runs *opposite* to Pattern 9, which normalizes precisely where
English has no exponent. The difference is what the defect is evidence OF:
Pattern 9's cases (grammatical gender, section labels) are systemic features of
Latin that carry no information about this plate, while a number disagreement in
one clause is a fact about this printing. Normalize the language; mark the page.

**Where Migne prints his own *sic*, do not add ours.** 10517 col. 1099B prints
*De hoc loco acenti ( sic )* — the nineteenth-century editor had already caught
it and said so. His `( sic )` is reproduced verbatim like any other printed
matter, and it does the job our marker would do; adding `[sic: …]` on top would
tell the reader twice and blur whose observation it was. Ours marks defects
Migne passed over, not defects he flagged.

**The operational test, found during the sweep and worth stating plainly:** read
the crux's own verb. A crux that says the reading was *"rendered as printed"* or
*"rendered literally"* means the word on the page is **English, and ours** — no
marker. A crux that says the run was *"carried into the English untranslated, in
italics"* means the word on the page is **Latin, and Migne's** — marker. The
question is never how wrong the Latin looks; it is whether what the reader sees
is our translation or his type.

**Scope at adoption (2026-07-28):** ~73 instances across 30 works, swept from
each work's `cruces.md` rather than by pattern-matching the prose — per the
method warning of 2026-07-28, a phrase-matching sweep reports itself complete
while leaving half the instances in place.

### 13. `[ed: …]` — the edition's own voice, for holes in the digitization

Pattern 12 marks a defect the plate *has*. This marks text the plate has and our
**source** has lost — a different thing, and it cannot wear the same mark,
because there is nothing there to call *sic*.

The case that forced it: **11055** at cols 0104B–0105A, Hugh's catalogue of
David's mighty men. Corpus Corporum's TEI transcribed the tally column and
dropped every name, as literal empty `<item/>` elements (entries 27–31 survive
only because they happened to be marked up as a `<table>` rather than a `<list>`
— which is itself the evidence that this is a markup artifact, not Migne).
Rendered faithfully, the page shows a numbered list with no names: a hole that
reads as *our* bug to anyone who does not open the notes. Silence was the wrong
answer to that, and so was inventing the names.

**The rule:** where the digitized source has demonstrably lost text the plate
carries, say so on the page, in our own voice, in a `[ed: …]` marker.

- Content is **ours** — English, plain, factual. Name what is missing, whose
  loss it is, and what recovery would require. Never speculate about the content
  of the lost text and never supply it from elsewhere.
- Renders set apart from the text (`.ednote` — smaller, gilt, letter-spaced), so
  that it cannot be mistaken for something Migne printed. This is the **only**
  thing on a reading page that is neither the author's words nor Migne's.
- **English-only**, and the verifier enforces the mirror of the `[sic: …]` test:
  an `[ed: …]` whose content appears verbatim in the Latin twin is a hard error,
  because that would mean Migne's words had been dressed as ours.
- Stripped from the word-ratio count — our note is not the author's word count.
- Use it **sparingly**. It is for demonstrated source loss, not for uncertainty,
  not for commentary, and not for anything a crux can carry. A page thick with
  editorial asides has stopped being an edition of Migne. When in doubt, the
  crux is the right home.

Where the loss is later recovered from the plate, the fix belongs in
`data/tei-patches/<idno>.json` with provenance (the 11085 precedent, below), and
the `[ed: …]` marker is removed in the same commit — the note exists only for as
long as the hole does.

#### 13a. When the loss IS recoverable — the visible-structure rule (Wilson, 2026-08-01)

The rule above was written for a hole that stays a hole. The PG paired pilot hit
the other case constantly: **our source has lost text, and the plate carries it,
and we can put it back.** Three agents on three works answered three different
ways — silently, with `[ed:]`, and by marking the break without restoring — each
defensible, because Pattern 13 and the attribution ladder's row 1 (certain Calfa
damage is corrected *silently and logged*) both applied. Wilson ruled:

1. **Words lost mid-sentence, plate certain → restore SILENTLY, log the crux.**
   Ordinary source damage. PG damage is dense enough that marking each one would
   put our voice on nearly every paragraph — which is the "drown the text"
   failure the ladder's silent-correction rule already anticipates.
2. **A reader-visible structural unit lost — a heading, a speaker turn, a
   subscription, a division mark → restore WITH `[ed: …]`.** Its absence would
   otherwise be invisible *as an absence*: nobody can miss what they cannot see
   was ever there. This is the same argument that forced the pattern in 11055.
3. **Text lost and NOT recoverable (plate absent or illegible) → `[ed: …]`
   marking the hole, supplying nothing.** Unchanged from the rule above.

**The principle, stated once:** the marker's job is to make an absence visible
when it would otherwise be invisible as an absence. It is not a receipt for
every keystroke of repair — that is the cruces file's job, and the cruces file
is where an auditor looks.

Worked cases from the pilot: Nicetas's five ΛΟΓΟΣ division headings and a whole
lost speech of the Latin → clause 2, `[ed:]` (and note Calfa strips all five, so
without the marker the work reads as one undifferentiated fragment where the
plate prints five discourses). Oecumenius's nine words lost at the 1325 column
break → clause 1, silent. Oecumenius's truncated final subscription → clause 2,
`[ed:]`. Two Oecumenius sigla whose letters are lost → clause 3.


### 14. `[var: …]` — Migne's scripture citation diverges from the received text

Pattern 12 marks type the plate got **wrong**. Pattern 13 marks text our **source**
lost. This marks a third thing that is neither: the plate is perfectly legible,
nothing is missing, and the quotation simply **does not agree with the Vulgate**.

The case that forced it: **10083** at col. 0493D. Peter Damian argues that
*Jezrahel* here sounds *vindictam Dei et furorem*, and introduces Hosea 1:4 as
proof — but Migne prints *et **requiescere** faciam regnum **domum** Israel* where
the Vulgate has *quiescere faciam regnum domus Israel*, "I will cause the kingdom of
the house of Israel **to cease**." Rendered faithfully — and the scripture policy
requires it to be rendered faithfully — the proof-text promises **rest** in a
passage arguing for vengeance, and Damian appears to argue badly.

Neither existing marker could carry it. A `[sic: …]` may only wrap words carried
**verbatim from the plate**, so the comparison could not go inside it (the verifier
correctly rejected the attempt); and `[ed: …]` is reserved for what the digitization
has lost. The divergence therefore had nowhere to live but `cruces.md`, which no
reader opens.

**The rule:** where Migne's printed scripture differs from the received text in a way
that changes the sense, render Migne — always — and note the received reading in a
`[var: …]` marker.

- **Render what Migne prints. This pattern never licenses substitution.** The
  scripture policy is unchanged and unconditional; `[var: …]` is a note *beside* the
  faithful rendering, never a replacement for it.
- Content is **ours**: English, plain, factual. **Open by naming the witness** —
  `Vulg.` · `LXX` · `Gk` · `Heb.` · `Douay` · `Vet. Lat.` — then give the received
  reading and, if the sense turns on it, a two-or-three-word gloss.
  `[var: Vulg. *quiescere*, "cause to cease"]`
- **Never speculate about why they differ.** A divergence may be Migne's compositor,
  his copy-text, an Old Latin reading, or the author quoting from memory — and
  telling those apart is a research question, not a translation one. State the two
  readings; let the crux argue.
- **English-only, never empty**, and the verifier enforces the `[ed: …]` mirror test:
  the content may not appear verbatim in the Latin twin, because that would mean our
  own note had been filled with Migne's words. Stripped from the ratio count.
- Renders as `.varnote` — small, roman, in the maroquin rather than the gilt, so it
  cannot be mistaken for `[ed: …]`. One annotates the text; the other confesses a
  hole in it.
- **It may sit beside a `[sic: …]`** when the plate is both divergent *and* broken.
  They answer different questions and neither subsumes the other.

**Not retroactive.** Introduced 2026-07-29 and applied to 10083 only. The corpus has
not been swept for this class, and the polarity sweep did not hunt it — scripture
divergence was on that sweep's do-not-report list. Assume unmarked divergences remain
in the 86 shipped works; mark them as they are found, and do not read the absence of a
`[var: …]` as evidence that a citation agrees with the Vulgate.

### 15. `[nt: …]` — a note that is PROSE, not a citation, and is translated

`[n: …]` contents stay verbatim Latin because they are Migne's *citations* —
`(Gen. II)`, *De consid.* l. 3, c. 3. That rule was written for locators, and
applied to a note that is an argument it does something it was never meant to
do: it leaves an English reader a Latin paragraph in the middle of the page.
Pattern 4 already drew exactly this line for `[f:]` tails (locator verbatim,
editorial comment translated); it holds for notes too.

- **`[n: …]` = citation.** Verbatim Latin, unanglicized, content-checked against
  the Latin twin. Unchanged.
- **`[nt: …]` = editorial prose.** A note whose content is a *statement* —
  explanation, scholion, editorial comment — is **translated**, and appears in
  the English chunk only.
- **Decide by content, not by length.** A 23-item citation list is still a
  citation (11064's stays `[n:]`); a 64-word explanation of how Roman numeral
  subtraction works is prose (8407). Length is only a hint: in the whole chunked
  corpus **just six notes exceed 20 words**, so the class is small and each case
  can be judged on its own.
- The Latin twin keeps `[n: …]` where Migne prints the note. **`[nt: …]` in a
  Latin chunk is a hard verifier error** — the marker exists to say "this one was
  turned into English," which is only ever true on our side. Marker positions are
  matched positionally across the pair, so an `[n:]` may become an `[nt:]` at the
  same index but may not move.
- Renders as `.notecite.prose` — a note, visibly, but readable.
- **Prose notes are NOT sources.** `index-work.mjs` keeps them out of `fontes[]`
  in a separate `proseNotes[]` bucket. This mattered: 8407 and 9519 had each been
  indexing a scholion as though it were a cited work.

**Worked instances (Wilson, 2026-07-28):** 8407 (numeral subtraction), 9519
(scholion on epilepsy), 11436 (the *quadrilogus* note) converted and re-verified;
11064's citation list correctly stays `[n:]`.

### 16. `[lat: …]` — Migne's Latin column diverges from his Greek text (PG only)

PG prints two parallel witnesses of every work: the Greek text and a Latin
translation (Allatius, etc.). Where they **assert different facts**, PLAN.md
rule 6 calls the divergence "scholarly gold" — it is evidence about the
transmission that neither column carries alone. The English follows the printed
Greek (rule 4); the marker records what the Latin column says instead.

- **Form:** `[lat: …]` in the English only, at the point of divergence, quoting
  the Latin verbatim (italic) with a literal gloss —
  `reigned two years [lat: the Latin gives *duodecim*, twelve]`.
- **Fires on MATERIAL divergence only:** a different number, name, negation or
  polarity, an added or missing clause, a different fact — the test is whether
  a reader of the Latin column would take away something a reader of the Greek
  would not. **Allatius translates freely; looseness, compression, and
  paraphrase are his norm and are NOT divergences.** A marker that fired on
  free rendering would be spam on every page.
- **Numerals need the plate first.** Greek letter-numerals are Calfa's most
  mangled class, so a numeral "divergence" is a Calfa artifact until the Greek
  is verified against a leaf render. Both worked cases are numerals found
  against the scan in the 2026-07-03 pilot: Joram βʹ vs *duodecim* (PG 139) and
  Michael VII ζʹ vs *sex*.
- **Not a defect marker.** `[sic:]`/`[d:]` say the plate is damaged; `[lat:]`
  says the two columns disagree — often neither is "wrong," they descend from
  different exemplars. Where the Greek is *also* suspect, that is the
  attribution ladder's business (`pg-paired-pilot.md` §4), not this marker's.
- Every `[lat:]` gets a `cruces.md` line citing the Latin column number, so the
  claim is checkable against the committed twin (`src/pg-latin/<workKey>/`).
- Renders like `[var:]`: a visible note whose tooltip reads "Migne's parallel
  Latin column diverges from his Greek text."
- **NOT retroactive.** Applied from the paired pilots forward. ✅ **Joel's
  backfill is DONE (2026-08-01)** — its twin was harvested and the retroactive
  pass placed **three** markers, not the two anticipated here: 0240 Joram
  (`βʹ` ‖ *annos duodecim*), 0288 Michael VII (`ζʹ` ‖ *annos sex*), and 0269
  Justinian II (`ἔτη ιʹ` ‖ *annum unum*, where the LATIN is the outlier —
  a divergence is material whichever column is the odd one out).
- **A truncated Latin crop can manufacture a divergence that is not there.**
  The twin and the third-witness Greek crop lose *different* words at the
  column boundary (`pg-paired-pilot.md` §4a). Joel 0236 nearly took a marker
  for Greek `ογʹ` (73) against a Latin reading *anno septuagesimo* (70) — the
  Latin crop had dropped *tertio*, and the **Greek** crop was holding it.
  **Before firing on a numeral, grep the other crop.** The dangerous truncation
  is the one that still parses as a complete, plausible number.

### 17. Second person: **thou is the SINGULAR, you is the PLURAL** — a number marker, not a reverence marker

**Ruled 2026-08-08.** The corpus had drifted into two habits and never chose
between them. This chooses, and ratifies the majority — but for a reason the
majority did not have.

**The rule:** archaic second person (*thou · thee · thy · thine*, with `-est`
/ `-st` verbs) renders a **grammatically singular** addressee. Modern *you ·
your* renders a **plural** one. Nothing else decides it — not who is being
addressed, not how exalted they are, not whether the sentence is a prayer.

- God addressed as `σύ` / *tu* takes **thou**.
- A brother, a monk, a reader, a patron addressed as `σύ` / *tu* takes
  **thou** — the same word, because the source uses the same word.
- A congregation, "brethren", a plural `ὑμεῖς` / *vos* takes **you**, even in
  the middle of a letter written to one man.

**Why it is a number marker and not a reverence marker.** Greek and Latin have
no reverential second person. `σύ` to God is the same `σύ` as to a novice.
Using *thou* for God and *you* for a brother — which is what an English ear
reaches for, and what this translator did before the ruling — **invents a
distinction the source does not make**, and is the same fault as latinizing a
Greek divine name or harmonizing a lemma across works. The archaism has to
earn its place, and this is what it earns: **it recovers a distinction every
source text in this corpus marks and modern English cannot.**

That distinction is already treated as load-bearing elsewhere in this file —
`ἡμεῖς/ὑμεῖς` is a named hazard class with its own plate-verification rule
(the lemma-and-gloss section, Pattern 16). A translation policy that protects
the number of a pronoun with a *marker convention* while erasing it in the
running prose is incoherent. This closes that.

**The worked case, and it is the whole argument in one sentence.** Dorotheus's
Epistles are eight letters to individual brothers, singular throughout — and
Ep. IV quotes Phil 4:7, `φρουρήσει τὴν καρδίαν **ὑμῶν**`, which is plural. Under
this rule the English reads *thou* for nine paragraphs and then "shall guard
**your** heart" inside the quotation, and a reader can see, with no apparatus,
that Dorotheus has just moved from the man in front of him to the church. Under
a flat "you" that is invisible; under a flat "thou" it is falsified.

**Boundaries.**
- The scripture-echo licence (Register, above) is unaffected and is *separate*:
  a familiar verse may echo traditional wording where the printed source matches
  it. That licence covers the **quoted words**; it stops where the quotation
  stops, and it never licenses archaism in the author's own voice.
- Liturgical formulas keep their received English (Εὐλόγησον, Πάτερ = "Give the
  blessing, Father"), archaic or not — an existing rule, unchanged.
- A third-person doxology ("to whom be glory…") has no second person and is
  untouched.
- **An indefinite or generalizing singular is still singular** (Dorotheus VII's
  `τὸ μὴ μεριμνῆσαί τινας` is indefinite *plural* — "that men are not to be
  anxious" — and correctly takes neither).

**Checkability.** This is the point of ruling it this way: under Pattern 17 the
error is *"you" addressed to a singular*, and **the Greek/Latin morphology
decides it, not taste** — so it is adjudicable against the committed twin, like
guillemet parity under Pattern 6. Under the alternative rule ("you" everywhere)
nothing is checkable and 52 shipped works are wrong.

**Sweep — the state of it, measured 2026-08-08, and it is NOT done.**
- 5,811 archaic tokens across **72 of 99** works; 2,964 sentences carry one.
- 61% sit in a sentence with a quotation cue (« », " ", `[n:]`, italics); the
  remaining **1,167 sentences in 52 works carry no cue**. Sampling those shows
  they are overwhelmingly *correct under this rule* — unmarked scripture, or the
  author addressing one monk (`Thou seest then, poor little man` — 11063;
  `Dost thou see…` — 11321). **They are not the sweep's target.**
- ⛔ **The sweep's target is the opposite: "you" used for a SINGULAR.** Two works
  are known out of conformity, both PG monastic prose, both recent:
  **`dorotheus-epistolae-ad-diversos`** — converted 2026-08-08, this ruling's
  worked case — and **`antiochus-epistula-ad-eustathium`**, 21 tokens, every one
  a singular address to Eustathius rendered "you". **Antiochus is SHIPPED AND
  LIVE and has not been converted.** Do it before its next deploy, or rule
  explicitly that it stays.
- No other work has been checked in that direction. **Absence of a fix is not
  evidence of conformity**; assume unconverted instances remain and convert them
  as they are found, per the Pattern 14 precedent.

### 18. `[cj: …]` — the printed word is REAL, and the faithful English misleads

**Ruled by Wilson, 2026-08-15.** This is the gap 7a⁗ cannot reach and `[sic:]`
cannot mark. Migne prints a word that is a perfectly good Latin form, so Pattern 7
renders it and Pattern 12 has nothing to wrap — **and the English then asserts
something the author did not.** The founding case, 11081 @0030B:

> *Ideo in nativitate Christi angeli pacem **munde** nuntiant*, followed at once by
> *in terra pax hominibus bonae voluntatis*.

*munde* is a real adverb, so the page read "the angels announce peace **purely**",
while the sense the passage requires — and its own next clause — is the dative
*mundo*, "**to the world**". Nothing was defective; nothing was marked; the crux
carried the conjecture where a reader would not meet it. **The crux's own closing
formula there ("the conjecture is here and not in the text by design") is the same
formula that proved wrong in all fifteen of its other findings.**

**The rule: the gloss is ADDITIVE.** Migne's word keeps its English, and our
conjecture stands beside it. Nothing is removed, nothing is replaced, and the reader
sees both:

`the angels announce peace purely [cj: *munde*; read *mundo*, "to the world"]`

**The form is fixed, because it is what makes the marker checkable:**

1. **Migne's printed word FIRST, in italics.** `verify-english` requires it to appear
   verbatim in the Latin twin. ⚠ **This inverts the `[ed:]`/`[var:]` test** — for
   those, appearing in the Latin is the error; here, *not* appearing is. That check
   is the whole safety of the convention: it makes it impossible to gloss a word the
   plate does not carry, which is to say impossible to smuggle in an emendation of
   our own invention.
2. **`read *…*`** announces the conjecture as a conjecture. An unlabelled second word
   reads as a second printed reading.
3. **A short gloss in double quotes** giving the sense the conjecture yields.

Renders as `.cjnote`, the same maroquin family as `.varnote` and `.latnote` — a
scholarly aside about a divergence, never the edition confessing a hole (`[ed:]`) and
never broken type (`[sic:]`), because **the type here is not broken at all.**

#### 18a. ⛔ THE CENSUS IS CLOSED — do not re-open it (Wilson, 2026-08-18)

A corpus-wide census ran on 2026-08-18 over every declined conjecture candidate in the
cruces files, re-adjudicating each against the bar. **It promoted a small handful out of
roughly ninety and the rest stand declined. That result is ACCEPTED and final.**

⚠ **It was found during that census that the crux files — and the census agents reading them
— state the bar as "negations and correlatives only".** That is the 2026-08-15 *extension*
rather than the rule: the actual test below is whether the English **asserts something
false**, and the ✅ list includes a verb substitution and a word substitution. Several sites
were therefore declined with visible reluctance, **11535 @1360C** (*ab* for *ad
subdiaconatum*, direction reversed, 17-to-1 corpus control) and **11550 @0502B** (*Sponsus*
for *Sponsa*, wrong speaker) chief among them.

**Wilson ruled against re-adjudicating them**, and the reasoning is the standing one, not a
shrug: *"we were rigorous with this and that is all we can really seek. a billion more tokens
could move us a few more inches toward faithfulness, but the cost-benefit isn't there."*

⭐ **The principle, which reaches past this pattern: rigour is a standard to meet, not a
limit to approach.** This edition's method is disclosed, its Latin sits beside its English,
its judgments are logged, and its licence lets a reader publish a correction. **That is what
makes a remaining imperfection findable, and findable is the goal** — see `/method`'s own
argument. An audit that buys a few more inches of faithfulness at the cost of the next work
is a bad trade, because **the next work is what the project exists to produce.**

**So: do not re-run this census, and do not re-raise 1360C or 0502B as oversights.** They are
recorded, argued, and decided. If the bar itself is ever restated, that is a fresh ruling
about the FUTURE and it does not oblige a sweep of the past — same shape as the conjecture-note
ruling in CLAUDE.md.

**When it applies, and when it does not.** The test is whether the English *asserts
something false*, not whether it is odd:

- ✅ **8195 @1250B** — Migne's own double negative *nec … non aquiescas* rendered
  literally: "nor … **do not** give consent to anyone who is sinning", where the
  precept is the opposite.
- ✅ **8195 @1251A §22** — "in judgment also may you sit **without mercy**", which §23
  of the same work condemns.
- ✅ **8195 @1248C §7** — *praediceris* ("you are foretold") against the parallel
  *laudaris* two clauses later.
- ✅ **10703 @1126B** — *Oro* ("I pray") for *Pro*, leaving a stranded ablative.
- ❌ **A merely awkward or elliptical sentence.** 8195 is full of asyndetic
  imperatives that are elliptical *by design*; ellipsis is not a false claim.
- ✅ **BUT INCOHERENCE IS NOT A DEFENCE WHERE THE WORD THAT WENT WRONG IS A NEGATION OR A
  CORRELATIVE** (ruled by Wilson, 2026-08-15, on the withdrawn net's three declined
  sites). The original test asked whether the English *asserts* something false, and a
  sentence too broken to assert anything passed it. **It should not**: a lost or intruded
  negation is the defect class the whole 7a⁗ apparatus exists for — 7a⁗'s own questions 2
  and 3 — and where there is no marker it has nowhere else to live. The three sites, now
  glossed:
  - **11064 @1090B** — *apud non* for *apud nos*: "they are named angels more fittingly
    **among not** than the prior ones" → `among not [cj: *non*; read *nos*, "us"]`.
  - **7561 @0648** — Migne's setting **drops** the *non* of *non solum … sed etiam*:
    "from which **only** the discipline … but also the censure … deters us" →
    `only [cj: *solum*; read *non solum*, "not only"]`. ⚑ **A dropped word is glossable
    under this pattern too**, because the gloss opens on the word Migne *did* print — the
    verbatim-in-the-Latin-twin guard is satisfied by *solum*, and the conjecture supplies
    what fell out.
  - **11064 @1142D** — *si* for *sic*, a correlative weakened into a condition →
    `if [cj: *si*; read *sic*, "so"]`.

  - ✅ **11535 @1231B — A STRANDED COMPARATIVE IS A CORRELATIVE for this rule** (ruled by Wilson,
    2026-08-17, on the 11535 fleet's one bar-boundary marker). Migne prints *quam* with no
    comparative anywhere for it to complete, while Richard supplies *facilius* himself twice within
    eight lines. The gloss opens on the word Migne *did* print, exactly as 7561 @0648 does for a
    dropped *non solum*, so the verbatim-in-the-Latin-twin guard is satisfied and nothing about it
    had to be loosened. **The class this admits is narrow: a correlative whose answering member is
    printed and whose own member is not.** It does NOT admit comparatives that merely read
    awkwardly, and it does not disturb any decline below.

  ⚠ **The ruling is otherwise scoped to that class and was not read wider.** Mood, voice, number and
  person anomalies that merely fail to construe stay declined — 11064 @1021A *efferte*,
  @1036B *dic*, @1064B *ipsos*, @1154C *suscepit*, 11083's *aequare* and *praesumatur*.
  The nearest to the line is @1154C, where *suscepit* for *suscepi* puts an unnamed third
  person where Hugh has just written *praesumpsi*; it is declined because the defect is a
  person slip, not a negation, and because its sentence has no main clause in **either**
  language. If the ruling is meant to reach that class too, it is a one-line change here.
- ❌ **Anything already inside a marker.** If the type is defective, `[sic:]` and 7a⁗
  govern — the sense is supplied in plain words beside the marker, not glossed.
- ❌ **Anything the EDITION already glosses** (added 2026-08-15, the largest declining
  class in the withdrawn-net read). 8715 @1160C reads "to greet his **victims** with
  devout kisses" — fluent and false, *hostia* for *ostia* — and would earn a `[cj:]` but
  for Migne's own bracket, which the English carries: `[ *F.,* pio osculo . . . ostia]`.
  **A conjecture the reader already meets does not need ours beside it.** Same at 8715
  @1164A twice (*casta* for Migne's bracketed *charta*, *serva* for *sacra*).
- ❌ **A divergence inside a QUOTED SCRIPTURE — that is Pattern 14, not this.** 7561
  @0664 prints *modio* for *medio* in Deut. 13:1, so the page reads *If there arise
  **within your measure** a prophet*: the Pattern 18 shape exactly, but 10083 @0493D's
  case exactly too. **The rule that separates the two conventions is WHERE the divergence
  sits, not how it reads — `[var:]` inside a quoted scripture, `[cj:]` in the author's
  own prose.**

⚠ **The gloss does not license conjecture at will.** The bar is Wilson's: the printed
word must make the sentence *say something the author is arguing against*. Where a
reading is merely uncertain, it stays in the crux, where it always was.

⬜ **Corpus census still not run.** The four founding sites came out of the "withdrawn"
net's first five works, and the net's remaining 44 were read on 2026-08-15
(`WITHDRAWN-NET.md`) — which yielded **six more applications and the two decline classes
above**, but is still a biased sample: the net finds sites where a rendering was
*withdrawn*, and a real word that misleads may equally have been left alone from the
start. **A proper census reads the cruces of all 102 works for the class.** ⭐ Its
highest-yield targets are already named: **10103, 11031, 11066, 11208, 11436, 11542,
11648 and 7508** each carry a preamble recording that conjectures were applied to the
running text under the withdrawn 10103 precedent and then *restored to the printed
readings wholesale* — 33 passages in 11066 alone. **Every one of those restorations is by
construction a real printed word whose faithful English someone once thought needed
fixing**, which is the Pattern 18 population stated in advance.

Applied so far (7 sites, 4 works): 11081 @0030B · 11064 @1078B, @1142D, @1125A · 11083
@0846D · 7561 @0663. Plus one site ruled into Pattern 14 instead: 7561 @0664.

### 19. `[cn: n | …]` — MIGNE'S OWN foot-of-page note, in the Latin, never in the English

Migne prints numbered textual notes at the foot of his pages — his own editorial
conjectures, set `Forte *word*.` (sometimes `F.` or `f.`). **Corpus Corporum's TEI carries
none of them**: measured 2026-08-18 across all 5,276 PL files and 498,774 `<note>`
elements, zero. The `[n: …]` notes we do get are his inline parenthetical citations, a
different layer. So for 105 works we translated a text whose apparatus we could not see —
and declined cruces Migne had already answered on the same page (11613 col. 1254B).

Where a work's plate has been read (`data/plate-notes/<idno>.tsv`; per-work status in
`data/plate-notes/coverage.json`), `scripts/inject-plate-notes.mjs` puts each note back
beside the word he queried, as **`[cn: 46 | F. *earum*.]`**.

**It is the one marker that runs the other way: LATIN-ONLY.** `[d:]`, `[sic:]`, `[ed:]`,
`[var:]` and `[cj:]` are English-only because the Latin chunk carries what Migne printed
and nothing of ours. `[cn:]` is in the Latin for exactly the same reason — *this apparatus
is his*. `verify-english.mjs` errors on a `[cn: ]` found in the English.

**⭐ THE ASTERISK LAYER — the one case that takes an ENGLISH twin (Wilson, 2026-08-24).**
Migne prints a *second* foot-of-page layer keyed by a raised asterisk instead of a number:
editorial cross-references, not conjectures. It is recovered the same way and lives in the Latin
as **`[cn: * | …]`** — but it also gets a **translated `[nt: …]` at the same point in the
English**, because these notes are sentences that say something and a Latin-only rendering
strands an English-only reader. Worked case, PL 114 p. 37, in the *Prophetia Baruch* preface:
*in Vulgata editione\** keyed to *Vulgata editio, de qua fit mentio in prologo super Baruch,
exponitur in prologo super Ezechielem. Caetera plana sunt.*
⛔ **A NUMBERED `[cn:]` still takes no English twin.** *Forte earum* is a reading, and a reading
needs no translating. `verify-english.mjs` enforces the split.

**⭐ AND A THIRD KEY SHAPE: A LETTER (8950 *Liber Genesis*, read at the plate 2026-09-05).**
Migne keys that book's foot notes `(a)`, restarting on every page, so the key carries no sequence
and there is no run to check for gaps. It takes the **same English twin as the asterisk layer**,
and for the same reason — these are sentences, not readings: col 0094D keys `« pectus ª »` to
*In Hebraeo est gahon, quod ventrem et pectus significat.* ⚑ **The split is by WHAT THE NOTE SAYS,
not by which glyph keys it.** A number that carried a sentence would take a twin too; the numbered
layer is exempt because *Forte earum* is a reading, not because it is numbered.
⚑ **Migne's raised key itself is NOT carried into the English** (following 9005/0000 and 8996/0001).
⭐ **This is also the first work whose TEI KEPT the raised key while dropping the note** — Corpus
Corporum gives us `col. 13 ª` and `« pectus ª »` with no note attached. So on such a book the
anchors are greppable and the layer need not be sampled for; and a raised letter you meet in your
Latin is **Migne's apparatus**, never a defect and never yours to mark.

**What a translator does with it:**

- **The printed reading still stands and is still what the English renders.** Pattern 7 is
  untouched. A conjecture is a conjecture, and Migne's own note does not license us to
  emend his text — it tells us he saw the same difficulty.
- **Where the note decides a crux, say so in the crux, citing his number and column**: "the
  foot of col. 1254 carries Migne's note (46), *F. earum*, which construes." That is a
  witness we did not have before, and it is the difference between *declined for want of a
  witness* and *answered*.
- **Never re-label his conjecture as ours.** `[cj: …]` reads on the page as "the reading
  beside it is our conjecture" and must keep meaning that. If Migne has already conjectured
  the word, the reader meets it on the Latin side, in his voice, and ours is not needed.
- ⛔ **RULED (Wilson, 2026-08-18): the English side does NOT show Migne's conjecture. The
  crux plus the parallel Latin is enough.** His words, and they are the reason: *"the cj: is
  for scholars where the english is for all."* The conjecture layer is scholars' business
  and it has two addresses already — his note beside his own text on the Latin side, and the
  crux that says what we did with it. Putting a third copy into the English page would buy a
  reader who is not asking the question nothing, at the cost of the page they came for.
  **Do not propose a Migne-conjecture marker for the English again.**

**Recovery is per VOLUME, at chunking, and never retroactive** (Wilson, 2026-08-18 — the
completed corpus is not re-run until funding justifies it; shipping new works is the
funding lever). Method, crop rules and the sequence detector: `CLAUDE.md`.

⚠ **A gap in the numbering is the crop detector** — it is what caught a narrow bottom-strip
crop losing 3 of the first 10 notes on PL 202. But Migne skips numbers himself (11613 never
prints 59), so a gap is silenced ONE NUMBER AT A TIME in `coverage.json`
(`sequence_gaps_documented`), only after someone has looked at the plate.

⚑ **A note that will not place is evidence.** 69 of 11613's 71 place uniquely; the two that
do not are both real divergences between the plate and Corpus Corporum's text — at (5) our
TEI reads *immortalium* where the plate reader has *immortalitas*, and Migne's conjecture
*in mortalium* only makes sense against ours. The injector reports them and places nothing.

## Source patches — `data/tei-patches/<idno>.json`

Our Latin is Corpus Corporum's TEI, not the plate. Where the *transcription* is
demonstrably wrong about what Migne prints — not where Migne is wrong, which is
Pattern 7's business — the fix is a patch file applied to the XML by
`chunk-work.mjs` **before** the transform, so that a re-harvest reproduces it
instead of silently reverting. This is the PL analogue of `data/calfa-patches/`
on the Greek side.

- **A patch corrects the markup, never the words.** The 11085 precedent: Corpus
  Corporum had wrapped ~60 words of Hugh's running argument inside a `<note>`
  element. It is not a note Migne prints — the host sentence does not construe
  without it (the verb of the `ut` clause, *demonstremus*, sits inside the
  marker) and the parentheses do not balance. The patch drops the spurious
  element. **Not one word of Migne changed**; `noteCount` went 7→6 and the sixty
  words became translatable.
- **Prove it before patching.** Grammar that does not construe, unbalanced
  punctuation, or empty elements where the plate has text (11055). A reading you
  merely dislike is not a defect, and a defect in *Migne* is rendered literally
  under Pattern 7 — never patched.
- **Patches fail loudly.** A find string matching anything other than exactly
  once is a hard error, not a silent no-op.
- Re-chunk after patching and confirm chunk boundaries are unchanged; record the
  reasoning in the work's `cruces.md`.
- Where the plate's text is lost and *not* recoverable from our source, do not
  patch — mark it `[ed: …]` (Pattern 13) and say what recovery would require.
