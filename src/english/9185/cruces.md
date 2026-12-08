# Cruces — 9185, chunks 0000–0004 (cols 1221C–1240C, the whole work)

*Versus* of John Scottus (work 4161), Eriugena queue E4, stint 2026-12-08. Governed by `translation-style.md`:
Pattern 7, E1–E13 and the Latin-verse rules LV1–LV11. 9185 is listed in `data/pl-verse.json` (added by this
stint before chunking, per LV11), so every printed line is one line of the chunk. The English has the same lines
in the same order: 164 / 186 / 159 / 224 / 176 file lines per chunk, with heads, blank lines and column anchors
at the same rows. This was checked mechanically. The English is unstamped; the merge runs `mark-sentences`.

**Every column of the range was read at the plate.** Archive `patrologiaecurs113unkngoog` leaves n649–n658,
with the corners checked on each (1221/1222 … 1239/1240). ⚑ The leaf map here is `leaf = (odd column + 77)/2`,
not (col+73)/2. The second witness was Princeton `YkVOAAAAYAAJ` PA1221–PA1239; Google did not refuse.
- Reads: `data/briefs/9185-PLATE-READS-0000.json`.
- Floss rows: `data/briefs/9185-PLATE-NOTES-0000.tsv`.
- TEI divergences: `data/briefs/9185-PENDING-TEI-PATCHES-0000.md` (apply them BEFORE injecting; see its head).

**Markers fired.** There are **22 `[nt:]`**, 0000: 6 · 0001: 3 · 0002: 5 · 0003: 0 · 0004: 8. Of these, 10 are
Floss NOTAE (`fn`) and 12 are Floss sentence-notes (`vl-prose`). Their Latin `[fn:]`/`[vl: N+]` lands at merge.
There is no `[var:]` (see Scripture below), and no `[sic:]` (E12), `[d:]`, `[ed:]` or `[gr:]`. **Two `[cj:]`** were
added by the blind-read fixes (2026-12-08, `translate/eriugena-e4-versus/BLIND-FIXES.md`): 1222D *fui* and 1227C *Cui*.

---

## PROPOSED RULING (Greek in the verse)

John's Greek is his text, not a quotation he glosses (cf. E14–E28: it is not his Latin *version* of a Greek
source either). It is kept, as printed, in Greek type in the Latin column, which faces the English row for row.
The English translates it **as English words of the line**, under the same rules as his Latin. In detail:

1. **A Greek word or phrase inside a Latin line** is translated in place, in plain English order like any
   other word of that line. The Greek is not repeated in the English, and it takes no italics, no brackets and
   no marker.
   - 0000, 1221C: *Trojorumque μάχας dicere ludus erat.* → "And the battles of the Trojans, were a game to tell."
   - 0000, 1224A: *Te πνὺξ nostra dehinc justo modulamine laudat,* → "Thee our assembly praises henceforth with just measure,"
   - 0003, 1236B: *Gnostica dum scandit βήματα mentis iter.* → "While the mind's journey climbs the gnostic steps."
2. **A whole Greek line** (the coda of I and V, and in VIII the planetary and Christological lines) is its
   own English row, translated plainly under LV1–LV5.
   - 0000, 1225B: *Σώφρων χριστοφόρος κύριος ὁ Κάρολος .* → "Temperate, Christ-bearing, the lord Charles."
   - 0002, 1231A: *Φοίβη, καὶ Στίλβων, καὶ Φῶς, καὶ Ἥλιος, Ἄρης,* → "Phoebe, and Stilbon, and Phos, and Helios, Ares,"
