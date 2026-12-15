# 10826 *Epistola G. abbatis ad A. priorem S. Victoris Massiliensis* — cruces (stint S1, chunk 0000)

Plate: PL 166 archive `patrologiaecurs11goog.pdf` p. 675 (corners 1335 / 1336, both clean) and p. 676 (corners 1337 / 1338,
clean). Read in full at 300 dpi, corners first. Single on-disk witness (Gallica `ark:/12148/bpt6k56967414` exists, not
fetched: no web for this stint). Clean, sharp copy. Running head p. 676 prints `AD A. PRIORES S. VICTORIS.` (sic, plural;
running heads are not text).

## Collation (TEI vs plate): our TEI's defects, plate clean → pending patches

- **1337A** TEI `tam coeli a vestra paternitate feriri sententia`; **plate `tam crudeli`**, unmistakable. English renders the
  plate, "so cruel a sentence". Patch filed.
- **1337B** TEI `eoram metropolitano`; **plate `coram`**. English "in the presence of". Patch filed.
- **Lacuna dots.** The plate prints compact leader dots; the TEI spaced ones, and the counts differ at four of five sites.
  Plate / TEI: 1337B `manifeste.....mihi` 5/5; 1337B `tunc... supersedeo` **3**/4; 1337C `gratia....sive` **4**/3; 1337C
  `Et ne.... a vestra` **4**/7; 1338A `corpora.... tumulari` **4**/6. The English carries the plate's count, dot for dot (E7
  practice), attached as the plate sets them. Patches filed for the four (they are what a reader of the Latin pane counts).
- **Foot note (1)**: the plate reads **`se reclusit`**; PREP's TSV and the injected `[fn: 1 | …]` read `se recluserit`. See
  NOTES.

## Collation: plate differs, TEI construes, single witness → TEI followed, no marker, no patch

- **1338B** plate `qui hactenus contemptus lacui, læsus silui` (`l` clear at 300 dpi); TEI `tacui`. One letter, one witness:
  no `[sic:]` (brief: nothing stands on one witness; Gallica could settle it). English "have kept silent" (TEI). Echoes Isa
  42:14 *Tacui ... silui ... sicut parturiens loquar*, which supports *tacui*.
- **1338A** plate `semper est paratum Verumtamen,` with **no point** before *Verumtamen*; TEI has a full stop (and the
  sentence stamp opens ⟦s20⟧ there). English keeps the sentence break; a dropped point on one copy is not settled.
- Minor: plate `Vale valeant` (no comma), TEI `Vale, valeant`; plate `Quæro igitur a te charissime frater,` without the first
  comma. English unaffected.

## Readings and renderings

- **1336C** *nec, si placet, ... non renuas*: a **double negative** in the plate and the TEI alike. Carried, both
  negatives: "nor, if it please thee, mayest thou not refuse to lend the ears ...". The sense the writer plainly wants is "do
  not refuse to lend" (*ne ... renuas* or *nec ... renuas*); the doubled negation is left to stand (Pattern 7a).
- **1336C** *Propterea quod querimoniae tuae ... respondere curavi, nec ... non renuas, sed ... justa ratio poposcit*: the
  period does not close grammatically (the *quod* clause has no main verb of its own; *sed sicut ... ita pro te et pro aliis,
  ut universaliter respondeas, justa ratio poposcit* is a fresh clause). Rendered as it stands.
- **1337A** *et post sepulturam multo sudore fabricatam*: "and that after a grave made with much sweat" (*sepultura* = the
  grave built for the body).
- **1337B** *manifeste ..... mihi canonicam auctoritatem*: the lacuna takes the verb (probably "show") with it; the English
  stops where the plate stops.
- **1337C** *spontaneae visitationis gratia .... sive laetificare*: the lacuna again swallows a verb; rendered "by way of a
  spontaneous visit.... or has wished to gladden me".
- **1338A** *Ecce quomodo amabant eum*: the plate prints the plural *amabant* where John 11:36 has *amabat*; `[var:]` fired
  (col 1338A read at the plate). The plural is arguably deliberate irony ("see how they loved him"), which is exactly why
  the received reading is shown and not substituted.
- **1338B** *jubet me venire ad se*: "bids me come to it" (*se* = the *dulcedo fraternitatis*).
- **1338C** *quod absit!*: "which God forbid!".
- **Pattern 17.** The letter moves between the prior (*tu, tibi, tua*: thou) and the community (*vos, vestra paternitas,
  volueritis*: you), sometimes inside one sentence (*vestra paternitate* in a question to *te*). The English follows the
  Latin's number every time.
