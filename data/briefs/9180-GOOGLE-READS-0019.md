# 9180 Eriugena E3 stint E (cols 0198B–0219B): second-witness reads, Google Books Princeton `YkVOAAAAYAAJ` (2026-12-08)

**Method.** As in `9180-GOOGLE-READS-0010.md`: `books?id=YkVOAAAAYAAJ&pg=PA<odd col>&jscmd=click3` for the signed
`zoom=3` src (fresh cookie jar per page), then the image fetched with the cookie jar, a browser User-Agent and
the Referer, per `PL122-WITNESSES.md`. **No refusal this time.** All twelve fetches succeeded: PA197, 199, 201,
203, 205, 207, 209, 211, 213, 215, 217 and 219. Each is 575 × 921–935, 8-bit grayscale, 75–84 KB. All are real
renders, not the placeholder, and every one was looked at.

Each page was read whole, then in crops at 2.6×–22×. The crops are upsampled, so they carry no information
beyond 575 px. Images and crops are in `scratchpad/g2/` only and are not kept in the repo.

**Scope of licence (PL122-WITNESSES.md).** Google is a witness for a WORD, for a key's presence and position,
and for punctuation with care. It is **not a witness for a single letter**. Letter-level observations below are
recorded as "consistent" or "suggests", never as a correction on their own.

**Corners.** Every page's corners were read first, and the `pg=PA<n>` map held throughout (left column = n):

| pg | corners | running head |
|---|---|---|
| PA197 | 197 / 198 | SUPER IERARCHIAM CAELESTEM S. DIONYSII |
| PA199 | 199 / 200 | EXPOSITIONES JOANNIS SCOTI |
| PA201 | 201 / 202 | SUPER IERARCHIAM … |
| PA203 | 203 / 204 | EXPOSITIONES … |
| PA205 | 205 / 206 | SUPER IERARCHIAM … |
| PA207 | 207 / 208 | EXPOSITIONES … |
| PA209 | 209 / 210 | SUPER IERARCHIAM … |
| PA211 | 211 / 212 | EXPOSITIONES … |
| PA213 | 213 / 214 | SUPER IERARCHIAM … |
| PA215 | 215 / 216 | EXPOSITIONES … |
| PA217 | 217 / 218 | SUPER IERARCHIAM … |
| PA219 | 219 / 220 | EXPOSITIONES … |

Princeton is the same setting as the archive copy throughout: the same line breaks, key positions and apparatus
layout. No press variant was found at word level.

⭐ **The archive's "right-margin clips" are mostly not clips.** On Princeton the same line-ends are also faint
(n141), or they are printed whole where the archive lost them (n137 ³⁴, n142 ²⁷, all of n146). Princeton has
white margin beyond every one of these line-ends, so nothing further is printed there on either copy.

**Extent of the check.** The text was not re-collated word by word: C's and E's checked zeros rest on the
archive at 7× this resolution. The checks made were these:
- every TEI patch, `[var:]` and crux site, zoomed;
- every foot band read against every TSV row;
- key positions checked in the whole-page views and at every zoomed site, with none seen out of place.

---

## PA197 (col 198B–D only; keys 1–24 are stint D's)

- **VL 25–34:** all present at their anchors, and the readings match the TSV word for word. **CONFIRMED.**
  - VL 31 `Corr. B*, A [?] *perfecto*`: on Princeton the *A* is faint and followed by a short low slanted stroke
    at the line end. It may be a comma, or the remnant of a faint *B* (*AB perfecto* is what the formula
    expects). **Not settled on Princeton either. No edit.**
- NOTAE: none. **CONFIRMED (zero).**

## PA199 (n136)