3. **Section V's pairs.** Here the plate prints each Greek line under the codex's interlinear Latin gloss line,
   and both are `<l>`. The **gloss row is a word-for-word crib** and is rendered as a crib: word for word, in
   the gloss's order and case (lower case where the plate has it), never smoothed. This follows LV8 (do not make
   it clearer than its Latin) and E9 (Floss prints the codex's gloss; it is a witness, not the poem). The
   **Greek row is rendered as sense**. Floss's raised keys go on the Greek row, where he set them.
   - 0004, 1237B: *ut possidere choros possit caelestes* / *Ὡς κληροῦσθαι χοροὺς δυνατὸς οὐρανίους.* →
     "that to possess choirs he may be able heavenly" / "That he may be able to inherit the heavenly choirs."
   - 0004, 1239B: *tria genera musicae artis confinis conclusio* / *Κρούσματα non noscens nec συμπέρασμα requirens.*
     → "three kinds of the musical art bordering conclusion" / "Not knowing the musical strokes, nor seeking a
     conclusion."
   - The gloss's *arti* (1240C, twice) is its mark for the Greek article, not a word. It is carried in
     italics, as *arti*.
4. **Names in Greek take their English (or Latin) name form, never a translation:** Phoebe, Stilbon, Phos,
   Helios, Ares, Phaethon, Phaenon (the seven planets, 1231A and 1237C–1238B), Thetis, Arachne (1227B
   ἀράχνη: the weaver of the myth, set against Pallas in the next line), Hincmar (Ἵγκμαρος), Liuddo
   (Λιύδδο), Ermentrude (Ἱρμινδροὺδ, as for *Yrmindrudis*). Common nouns are translated: ἄναξ and
   βασιλεύς are both "king" (the codex glosses both *rex*), κύριος is "lord", σεβαστός is "august one"
   (gloss *Caesar*), πνὺξ is "assembly" (1224A, 1239B), ἀλάλαγμα is "shout of victory".
5. **Wordplay that lives in the Greek is kept as wordplay, not resolved.** 1236C *Hic θεῷ fert palmam cunctis
   perpulchra logya* splits θεο-λογία across the line (tmesis). It is rendered "Here Theo- carries the palm
   before all, most beautiful -logy". The alternative, "theology" closed up, removes what the line does.
6. **In a translated note (`[nt:]`)**, the codex's Greek and Labbe's L-forms are readings: they are carried
   verbatim, unaccented as Floss prints them, and are never translated. Floss's own words are translated.

**Rejected alternatives.**
- (a) Keeping the Greek in Greek type in the English row with a gloss beside it. That is the E3 commentary
  practice, where he *quotes* Greek and glosses it. In the verse it doubles every row the facing column
  already shows, breaks LV2 (padding), and pushes Section V past the word-ratio ceiling (about 2× before
  the notes).
- (b) The `[gr:]` marker (E19). It belongs to his Latin versions, where the Greek is the source behind his
  Latin. Here the Greek is the text itself.
- (c) Italicising the words that were Greek. There is no warrant on the plate (Greek is set in Greek type, not
  italic), and our italics already mean "italic on the page".

⚑ **For the coordinator to rule; applied consistently across all five chunks as written.**

---

## Standing decisions

- **Heads (E13 precedent):** Floss's titles are translated, and the bibliographic citations are carried
  verbatim. Examples of verbatim citations: *E cod. pervetusto Vatic. Sec. X vel XI ed. Angelo Mai. Classic.
  Auct. Tom. V, p. 426 sqq.*; Ravaisson's *Rapports au ministre…*; Cousin's *Fragments philosophiques*;
  *Cod. Cantabr. Collegii Corporis Christi nº 223, sec. IX.*; the Brussels shelfmark. Floss's own sentences in
  the heads are translated: *Jam prodeunt … recogniti* (Sections I and II), and *Textum corruptissimum
  saepissime sanavi. Labbei lectio litera L insignita est.* (Section V). The lumped TEI heads are kept as one
  English head each.
- **The banner** *JOANNIS SCOTI / VERSUS.* is missing from the twin (patch filed). When the Latin gets it,
  its English is **VERSES OF JOHN SCOTTUS.** In the Section II head, ΣΚΟΘΘΙ (the name in Greek letters) is
  "SCOTTUS", by ruling 4.
- **Names:** *Ludouuici / Hluduuuice* → Louis; *Yrmindrudis* → Ermentrude; *Caiphas* → Caiphas (Douay
  form); *Maro*, *Tullia castra* "Tully's camp", *Ausonia*, *Nereus*, *Cypris*, *Erebus*, *Styx*, *Tartarean*
  and *Pyriphlegethon* stay names; *Francia* stays Francia.
- **Vocabulary:** *pascha* "pasch", *transitus* "passage" (the poem's etymology turns on the pair, 1225B–C);
  *virtus* "power" of God or Christ, "virtue" of the soul and the angelic order (*Virtutes* 1224A); *sophia*
  "wisdom" (capital where the plate personifies *Sophyae*, 1238); *vates* "prophets"; *symbolum* "symbol",
  *mysticus* "mystical", *figura* "figure" (E4); *Verbum* "the Word". *Vobis* / *Vestrum* (1235B) are
  capitalised on the plate and take "You/Your" (9183 precedent).
- **Thou/you by number** (Pattern 17): Christ, Louis, Pharaoh, Magdalene, Maximus and the reader are "thou".
  *Joannes vester servulus* (1225B) is plural, "your".
- **vl-prose (E13).** A VL note gets a `[vl: N+]` and an English twin when it contains a finite verb or Floss's
  own judgment: *videtur habere*, *male corr.*, *Sic intellige*, *adest*, the gloss sentence *Eritryum mare
  est rubrum mare*, *desideratur, addidi*, *add. ex conj.* (as *addidi*), *sequimur … differt*, *Forte …
  mavis corrigere*, *τε superfluum est*. Bare *Glossa X*, *Cod. X*, *Corr. Mai., cod. X*, *Sic cod.*,
  *Conj., L …* and *f. X?* stay Latin-only `[vl:]`.
- **Scripture:** **no `[var:]` fired.** The verses allude and do not cite. The allusions are *omne genu*
  (Phil 2:10, 1222D), *mulier fortis* (Prov 31:10, 1227C), *Abba Pater* (Rom 8:15, 1234B), *Verbum caro
  factum* (Jn 1:14, recast at 1232A) and the Exodus narrative (1224B, 1226A–B). No line reproduces a
  Clementine verse closely enough to collate, so nothing was fired. The Clementine was consulted for the
  wording of these allusions only.

---

## Cruces that need a human

1. **1226B *In quo collucent* (0001).** Both copies print *In que*. E11: the English follows *quo* ("In
   whom"), the only reading that construes, and no patch is filed toward the defective printing.
2. **1222D–1223A *sideris umbra fui* (0000).** The TEI and the plate both end the line *fui* ("I was"), which
   does not construe with *Eclipsis*. **Settled by the blind-read fixes (Pattern 18):** the printed word is
   rendered and the conjecture glossed beside it: "I was [cj: *fui*; read *fuit*, "was"] the shadow of a star".
3. **Single-letter non-words rendered by sense (E12):** 1225B *indiguus* → "unworthy" (*indignus*); 1233B
   *frigilem* → "frail" (*fragilem*). **1234B *mumurque* is carried literally** ("the perpetual *mumur*",
   blind-read fixes): both copies print it, but two readings are possible, Mai's evident *murmur* and the
   codex's *munus* (Floss VL 9 *Sic Mai., cod. munusque*), so E12's sense clause does not apply and Pattern 7
   carries the non-word.
4. **1225C–D *Sex numero septem spaciis modulantibus octo / Caelestis sphaerae condidit harmonia* (0001).**
   This is the music of the spheres (six tones? seven intervals, eight spheres). It is rendered line by line as
   it stands (LV8): "Six in number, with seven intervals, eight making melody, / The harmony of the heavenly
   sphere established." The object of *condidit* is not expressed.
5. **1229A *Primitias vitae quae moribunda stupet* (0002).** The antecedent of *quae* (Erebus? the light?)
   is unsettled. *quae* is nominative and the subject of *stupet*, *primitias* its object, so it is rendered
   "Which, dying, is struck dumb at the firstfruits of life" (blind-read fixes; was "At which, dying, it is
   struck dumb, the firstfruits of life"). Floss's VL 1 says *quae* is not in the codex.
6. **1229B *Quis genus humanum subdidit ipse sibi?* (0002).** *Quis* is taken as *quibus* ("With which"),
   picking up *arma sueta*. The plate's "?" is kept.
7. **1230D *vestigia ταρσῶν. ,* (0002).** The TEI prints both points. The English keeps the comma only (the
   sentence runs on). The plate point is not settled at this size.
8. **1236C *Omnia (?) quod, quod non, omnia denegat omne simul* (0003).** Floss's own "(?)" is carried. It
   is rendered as printed: "All (?) that [is], that [is] not, it denies all, all at once". The plate prints no
   *est*, so "is" is bracketed (blind-read fixes). Ravaisson's *Omne quod est, quod non, detegit omne simul* is
   in VL 3 (Latin-only).
9. **1236D *conterno normate* and *Obliquas tyrridas caleni luminis haustus* (0003).** Floss's conjectures
   (VL 7, 8; cod. *contero*, *tyridos*). *conterno* is rendered "threefold", which is uncertain. *tyrridas* and
   *caleni* yield no secure sense (turrets? windows? *καλὸν*?) and are carried in italics (LV8).
10. **1240C *μεγαλύνοι* (0004).** The plate is smeared on both copies (*μεγαλύνει*?). It is not settled at
    letter level and not filed. The English "magnified" follows the gloss *magnificavit*.
11. **Greek accents:** 1231B *Ὤν / ὤν* and *εἰσὶν*, *μωρφῶν* (*μορφῶν*?); 1232A *Σαρκικἀ* (plate
    *Σαρκικὰ*); Section V *Χριστὁς*, *Καρὸλῳ*, *ᾖ* (plate *ἦ*), *στιλβων*, *ἀφειλετο*. These are letter-level,
    affect no sense, and are not filed.
12. **1226A *Bis quina plaga percutiens Isidam* (0001).** This is rendered "Striking Isis". The codex glosses
    Ισιδα as *Aegyptus* (Floss NOTA a, 1225B: "*armatus serpens Aegyptus …* / 'Οπλιστης ὀφις Ισιδα"), and
    the English keeps the name the poet chose.
13. **1223C *Hluduuuice*.** Princeton may read *Hluduuice*, but this is unsettled on 575 px. The English
    "Louis" is unaffected.
14. **Section V gloss rows are lower case where the plate has them lower case** (*temperans …*, *ut possidere
    …*), an exception to LV5's capitals. The crib is the codex's, not a verse line.
15. **Section V 18. and 19. (1240A) are prose set to the measure.** They are Greek prayers without a gloss,
    wrapping mid-phrase. The TEI makes each printed line an `<l>`, and the English keeps the same three-line
    breaks, lower case at the turns, so that the rows align. ⚑ If the builder should treat them as prose
    (LV6, "verse printed run-in is prose"), that is a chunker/TEI decision; the English needs no change
    beyond rejoining the rows.
16. **1238C, Section V 9., the brace.** The plate prints *Στίχοι Ἰωάννου* once, with a brace over two
    half-lines. The TEI repeats it on the second line. The English follows the TEI rows.
17. **Floss NOTA c on 1231/1232 (*Ita in codice, non σκότου.*) is UNPLACED.** Its key is not visible in the
    Section II title (ΣΚΟΘΘΙ) on either copy. Following the brief, the key is not inferred. The row was left
    OUT of the injected TSV (merge ruling), and **no English `[nt:]` was written for it**. Text of the note for the
    cruces page: *Ita in codice, non σκότου.* ("So in the codex, not σκότου"), Floss, leaf n654 / cols 1231-1232.
    Also: the 1229A *δυνατὼς* and *Βοήθει* readings of the plate were NOT patched into the TEI (archive-only reads).
18. **TEI band labels.** Section II's first lines carry 1231C/1232C a second time. On the plate they stand
    at the foot of both columns, below the SECTIO II title. Section starts carry bare `[1231]`, `[1235]` and
    `[1237]` anchors. All are carried verbatim and in place, as TEI structure. ⚑ For the builder: the column
    anchors do not run in order across the 0002/0003 seam. 0002 ends at `[1232C]`, and 0003 opens with
    `[1231C]` then `[1232C]` again.

19. **Blind-read fixes, 2026-12-08** (`translate/eriugena-e4-versus/BLIND-FIXES.md`). Crux lines for the
    changes and calls made there:
    - 1221C *caeligenum regis*: *caeligenum* is the genitive plural of *caeligena* (*regis* is genitive, so it
      cannot agree): "the king of the heaven-born" (was "the heaven-born king").
    - 1221D *versibus Arcadias*: *Arcadias* is accusative of *Arcadia* (the Arcadias), not *Arcadas*
      "Arcadians". The English "beguile Arcadians" renders the sense the line needs; "Arcadian verses"
      (*Arcadicis*) is the other possibility. Not emended.
    - 1224A *Te Domini rerum, Virtutes atque Potestas, / Ordo colit*: *Ordo* is the subject of singular
      *colit*, the names in apposition: "The order worships". *Princeps* (1224A) is "Prince", not
      "Principality" (*Principatus* is not printed).
    - 1224C *praefatibus*: not a regular form (*praefatis*); one reading only, rendered "aforesaid" (E12).
    - 1226C *Dum memores coena Domini revocamus*: Floss prints *coena* (ablative) against Mai's *caenam*;
      rendered "at the Lord's supper we call [them] back" (the object, *harum rerum*, understood).
    - 1227C *Cui* (*Sic cod., Mai. Qui*): the printed *Cui* continues the poem's chain of relatives to Charles
      but leaves *videt* without its subject; Mai's *Qui* construes. Pattern 18: "For whom [cj: *Cui*; read
      *Qui*, "who"], dedicating … / Sees …".
    - 1228D *Inclyte qui regum, te rex conservet*: *qui* is the second-person relative to the vocative ("Thou
      who [art] renowned among kings"), as *Qui … statuis* two lines on; *rex* is God, "the King" (capital kept
      as for a plain divine reference). The other construal, hyperbaton *qui regum … rex* "he who is king of
      kings", is possible and was considered.
    - 1229C *jam cuncta gubernat / Virtus, vita, salus*: the three nouns are the subject: "now there governs all
      things / Power, life, salvation" (was "now he governs").
    - 1231B and 1238B ὤν ὄντα τὰ εἰσίν: τὰ is relative (gloss *quae sunt quae subsistunt*): "the things that
      are, which are".
    - 1232B *Ambitur … φύσιν*: passive in form with an accusative; taken as deponent, "Goes about".
    - 1233A *Fervida vis ignis nescit … frigus?*: no particle; it continues *Num*'s expected denial. Rendered
      "Does … know no cold …?" so the negation stays on the verb and the rhetoric is not tipped (polarity
      unchanged).
    - 1235B *quae multo tempore quaerunt*: the printed ablative is "for a long time"; the English "what asks much
      time" follows Floss's own note (*Sic, pro multa tempora*).
    - 1236B *Hic θεῷ fert palmam … logya*: θεῷ as printed is a dative ("to God"); the tmesis reading of ruling 5
      stands.
    - 1238B, 1239A ζῇς: second singular (gloss *vivas*), a wish: "mayst thou live" (Pattern 17).
    - 1239C Ἰωάννης ἦ κλέος ἐστίν: ἦ "truly".
    - 1240B `[nt:]` *mavis*: singular, "thou wouldst rather" (Pattern 17).
    - 1237 `[nt:]` *Martino διδασκάλῳ*: Labbe's own Greek word, translated in place, "Martin, a teacher" (ruling
      1; ruling 6 keeps only the codex's readings and L-forms in Greek).

## LV1 moves

Every English row holds words of its own Latin line. The longest moves are each two rows or fewer, inside
the sentence:
- 1221C *Ast nobis Christum … / Sanguine perfusum psallere dulce sonat*: "to psalm" moves up a row.
- 1225C *dicitur esse / … transitus ex nihilo*: "passage" stays in row 2, and "is said … all at once" in row 1.
- 1229B *strictisque catenis / Detentus*: "Held" stays in row 2.
- 1230A–B *Agmina* is split "the ranks / Of the gods above".
- 1234D *tua λείψανα sancta / Ornantis*: "He adorns" stays in row 2.
- 1224D *Spiritus immundus nullam reperire quietem / Qua numquam potuit*: "could never find" moves up, "Any
  rest" down; row 2 keeps *sed redit unde venit*.
- 1235C–1236A *si planos carpere sensus / Possem tardiloquus*: "I could gather" moves up a row (LV2, blind-read
  fixes); row 2 keeps "Slow of speech".

No row ends up holding nothing of its own line.

## Chunks found clean

- **0002 (1229B–1232C): no TEI divergence filed.** It has only the letter-level Greek accents of crux 11 and
  the punctuation of crux 7.
- Every other chunk carries at least one filed patch:
  - 0000: *tremulantia*, the banner;
  - 0001: *legitans*, *vehat*, *δυνατὸς*, *βοήθει*;
  - 0003: *vinclisque*;
  - 0004: *Ῥήματος*, *ἄρχος*.
