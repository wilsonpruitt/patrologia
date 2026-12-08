# 9182 Eriugena E5 (*Homilia in prologum S. Evangelii secundum Joannem*, cols 0283B–0296D): second-witness reads, Google Books Princeton `YkVOAAAAYAAJ` (2026-12-08)

**Method.** `books?id=YkVOAAAAYAAJ&pg=PA<odd col>&jscmd=click3` for the signed `zoom=3` src (fresh cookie
jar per page), then the image fetch with cookie jar, browser User-Agent and Referer, per `PL122-WITNESSES.md`.
⚑ The signed src must be fetched **exactly as returned**: appending a second `&zoom=3` breaks the signature and
returns a 9,103-byte 575 × 750 placeholder (first attempt, all seven pages). Refetched unchanged, all seven
succeeded, no refusal: PA283, 285, 287, 289, 291, 293, 295, 575 × 911–943, 8-bit grayscale, 69–85 KB (real
renders; every one looked at). Read whole-page and in crops at 3×–20× (upsampled, so nothing beyond 575 px).
Where Princeton was soft or disagreed with the twin, the archive leaf (`patrologiaecurs113unkngoog` n178, n180,
n182, 4309 × 6684) was re-opened at the same spot for comparison; those are marked "archive:". Images in the
agent scratchpad only, not kept in the repo.

**Scope of licence (PL122-WITNESSES.md):** Google is a witness for a WORD, a key's presence and position, and
punctuation with care; **not for a single letter or digit on its own**. Letter-level observations below say
"consistent" or "suggests". Where a letter-level site now has **both copies agreeing**, that is said separately.

**Corners.** Every page read first; the `pg=PA<n>` map held throughout (left column = n):

| pg | corners | running head |
|---|---|---|
| PA283 | 283 / 284 | JOANNIS SCOTI |
| PA285 | 285 / 286 | HOMIL. IN PROLOG. EVANG. SEC. JOAN. |
| PA287 | 287 / 288 | JOANNIS SCOTI |
| PA289 | 289 / 290 | HOMIL. IN PROLOG. EVANG. SEC. JOAN. (foot: *PATROL. CXXII.* signature 19) |
| PA291 | 291 / 292 | JOANNIS SCOTI |
| PA293 | 293 / 294 | HOMIL. IN PROLOG. EVANG. SEC. JOAN. |
| PA295 | 295 / 296 | JOANNIS SCOTI |

Princeton is the same setting as the archive copy throughout (same line breaks wherever compared, incl. 0291C
*aethe-|reus* and the 0292A opening; same key positions; same apparatus layout). No press variant found.

---

## 1. The TEI patches (`9182-PENDING-TEI-PATCHES-0000.md`)

### The five marked "confirm on Princeton before merge"

| site | Princeton prints | verdict |
|---|---|---|
| 0283B head *lerarchiae* → *Ierarchiae* | *Omelia Joannis Scoti translatoris* ***Ie-***\|*rarchiae Dionysii* ¹ — an italic capital **I** with serifs top and foot (not an ascender *l*), and a **hyphen at the line end** after *Ie* | **CONFIRMED** (*Ierarchiae*). Both copies. The hyphenated break does not affect the find string. |
| 0285D *qua* → *quae* | *subvectus, in ea,* ***quae*** *super omnia* \| *sunt, secreta videlicet* | **CONFIRMED** |
| 0286A *Animadvertere* → *Animadverte* | *mundo mysterium.* ***Animadverte*** *angelum divinum* — no *-re*; the word length is clear | **CONFIRMED** |
| 0289D *cognitionibus* → *cognitionis* | *angelis, omnique creaturae, divinae* ***cognitionis*** *par-* \| *ticeps fieri valenti* — two letters shorter than *cognitionibus*, which shows at 575 px | **CONFIRMED** |
| 0291C *ethereus* → *aethereus* | *Extra haec omnia et ultra* ***aethe-*** \| *reus ille igneusque* | **CONFIRMED** (*aethereus*). ⚑ The patch file says the plate breaks *ae-\|thereus*; **both copies break *aethe-\|reus*** (archive n182 re-checked). The reading is right, the description of the break is not. The find string is unaffected. |

