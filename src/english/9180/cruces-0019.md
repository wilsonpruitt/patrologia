# Cruces: 9180, stint E, chunks 0019–0022 (cols 0198B–0219B)

*Expositiones super Ierarchiam caelestem S. Dionysii* (work 4156), Eriugena queue E3, stint E, 2026-12-08.

These cruces are governed by:
- `translation-style.md` (Pattern 7, E1–E13);
- `data/briefs/PL122-RUN-BRIEF-2026-09-16.md`;
- `data/briefs/E3-STINT-BRIEF.md`, including "Added after round 1";
- `translate/eriugena-e3-ierarchia/GLOSSARY.md`, which binds the vocabulary.

The lemmata are rendered as Eriugena's Latin version prints them. They are never conformed to the Greek, and no `[gr:]` is used. Where Eriugena himself cites the Greek, the Greek script is carried.

**Plate.** Every column of the range was read at the archive plate, on leaves n135–n146:
- The corners were read on every leaf, and `leaf = (odd column + 73)/2` held throughout.
- Each leaf was read in column strips with zooms, and its foot was cropped full width.
- A tesseract-lat OCR of every column was diffed against the twin on every leaf.

The records are in four places:
- Reads: `data/briefs/9180-PLATE-READS-0019.json`.
- Floss rows: `data/briefs/9180-PLATE-NOTES-0019.tsv`, 315 rows (295 `vl`, 18 `vl-prose`, 2 `fn`).
- TEI divergences: `data/briefs/9180-PENDING-TEI-PATCHES-0019.md`, five sites.
- A dry run in a scratch copy of the tree injected 315/315, and `verify-english` then passed 0019–0022, note-marker parity included. The real tree was NOT injected.

**Second witness: Google Books Princeton `YkVOAAAAYAAJ`, PA197–PA219, read 2026-12-08** by the coordinator's second reader (`data/briefs/9180-GOOGLE-READS-0019.md`; this stint's own fetch at PA201 had been refused by its session's permission classifier). Princeton is the same setting: all five TEI patches and all four `[var:]` are CONFIRMED there.

No `[sic:]` is fired anywhere. Several Floss notes were clipped at the archive copy's right margin. Princeton settled them (the TSV rows now cite it; harmoniser, 2026-12-08):
- n146 ⁴, ⁶, ⁸, ¹¹: printed whole on Princeton and recovered (*supra*, *Pro*, *C, ab*, *Sic*); and n146 ¹³, not flagged, had lost a word there (A *sed haec*), now recovered.
- n137 ³⁴ (*primo.*) and n142 ²⁷: complete as transcribed.
- n137 ³¹: siglum consistent with B\* on both copies (now `B*`).
- n141 ⁴, ⁸, ¹⁸: faint at the line end on both copies, ending where the faint word ends; ⁴ and ⁸ narrowed to `ips[a?]s`, `propri[a?]s`, ¹⁸ unsettled.

**Seams.**
- n135 (197/198) is shared with stint D. Only 198B–D was read and taken (VL keys 25–34); keys 1–24 are D's.
- n146 (219/220) is shared with stint F. Only 219A–B was read and taken (VL keys 1–14); keys 15–41, keyed from 219C onward, are F's.

## Standing decisions for this range

- **`[nt:]` twins.** By the GLOSSARY ruling there are 18 `vl-prose` rows. The B\* corrector's marginal sentences and questions are among them, as is a recent hand's sentence in codex A (n137 ⁶). So are Floss's verb notes: *add. ex conj.* (n136 ¹³), *fortasse legebatur* (n139 ¹⁴) and *addidi ex conj.* (n145 ¹³). There are also 2 `fn` (NOTAE).
- Two stint calls are flagged for the coordinator:
  - n136 ³¹ (*s. negotio captivitatis et reductionis Israel ut dictum est in prophetia*) is a summary sentence, so it is `vl-prose`.
  - n138 ³⁰ (*De justificatione impii, quod exigitur gratia et usus liberi arbitrii, seu bona voluntas*) opens like a *De* heading but continues as a *quod*-clause that asserts something, so it is `vl-prose`. If the coordinator reads it as a heading, flip the row to `vl` and remove the `[nt:]` at 0204B.
