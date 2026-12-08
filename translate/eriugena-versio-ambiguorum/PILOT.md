# PILOT — Eriugena E6, *Versio Ambiguorum S. Maximi* (idno 9183): the convention

Fable pilot, 2026-12-08. A decision document for Wilson. Nothing here binds until he rules.
It governs E6 (web: the PL 122 fragment; print: the whole version from PG 91) and E8 (the Dionysius version).
Companions written with it: `CARD.md` and `GLOSSARY.md` in this folder, both marked DRAFT.
Not touched: `translation-style.md`, `src/english`, any builder, `data/`. No commit.

---

## 0. The recommendation, in one paragraph

**Render Eriugena's Latin as Latin** (Convention A). The English says what his Latin says to a reader who has
only the Latin. His additions, his different Greek and his misreadings are rendered as his text. Maximus's Greek
comes in through notes, never through the running English. Three reasons carry it, and the third was found at the
plate in this pilot:

1. **It is the house rule already.** Pattern 7 ("render the printed Latin literally, the hardest rule") and CONTEXT
   §2a ("these are not errors, they are his text") both point here. Convention B would be the one work in the
   corpus whose English translates a text other than the one in its own Latin pane.
2. **Convention B is a second English of Maximus, and we have one.** Done honestly on S2, B converges on
   `src/english/maximus-confessor-ambigua/` almost word for word (see §2). One translation, one home.
3. **"The Greek" is not one thing, and B has to pick.** At 1199D Eriugena writes *in infinitum habitum* where
   Migne's Greek has ἕξειν ("will have"). It reads like a blunder. PG 91's own *Variae lectiones* on that page
   (pdf p. 589, key 74) give **ἕξιν ed. Gal.**: his Latin renders a Greek reading that is in print. Two lines up,
   Gale and Floss both say of *permotata* that "Scotus saw nothing here"; the same *Variae lectiones* (key 73)
   give **περικινηθέντα ed. Gal.**, which *per-motata* calques exactly. A translator following Migne's Greek would
   have corrected two true readings out of the English. A needs no such choice.

The cost of A is real and is priced in §3: the English is sometimes strange, and the page needs a note layer
(a new marker, `[gr:]`) so that a reader does not take *weighed down by children* for our mistake.

---

## 1. The samples under Convention A (recommended)

Latin from `src/latin/9183/`, checked against the archive plate (leaves n635–n638, n647, n648; corners read on
each). Notes are numbered once through the four samples and anchored in the English. Each note carries a class:

- **F** = one of Floss's NOTAE, read at the plate. In production: `[fn: a | …]` in the Latin, translated `[nt: …]` in the English (E10).
- **G** = a translator's note on Migne's Greek. In production: the proposed `[gr: …]` marker (ruling E19).
- **C** = a crux for `cruces.md`. Not on the page.

Words in [square brackets] are words the Latin lacks and the English cannot do without (ruling E15).

### S1. The preface (0000; PL 1193C–1195A and 1195C–1196A; leaves n635, n636)

> To the most glorious and most pious lord, by the providing and helping grace of God king, CHARLES, JOHN, the last
> of Your servants, [wishes] everlasting salvation in Christ.
>
> This work of Maximus, monk and abbot, which he composed at the request of the most holy and most blessed John,
> archbishop of Cyzicus,[1] on the explanations of certain *Ambigua*,[2] that is, things difficult to understand, in
> the discourses of the most blessed Gregory the Theologian, I have brought out of Greek into Latin at Your
> command. A most difficult labour altogether, most orthodox of Kings, have you laid upon your little servant, who
> is very weak even in Latin matters, how much more in Greek. Moreover you have also commanded me to make haste,
> as though I were learned in both tongues, and to finish quickly. But according to the strength of my small wit I
> have both made haste and, with divine grace leading and bestowing, brought it through to the very end.