- *spelunca*: "cave" (the hermit's cell at the Sainte-Baume grotto, per note (1)).
- *Biterrensis*: of Béziers. *B. Joannis festo*: "the feast of blessed John" (which John is not said). *B. Victoris festo*:
  "the feast of blessed Victor" (St Victor of Marseille, the *gloriosus martyr*).

## NOTES

- (1) key after *peccator G.*, collated on p. 675. The note spans the L and R foot. **Misread in PREP: the plate prints
  `se reclusit`, not `se recluserit`.** Not edited in the Latin (brief); the integration should correct
  `data/plate-notes/10826.tsv` and re-inject. The English translates the plate ("he shut himself up"); the English is the
  same for either form. Everything else in the note agrees with the TSV. p. 676 has no foot note; checked zero.

## VULGATE (every quotation and allusion, word by word against the Clementine)

1. **1338A Isa 1:2** *Filios enutrivi et exaltavi, ipsi autem spreverunt me?* — Vulg. *Filios enutrivi, et exaltavi: ipsi
   autem spreverunt me.* Words identical (punctuation only; plate closes with `?`, carried).
2. **1338A** *Isti labiis me honorant, cor autem eorum longe est a me.* — Vulg. Matt 15:8 *Populus hic labiis me honorat: cor
   autem eorum longe est a me* (cf. Isa 29:13 *... labiis suis glorificat me*). Divergences: *Isti* for *Populus hic*;
   *honorant* (pl.) for *honorat*. Sense unchanged; no `[var:]`.
3. **1338A John 11:36** *Ecce quomodo amabant eum.* — Vulg. *Ecce quomodo amabat eum.* Divergence *amabant*/*amabat*:
   **`[var:]` fired**.
4. **1338A** *tempus meum nondum advenit, tempus autem vestrum ... semper est paratum* — John 7:6 *Tempus meum nondum advenit:
   tempus autem vestrum semper est paratum.* Words identical, with *ad me floccipendendum, ad me vituperandum* inserted.
5. **1338B** *hactenus ... tacui, laesus silui, quandoque sicut parturiens loquar* — cf. Isa 42:14 *Tacui, semper silui,
   patiens fui: sicut parturiens loquar.* Adaptation.
6. **1338C** *ascendam ex adverso, opponens me murum pro domo Israel, et stabo in praelio in die Domini* — Ezek 13:5 *Non
   ascendistis ex adverso, neque opposuistis murum pro domo Israel, ut staretis in praelio in die Domini.* Adaptation (the
   prophet's reproach turned into the writer's vow); no `[var:]`.
7. **1338C Exod 32:26** *Si quis Domini est, jungatur mihi.* — Vulg. *Si quis est Domini, jungatur mihi.* Word order only.
8. **1335C** *recta sapere* — the Pentecost collect (*recta sapere*), not Scripture.

## Negations

Latin 22 (+ *nondum*): *non* 7 (incl. the italic argument line), *nunquam*, *nullatenus* 2, *nequirem*, *nec*, *neminem*,
*nescis*, *nulla*, *nullis*, *ne*, *nullo*, *nisi* 2, *nemine*, *nulli*. English carries every one: "not" 10 (incl. "not yet",
"Dost thou not", "could not"), "never", "in no way" ×3, "by no reasoning", "by no prayers", "by no one", "to no one",
"none", "nor", "lest", "unless" ×2. The double negative at 1336C is carried as two.

## TERMS

| Latin | English | note |
|---|---|---|
| *charissime frater* | dearest brother | |
| *tua fraternitas / dilectio / benignitas / pietas* | thy fraternity / love / kindness / kindness | singular: thou |
| *vestra paternitas / sanctitas / beatitudo / prudentia* | your paternity / holiness / beatitude / prudence | plural: you |
| *domnus Guido* | dom Guy | ⚑ *domnus* = "dom" (monastic title) |
| *D. Furnerius, D. Martene* | Dom Furnerius, Dom Martène | title block |
| *sacrista* | sacristan | |
| *cappa* | cope | |
| *capitulum* | chapter | |
| *animus* | spirit | 11535 convention |
| *mens* | mind | |
| *regularis correctio* | regular correction | |
| *suffraganei episcopi* | suffragan bishops | |
| *virga pastoralis officii* | the rod of the pastoral office | |


## Blind fix (letters), 2026-12-14 — supersedes the entries above where they conflict

Source: `data/briefs/VICA-BLIND-READ-A.md` / `-B.md`; record: `translate/victorine-a/BLIND-FIXES-LETTERS.md`.

- **1336C** *nec, si placet, … non renuas* (R-A F4) — **Migne-class decision; plate re-read 2026-12-14** (PL 166 p. 675,
  300 dpi, corners 1335/1336 first): plate = TEI, `vi, nec, si placet, verbis meis tuæ benignitatis | aures accommodare non
  renuas`, comma after *nec*, *nec* and *non* on different lines with a parenthesis and seven words between. **Not *necnon*:**
  (1) *necnon* is the connective "and also" and would consume BOTH negatives, leaving *accommodare renuas*, "and also refuse to
  lend the ears", the opposite of the request; (2) the same writer sets *necnon et* unsplit at 1338B (*necnon et sanctae matris
  nostrae*); (3) the plate's comma after *nec* is not how a split *necnon* is set. So it is a pleonastic double negative with
  one negative sense (cf. 8195 @1250B *nec … non aquiescas*; 11577 @1130B *Nec … non est homo* in this run, both `[cj:]`).
  The literal English "nor … mayest thou not refuse" reads as a cancelling double negation, i.e. as an invitation to refuse:
  Pattern 18 (negation class) → **`[cj: *non renuas*; read *renuas*, "nor … refuse"]`** added after "not refuse". Running text
  unchanged; both printed negatives still carried; the line at § Readings 1336C above is superseded on the marker only.
- **1337B** column anchor (R-A F10): English `[1337B]` moved from "those [1337B] passing by" (s8, ~25 words late) to the
  Latin's place, *cupiditatis vitio [1337B] vinctus* → "by the vice of cupidity [1337B] bound". Word order inverted
  ("bound" after its agent) so that nothing of 1337A's text falls after the anchor.
- Housekeeping (not changed): English "⟦s10⟧ I forbear. ⟦s10⟧ Moreover" — *supersedeo* sits inside Latin s9; the duplicate
  id was left to the aligner (rule: no hand-editing of ⟦s⟧), which kept it.