- **VL 1–38:** all present and matching at word level, with one exception and two unresolved letters.
  - ⚑ **VL 9: Princeton prints a superscript _sus_ above the first syllable of _concipiunt_**, with points
    beneath it (B\*'s correction to *suscipiunt*, the text's word). The TSV row `B *concipiunt*.` lacks it. This
    is printed matter, not a single letter, and it is clear at 7×. **Edit below.** (Check archive n136 at the same
    spot: it may simply not have been visible on the 1-bit scan.)
  - VL 3 *contemplati[v?]is*: broken on Princeton too (*contemplati·is*). **Unresolved; consistent.**
  - VL 38 *omn[…]a*: the note's last line on Princeton is *omn* + gap + *a.*, with a row of points above the gap.
    The points may be Floss's own lacuna dots rather than damage. **Not recovered.** The row stays as is.
- NOTAE: none. **CONFIRMED (zero).**

## PA201 (n137)

- **0202B lemma _secures_ (unfiled crux): Princeton prints _secure_ followed by a faint broken mark**, exactly
  as the archive does (*qui secure· habebant*). This is now two independent copies showing the same thing. That
  points to a weak or damaged sort in the setting itself, not to copy damage, but it is a single letter. **Crux
  stands; no patch. The English follows the twin (E11).** Only the crux wording changes (edit below).
- **VL 1–41:** all present and matching at word level.
  - **VL 31 (archive-clipped siglum):** Princeton shows a capital with a vertical stem and serifs plus a raised
    star at the line end, then *marg. adscr. transducens ipsum*. That shape rules out *C*, which was the
    archive's worry, and is consistent with **B\***. It is letter-level, so this is an optional edit.
  - **VL 34 (archive-clipped):** Princeton prints **_B cherubin primo._**. The word is complete and the note
    ends with a full point; nothing further is printed. **The TSV text is already right.** Only the clip flag
    changes.
  - VL 6 *un[i?]tiva*: soft on Princeton too. Consistent.
- NOTAE: none. **CONFIRMED (zero).**

## PA203 (n138)

- **[var:] 0204B Phil 2:7–8:** Princeton prints *formam servi accipiens in similitudinem ³¹ hominum factus,
  obediens Patri usque ad mortem*. **CONFIRMED.**