> And how the aforesaid divine procession into all things is called ἀναλυτικὴ, that is, resolution, but the return
> θέωσις, that is, deification.[3] And for what reason the things that are greatest in multiplication are least in
> power, while those that are least in multiplication are greatest in power. What shall I say of the καταφατικὴν
> and ἀποφατικὴν θεολογίαν, in which above all the most profound and most divine disputation of the aforesaid
> blessed Dionysius the Areopagite is to be admired? How clearly and beautifully he opens how, though they seem
> opposed to one another and strongly contrary, they nevertheless come to one agreement, so that, while the one
> denies and the other confirms, each is contained in each; so it comes about that neither does the καταφατικὴ
> confirm what the ἀποφατικὴ denies, nor does the ἀποφατικὴ deny what the καταφατικὴ[4] affirms.

1. **C.** Our TEI has *archiepiscopi Cyzici Joanne*; the archive plate reads *archiepiscopo* (n635, right column, line 1), which construes. The English follows the plate. TEI patch owed; the stint confirms on the second witness first (one letter).
2. **F** (n635, note a, keyed after *Ambiguorum*). "This is the title of this book. For the «Scholia» are another work of this Maximus. Maximus himself mentions these *Ambigua* (published works, vol. II, p. 15), Photius mentions them, Baronius mentions them and testifies that they are kept in Vatican codices."
3. **C.** As printed: the *procession* is called ἀναλυτικὴ and glossed *resolutio*. A reader may expect that name for the return. Rendered as it stands (Pattern 7), no page note. The Greek word is split across the column break (ἀνα-|λυτικὴ, 1195C/1196A): one word.
4. **C.** Our TEI has *καταφατκὴ* at this last occurrence. The plate is worn there (line end, 1196A) and I could not settle the iota on the archive copy. The English carries the word as the plate prints it two lines above. Second witness owed.

What S1 settles: the register (superlatives kept, *servulo* "little servant", *ingenioli* "small wit"); *Vobis / Vestrorum* take the printed capital, *vestro* the printed lower case; Greek stays in Greek script **in the case he wrote it** (E3); *hoc est* is "that is," (E1).

### S2. Cap. I = Amb 6 (0001; PL 1197C–1199A; leaf n637, top of n638)

> CHAPTER I. FROM THE DISCOURSE ON HOSPITALITY.[5] On this: *I spare it as a fellow-worker, and I have not how I
> may flee its onset, or how I may not fall from God, weighed down by children[6] dragging down or holding down to
> the earth.*
>
> **(a)** It did not seem to this blessed man that *to be dragged down* is the very same thing as *to be held
> fast*; nor shouldst thou so judge, most approved one, if it is a care to thee to understand anything worthy of
> his magnanimity. For he would be shown superfluous in words, and as not having an intellect that rises above his
> speeches, if he were not left, on any way of deciding, as one who sets a fitting notion in almost every
> syllable, leading those who follow to what is most beautiful and useful.[7] These things are far from standing
> so; rather they both wisely establish speech for intellect, and a lofty intellect rises above lofty speech, so
> that the lofty may be announced by the lofty, and from both there may be shown, in some small measure, the
> greatness of the truth, pathless for the present to many, or even to all.
>
> **(b)** … attaching myself to God by an inseparable likeness through cognition,[8] by fittingly thinking upon the
> irrational powers of the soul, and bringing them to the mind through reason, and making them of its household, I
> mean fury and desire, changing the latter into charity and the former into joy …[9]
>
> **(c)** If therefore, as has been said, I am such a one, on the divine summit possible to men in the present
> transitory life,[10] but shall have neglected the deiform habit, willingly bending myself to the longing of the
> body, I have been dragged down, weighed down by children, that is, by cares, and have fallen from God, as one
> who assigns the thought and the inquiry that are of the kingdom of heaven alone to that to which it was not
> lawful, I mean to earthly life, and who dishonours the mind by carrying it along with the senses [rather] than
> carrying it toward God.[11]

