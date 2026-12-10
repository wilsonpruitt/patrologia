# Cruces — 9179, stint F: chunks 0026–0030 (cols 0423B–0440A)

*De divina praedestinatione* (work 4155), Eriugena queue E7, stint F (Opus), 2026-12-09. End of Cap. XVI (§§ VI–IX),
Cap. XVII, XVIII (the Greek chapter), XIX (*De igne aeterno*), and the Epilogue, to *Explicit*. Governed by
`translation-style.md` (Patterns 6, 7/7a, 8, 14, 17; E1–E13), `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`,
`data/briefs/E7-STINT-BRIEF.md`, and GLOSSARY § R1 (binding, round 2). Brennan's translation was not consulted.
Augustine's and Gregory's quotations are rendered as Eriugena quotes them, from the printed Latin.

**Plate.** Every column of the range was read at the archive plate, leaves n248–n256 (corners read on every leaf,
on Princeton where the archive corner is smeared; `leaf = (odd column + 73)/2` held throughout), with Google Princeton
`YkVOAAAAYAAJ` PA423–PA439 as second witness on every leaf: for every clipped line end, for the black smears over the
left-column line starts on n251 and n253, and for every foot (the faded feet of n249 and n253 were read there).
Column OCR (tesseract `lat`) diffed against the twin on every leaf. Reads: `data/briefs/9179-PLATE-READS-F.json`.
Floss rows: `data/briefs/9179-PLATE-NOTES-F.tsv` (130: 80 `vl`, 4 `vl-prose`, 46 `fn`). A dry run of the injector on a
scratch copy (F rows only) placed 130/130, and `verify-english` then passed 0026–0030, note parity included. TEI
divergences: `data/briefs/9179-PENDING-TEI-PATCHES-F.md` (none filed; list of sites looked at).

**Expected verifier mismatch until the merge** ("note markers — Latin 0, English k"): **0026 k=16, 0027 k=7,
0028 k=15, 0029 k=5, 0030 k=7** (50 = 46 `fn` + 4 `vl-prose`). Ratio warnings (1.61–1.69 on 0027, 0028, 0030) come
from the long translated Prudentius notes; with markers stripped the running text is within band.

**Markers fired: two `[var:]`, no `[sic:]`, no `[cj:]`, no `[d:]`.**
- 0428C *Omnis ordo a Deo est* (Rom 13:1): `[var: Vulg. *quae autem sunt, a Deo ordinatae sunt*, …]`. Eriugena's
  argument (every order is from God, so the fire as order is good) rests on the wording.
- 0431A *destinati filii Dei in virtute* (Rom 1:4): `[var: Vulg. *qui praedestinatus est Filius Dei*, …]`. Eriugena
  says the interpreter used *praedestinatio* in all three verses; his Latin of the first has *destinati*. The divergence
  bears on his claim.
Both columns read at the plate (n250, n252), so the gate holds.

## Standing decisions for this range

