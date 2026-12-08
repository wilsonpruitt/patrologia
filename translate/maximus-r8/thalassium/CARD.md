# TRANSLATOR CARD: R8-A, the Commemoratio from Maximus's letter to the abbot Thalassius (CPG 7702), PL 129.583D-586B

Drafted 2026-12-07 (Sonnet, setup A). A LATIN-ONLY card in the R6 format: **everything in `translate/maximus-acta/CARD-LATIN.md` and the "Terms" and "Register" parts of `translate/maximus-acta/CARD.md` binds, except what this card changes.** Style: `translation-style.md` (Tier-2 register: literal, every clause, corrupt printed Latin rendered literally and logged; Pattern 7 for Migne's own misprints; "What the English translates: the plate where read" section; the Maximus/Sophronius register M1-M6 and R1-R8 carry over). Glossary: `translate/maximus-acta/GLOSSARY.md` (Section XIII first, then the inherited tables), with `translate/maximus-epistulae/GLOSSARY.md` for the Christological vocabulary.

## The piece
A short extract (554 Latin words under a three-line title) of a letter of Maximus to the abbot Thalassius, as Anastasius Bibliothecarius put it into Latin for his *Collectanea*. Maximus tells Thalassius what he has just heard "from the City" (Rome) about the Roman legates at Constantinople: they were pressed, as the price of their business (the confirmation of a pope), to subscribe a dogmatic document, put the Roman see's authority to the Constantinopolitans, declined to subscribe, promised to show the document to the pope-elect, and returned; Maximus then says the document came to him too, and that it forbade speaking of one or of two natural operations in Christ. It has **no address and no closing**: it begins mid-letter («In his et hujusmodi esse te, Pater, sciens…») and stops mid-argument. The extract's title is Anastasius's («Commemoratio quid legati Romani Constantinopoli gesserint»).
The Greek behind it is lost; you render **Migne's Latin**, not any Greek and not the TEI. Do not identify the "dogmatic document" or the pope in the English text; a P note may say «probably the *Ekthesis*» only if marked as the editor's inference, not Migne's.

## What changes against R6's Latin-only card
- **The scaffold is not OCR.** `th-001.md` is the Latin of PL 129 as the TEI (Corpus Corporum) prints it, **already read against Migne's plate on two scans** and brought to the plate in six places (the brief lists them). So there is **no OCR table of Latin misreads**; the `## OCR` section is replaced by a short `## Cruces` table (below). No `[w9284:]` fills, no tags: the Latin is a continuous text with column anchors.
- **Anchors:** `[0583D]` `[0584D]` `[0585A]` `[0585B]` `[0586A]` `[0586B]` are Migne's column+band marks; reproduce each in the English at the same sentence (the sentence in which the Latin anchor falls). `[0585A]` falls after *continentur* because the TEI keeps a hyphenated word whole; on the plate col. 585 opens with *nentur*. Keep the anchor where the file has it.
- **Italics:** Migne sets the legates' speech («Nos quidem super hoc… consistunt.») in italics. Proposal: render it **in « » with no italics** (the R6 convention for reported speech in Anastasius's letters); the coordinator may overrule.
- **Second person:** Thalassius is addressed in the singular (*te, Pater; tibi; divinitus honorate Pater*): *thou/thee*, with «Father» as printed; the legates and the Constantinopolitans speak as *we/you* (plural, to the Roman envoys: *you*).
- **Title block:** English heading in the same three-line shape (small caps for the first line is the builder's job; give it in capitals), with the italic third line; no note on «Collectanea».

## Terms (proposals; the glossary rulings bind first)
*apocrisiarii* apocrisiaries (P note on first use: the pope's representatives at Constantinople) · *dogmatica charta* dogmatic document · *motio* stir, agitation (the Greek is probably κίνησις, but the English must not say «motion» here; T note only if you think it needed) · *regia urbs* the royal city · *Urbs* (capital U) the City (= Rome; P note on first use) · *vidua… Ecclesiarum princeps mater et urbs* the see of the capital left a widow: «mother and city, the chief of the Churches» (keep the apposition; P note) · *consecrandus / sacrandus* he who is to be consecrated (the pope-elect, not named) · *sanctum mathema* NOT here (that is Theodore's letter before the extract) · *naturales operationes* natural operations (Christological: «operation», T note, per the glossary) · *una sive duae* one or two · *Deo decibilia et humana* things befitting God and things human · *petra* rock, *petrae ministri* ministers of the rock · *senior cunctarum… Ecclesiarum* the elder of all the Churches under the sun · *pontificatus provectio* promotion to the pontificate · *synodicarum editiones chartarum* the issuing of synodical documents · *Dei Verbum incarnatum* the incarnate Word of God. Scripture: none quoted.

## Cruces (the six readings; full evidence in `SETUP.md`)
Where Migne's print and the sense part, **the English follows the sense and a T note says what Migne prints**, as in `CARD.md` kind `print`; where the printed word construes, the English renders it plainly.
1. `[0584D]` **hunc venistis**: Migne prints *hunc*; *huc* (hither) is meant. English «you came hither»; T note.
2. `[0585B]` **indicaverit**: Migne prints it; it construes («if he shall have declared this to be sound»). No note needed; log.
3. `[0585B]` **praeest?** («presides over all»): clean (the TEI's *pravest* was a digitization error).
4. `[0586A]` **ad horum summo principatu**: Migne prints *ad*; *ab* is meant (it answers *tam a conciliis et apostolis, quam…*). English «from the supreme headship of these»; T note.
5. `[0586B]` **tacendarum**: Migne prints *tacendarum* («of things to be passed over in silence»), which fits the sense (the document forbids speaking of one or of two operations). Render it so; the TEI's *facendarum* is NOT Migne's word.
6. No comma after *subjecta* (no effect on the English).

## Your English file, exactly this shape
    title: Epistle to Thalassius (Commemoratio), 1
    ---
    [0583D] COMMEMORATION OF WHAT THE ROMAN LEGATES DID AT CONSTANTINOPLE.

    *From the letter of the holy Maximus written to the abbot Thalassius.*

    In this … [0584D] … [^1]

    ## Notes
    [^1]: T. …
    ## Cruces
    | anchor | printed | reading | kind | why |
    |---|---|---|---|---|
Notes: numbered `[^n]`, marker in the sentence it belongs to, in the same Write; kinds T (textual), S (Scripture, none expected), P (person/place/event, one line, first appearance, only where a reader would be lost). The Latin carries no foot-of-page notes (spot-checked on all four columns, two scans), so there is nothing of Migne's apparatus to translate.
Length: expect about 1.4 × the Latin (≈ 780 English words for 554 Latin).

## Report (short)
Latin words, English words, notes, the six cruces and what you did with each, the three spots you are least sure of, every term you chose (Latin → English, one line), and the treatment of the legates' italic speech.