5. **G.** Migne's Greek: περὶ φιλοπτωχίας, "On Love for the Poor".
6. **F** (n637, note d, keyed at *pueris* in the lemma). "He has translated most ignorantly. In the Greek, ταῖς πέδαις, that is, *by fetters, by bonds*."
7. **G.** The Latin does not fully construe; rendered as it stands. Migne's Greek: διεγνωκέναι ὑποληφθῇ, "be supposed to have resolved". *relinqueretur*, "were left", would answer ὑπολειφθῇ.
8. **G.** Migne's Greek: ἁπλώσας Θεῷ, ἀδιαιρέτῳ κατὰ τὴν γνώμην ταυτότητι, "having made myself simple toward God by an undivided identity of inclination". The Latin has *attaching* for "making simple", *cognition* for "inclination", *likeness* for "identity".
9. **G.** The Latin turns desire into charity and fury into joy. Migne's Greek has it the other way: τὸν μὲν εἰς ἀγάπην, τὴν δὲ εἰς χαράν, anger into love and desire into joy. **C:** our TEI has *cum vero*; the archive plate reads *eum vero* (1198B), and so does PG 91's Latin (OCR, not yet read at that plate). English follows *eum*. TEI patch owed after the second witness.
10. **G.** The Latin has no verb here and adds *transitoriam*. Migne's Greek: τῆς … θείας ἀκρότητος ἐπέβην, "I have set foot on the divine summit".
11. **G.** *dehonestans*, "dishonouring": Migne's Greek has ἀνασχόμενος, "having consented". The Latin has *quam* with no *magis*.

Two things S2 shows that the setup did not see:
- ***id est curis* is not Eriugena's patch.** The Greek has it: βαρηθεὶς ταῖς πέδαις, ἤτοι ταῖς φροντίσι. Maximus glosses "fetters" as "cares"; Eriugena's Latin, having *pueris*, now glosses "children" as "cares". As Latin it reads perfectly well, which is the point of Convention A: the mistranslation made a new sentence, and Latin readers read that sentence.
- Floss's note e on the same leaf (outside the slice, at *nil matris distat judicio laetantis*, 1198C) is the same kind: "In the Greek, μήτρας ζόφῳ περικεχυμένης, that is, *in nothing from a womb wrapped in darkness*." His Latin says "the judgement of a rejoicing mother".

### S3. Cap. II = Amb 7 (0001/0002; PL 1199D–1200A and 1200C; leaf n638)

> **(a)** But if they order by decree that this once was so, and that the rational beings, moved right out of[12]
> their settlement and abiding, namely [that] in the last and abiding thing given,[13] received their dispersion
> (not to say superfluous things: what sort of proof is there?), then the rational beings will of necessity
> justly undergo the same falls in themselves, unto an infinite habit.[14]
>
> **(b)** Now those who sacredly brought in for us the sacred knowledge of the divine mysteries[15] call such a
> motion a natural power, hastening to its own end; or a passion, that is, a motion coming from one thing to
> another, whose end is impassibility; or an active operation, whose end is perfection through itself.

12. **F** (n638, note b, keyed after *permotata*). "In the Greek, περικινηθέντα. Perhaps he had read προκινηθέντα. J. Scotus saw nothing at all here. And he perverts almost everything in this chapter; we forbear to note these places, since they are many." **G, added under E20:** Migne's Greek prints παρακινηθέντα and records περικινηθέντα as the reading of ed. Gal. (PG 91, *Variae lectiones*, key 73, pdf p. 589). *per-motata* answers περι-κινηθέντα part for part.
13. **G.** Migne's Greek: ἐν τῷ ἐσχάτῳ καὶ μόνῳ ὀρεκτῷ, "in the last and only object of appetite". The Latin has *abiding* for "only" and *given* for "object of appetite" (so too *largito*, "bestowed", for ὀρεκτῷ at 1199C).
14. **G.** Migne's Greek: ἐπ᾿ ἄπειρον ἕξειν … ὑποθήσονται, "they will suppose that the rational beings will have the same relapses … to infinity". *habitum*, "habit", answers ἕξιν, which Migne records as the reading of ed. Gal. (*Variae lectiones*, key 74, same page).
15. **F** (n638, note c, keyed after *introduxerunt*). "*Qui sacram* — *introduxerunt* are wanting in the Greek text. It is not to be doubted that J. Scotus saw these words in his exemplar, since they are read in the Latin."