- **Kept `vl` as headings or word glosses:**
  - *De* headings and tags: n137 ²⁶ *Item de visione prophetica*, n140 ¹² *De visione in patria*, n141 ¹² *De archangelis*, n142 ¹⁸ *De angelis*, n142 ⁵ *Quaestio*.
  - Word glosses in *i. e.* or *vel* form: n143 ², ¹², ¹⁷.
  - n146 ⁶ (*Voci ut B\* punct. subj., et ad marg. adscr. quod*): a punctuation formula.
- **NOTA (a) in the chapter IX title** (n140, 0208C). Following the precedent of n123 0174A, its `[nt:]` is written inside the `## CHAPTER IX` head line of 0020, after "hierarchy". Floss's note opens with no siglum on the plate, and the English follows it as printed.
- ***Principes* / *Principatus*.** The chapter title and the lemmata call the order *Principes*, rendered "Princes". *Principatus* is rendered "Principalities" as the order's name (GLOSSARY) and "principate" otherwise (*angelorum imperia et principatus*, *ejus principatus*, *omnem principatum*, *intelligibilis principatus*). ⚑ The GLOSSARY has no row for *Principes*. See TERMS.
- ***videlicet* / *scilicet* are rendered "that is,"** throughout (GLOSSARY row, E1). *plane* is "plainly" and *profecto* "indeed". One case keeps "namely": B\*'s margin at n137 ³⁸ (*scilicet, i. e.*), so that the two are told apart.
- ***conditus* / *universitas condita*** is rendered "founded", keeping "establish" for *substitutio*. *conditor* is "founder".
- **Scripture `[var:]`.** Four were fired, each on a plate-read column with a divergence of more than one word that changes the sense:
  - 0204B Phil 2:7–8;
  - 0207A–B Ez 10:1–2;
  - 0215B Dt 32:8, in Dionysius's lemma;
  - 0216B Os 4:6, in the lemma.

  Collated and left unmarked, because the difference is one word or a truncation with no change of sense:
  - Mt 5:12, Jo 14:21, Jo 21:17, Ps 118:113 and Mt 26:38 (all 0201A–B);
  - Rm 3:28 (0203B, truncated);
  - Ps 8:6, *Minorasti* for Vulg. *Minuisti* (0204B, one word);
  - Dn 9:21–23, *nunc ego egressus sum*, *Tu autem* (0206C);
  - the second quotation of Ez 10:2 (0207B, truncated);
  - Dn 8:15–16, *inter Ulai* omitted (0207C);
  - Ps 135:5, *fecisti* for *fecit* (0216A);
  - Rm 1:28 (0216B);
  - Jo 1:9 (0217A);
  - Rm 1:21, *obcaecatum* for *obscuratum* (0217C);
  - Rm 2:11 (0218A);
  - Apc 19:10 (0214D).

## 0019 (cols 0198B–0208B)

