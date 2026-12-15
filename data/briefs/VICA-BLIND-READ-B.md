# Victorine tier A — blind read, reader R-B (2026-12-14)

Range: **11525** (Odo, *Epistolae*, PL 196) chunks **0003–0006** (cols 1406D–1418B); **11577** (Walter of St Victor,
*Contra IV labyrinthos*, PL 199) chunks **0000–0003** (cols 1129A–1142B). Every sentence of all eight chunks was read
English against Latin. Findings were formed BEFORE any cruces file was opened; the cruces (11525 S2/S3, 11577 S4) were
consulted afterwards only to mark each item "already logged" or "new". No chunk edited.

Summary: **11 findings**: 1 neg (ours), 6 err (ours; F2–F3 medium/medium-low, F4–F7 low), 4 migne. All 11 are **new**
(none in the cruces). No dropped or added negation found anywhere in the range; the one neg finding is a negation whose
**scope** the English moved.

---

## A. Our defects

### F1 — neg (scope moved) — 11577/0002 @1137B–C, p6 s8 — confidence MEDIUM — NEW
- Latin: *Sed dico quod ista, **nec conjuncta nec disjuncta, sunt homo**; si jungantur paries, tectum, fundamentum, sunt domus …*
- English: "But I say that these, neither joined nor disjoined, are man; …"
- Problem: *nec … nec* negates the predicate: "these are man neither [when] joined nor [when] disjoined", i.e. in neither
  state are soul and body *man* (the heretic's rebuttal of s7 *Sed ista conjuncta, sunt homo*). The English hangs the
  negation on the participles and leaves "are man" affirmative, so it reads as the heretic **conceding** what he denies.
  Mechanism 3/5 of Pattern 7a (scope, not a dropped word — the negation count is level, which is why it hides).
- Fix: "But I say that these are man neither joined nor disjoined; …" (or "these, whether joined or disjoined, are not man").
- Caveat: the house analogy that follows is itself compressed; the polarity of the *dico* clause is what the fix restores.

### F2 — err (sense near-reversal) — 11577/0002 @1136A–B, p1 s16 (and s11) — confidence MEDIUM — NEW
- Latin s16: *Audiamus tamen rem, ut dicis, difficilem, **nunquam retractandam**, sed ipso statim auditu respuendam*
- English: "… difficult, never to be retracted, but to be spat out at the very first hearing"
- Problem: *retractare* here = to handle again / reconsider (the thesis is "never to be re-examined, but rejected on first
  hearing"). English "retracted" = withdrawn, so "never to be retracted" says the heresy is never to be withdrawn — the
  opposite of Walter's point, and incoherent with "spat out".
- Fix: "never to be reconsidered" / "never to be gone over again".
- s11 (*aut non credantur, aut retractentur*, of the Catholic formulae) "or be retracted" is defensible but better
  "or be reworked/revised" (low).

### F3 — err (protasis mis-bound) — 11577/0001 @1135A, p17 s6 and s9 — confidence MEDIUM-LOW — NEW
- Latin s6: *Quod si nihil est Christus, non jam minor, sed nihil secundum humanitatem.* s9: *Quod si nihil est ipse qui
  loquitur, nihil est secundum humanitatem*
- English s6: "But if Christ is nothing, he is now not less, but nothing according to humanity." s9: "But if he who speaks
  is nothing, he is nothing according to humanity"
- Problem: the subject of the conditional throughout this paragraph is *humanitas* (s5 *Humanitas … nihil est*; s13 *Quae
  si nihil est*; s18 *Quod si nihil est, nullus homo …*). Read so, s6 = "If [humanity] is nothing, Christ is no longer
  less, but nothing, according to humanity"; s9 = "If it is nothing, he who speaks is nothing according to humanity." The
  English makes Christ the subject of "is nothing" — an absurd protasis (if Christ is simply nothing he is not "nothing
  according to humanity") and s9 becomes a tautology. Mechanism 5 (reference mis-bound).
- Fix: as above. Punctuation is the TEI's; confidence held down because the printed comma placement supports the present
  construal — worth a look at the plate's pointing.

### F4 — err (lemma conformed, minor silent repair) — 11577/0001 @1134B, p15 s10 — confidence LOW — NEW
- Latin: *Audire illi scire est, scire vero esse est esse: A quo illi essentia, **ab illa** scientia.*
- English: "To hear is for him to know, and to know is to be: From whom he has essence, from him knowledge."
- Problem: printed *ab illa* (fem.) = "from it [the essence], knowledge"; "from him" is Augustine's *ab illo* (Tr. in Ioh.
  99), i.e. the lemma conformed to the source (Pattern 7a″). Also the printed doubled *esse est esse* is silently
  reduced to "to know is to be" — probably a dittography, but it is dropped without trace.
- Fix: "from it, knowledge" (or keep "from him" with a crux naming *illa*); carry or crux the *esse est esse*.

### F5 — err (referent) — 11577/0000 @1129C, p16 (cap. I.9) — confidence LOW — NEW
- Latin: *De illo qui dicit quod Christus non est aliquid ex Virgine, sed **ejus vestis** tantum inest*
- English: "… but that **her** garment only is in him"
- Problem: the doctrine is the *habitus*/garment theory — the humanity is the Word's garment (cf. cap. 13 *Incarnationem
  velut vestem ejus*, rendered "his garment", and 1130C *verbum … quasi indumento vestitum*). "Her garment" (the
  Virgin's) is a referent the theory does not have.
- Fix: "but that only his garment is in [him]" / "is only his garment".

### F6 — err (agreement) — 11577/0000 @1132B, p30 s11 — confidence LOW — NEW
- Latin: *Dicitur alibi quod **tota est unio** hominis et Dei; quod totum Deus, totum homo.*
- English: "It is said elsewhere that the whole is the union of man and God"
- Problem: *tota* agrees with *unio*: "that the union of man and God is entire (whole)". English makes "the whole" a
  subject.
- Fix: "that the union of man and God is whole; that [he is] wholly God, wholly man".

### F7 — err (pointing) — 11577/0001 @1135D, p18 s2 — confidence LOW — NEW
- Latin: *tertia persona in Trinitate, Verbum scilicet Patris, **Filius, Dei carnem** assumpsit*
- English: "… the Son, assumed the flesh of God"
- Problem: "the flesh of God" is a theologically loaded phrase produced by the TEI comma; *Filius Dei, carnem assumpsit*
  ("the Son of God, assumed flesh") is the obvious sense. Check the plate's pointing; if the plate has *Filius Dei,* this
  is a TEI defect and the English should follow the plate; if the plate has the comma, a crux.

## B. Migne's (or the source text's) defects — report, do not fix

### M1 — migne (dropped/altered word) — 11525/0003 @1407D, p4 s6 — confidence MEDIUM — NEW
- Latin: *Idem etiam propheta cum alibi quaereret, quis scilicet **etiam** vellet, et dies bonos videre diligeret?*
- Ps 33:13 is *Quis est homo qui vult **vitam**, diligit dies videre bonos*, and Odo's own paraphrase in the same sentence
  pays it off: *vitam et dies bonos procul dubio consequeris*. *etiam* for *vitam* (or *vitam* lost after *etiam*).
- English "who, namely, would also wish" faithfully carries the print. Needs a crux; plate-read to settle TEI vs plate.

### M2 — migne (sense-reversing prefix) — 11577/0002 @1137C, p7 s3 — confidence MEDIUM — NEW
- Latin: *Aug.: Dicit tibi, homo est animal rationale, **immortale***
- The school definition Augustine cites is *animal rationale **mortale*** (De ordine II.11; De Trin. VII). *immortale*
  inverts it. English "rational, immortal animal" carries the print correctly. Crux + plate read (both copies).

### M3 — migne (self-contradiction) — 11577/0003 @1140C, p4 s7 — confidence LOW-MEDIUM — NEW
- Latin: *persona Filii Dei **non aliquibus est unita**, nec aliqua ei, **sed tria sunt ei unita***
- The sentence denies and then asserts that things are united *to it* (*ei*); the heretic's position (s5 *Verbum … nulli
  uniretur*; s6 *non dicit Christo, sed in Christo*) wants *in eo* / *in Christo* (or *inter se*). English carries both
  halves as printed. Crux.

### M4 — migne/source (argument collapses) — 11577/0000 @1132B, p30 s13–15 — confidence LOW — NEW
- Latin s15: *… dicere debet, Aliud est Verbum Dei, aliud est homo, cum per hominem plura et non unum significetur.*
- The counterfactual "he ought to say …" repeats verbatim the form Augustine actually used (s13 *aliud est Verbum Dei, et
  aliud homo*); the argument (if *homo* = soul + flesh, two things) requires a plural (*alia* / *alii*). English carries
  the print. Crux only.

---

## C. Clean chunks (no defect of ours found)
- **11525/0003** (only M1, which is the print's; English faithful)
- **11525/0004** — clean
- **11525/0005** — clean
- **11525/0006** — clean
- **11577/0003** — clean on our side (only M3, the print's)
- 11577/0000 (F5, F6, M4), 11577/0001 (F3, F4, F7), 11577/0002 (F1, F2, M2) carry findings.

## D. Rejected candidates (with reason)
1. 11525/0004 @1409C *qui incassum* → "whereby": defensible (old abl. *qui* or slip for *quia*); already logged S3.
2. 11525/0005 thou/you alternation in Letter VI: follows the Latin's own tu/vos shifts; logged S3.
3. 11525/0006 @1415C *Nolo … mireris* → "I do not wish … that thou wonder": negation carried.
4. 11525/0006 @1416A *meliores … despicimus* → "despise all others, better men": correct (they despise their betters).
5. 11525/0003 @1408B *nec libeat, plerumque nec liceat* → "neither pleases us, nor for the most part is it lawful": both
   negations carried, scope correct.
6. 11525/0003 @1408C *exteriora vestra* → "your exterior" beside *nostrum exteriorem habitum*: follows the print.
7. 11577/0000 @1130B–C *Nec … non est homo*: `[cj:]` already fired; English carries the *non*. Logged S4.
8. 11577/0001 @1133A *Personae et personales*: `[cj:]` already fired. Logged S4.
9. 11577/0001 @1134B *Destruimus … Trinitatem.* as a statement: follows printed period; logged S4.
10. 11577/0001 @1134A *non quidquid acciderit … transit* → "not whatever may befall it passes": literal, scope preserved.
11. 11577/0001 @1134D *contra Apostolicum … promulgatum, ibidem interdictum*: English follows the printed order.
12. 11577/0002 @1136C supplied "[him]": bracketed, logged S4.
13. 11577/0002 @1138C *nec suscipere debuit*: negation carried; logged S4.
14. 11577/0003 @1139B *non est unita passibili*: `[cj:]` fired, negation carried; logged S4.
15. 11577/0003 @1139A *plus quam Arius qui … negat*: English "one more than Arius, who denies" is ambiguous in the same
    way the Latin is; no change.
16. Merged sentence markers (11525/0004 ⟦s3+4⟧, 11577/0000 ⟦s1+2⟧, 0001 ⟦s2+3⟧, 0002 ⟦s1+2⟧) and the 11577/0000 p5
    stray ⟦s1⟧ inside the Bulaeus citation: markers, not sense; outside this brief (noted for the coordinator).

## E. Negation table
Counts by regex over the chunk body with `[var:]`/`[cj:]`/`[sic:]`/`[n:]` stripped. Latin: non, nec, neque, nisi, haud,
nunquam, null-*, nihil, nemo, ne, nesci-, nol-, nullatenus, necdum, nondum, nonnulli, ullatenus. English: not, no, nor,
neither, never, nothing, none, unless, cannot, lest, nobody, n't. Every gap was traced by reading.

| work/chunk | Latin | English | gap explained |
|---|---|---|---|
| 11525/0003 | 26 | 24 | *nonnulli* → "some" (1407A); *nisi* → "but" (1407C *nisi … audire*) |
| 11525/0004 | 49 | 49 | level |
| 11525/0005 | 28 | 28 | level |
| 11525/0006 | 25 | 24 | *nisi* → "but" (1416D *nisi fluxum … cohibere*) |
| 11577/0000 | 48 | 45 | *non … nisi* → "not … except" ×2 (cap. 16; 1130C), *non intelligunt nisi* → "nothing but" |
| 11577/0001 | 67 | 65 | *Nihil … nisi* → "nothing but" (1134B); *nemo nisi* → "no one but" (1135A) |
| 11577/0002 | 61 | 59 | *Nihil … nisi* → "nothing except" (1138C); *Neque … ullatenus* → one "in no way" (1138D) |
| 11577/0003 | 61 | 60 | *nihil aliud … nisi* → "nothing else, but" (1140D) |

No printed negation is dropped and none is added in the range. F1 is the only negation finding, and it is a scope shift
the count cannot see.