- **0203A crux _dare regnum_:** Princeton prints *dare regnum in frontes innoxiorum virorum*, with a six-letter
  *regnum* and the *g* clear. **CONFIRMED in both copies.** It is not a damaged *signum*. The crux stands as
  written ("needs a human": Floss's, his MS's or Eriugena's).
- 0204B *Obnoxii erant, sed signorum noxii sunt facti* is the same on Princeton.
- **VL 1–40:** all present and matching. VL 25 *e[s?]sit* is unresolved on Princeton (*c/e·sit*). Consistent.
- NOTAE: none. **CONFIRMED (zero).**

## PA205 (n139)

- **0206B crux _deformi ornatu_:** Princeton prints **_ierarchiarum ¹⁴ de-|formi ornatu_**: *deformi*,
  hyphenated across a line end, with no *i* after *de*. **Same word as the archive.**
  - ⚑ New observation for the crux: the word breaks **exactly at the line end, at the point where *dei-* would
    have its *i***. Compare the gloss's *deiformi* at 0208A. A compositor's loss at a break is a plausible origin.
    This is a hypothesis about Migne's setting, not a reading; nothing can be fired on it. **Crux stands.**
    Wording edit below.
- **VL 1–18:** all present and matching (incl. 9 and 14 vl-prose, 12 *Ex vers. et text. graec. AB
  dignissimum*). **CONFIRMED.**
- **NOTA (a)** at *punietur (a)*: present, with the text matching (Prudentius quotations and ellipses).
  **CONFIRMED.**

## PA207 (n140)

- **[var:] 0207A–B Ez 10:1–2:** Princeton prints *quasi species similitudinis, soli apparuit super ea. Et dixit
  ad virum, qui indutus erat lineis, et ait: Ingredere in medio rotarum, quae sunt inter Cherubim, et effunde
  super civitatem*. **CONFIRMED**, including the comma before *soli*.
- 0207A ἐζῆλθεν ὁ λόγος with key ¹ after the comma, as recorded.
- **VL 1–19:** all present and matching at word level.
  - VL 1, AB's Greek: on Princeton it is two Greek words, read roughly ξ·λθεν γοσε/γοσι, with *(sic!)*.
    Letter-level, not resolvable. Consistent with the TSV's `ξ[…]λθεν[…]γοσι`.
  - VL 16 *qui[?]*: soft on Princeton too.
- **NOTA (a)** in the chapter IX title: present, with the text matching. **CONFIRMED.**

## PA209 (n141)

- **TEI patch 0209A _possible_ → _possibile_:** Princeton prints *quantum possibile, ² reformari*. **CONFIRMED.**
- **VL 1–28:** all present and matching at word level.
- **The three archive-clipped notes (4, 8, 18).** On Princeton too these line-ends are faintly printed, with
  white margin beyond them. **Each note ends where the faint word ends; nothing was lost after it.** The faint
  letters themselves:
  - **VL 4:** *B suas ips·s* reads as a five-letter word, so **_suas ipsas_** (the transposition the note
    describes). The fourth letter is soft. Consistent with the TSV `ips[as?]`, and the bracket can narrow (edit).
  - **VL 8:** *B per propri·s* is one word of *propri* + one soft letter + *s*, so **_proprias_** by the text's
    word. The archive's `[…]` overstated the loss: only one letter is unsure (edit).
  - **VL 18:** AB's word is faint. By form it reads *colli?e* / *colligae* rather than *colleg-*; compare n142 VL 7
    *AB colligae*. Letter-level, and the two copies point different ways. **Not settled.** Only the flag changes
    to say the note ends with this word.
- NOTAE: none. **CONFIRMED (zero).**

## PA211 (n142)

- **VL 1–27:** all present and matching.
  - **VL 27** (flagged clipped): Princeton prints **_C appellantur._**, complete with a full point. The TSV text
    is already right; only the flag changes.
  - VL 10, line-initial siglum `[B*?]`: broken on Princeton too. Unresolved.
- NOTAE: none. **CONFIRMED (zero).**

## PA213 (n143)

- **TEI patch 0213C _santificatur_ → _sanctificatur_:** Princeton prints *et ordinatur et sanctificatur vel
  sacrificatur*, with the *c* present. **CONFIRMED.**
- **VL 1–20:** all present and matching. VL 12 *perc[ip?]ere* is broken on Princeton too (*perc… cre*).
  Unresolved. VL 17 *praeceptum* is clear.
- NOTAE: none. **CONFIRMED (zero).**

## PA215 (n144)

- **TEI patch 0215C _illum nationes_ → _illuminationes_:** Princeton prints *solus in divinas illuminationes*
  as one word. The *i* after *illum* is faint (a visible gap with its dot), which is surely how the digitization
  split it. Floss VL 13 is *Solus in divinas illuminationes*. **CONFIRMED.**
- **0215A crux _in ?um omnia convertuntur_:** Princeton shows **the same broken first letter**: a stroke with a
  low hook, and no visible bowl or bar. Two copies agree, which again points to a damaged sort, but the letter
  cannot be decided between *eum* and *cum*. **Crux stands (E12 sense, no marker, no patch).**
- **[var:] 0215B Dt 32:8:** Princeton prints *Statuit enim excelsus terminos gentium secundum numerum
  Angelorum Dei*. **CONFIRMED.**
- **[var:] 0216B Os 4:6:** Princeton prints *Cognitionem enim Dei, ait, ²⁴ repulisti, et post cor tuum
  existi*. **CONFIRMED.**
- **VL 1–27:** all present and matching. VL 25 *bonitate paterna* has no siglum on Princeton either.
  Consistent.
- NOTAE: none. **CONFIRMED (zero).**

## PA217 (n145)

- **TEI patch 0218A _altenigenae_ → _alienigenae_:** Princeton prints *pelagus, non alienigenae quidam
  imperabant dii*. **CONFIRMED.**
- **0218C crux _ad veram/verum_:** Princeton **also reads _ad verum et solam divinitatem_**. The fourth letter
  has an open top and two strokes like a *u*, unlike the closed bowl of the *a* in *ad* beside it. **Two
  independent copies now agree on *verum*.** It is still a single letter, outside Google's licence, so no
  patch and no `[sic:]`. The English follows the twin (E11), and the gloss at 0218D prints *ad veram et solam
  Divinitatem*. The crux wording must stop saying "one letter on one copy" (edit below).
- **VL 1–31:** all present and matching at word level (incl. 13 vl-prose *diffunditur om., addidi ex conj.*).
  - ⚑ **VL 26: Princeton prints a superscript _s_ above the final _m_ of A's _intelligendum_** (an
    *intelligendus* correction). The TSV row `Sic BC, A *intelligendum*.` lacks it. It is one letter, so this is
    an optional edit, and archive n145 should be checked at the spot.