- **0198B lemma *symbolum*, gloss *signum*.** The lemma's *symbolum* is "symbol" (GLOSSARY). The gloss's *signum* is "sign", and *argumentum* is "argument". The gloss changes the word; the English keeps the change.
- **0200B *principalium videlicet Virtutum*.** Migne capitalises *Virtutum* here for the first ranks around God, not for the fifth order. By the GLOSSARY, "Virtues" is reserved for the order's name, so it is rendered "the principal powers". ⚑ Flagged in case the coordinator wants the capital kept.
- **0201A εὐπάθεια.** *quod Cicero voluit transferre constantiam* is Eriugena's own report: Cicero's *constantia*, Tusc. IV, for the Stoic εὐπάθειαι. It is translated as it stands, and the Greek is carried as printed: εὐπάθειαν, εὐεργεσίαν, Εὐπάθειαι, εὐπαθείας, κακοπάθειαι. All are clean on the plate.
- **0201C Zech 2:4.** Eriugena himself sets the Seventy's *fructuose* against Jerome's *sine muro* and says the sense is one. No `[var:]` is fired, because the text already does that work.
- **0202B lemma *secures*.** Plate n137 shows *secure.* with a speck where the *s* stands; the twin has *secures*, "axes". The twin construes and a speck on one copy is not a reading, so under E11 the English follows the twin. No patch is filed. Princeton (PA201) shows the same *secure·* with a faint broken mark: two copies agree, which points to a weak sort in the setting, but it is a single letter, so the crux is not closed.
- **0203A lemma *dare regnum in frontes*.** Plate and twin both print *regnum* (CONFIRMED on Princeton PA203: six letters, clear *g*), but the gloss explains a *signum* (*et dare signum, crucis Christi videlicet*), and so does Ezekiel. Following Pattern 7, the English renders the lemma literally ("to give a kingdom upon the foreheads") and the gloss as printed ("to give the sign"). ⚑ **Needs a human:** it may be Floss's or his MS's slip, or Eriugena's version.
- **0203B *Velut simpliciter potest intelligi … sed per se ipsum Cherubim dixit*.** The syntax is loose. It is rendered word for word ("As though it can simply be understood: …; but the Cherubim through himself said …"), with no repair.
- **0204A *filietatem*.** This is Floss's spelling of *filiationem*, a real medieval form, so no marker is used. It is rendered "filiation".
- **0204B *Obnoxii erant, sed signorum noxii sunt facti*.** Plate n138 prints exactly this. The argument wants something like *signo innoxii* ("made innocent by the sign"), but no witness prints that, so the English carries the words as they stand: "they were made guilty of the signs". There is no marker (it is not a single letter, and it is not ours). ⚑ **Needs a human.**
- **0204B Phil 2:7–8 `[var:]`.** Eriugena prints *in similitudinem hominum factus, obediens Patri usque ad mortem*. The Clementine reads *… factus, et habitu inventus ut homo. Humiliavit semetipsum factus obediens usque ad mortem*, without *Patri*. Fired.
- **0204D–0205A *quod nulla natura in ullo punietur* and Floss's NOTA (a).** The NOTA is translated whole (E10/E21), including Prudentius's two quotations as Floss gives them, with his ellipses. *in libro de praedest. cap. XVI* is rendered "in the book *On Predestination*, chapter XVI".
- **0206B lemma *deformi ornatu*.** Plate and twin both print *deformi*; both copies set it *de-|formi* across a line end, exactly where *dei-* would have its *i* (Princeton PA205: a hypothesis about the setting, not a reading). The gloss at 0208A has *deiformi ornatu*. *deformis* is a real word ("misshapen"), so neither E12 nor `[sic:]` applies. The English carries it as "the deform adornment", which keeps the form and leaves the sense open. The gloss's *deiformi* is "deiform". ⚑ **Needs a human.**
- **0207A ἐζῆλθεν ὁ λόγος.** This is Eriugena's Greek as printed; the plate and the twin agree (for ἐξῆλθεν). It is carried as printed, with no marker.
- **0207A–B Ez 10:1–2 `[var:]`.**
  - Eriugena prints *quasi species similitudinis, soli apparuit super ea*, where the Vulgate has *similitudinis solii*, "of a throne". By Migne's comma, *soli* attaches to *apparuit*, so it is rendered "it appeared alone".
  - He also condenses verse 2 to *Ingredere in medio rotarum, quae sunt inter Cherubim, et effunde super civitatem*.
  - Both differences go in one `[var:]`. Eriugena himself quotes the fuller verse at 0207B (*subtus Cherubim, et imple manum tuam prunis*) and comments on the difference.
- **0208A *donec veniamus in unum*.** This is Eph 4:13 woven into the gloss without quotation marks, so it is not collated.

## 0020 (cols 0208C–0210A)

