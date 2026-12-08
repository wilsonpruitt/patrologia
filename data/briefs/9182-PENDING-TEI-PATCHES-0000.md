# 9182 Eriugena, *Homilia in prologum S. Evangelii secundum Joannem* (*Vox spiritualis aquilae*): pending TEI patches (stint E5, cols 0283B–0296D)

These are sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.
Do not edit `sources/pl/tei/9182.xml` or `data/tei-patches/9182.json` from here; the orchestrator merges.
Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9182.xml`. In the find strings,
`\n` stands for a newline in the file.

**Working plate:** archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n178–n184. The corners were
checked on each leaf (283/284 … 295/296), and the map `leaf = (odd column + 73)/2` holds. The right-hand corners of
n180 and n182 are clipped; the left corners (287, 291) fix those leaves.

⚠ **ONE WITNESS ONLY.** The Google Books Princeton fetch (`YkVOAAAAYAAJ`) was refused by the session's
permission classifier, so the stint stopped fetching, as the brief directs. `q2mQHvy4_usC` is the same physical
copy as the archive scan, so it is not a second witness. Accordingly:

- **Word-level sites** (word division, punctuation, the banner) are licensed on one copy and marked PROPOSED.
- **Letter-level sites** are marked **PROPOSED, CONFIRM ON PRINCETON BEFORE MERGE**: the rule is that a letter is
  never settled on one bitonal copy.
- At every letter-level site, the plate's reading is also the one that construes and the twin's does not. So the
  English follows the construing reading under E11 whichever way the confirmation goes. Each site gives the reason.

---

## 0283B: the book-title banner is MISSING from our twin: PROPOSED

- **The plate prints** (n178, above the head, below the close of 21405 at 283A):

      JOANNIS SCOTI
      HOMILIA
      IN PROLOGUM S. EVANGELII SECUNDUM JOANNEM.
      (CAP. I, 1—14.)
      Ex cod. ms. bibliothecae Alenconiensis primus edidit M. Felix Ravaisson, Rapports sur les
      bibliothèques des départements de l'Ouest. Paris, 1841, pag. 351 sq.; denuo excudit M. Saint-René
      Taillandier, Scot Erigène et la philosophie scholastique, Strasb., 1843, pag. 299 sqq.

  (The two titles are in italic.)
- **Find:** `<div1>\n        <head>\n<pb n="0283B"/>`
- **Replace:** `<div1>\n<pb n="0283B"/>\n<head type="book-title">JOANNIS SCOTI HOMILIA IN PROLOGUM S. EVANGELII SECUNDUM JOANNEM. (CAP. I, 1—14.)</head>\n<head type="book-title">Ex cod. ms. bibliothecae Alenconiensis primus edidit M. Felix Ravaisson, <hi>Rapports sur les bibliothèques des départements de l'Ouest</hi>. Paris, 1841, pag. 351 sq.; denuo excudit M. Saint-René Taillandier, <hi>Scot Erigène et la philosophie scholastique</hi>, Strasb., 1843, pag. 299 sqq.</head>\n        <head>`
- **Why:** this is head matter lost from the digitization. It follows the 21405 / 9181 precedent (the FRONT MATTER
  TO HEADS ruling, E13).
  - ⚑ The page number **351** is not settled at the digit level (351 or 331) on the one copy.
  - There are **no sigla**, **no Floss preface** and **no MONITUM** for this work. The banner is its whole front
    matter, and it is the attribution evidence: Floss reprints it from Ravaisson's Alençon codex, under
    *Joannis Scoti*.
  - ⚑ After the merge and a re-chunk, the English 0000 needs the two banner paragraphs added. The pattern is
    21405 0000: the title translated, and the *Ex cod.* line carried untranslated. They are not in the English
    now, because the Latin chunk does not have them and the paragraphs must align.
  - The `<pb>` moves above the banner, so the column anchor still opens the work.

## 0283B *lerarchiae* → *Ierarchiae*: PROPOSED, CONFIRM ON PRINCETON BEFORE MERGE

- **Find:** `translatoris lerarchiae`
- **Replace:** `translatoris Ierarchiae`
- **Why:** plate n178 sets an italic capital **I**. The twin's *l* is the classic I/l OCR confusion. It is a letter
  on one copy, but the twin's form is not a word. The English ("Hierarchy") is unaffected.

## 0285D *qua* → *quae*: PROPOSED, CONFIRM ON PRINCETON BEFORE MERGE

- **Find:** `in ea, qua super omnia`
- **Replace:** `in ea, quae super omnia`
- **Why:**
  - Plate n179 (left column, band D) prints *quae*.
  - *ingressus est in ea, quae super omnia sunt, secreta videlicet …* construes. With *qua* the relative has no
    antecedent it can agree with.
  - The English renders "into those things which are above all things".