All five letter-level sites now stand on **two copies** in agreement with the stint's plate reading.

### The other four

- **0283B banner.** Present above the head exactly as the patch transcribes it (two italic titles, *Rapports
  sur les bibliothèques des départements de l'Ouest* and *Scot Erigène et la philosophie scholastique*;
  *Paris, 1841*; *Strasb., 1843, pag. 299 sqq.*; *(Cap. I, 1—14.)*). **CONFIRMED at word level.**
  - ⚠ **The Ravaisson page number is neither 351 nor 331. It reads 334 on both copies.** The banner's
    figure 4 is a thin broken sort that looks like a dotted *i* (*18ł1*, *18ł3*), and the third digit of the
    page number is the **same sort**: *33ł*. On the archive at full resolution (n178) the three glyphs sit
    side by side on two lines and are identical. The final *1* of *1841* on the same line is a clean, flagged
    *1*, unlike the page number's third digit. The second digit is a clean *3* on the archive. On Princeton it
    is softer (3 or 5), and the *3* of *1843* also renders 5-like there, so Princeton does not disagree.
    **This is a digit, so Google alone does not license it. But it is not a Google-only reading:** the archive
    copy shows it once the 4-sort is recognised. **Recommended: `pag. 334 sq.`** in the patch's Replace string.
    The orchestrator may want one more look at the archive n178 crop (banner line 2, x≈900–1700,
    y≈2260–2420).
- **0287B *dicentem;* → *dicentem :*.** Princeton: *Audi ipsum Filium dicentem :* at the line end, with a
  clear colon (two points, spaced). **CONFIRMED.**
- **0287C *procreatum* / *concreatum*.** Princeton: *non* \| *autem* ***pro****creatum, sed* ***con****creatum.*
  Each is one word, with only the prefix in italic. **CONFIRMED.**
- **0290A *suae que* → *suaeque*.** Princeton: *manifestavit, suaeque divini-* \| *tatis*, joined. **CONFIRMED.**

**All 9 TEI patches CONFIRMED.** One amendment is recommended: the banner's page number, *351* → *334*.

---

## 2. Line-ends of cols 0288 and 0292 (clipped on the archive)

Every line of both right-hand columns (0288A–D, 0292A–D) was read against `src/latin/9182/`.

- **Col 0288: all agree.** Every line-end matches the twin's text and word division (e.g. *Nam et* \| *ibi*,
  *remo-*\|*tissima*, *Pa-*\|*ter*, *rog-*\|*atus*, *intelle-*\|*ctus*, *quod* \| *factum*, *seu segrega-*\|*tum*,
  *i-*\|*tervallis*, *solum-*\|*modo*, *quaecunque*, *aeternali-*\|*ter*, *subsi-*\|*stunt*, *per* \| *ea*,
  *Con-*\|*spicare*, *hujus*). Nothing new is filed.
  - Mid-line, 0288C: Princeton's *in ipso viv?nt incommutabiliter* renders the fourth letter with a closed
    bowl (*vivant*?). The archive (n180, this part of the line is not clipped) prints *vivunt*, as the twin
    does. This is letter-level softness on Princeton. **No action.**
  - 0288A *ἄνεν*: printed on Princeton too (the word is there; the accents cannot be resolved at 575 px). The
    crux stands as the stint recorded it.