- **Head NOTA (a).** See the standing decisions above. *synage* (B's rubric *repetitio synage angelicae*) is kept as printed. Probably σύναξις.
- **0209A lemma *quantum possible*.** The plate prints *possibile*, and a TEI patch is filed. The English is unaffected.
- ***eductivum*, *principativus*, *princificum*, *superprincipale*.** Rendered as calques: "eductive", "principative", "princific", "superprincipal". The lemma's understood noun is supplied in brackets: "that deiformly principal eductive [character]".
- **0210A *taxis*, *taxiarches*, ἀρχός, ἀρχή.** Carried as printed.
- Collation of 208C–210A is clean apart from 0209A.

## 0021 (cols 0210B–0215C)

- **0210B ὁμοταγής / 0211C *omotages*.** Both are carried as printed, the Greek in Greek and *omotages* in Latin letters as Eriugena wrote it.
- **0211A lemma *hypophetico*.** Rendered "hypophetic", which is Eriugena's own gloss (*id est, propheticus*). Floss's VL n142 ³ says AB write *ypofetico* everywhere.
- **0213A *significantius … non sunt comparativa adverbia, sed neutralium nominum comparativa*.** This is Eriugena's grammatical note. "More significantly" is kept in the lemma so that his note has something to correct.
- **0213B lemma *sanctificare secundum*.** The lemma prints *secundum*; the gloss's *Ordo verborum* has *secundam* (Floss VL n143 ⁶: A *secundum*). The English has "the second" for both.
- **0213C *santificatur*.** The plate prints *sanctificatur*, and a TEI patch is filed. The English is unaffected.
- **0214A *Prima quidem ierarchia aestimanda est principari tertiae manifestius*.** The italic run here is Eriugena weaving lemma words into the gloss. Floss's VL n143 ¹³ conjectures *tertia* against ABC *tertiae*. The sentence is hard: the first hierarchy is said to rule over the third "more manifestly than the first rules over the middle". It is rendered literally. ⚑ A human may want to look at it.
- **0214C δι' ἀλλήλων.** Carried as printed. Eriugena's version has *per consequentia*.
- **0215A *Ut enim in cum omnia convertuntur*.** The twin has *cum*. On plate n144 the first letter is broken, and Princeton (PA215) shows the same broken sort, so it could be *eum* or *cum* on both copies. Only *eum* construes, and the next clause (*ab eo omnia procreantur*) is its pair. By E12 the English gives the sense, "into him", with no marker and no patch.
- **0215B Dt 32:8 `[var:]`.** Dionysius's lemma reads *Statuit enim excelsus terminos gentium secundum numerum Angelorum Dei*, the Greek Bible's text. The Clementine reads *constituit terminos populorum juxta numerum filiorum Israel*. Fired once, at the lemma; the gloss's repetition at 0215C is not marked again.

## 0022 (cols 0215C–0219B)

- **0215C lemma *illum nationes*.** The plate prints *illuminationes*, and Floss's VL n144 ¹³ quotes the words. A TEI patch is filed, and the English renders the plate.
- **0216A *corrationabiliter*.** Rendered "co-reasonably", in both the lemma and the gloss. The gloss explains it as *convenienter … divino consilio*.
- **0216B Os 4:6 `[var:]`.** The lemma reads *Cognitionem enim Dei, ait, repulisti, et post cor tuum existi*; the Clementine reads *quia tu scientiam repulisti*, with no "gone out after thy heart". Fired.
- **0216D *ut occulta et intelligibili admonitione intellectualis rationalem, ad cognitionem Creatoris sui spontaneo motu reduceret*.** Plate n144 prints the same. The words *intellectualis rationalem* do not construe cleanly; perhaps *intellectualem rationalemque [creaturam]* was meant. The English keeps the printed cases: "that by the hidden and intelligible admonition of the intellectual the rational [creature] should be led back". ⚑ **Needs a human.**
- **0217A *ita ut nulla propria potestate … obcaecari … valeant prohiberi*.** The construction is overloaded, with two infinitives hanging on *valeant*. It is rendered literally and left unrepaired.
- **0217B ὄψις.** Carried as printed, as Eriugena's own note. B reads *oys* (VL n145 ⁶, `vl`).
- **0217D *diffunditur*.** Floss added this by conjecture (VL n145 ¹³, `vl-prose`). The English renders Floss's printed text and gives his note in an `[nt:]`.
- **0218A lemma *altenigenae*.** The plate prints *alienigenae*, as does the gloss on the same page. A TEI patch is filed, and the English is "foreign".
- **0218C lemma *ad veram et solam divinitatem*.** Both copies appear to print the italic as *verum* (archive n145; Princeton PA217). It is still one letter, so no patch (E11). *veram* agrees with *divinitatem*, and the gloss (0219A) prints *veram*. Under E11 the English follows the twin. No patch is filed.
- **0218C *eis … convertit* and *eduxit*.** The objects are not expressed in the Latin, so "[men]" is supplied in brackets once.
- **0219A *contemplation*.** The plate prints *contemplatione*, and a TEI patch is filed. The English is "contemplation". The note at Floss VL n146 ¹ concerns *actu et*.

## Chunks found clean at the plate

- 0019 at word level: the collation was clean on all eleven columns, 198B–208B (n135–n140). The one letter in doubt is 0202B *secures*, where the twin is followed (E11).
- 0020, apart from 0209A *possibile*, a lost letter in our twin, patched.
- 0021, apart from 0213C *sanctificatur*, a lost letter, patched.
- 0022 carries three twin defects (0215C, 0218A, 0219A). All three are ours and patched; none is a claim against Floss or Migne.

## TERMS (stint E; GLOSSARY binds; ⚑ = new, or a choice that may clash)

| Latin | English | note |
|---|---|---|
| ierarchia, ierarchicus, ierarchice | hierarchy, hierarchic, hierarchically | |
| theologus, theologia | theologian, theology | |
| theosophi · divini sapientes | theosophers · the divine wise men | |
| Seraphim, Cherubim, Throni | Seraphim, Cherubim, Thrones | |
| Dominationes, Virtutes, Potestates | Dominations, Virtues, Powers | |
| Principatus, Archangeli, Angeli | Principalities, Archangels, Angels | |
| ⚑ Principes (the order, in the title and lemmata of ch. IX) | Princes | not in the GLOSSARY. Kept apart from *Principatus* because the text uses both, even side by side (B\*'s rubric *de principibus et principatibus*) |
| principatus (not the order) | principate | GLOSSARY |
| virtus | power / virtue / Virtues (the order only) | 0200B *Virtutum* (capital) → "powers", see the 0019 cruces |
| potestas | authority (*per provisorum propriam potestatem*) | |
| intellectus | intellect(s) (beings, faculty) · understanding(s) (*divinorum intellectuum* = of the sacraments, 0204A) | |
| species | species (*quasi species similitudinis*, *quasi species viri*) | |
| similitudo | likeness | |
| contemplatio · speculatio · speculamen · contuitus | contemplation · speculation · ⚑ speculation (*secunda speculamina*) · gaze | |
| ⚑ intuitus | regard | keeps "gaze" for *contuitus* |
| dispositio · ordinatio · ornatus | disposition · ordering · ⚑ adornment | |
| taxiarchia, taxiarches, taxis | taxiarchy, taxiarches, taxis | |
| teletarchis, teletarchia, teletarchicus · theletarchicus (lemma) | teletarchis, teletarchia, teletarchic · theletarchic | Floss's two spellings kept apart |
| ⚑ manifestativus | manifestative | |
| ⚑ eductivus · principativus · princificus · superprincipalis | eductive · principative · princific · superprincipal | calques |
| ⚑ hypophetic(us) · omotages · ὁμοταγής | hypophetic · *omotages* (kept) · Greek kept | |
| ⚑ communicativus, -e | communicative, -ly | |
| unificare | unify | |
| adunatio | unification | |
| manuductio | manuduction | |
| reductio · reditus · reversio · conversio | reduction · return · return · conversion | |
| ⚑ metalepsis | metalepsis (roman, glossed by Eriugena) | |
| hostia · immolatio | sacrifice · immolation | |
| ⚑ podere · perizomata · femoralia · succinctoria | podere · perizomata · breeches · girdles | |
| ⚑ secures · dolatilia arma | axes · hewing weapons | |
| ⚑ humanitas (divina et paterna = φιλανθρωπία) | humanity | literal, as Eriugena glosses it with *clementia* |
| ⚑ exercitativus | exercising | |
| ⚑ εὐπάθεια · κακοπάθεια · εὐεργεσία | Greek kept; Eriugena's *benefacientia* "beneficence", *malae passiones* "evil passions" | |
| ⚑ corrationabiliter | co-reasonably | |
| ⚑ superexpansus / superextentus · fontalis | superexpanded / superextended · fontal | |
| cognitio · scientia | cognition · knowledge (*rectas scientias* "right knowledges") | |
| ⚑ conditus (universitas condita) · conditor | founded · founder | keeps "establish" for *substitutio* |
| ⚑ filietas | filiation | |
| *hoc est* · *id est* · *videlicet* · *scilicet* | that is, | |
| *Ac si diceret* · *Ac si aperte diceret* | As if he said: · As if he openly said: | |
| *Ordo verborum* · *Sequitur* · *Notandum, quod* | The order of the words: · There follows: · It is to be noted that | |
| *subaudiatur* / *subauditur* · *ut subaudias* | it is to be understood: · so that thou understandest: | |