## 0286A *Animadvertere* → *Animadverte*: PROPOSED, CONFIRM ON PRINCETON BEFORE MERGE

- **Find:** `mundo mysterium. Animadvertere angelum`
- **Replace:** `mundo mysterium. Animadverte angelum`
- **Why:**
  - Plate n179 prints the imperative *Animadverte*, parallel to *Intuere caelum apertum* in the line before.
  - The twin's infinitive has no governing verb. (The second *Animadvertere debemus* at 0293D is correct and is
    not touched; this find matches only the first.)
  - The English renders "Mark the divine angel".

## 0287B *dicentem;* → *dicentem :*: PROPOSED

- **Find:** `Audi ipsum Filium dicentem;`
- **Replace:** `Audi ipsum Filium dicentem :`
- **Why:**
  - Plate n180 sets a colon before the quotation, as at every other *dicentem / ait* in the work.
  - This is punctuation, so it is word-level and licensed on one copy.
  - The English already has the colon.

## 0287C *pro creatum* / *con creatum* → one word each: PROPOSED

- **Find:** `autem <hi>pro</hi> creatum, sed <hi>con</hi> creatum.`
- **Replace:** `autem <hi>pro</hi>creatum, sed <hi>con</hi>creatum.`
- **Why:**
  - Plate n180 sets each as ONE word, *procreatum* and *concreatum*, with only the prefix in italic. The point
    is the prefix contrast within a single verb.
  - The twin's spaces are a digitization artifact of the italic change. This is word division, so it is
    licensed on one copy.
  - The English renders "not *fore*-created, but *co*-created".

## 0289D *cognitionibus* → *cognitionis*: PROPOSED, CONFIRM ON PRINCETON BEFORE MERGE

- **Find:** `divinae cognitionibus\nparticeps`
- **Replace:** `divinae cognitionis\nparticeps`
- **Why:**
  - Plate n181 prints *cognitionis*.
  - *particeps* governs a genitive, so *divinae cognitionis particeps* construes and *divinae cognitionibus*
    does not.
  - The English renders "a partaker of divine knowledge".

## 0290A *suae que* → *suaeque*: PROPOSED

- **Find:** `manifestavit, suae que divinitatis`
- **Replace:** `manifestavit, suaeque divinitatis`
- **Why:**
  - Plate n181 sets the enclitic joined.
  - This is word division, so it is licensed on one copy.

## 0291C *ethereus* → *aethereus*: PROPOSED, CONFIRM ON PRINCETON BEFORE MERGE

- **Find:** `et ultra ethereus\nille`
- **Replace:** `et ultra aethereus\nille`
- **Why:**
  - Plate n182 sets *ae-|thereus* across a line break.
  - This is spelling only, and both forms are words, so the merge is optional. It is filed because the twin
    otherwise prints *aethera* (0283B) as the plate does.
  - The English ("ethereal") is unaffected.

---

## Checked and NOT filed

- **0287B *Cor patris*** (plate, lower-case *p*) vs twin *Cor Patris*: case only. Not filed.
- **0288A ἄνεν**: the plate and the twin both print it, for ἄνευ. This is Migne's/Floss's type or a Greek-font sort, not ours,
  and it is on one plate. Crux only. The English carries the Greek as printed.
- **0288C *aliter in ipso sunt ea, quam ipse est***: printed so (left column; the twin agrees). It does not
  construe smoothly, but there is no divergence. Crux only.
- **0290C *porticipatione*** (plate, one letter) vs twin *participatione*: the twin's is the word. Under E11/E12
  it is a crux only, with no patch and no `[sic:]` on one copy. The English has "participation".
- **0290D *nos vos estis*** (plate, in *sonare: non vos estis, qui lucetis*) vs twin *non*: one letter. The twin
  construes and carries the negation (Pattern 7a). Under E11 it is a crux only, with no patch. The English keeps
  "it is not you who shine".
- **0292B *Regi regum*** (plate, capital) vs twin *regi regum*: case only. Not filed. The English has "the King of
  kings".
- **0295D *tranformationis***: the plate and the twin agree. Crux only. The English has "transformation".
- **0296B *accipimus*** (plate) vs twin *accepimus*: both construe. It is one letter on one copy, so the twin is
  kept. Crux; needs Princeton PA295.
- **0296C *incarnati Verbi et Novo Testamento*** (plate) vs twin *de Novo Testamento*: word-level. The twin's
  *de* gives the construction *intelligere de* used throughout the homily (*de Christo … accipere*, *de Spiritu
  sancto intelligi*). Under E11 the English follows the twin ("of the New Testament"). Crux, no patch.
- **Cols 0288 and 0292, line-ends**: the archive photograph clips the right edge of the right column on n180 and
  n182, losing the last 1–8 letters of every line. The visible text agrees with the twin throughout. The
  line-ends are **unread**, not checked zero.