- **Col 0292: one divergence at a line end.**
  - **0292D: Princeton prints *Propterea subditur : Erat autem lux vera quae* \| *illuminat* with NO comma
    after *vera*.** The twin has *lux vera, quae illuminat*. At 9× there is plain space between *vera* and
    *quæ*, and no point. The archive cannot see it: n182 is clipped at *lux ver*. This is punctuation on one
    copy, inside the clipped zone, so it is licensed with care and is the only witness to the point.
    **Suggests a patch** find `<hi>Erat autem lux vera, quae` → `<hi>Erat autem lux vera quae` (TEI line 624;
    matches once. The second *Erat lux vera quae* at 0292D already has no comma, as Princeton prints). It is not a word change and the English is unaffected. **Coordinator's call.**
  - Every other line-end agrees (*mis-*\|*sum*, *a* \| *luce*, *humani*, *demoliente.*, *Deus ;*, *fuit*,
    *na-*\|*turam*, *et*, *Homo*, *praecurrit ;*, *vo-*\|*cem*, *cui*, *in car-*\|*nati*, *filieta-*\|*tem*,
    *peccata* \| *mundi*, *o-*\|*dine*, *perhiberet de* \| *lumine*, *intellige :*, *nulla*, *ac*, *omnibus,*,
    *quae* (*quæ*), *secula* \| *genitum*, *homi-*\|*nem*, *lux*, *tenebris,*, *vera*, *mun-*\|*dum*, *quis*,
    *venit*, *iis*).

---

## 3. The single sites

- **0296B *accipimus* / *accepimus*.** Princeton: *nos* \| *omnes* ***accipimus*** *gratiam deificationis* —
  clean, with *-cip-*. **Both copies now print *accipimus***; our twin's *accepimus* is not Migne's. It is
  still one letter. Both forms construe, and the brief keeps the twin under E11. With two copies agreeing,
  the case for a TEI patch `omnes accepimus gratiam` → `omnes accipimus gratiam` is now as good as the
  0285D/0289D patches. **Coordinator's call.**
- **0294A *invisibilibus*.** Princeton: *Secundus, qui praefato oppo-*\|*nitur e diverso, quoniam absolute ex*
  ***invisibilibus*** \| *et corporalibus constituitur naturis.* The *in-* is a whole syllable and plainly
  present. **Princeton prints *invisibilibus*, as the twin does.** The stint's `[cj:]` (read *visibilibus*)
  is a conjecture against both copies, which is what `[cj:]` is for.
- **Jn 1:29 *peccata* / *peccatum*.** The verse is at **0292B**, not 0295 (it is the only *tollit pecca-* in the
  TEI, line 596). Princeton: *ecce qui tollit* ***peccata*** \| *mundi ; »* — ends *-ata*, at the line end.
  **CONFIRMED *peccata*** (the Vulgate *peccatum* is not printed).
- **n179 VL 2, the codex form (*veta[n?]um*).** Princeton: *² Corr., cod.* ***veta?um*** — the italic reads *v-e-t-a*,
  then one small rounded letter, then *-um*. At 20× the fifth letter's top looks open and round (*c* or *o*)
  rather than an *n* with two stems. It is **not resolvable** at 575 px. **Illegible at the letter; no
  reading offered.** The bracket in the TSV stays.
- **NOTA a on n178 (283C), the three Hebrew words.** Princeton: *Derivatur enim* [1] *a* [2] *et* [3]*, ita ut
  proprie significet cui Jehova propitius.*
  - [1] is consistent with **יְהוֹחָנָן**: yod, he, vav with holam, het, qamets, nun, final nun descending below
    the line.
  - [2] **יהוה**, four letters, unpointed or nearly so.
  - [3] is three letters with pointing and is consistent with **חָנַן**. The first letter, ḥet or he, is not
    distinguishable at 575 px.
  - The pointing is visible but cannot be read letter by letter.
  - **Word-level: consistent with the TSV's parenthetical (יהוחנן ← יהוה + חנן). Letter-exact: not
    licensed.** The `(Hebrew)` placeholders can stay, or be filled as above with a "Princeton, not
    letter-certain" note: coordinator's call.

---

## 4. Floss's notes (5 TSV rows) and the foot of each page