- **R1 binding terms** used throughout (free choice / free will; punishment *poena*, torment *supplicium*, torture
  *tormentum / cruciare / cruciatus*; founder / Creator / creatrix; charity / dilection / love; cherish *diligere*;
  incommutable / immutable / mutable; beatitude / blessed; damn / condemn; twin / bipartite / double for *gemina /
  bipertita / dupla* in the Epilogue's anathema; *munus* boon; *ratio* reason).
- **Greek (Cap. XVIII).** Eriugena's own Greek is kept as printed, in Greek script (E3), and glossed by his Latin:
  ὁρῶ "is interpreted both I see, and I define, and I destine". *praevisio / praedefinitio / destinatio / visio /
  definitio* kept morphologically parallel (prevision / predefinition / destination / vision / definition). The plate
  lists only *praevisio, praedefinitio* as the composita; rendered as printed.
- **Pattern 17.** The prayer at 0432B–C (*ostende te … creatrix*), Ezek 33:11 (*Non vis mortem*), and the Epilogue's
  address to truth (*praedicatores tuos … te … praedestinasti, Domine*) → thou. Matt 25:41 *Ite, maledicti* → ye.
- **Pattern 8.** Questions the plate closes with a full stop keep it: 0425B Gregory *quid sibi aliud … facit.*;
  0428D; 0435B *Quis autem recte judicantium … addatur.* (0029).
- **Pattern 6.** No quotation marks supplied; guillemets only where Migne prints them.
- **Floss's brackets** *[Deus]* 0424 and *[abstinere]* (n248 VL 13) are on the plate: "[God]", "[abstain]".
  *[ignorantia]* 0430C: "[ignorance]".
- **Floss's later-hand marginalia** (n248 VL 3, 6, 7, 9: *Illa al. m. ad marg. adscr.*, *Ead. al. m.*) are `vl-prose`:
  translated `[nt:]` "That other hand has written in the margin: …", "The same other hand …".

## 0026 (cols 0423B–0426B)

- Negations: Latin 42 (with *nonnulli* → "some"), all carried. *minime meretur* → "deserves least of all to find"
  (no added *not*).
- **0423B** the text says the *seventh* psalm; Floss's NOTA b prints "Ps. VI". Rendered as printed both places. Human:
  numbering (Vulg. 6 = Heb. 7?) not ours to settle.
- **0424B** *justitia perdat* has no object (VL 10 cod. *justitiae*). Rendered as printed.
- **0425C** *Recludit* rendered "shuts up" (the sense the Job context requires; *recludo* also "open"). Human check.
- **n249 NOTA d** *de vera Relig.* c. 5[4]: the last digit faded on both copies; the English prints "chapter 5[4]".
  ⟶ **Blind fix C F16b (ruling 4):** the `[nt:]` now prints "chapter 5…" (the legible figure; "…" for the digit
  we cannot read). Our reading 4 (or 1) is recorded here only.

## 0027 (cols 0426C–0429B)

- Negations: Latin 53, English 54, mapped (*nolente* → "he himself not willing it").
- **0426C** *Cum … clamet* rendered concessive, "Though".
- **0427A *liis*** (E12): sense *his*, "these"; no marker.
- **0427B** *nec plene nolebam* "nor fully did not will" (Augustine, *Conf.* VIII): double negative kept.
- **0428D** a question closed with "." on the plate: kept.
- **n251 NOTA g** *tant[u?]m*: rendered "only", reading *tantum*.

## 0028 (cols 0429C–0432C)

- Negations: Latin 70, English 70.
- **0431B ἀγάπῃ**: the plate shows no visible iota subscript; twin has it. Not decidable at this size; Greek kept as
  the twin.
- **n252 VL** Greek transcribed exactly; three letters uncertain: VL 4 εναγαπ[ι?], VL 5 προσ[δ?]ησιν, VL 8
  ενχειρι[δ?]ον. VL 5* prints "Conc." (not "Conj.") on both copies.
- **0432C** *si moreretur … non pateretur poenas*: rendered "since, if it died, it would not suffer punishments".

## 0029 (cols 0433A–0435D)

- Negations: Latin 48, English 47: two *nisi* rendered "other than" (−2), *excepto* "except" (+1). All carried.
  *nullo impetu … transituros* kept as "by no onrush … to pass beyond them" (not "not … any").
- **0433A *deferit*** (plate = twin): sense *deserit*, "forsakes" (E12, no marker).
- **0434A *nequicquam*** "nothing worth, that is, nothing": Eriugena's etymology of *nequitia*; untranslatable pun,
  noted here only. ⟶ **Blind fix C F8 (E3, etymologies keep their form):** "hence *nequitia* [wickedness] was named,
  because it strives to be *nequicquam* [nothing worth], that is, nothing", as *Parcae* / *lucus* at 0415C.
- **n253 NOTA b** (*August. in Enchirid. c. 10[9?]*): the inventory had only NOTA a on this leaf; b is the faded second
  item of the NOTAE line, read on Princeton. Last digit 9 or 0; English "chapter 10[9 or 0]". ⟶ **Blind fix C F16c
  (ruling 4):** the `[nt:]` now prints "chapter 10…"; "9 or 0" is recorded here only. Human: n252 NOTA d cites
  the same pair of phrases as c. 110.
- **n253 VL 9** *Sic cod., missis*: no siglum visible after *cod.,*; a lost "M" at the faded line end cannot be ruled out.

## 0030 (cols 0436A–0440A)

- Negations: Latin 38, English 38 (two *nisi* "other than", *excepta* "except", *nequit* "cannot" uncounted in Latin).
- **0436A** *omnia quae voluit fecit* (Ps 113:11 / 134:6 *omnia quaecumque voluit fecit*): sense-neutral, no `[var:]`.
- **0436C** *aethereum spiritum*: "the ethereal a spirit" (we call the ether *spiritus* though it is the fourth part of
  the corporeal creature). Human check on the sense.
- **0437C** *Erimanthi*, *asbestum*: "Erimanthus", "asbestos". *Graii* checked at the plate (Princeton): as twin.
- **0438A** *sensum patientis et animum reluctantis … luctaturos*: "the sense of the sufferer and the mind of the one who
  struggles back will wrestle".
- **0438B** *reflexim* "turned back" (the converse). ⟶ **Blind fix C F15:** "reflexively", as 0421A (GLOSSARY).
- **0438D** *complicata* "folded together".
- ***Explicit*** → *Here it ends*. Floss's VL 1 (*Explicit recens alia manus addidisse videtur*) classed `vl`,
  Latin-only, as Floss's report; ⚑ the coordinator may reclass it `vl-prose` so English readers learn the explicit is a
  later addition.
- n255 NOTA a *aetheream*: the second *e* worn toward *c* on both copies; read *e*.

## Floss apparatus oddities (transcribed as printed, nothing emended)

- n249 VL 13–14 fall in 0027's text (band 0426).
- n251 NOTA h continues onto the head of n252's NOTAE; one row, keyed on n251.
- n252 VL 5* (starred) and "Conc."; three faded Greek letters (above).
- n253 has NOTAE a and b (inventory recorded a only).
- n255 VL 5 *extin-|qui nequitur* broken across the line.

## Seams

- **n248 / stint E:** VL 1, 2 and NOTA a are keyed in 0025's text (0423A); left to E. F took VL 3–13, NOTAE b–d.
- **n256 / 9177:** only the first three lines and VL 1 are 9179. Everything below the rule (title of *De divisione
  naturae*, sigla, *Monitum*, note (a)) left untouched.

## Chunks found clean at the plate

All five: text = twin at word level on every leaf (n248–n256); no patch filed.

## TERMS (stint F choices; ⚑ = may clash with a peer stint or needs the harmoniser)

| Latin | English | Note |
|---|---|---|
| *torquere* | rack | ⚑ kept apart from torment / torture / punishment |
| *interitus* | destruction | |
| *plectere* | smite | |
| *honestas / honeste / honestare* | comeliness / comelily / make comely | ⚑ |
| *dehonestare* | dishonour | |
| *decorus* | seemly | ⚑ |
| *turpis / turpitudo / turpiter* | foul / foulness / foully | |
| *universitas* | universe | |
| *ordinator* | orderer | |
| *habitatio* | dwelling | |
| *vitium* | vice | |
| *e contrario* | by contrast | |
| *mentis acies* | the keenness of the mind | |
| *passio* | suffering | |
| *ultio* | vengeance | |
| *praevisio / praedefinitio / destinatio* | prevision / predefinition / destination | ⚑ parallel morphology for Cap. XVIII |
| *praevidere / praedefinire* | foresee / predefine | |
| *Proinde* | Accordingly | |
| *Papa Gregorius* | Pope Gregory | |
| *interimere* | slay | |
| *aerumna* | hardship | |
| *invitus* | unwilling | |
| *benevolus* | well-willing | ⚑ (paired with *invitus*) |
| *moderamen / moderatio* | governance / moderation | |
| *refrenare* | rein in | |
| *contumelia* | contumely | |
| *Illa al. m. ad marg. adscr.* | That other hand has written in the margin: | Floss formula |
| *Ead. al. m.* | The same other hand | Floss formula |

## Harmonisation R2

Round-2 harmoniser, 2026-12-09. Rulings in `translate/eriugena-e7-praedestinatione/GLOSSARY.md` § R2; full method and counts in `HARMONISE-R2.md`. Targeted replacements only; Latin untouched; negations unchanged except where noted.

| chunk | site | ruling | was | now |
|---|---|---|---|---|
| 0026 | 0423D | contrario | So therefore, by contrast, every sin | So therefore, on the contrary, every sin |
| 0027 | 0426D | contrario | said by contrast to be | said from the contrary to be |
| 0027 | 0427A | contrario | pronounced by contrast in those | pronounced from the contrary in those |
| 0028 | 0430B | contrario | must by contrast be believed | must from the contrary be believed |
| 0028 | 0432B | contrario | can be said by contrast, | can be said from the contrary, |
| 0029 | 0434C | contrario | so that by contrast, whatever | so that, on the contrary, whatever |
| 0030 | 0436B | eligere | whom it chose by its grace | whom it elected by its grace |
| 0029 | 0435B | tormentum | before any torment [0435C] | before any torture [0435C] |
| 0030 | 0437C n255 d | cruciatus | suffer eternal torments both of souls and of bodies | suffer eternal tortures both of souls and of bodies |
| 0030 | 0437C n255 e | tormentum | but an interminable torment* | but an interminable torture* |
| 0026 | 0425C | recludere | He shuts up a man, | He shuts away a man, |
| 0030 | 0440A | n256 VL 1 | *Here it ends*. | *Here it ends* [nt: A recent other hand seems to have added *Explicit*.]. |
| 0028 | 0432B | prohibere | what prevents us, on hearing | what prohibits us, on hearing |
| 0029 | 0434B | prohibere | by which they are prevented from arriving | by which they are prohibited from arriving |
| 0029 | 0433C | constituere | natures are established in the art | natures are constituted in the art |
| 0030 | 0436C n254 nt | constare | Of this matter nothing is established. | Of this matter nothing is certain. |
| 0027 | 0427C | species | manifold kinds of windows | manifold species of windows |

- **0425C *Recludit*** (crux 2 above): "shuts up" → "shuts away". Gregory glosses *includere* (*clausis non aperire*), so the late-Latin "shut away" is the sense; "open, disclose" contradicts the sentence, and "shuts up" also reads as "silences".
- **0423B** "seventh psalm" (text) vs Floss NOTA b "Ps. VI": both as printed (coordinator); the cruces entry above stands, nothing changed.
- **n256 VL 1** (crux 6 above) reclassed `vl-prose`: `[nt: A recent other hand seems to have added *Explicit*.]` after *Here it ends*. 0030 k 7 → 8.
- **0435B *auctoritas* "authorship"** kept ⚑ (the punishment is the slave's self-torment, his sin's own; GLOSSARY § R2). *tormentum* there → "torture" (R1).
- *e contrario* "by contrast" retired (coordinator): "from the contrary" 0426D, 0427A, 0430B, 0432B; "on the contrary" (connective) 0423D, 0434C.
- *honestas* family "comeliness …" ruled for the whole work; *turpis* "foul" kept and imposed on A–C; *decorus* "seemly" kept (D's *decus* → "seemliness").

## Blind fixes (E7 blind fixer, 2026-12-09; record `translate/eriugena-e7-praedestinatione/BLIND-FIXES.md`)
Reader C. Negation counts unchanged in every chunk.
- **0423A (0026) C F6** *in tractatoribus ejus*: "expounders" → "treaters" (§ R2).
- **0425A (0026) C F16b** n249 NOTA d: "chapter 5[4]" → "chapter 5…" (ruling 4; the line above).
- **0430B (0028) C F4** *Sed ne ista collectio nullomodo in mentibus nostris nutet*: "lest this gathering waver in no way" cancelled in English. Now "But that this gathering may in no way waver in our minds, let us hear …": *ne … nullomodo* is one denial printed twice (non-cancelling), and the English keeps "in no way" for *nullomodo* and gives *ne* its purpose sense. The printed *ne … nullomodo* is recorded here. English negation count unchanged ("lest" was not counted, "no" kept).
- **0433C (0029) C F16c** n253 NOTA b: "chapter 10[9 or 0]" → "chapter 10…" (ruling 4).
- **0434A (0029) C F8** etymology form (the line above).
- **0432B (0028), 0435A (0029) C F11, C F12** stamps: not hand-edited (ruling 6); the coordinator re-runs `align-sentences --write`.
- **0438B (0030) C F15** *reflexim*: "turned back" → "reflexively" (the line above).