- NOTAE: none. **CONFIRMED (zero).**

## PA219 (n146; 219A–B only, keys 1–14; 15–41 are stint F's)

- **TEI patch 0219A _contemplation_ → _contemplatione_:** Princeton prints *et ¹ contemplatione. Pulchre*.
  **CONFIRMED.**
- **VL 1–14:** all present. **Every archive-clipped line-end is printed whole on Princeton**, so all four are
  recovered at word level, and a fifth clip E did not flag turns up:
  - **VL 4:** *⁴ B\* supra adscr. quod beatus. C Prius primus quidem quod beatus.* The `[s...]` is **supra**.
  - **VL 6:** *⁶ Si? C. Pro vetus A et eius, B ut eius. Voci ut B\* punct. subj., et ad marg. adscr. quod.* The
    `[...]` is **Pro**. The first word looks like *Sit* (the formula *Sic* with a broken *c*). That is
    letter-level, so the bracket in `Si[c]` may stay or go.
  - **VL 8:** *⁸ Sic C, ab om. AB, supra adscr. B\*.* The `[...]` is **C, _ab_**.
  - **VL 11:** *¹¹ Sic ABC, B\* corr. princeps.* The `[...]` is **Sic**.
  - ⚑ **VL 13 (not flagged by E, and a word lost): Princeton prints _Conj., pro secundum haec, A sed haec. B sed
    haec (punct. adj. B\*)._** The TSV has `A *sed* B *sed haec*`. The A reading ends at the right margin of its
    line, so the archive almost certainly clipped *haec.* there. This is a word, within licence. **Edit below.**
  - All other keys and readings (1, 2, 3, 5, 7, 9, 10, 12, 14) match.
- NOTAE: none. **CONFIRMED (zero).**

---

## Summary

- **TEI patches (5):** 0209A, 0213C, 0215C, 0218A, 0219A. **All 5 CONFIRMED on Princeton.**
- **[var:] (4):** 0204B, 0207A–B, 0215B, 0216B. **All 4 CONFIRMED** (the page reading is identical).
- **Clipped Floss notes (9 flagged).**
  - Recovered in full: n146 ⁴, ⁶, ⁸, ¹¹.
  - Shown complete as already transcribed: n137 ³⁴, and also n142 ²⁷.
  - Siglum narrowed (consistent with B\*, not C): n137 ³¹.
  - Faint on both copies, shown to end where they end, with the letters partly read: n141 ⁴, ⁸, ¹⁸.
- **Unflagged findings.**
  - n146 VL 13: a word was lost (*A sed haec.*).
  - n136 VL 9: the superscript *sus* is missing from the TSV.
  - n145 VL 26: the superscript *s* is missing from the TSV (letter-level).
- **All other Floss VL/NOTA rows:** keys present, readings matching at word level.
- **Unfiled single-letter sites.** All three show on Princeton exactly what E saw on the archive:
  - 0202B: *secure·*;
  - 0215A: the broken *?um*;
  - 0218C: *verum*.

  Two copies agreeing means the defect is in the setting, but each is one letter, so **all three stay cruces**,
  with no patch and no `[sic:]`.
- **Cruces.**
  - 0203A: *regnum* is CONFIRMED in both copies.
  - 0206B: *deformi* is CONFIRMED in both copies, printed *de-|formi* across a line end (new observation).