*virtutem … naturalem* is "a natural **power**", not "virtue": the Latin word bears both, and the Greek (δύναμιν) chooses (ruling E16).

### S4. Caps. VI and VII = Amb 10, sub-headings 1 and 2 (0008; PL 1218C–1219B; leaves n647, n648)

> CHAPTER VI. HOW THE FLESH IS A CLOUD AND A VEIL.
>
> But as to why the Master says that the *flesh* is a *cloud* and a *veil*: seeing, indeed, that every human mind
> which strays, and looks back from its natural motion, makes its motion about passion and sense and sensible
> things, having nowhere else to be moved, since it falls away from that motion which naturally bears toward God,
> he both divided the flesh into passion and sense (for both belong to animate flesh) and declared these by the
> cloud and the veil. For the cloud is the carnal passion overshadowing the principal [part][16] of the soul, and
> the veil is the error according to sense, overcoming it[17] with the surfaces of sensible things, and fortifying
> the passage to intelligible things.[18] Through these the soul, receiving forgetfulness of natural goods, turns
> its whole operation about sensible things, finds, through the things that have been said, unseemly furies and
> desires and delights.
>
> CHAPTER VII. HOW PLEASURE COMES TO BE.[19]
>
> For every delight in things that are forbidden is wont to come to be, in every case, from passion, through the
> medium of sense, toward something sensible. For delight is nothing other than a species of sense formed in the
> sensitive [part] through some sensible thing, or a mode[20] of sensitive operation constituted through irrational
> desire. For desire, set beside sense, is turned into delight, adding a species to it; and sense, moved through
> desire, works delight, receiving something sensible. The saints therefore, knowing that the soul, moved against
> nature toward matter through the medium of the flesh, puts on the earthly form, themselves[21] understood[22]
> rather that, through the medium of the soul moved according to nature toward God, the flesh too fittingly serves
> God, adorning it acceptably, through the training of the virtues, with divine understandings.

16. **F** (n647, note c, keyed after *principali*). "Thus word for word, for *principalem partem*."
17. **G.** *vincens*, "overcoming". Migne's Greek: ἐπερείδουσα, "fixing [it] upon". **C:** *vinciens*, "binding", would be one letter away; both printings (PL plate, PG 91 pdf p. 610) read *vincens*. No marker: nothing in the text settles it.
18. **F** (n648, note a, keyed after *muniens*). "In Greek ἀποτειχίζουσα, that is, *obstructing*."
19. **C.** The head has *voluptas*, the text *delectatio*; Migne's Greek has ἡδονή for both. Two Latin words, two English words (ruling E22).
20. **F** (n648, note b, keyed after *modus*). "A conjecture; Gale has *mos*; in Greek τρόπος." The English follows Floss's printed text (E9).
21. **C.** PL prints *ipse* (plate, n648), which does not agree with *sancti … intellexerunt*; PG 91's Latin has *ipsi* (OCR, plate not yet read). English "themselves" (ruling E26). No marker.
22. **F** (n648, note c, keyed after *intellexerunt*). "More correctly, *meditati sunt*."