- **n178 VL 1 (0283B):** *¹ Cod. Gerarchie Dionisii.* — key raised after *Dionysii* in the head. **CONFIRMED.**
- **n178 NOTA a (0283C):** key *ᵃ* after *ᾧ ἐχαρίσατο*. Note text *Sic locus reparari debet. In codice legitur
  oi-* \| *exapicato, quod est ᾧ EXAPICATO, id quod editores cl. omnino fugisse videtur. S. Hieronymus quoque
  interpretatur: Joannes, in quo est gratia, vel Domini gratia. Derivatur enim … ita ut proprie significet cui
  Jehova propitius.* Word for word as the TSV, including the hyphen break in *oi-\|exapicato*. **CONFIRMED.**
- **n179 VL 1 (0285A):** *¹ Corr., R. pervenientem.* Key after *per venientem* (two words in the text).
  **CONFIRMED.**
- **n179 VL 2 (0285B):** key ² after *πετηνόν*; text *Corr., cod. veta?um* (see §3). **CONFIRMED except the
  fifth letter, which is illegible.**
- **n183 VL 1 (0294C):** *Et sui eum [non] ¹ receperunt.* at the anchor; foot *¹ non om. cod., add. ex conj.*
  **CONFIRMED.**
- **Feet of PA287, 289, 291, 295:** no VARIAE LECTIONES and no NOTAE. **CONFIRMED (zero)**, which matches the
  TSV (notes only on n178, n179, n183). The VL block at the head of PA283 (*¹ Sic cod. ² Conj., cod. insb?atur*)
  belongs to 21405 and is outside this work.

### Other cruces from the "Checked and NOT filed" list, as Princeton prints them

| site | Princeton | standing |
|---|---|---|
| 0290C *porticipatione* | prints ***porticipatione*** | Same as the archive. **Both copies print *por-*.** Migne's type, so a `[sic:]` is now licensable on two copies if wanted; the crux standing is otherwise unchanged. |
| 0290D *nos vos estis* | prints *modo sonare :* ***nos*** *vos estis,* \| *qui lucetis* | Same as the archive. **Both copies print *nos*.** The twin's *non* is the construing reading. Same standing as 0290C. |
| 0292B *Regi regum* | capital ***R*** | Same as the archive. Case only. |
| 0296C *incarnati Verbi et Novo Testamento* | prints ***et*** *Novo* \| *Testamento* | Same as the archive. **Both copies print *et*.** The twin's *de* is not Migne's. The crux stands; the English follows the twin per the stint's ruling. |
| 0292A *ab eo de quo … ab eo qui emittit* | **no comma after either *eo*** | The archive also has no commas here (n182, not clipped). The twin prints *ab eo, de quo* and *ab eo, qui emittit*. This is a two-copy punctuation divergence the stint's collation did not record (TEI lines 575–576: `ab eo, de quo` and `ab eo, qui emittit`, each unique). Not a word, and the English is unaffected. **Optional patch, coordinator's call.** |

---

## Summary

- **TEI patches (9): all CONFIRMED on Princeton.** The five letter-level sites now each stand on two copies.
- **Amend one:** the banner's Ravaisson page number is **334** (`pag. 334 sq.`), not 351 or 331. The third
  digit is the volume's broken 4-sort, identical on both copies to the 4 of *1841* / *1843* on the same lines.
- **0291C:** the plate break is *aethe-\|reus*, not *ae-\|thereus*. This corrects the description only.
- **Col 0288 line-ends: all agree. Col 0292 line-ends: one divergence**, the comma after *vera* at 0292D, which
  Princeton does not print (the archive is clipped there).
- **0296B *accipimus***, **0290C *porticipatione***, **0290D *nos***, **0296C *et Novo*** are now each on two
  copies. **0294A:** Princeton prints *invisibilibus*. **Jn 1:29 (at 0292B, not 0295):** *peccata*.
- **Not resolvable at 575 px:** the codex form's fifth letter in n179 VL 2 and the Hebrew in NOTA a. Both are
  word-level consistent.
- **No press variant** found anywhere in 283–296.