- **No press variant** anywhere in 198B–219B.

## Required edits (Princeton changes or completes a recorded reading)

All are in `data/briefs/9180-PLATE-NOTES-0019.tsv`. The `anchor_words` column is untouched in every case, so
injection is unaffected. In the `anchor_in_our_latin` column, each "clipped" clause becomes
`… read on Google Princeton YkVOAAAAYAAJ PA<n> (2026-12-08)`, and the leading
`yes — key read at the plate (archive nNNN); ` stays.

1. **n146 0219B 13**
   - note_text `Conj., pro *secundum haec*, A *sed* B *sed haec* (punct. adj. B*).`
     → `Conj., pro *secundum haec*, A *sed haec*. B *sed haec* (punct. adj. B*).`
   - Flag: `A's reading clipped at the archive's right margin; read on Google Princeton … PA219`.
2. **n146 0219A 4**
   - note_text `B* [s...] adscr. *quod beatus*. …` → `B* supra adscr. *quod beatus*. C *Prius primus quidem quod beatus*.`
3. **n146 0219A 6**
   - note_text `Si[c] C [...] *vetus* A …` → `Si[c] C. Pro *vetus* A *et eius*, B *ut eius*. Voci *ut* B* punct. subj., et ad marg. adscr. *quod*.`
   - `Si[c]` → `Sic` is optional, since it is letter-level.
4. **n146 0219B 8**
   - note_text `Sic [...] om. AB, supra adscr. B*.` → `Sic C, *ab* om. AB, supra adscr. B*.`
5. **n146 0219B 11**
   - note_text `[...] ABC, B* corr. *princeps*.` → `Sic ABC, B* corr. *princeps*.`
6. **n136 0199B 9**
   - note_text `B *concipiunt*.` → `B *concipiunt* (*sus* supra scr., punct. subj.).`
   - Alternatively, render it in the "(dots set beneath)" style of n136 ⁵: `B *concipiunt* (*sus* set above, dots beneath).`
   - ⚑ Before editing, check archive n136 at VL 9: this is printed matter that E's row does not record.
7. **n141 0209C 8**
   - note_text `B *per propri[…]*.` → `B *per propri[a?]s*.`
   - Flag: the note is complete, with one soft letter; faint at the line end on both copies.
8. **Flag-only updates (note_text unchanged):**
   - n137 ³⁴: complete, *primo.*;
   - n142 ²⁷: complete;
   - n141 ⁴ and ¹⁸: the note ends there, faint on both copies, letters not settled.

Status lines that now misstate the witness: each still says "second witness REFUSED", and each should point at
this brief instead.
- `data/briefs/9180-PLATE-READS-0019.json`:
  - the `second_witness` field;
  - each read's `source` text.
- `data/briefs/9180-PENDING-TEI-PATCHES-0019.md`:
  - line 13;
  - "Considered and NOT proposed": 0202B, 0215A and 0218C should say Princeton shows the same form.
- `src/english/9180/cruces-0019.md` (crux notes only, not the translation):
  - line 24 and the clipped list at lines 26–29;
  - 0202B: "A human with the Princeton copy could close it" → Princeton shows the same *secure·*, not closed;
  - 0203A: *regnum* confirmed on Princeton;
  - 0206B: add *de-|formi* at a line end on both copies;
  - 0215A: same broken sort on Princeton;
  - 0218C: "one letter on one copy" → "both copies appear to print *verum*; still one letter, so no patch (E11)".

**No TEI patch, `[var:]`, or English translation text changes.**

## Optional edits (letter-level; Google is not licensed on its own; coordinator's call)

- n137 0202B 31: `[B?]* marg. adscr.` → `B* marg. adscr.` (Princeton's capital has a stem, so it is not C).
- n141 0209B 4: `B *suas ips[as?]*.` → `B *suas ips[a?]s*.` (five letters; only the fourth is soft).
- n145 0218C 26: `Sic BC, A *intelligendum*.` → `Sic BC, A *intelligendum* (*s* supra scr.).` Check archive n145 first.