Not noted on the page, by design (they go in the GLOSSARY as his habitual equivalents): *famulari* "serves" for οἰκειῶσαι "bring into kinship"; *acceptabiliter* "acceptably" for ἐνδεχομένως "so far as possible"; *intellectibus* "understandings" for ἐμφάσεσι "reflections"; *institutionem* "training" for ἄσκησις. The Latin has no question mark after *dicit Magister* (PG 91's printing has one); the English follows PL's pointing (Pattern 8).

A correction to SETUP §5: S4 is **not** free of Floss notes. n647 c and n648 a, b, c all fall inside it.

---

## 2. S2 and S3 under Convention B (rejected), on the same lines

B = "a window on his Greek": where the calque is opaque or misreads, Migne's Greek decides the sense and the note
records what the Latin says. I built these by keeping Eriugena's wording wherever his Latin is transparent and
letting the Greek decide elsewhere. **Compare them with our Maximus English (0005 ⟦p4⟧–⟦p5⟧, 0006 ⟦p1⟧, ⟦p3⟧⟦s4⟧,
⟦s17⟧): they are nearly the same text.**

| | **A — his Latin as Latin** (recommended) | **B — a window on his Greek** (rejected) |
|---|---|---|
| S2 head | FROM THE DISCOURSE ON **HOSPITALITY** … weighed down by **children** dragging down or holding down to the earth. | FROM THE DISCOURSE ON **LOVE FOR THE POOR** … weighed down by **the fetters** that drag me down or hold me to the ground.[B1] |
| S2a | … if he **were not left, on any way of deciding, as one who** sets a fitting notion in almost every syllable, leading those who follow … | … **unless he be supposed to have resolved**, setting the fitting notion in almost every syllable, to guide his followers in every way …[B2] |
| S2a | **These things are far from standing so**; rather **they** both wisely establish speech for intellect, and a lofty intellect rises above lofty speech, so that the lofty may be announced **by** the lofty … pathless **for the present** to many | **But it is not so; how could it be?** Rather **he** both joins a wise word to the mind and sets a loftier mind over a lofty word, so that the lofty may be announced **to** the lofty … inaccessible **till now** to the many[B3] |
| S2b | **attaching** myself to God by an inseparable **likeness through cognition**, by fittingly **thinking upon** the irrational powers of the soul … changing **the latter [desire] into charity and the former [fury] into joy** | **having made myself simple** toward God by an undivided **identity of inclination**, by fittingly **making rational** the irrational powers of the soul … changing **the one [anger] into love and the other [desire] into joy**[B4] |
| S2c | I am such a one, **on the divine summit** possible to men in the present **transitory** life … weighed down by **children**, that is, by cares … and who **dishonours the mind** by carrying it along with the senses [rather] than carrying it toward God | I am such a one, **and have set foot on the divine summit** attainable by men in the present life … weighed down by **the fetters**, that is, by cares … and **having consented to let the mind be carried** along with the senses rather than toward God[B5] |
| S3a | moved right out of their settlement and abiding, namely [that] in the last and **abiding thing given** … the rational beings **will of necessity justly undergo the same falls in themselves, unto an infinite habit** | moved away from their settlement and abiding in the last and **only object of appetite** … they **will of necessity, and reasonably, suppose that the rational beings will have the same relapses, for the same reasons, to infinity**[B6] |
| S3b | **those who sacredly brought in for us the sacred knowledge of the divine mysteries** call such a motion a natural power … whose end is **impassibility**; or an **active operation**, whose end is **perfection through itself** | they call this motion a natural power … **[the Latin adds: those who sacredly introduced to us the sacred knowledge of the divine mysteries]** … having as its end **the impassible**; or **effective activity**, having as its end **the self-complete**[B7] |

Notes B would need (each records what the Latin says, since the English no longer does):
B1 Latin *de hospitalitate*; *pueris*, "children". B2 Latin *ullo modo disceptandi relinqueretur*. B3 Latin *longe*; *constituunt* (plural); *interim*.
B4 Latin *applicans … per cognitionem similitudine*; *cogitando*; *eam … eum* reversed. B5 Latin has no verb; *transitoriam*; *dehonestans*.
B6 Latin *permanenti dato*; *habitum … sustinebunt*. B7 the clause is in the Latin only.

What the table shows:

- **B needs as many notes as A**, pointing the other way. Neither convention saves the note layer.
- **B's English is not Eriugena.** In seven rows it prints nothing a ninth-century reader of this book read. *Hospitality*, *children*, *likeness through cognition*, *an infinite habit* are what the Latin West had of these lines.
- **B6 is wrong on its own terms.** "His Greek" at that line was ἕξιν (ed. Gal.), so "an infinite habit" is the window on his Greek, and B, steering by Migne, closes it.
- **B7 has no good answer.** The clause is his text (Floss: "he saw these words in his exemplar"), and B must either bracket it as an intruder or print it against the Greek that is supposed to decide.
- **B cannot be handed to a cheaper model as a rule.** "Where the calque is opaque" is a judgment in every clause. A's rule is mechanical: translate the Latin; fire a note on the stated test.

---

## 3. What Convention A costs, measured on the slice

| | Latin words | **F** notes (Floss, already owed under E10) | **G** notes (new) | G per words |
|---|---|---|---|---|
| S2 (hard: Gale's "he perverts almost everything") | 210 + head | 1 | 6 | 1 per 35 |
| S3 | 82 | 2 | 2 (+1 added to an F) | 1 per 40 |
| S4 (plain) | 227 | 4 | 1 | 1 per 230 |
| S1 (his own Latin, no Greek behind it) | 191 | 1 | 0 | — |

Estimate for the fragment (10,284 words; Caps. I–II are the hard part, about 7,000 words): **120–200 `[gr:]`** beside
Floss's 45. For the whole version (about 70,000 words): **700–1,200**. That is the honest price of the
recommendation. The firing test in E19 is what keeps it there: without the test (every lexical habit noted) the
slice would have carried 4 more in S4 alone.

Other costs:
- **A new marker, `[gr:]`**, has to be taught to `verify-english`, the page builder and `scan-raw-markers` (three places, as the asterisk layer needed). Not done here. Until it is, a work carrying `[gr:]` cannot ship.
- **The stint must hold three things per sentence**: the Latin chunk, the PL plate, and the Greek (our `src/greek` chunk plus PG 91's *Variae lectiones* at the plate, E20). The Maximus run's `notes/result-*.jsonl` already holds PG's apparatus for these pages.
- **Some English will not read as sense** (S2a, note 7). That is Pattern 7's known cost.

---

## 4. Proposed rulings E14–E28 (for `translation-style.md` § "Eriugena — register rules"; Wilson adopts or changes)

They extend E1–E13. Nothing relaxes Patterns 7–19. They bind E6 (web and print) and E8.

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

---

## 5. How this answers the brief's sub-questions

| question | answer | ruling |
|---|---|---|
| As Latin, or as a window on his Greek? | As Latin. | E14 |
| Latin that will not construe (*de potestatis*) | Rendered as it stands, unrepaired, with `[gr:]`. | E15, E17 |
| *gravatus pueris … id est curis* | "weighed down by children, that is, by cares". *id est curis* is Maximus's own gloss (ἤτοι ταῖς φροντίσι), not Eriugena's patch. Floss's note d carries πέδαις. | E14, E21 |
| Latin that implies a different Greek word | Rendered as his text; note says what it answers, after checking PG's *Variae lectiones*. | E18, E20 |
| An added clause | Rendered in line, no brackets; note. | E18 |
| Greek words kept in Latin (*archetypiam*) | Kept, italic, glossed once. | E24 |
| *Verbum / Sermo / ratio* | His word, each time. | E23 |
| Do notes cite Maximus's Greek? | Yes: `[gr:]`, on two tests only, naming it as Migne's. | E19, E20 |
| Do notes cite our Maximus English? | Its wording supplies the gloss; the page links to it; nothing is re-hosted. | E27 |
| Floss's NOTAE that argue from the Greek | Carried whole under E10; his Greek as he prints it; corrections stay in the note. | E21 |
| Shared glossary | Latin-first, shared where natural; the test is in E22. | E22, `GLOSSARY.md` |

---

## 6. Questions only Wilson can answer (one line each; my answer in bold)

1. Adopt Convention A (E14)? **Yes.**
2. Approve the new marker `[gr:]` and its three-place builder work (E19)? **Yes; the stints write it from day one, and the work does not ship until the builder knows it.**
3. Accept the note load (est. 120–200 `[gr:]` in the fragment, 700–1,200 in the whole version), or tighten E19 to test (1) only? **Accept both tests.**
4. *pueris*: "children" or "boys"? **Children** (it makes *id est curis* read naturally, as it does in the Latin).
5. *animus* and *mens* both "mind", *intellectus* "intellect" (he uses all three for νοῦς)? **Yes; the one place two Latin words share an English word, logged in the GLOSSARY.**
6. *Sermo* said of the Son (print edition only, am-043/045): "the Speech", or "the Word" with a note? **"the Speech", with a note at first use; decide finally when the passage is at the plate.**
7. Print edition, cols 1062–1117: reuse the web English (made from PL 122) and note PG 91's differing Latin, or translate that stretch again from PG's Latin? **Reuse; one translation, one home.**
8. Print edition apparatus: Gale's lettered notes from PG 91 throughout, or Floss's for the fragment and Gale's after? **Gale's throughout in print (Floss's are Gale's reworded; add Floss only where he says more, as at n638 c); the web keeps Floss.**
9. Print edition numbering: PG 91 prints no chapter numbers (PL's I–VIII are the fragment's only). Ambiguum numbers as editorial page furniture? **Yes; never in the text.**
10. A link on the web page from each chapter to the same Ambiguum in the Maximus English (builder work)? **Yes.**
11. The preface's ἀναλυτικὴ / *resolutio* said of the procession (note 3): crux only, or a page note? **Crux only.**
12. Citation form for PG 91, where Greek and Latin columns carry different numbers: **cite the Greek column and say so ("PG 91, col. 1069, Greek").**
13. Do E14–E28 bind E8 (Dionysius) without a second convention pilot? **Yes, with a 300-word check slice at E8's setup, because its Greek is PG 3's and its apparatus is different.**

Still owed from setup, not mine to answer: the 1193C/1194C label collision with 9184; the Gale/Mabillon banner line.

---

## 7. What was and was not verified

- **Read at the archive plate** (`patrologiaecurs113unkngoog`, corners checked on each leaf): n635 lower half and foot; n636, n637, n638 whole; n647 lower half; n648 upper half and foot. All Floss notes on those leaves were read; the eleven quoted above are transcribed from the plate.
- **Read at the PG 91 plate** (`raw/kraken/maximus-ambigua/pages/`): p. 589 Greek column, *Variae lectiones* and NOTAE (keys 72–75, Gale l–n); p. 610 Latin column, upper part.
- **Not opened:** the Google second witness (`YkVOAAAAYAAJ`). Every one-letter call above (*archiepiscopo*, *eum*, *καταφατικὴ*, *ipse*) is therefore a candidate, not a finding, under the PL 122 rule that nothing stands on the archive copy alone.
- **Floss's Greek** was read on the 1-bit archive copy. περικινηθέντα is confirmed by PG's *Variae lectiones*; ταῖς πέδαις, μετὰ τοῦ εἰκότος, ἀποτειχίζουσα, τρόπος agree with our Greek chunks; μήτρας ζόφῳ περικεχυμένης agrees with our chunk but was partly worn on the plate.
- **From OCR only, not a plate:** PG 91's Latin *eum vero* (p. 588) and *ipsi magis* (p. 610).
- **Inference, labelled as such in the notes:** every "would answer" (ὑπολειφθῇ, *vinciens*, ὀρέγω behind *dato*).
- **A note on the print base:** PG 91 key 72 on the same page gives εἴχομεν ed. Gal., and Eriugena has *habebamus* (1199B). Three agreements with ed. Gal. against Migne's text in one column. Whether Gale's Greek was itself shaped by this Latin is a question I did not look into.
