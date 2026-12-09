# Cruces, stint S2: 9184 Eriugena, *Versio operum S. Dionysii*, chunks 0010–0013 (PL 122.1059C–1070C, *Celestial Hierarchy* chapters XI–XV to the explicit)

Stint S2, 2026-12-09. I read leaves n568 to n573 at the plate, corners first, on archive `patrologiaecurs113unkngoog`. Google Princeton `YkVOAAAAYAAJ` was the second witness on every leaf (PA1059 to PA1069) and at every one-letter site.

- Apparatus rows: `translate/eriugena-versio-dionysii/reports/S2-PLATE-NOTES.tsv` has 36 rows, all for n569 to n572. The n568 rows are S1b's and the n573 rows are S3's; both sets are already in `data/plate-notes/9184.tsv` and are placed here, not re-collected.
- Patches: `reports/S2-PENDING-TEI-PATCHES.md`.
- Plate reads: `reports/S2-PLATE-READS.json`.

## A. Plate against our TEI (E11, E12)

| col | our TEI | plate | English | action |
|---|---|---|---|---|
| 1060B | *relinquuntur ultima.* | *ultimi*, both copies (the *t* is broken on the archive copy) | "the last are left behind" | patch proposed |
| 1065C | *ignis pro rietatem* | the same on both copies: *pro*, then a dropped or worn sort, then *rietatem*; the *p* is missing on the plate | "the property … of fire" (sense, E12) | no patch: the plate's own error |
| 1067D | *angustae libertatem* | *angustae*, both copies | "freedom of the strait" (the Greek στενοχωρίας and the E3 lemma "freedom from straits" point to *angustiae*) | none; crux |
| 1067D | *oppositionem* | *oppositionem*, both copies | "opposition", with a `[gr:]` (Greek προσθήκην; the E3 lemma has *appositionem*) | none |
| 1068B | *aëris* | *aëris* with the diaeresis (archive; the Princeton copy is too faint) | "of air", with a `[gr:]` (Greek χαλκοῦ "bronze"; *aeris* without the diaeresis would be "of bronze") | none |
| 1068C | *transeundem in sanctam rescrationem* | *transeundum … reserationem*, both copies | "we must pass over into the holy unlocking" | patch proposed |
| 1070A | *ut ait theologus, .* | the Hebrew הגלגל (pointed), then keys 4 and c | "as the theologian says, הגלגל." | patch proposed (restores the word; S3's two anchors move with it) |
| 1070B | *fecimus memoriam: respondemus* | *memoriam ? respon-*, both copies | question mark kept | patch proposed |

The text was collated letter by letter against chunks 0010–0013 on every leaf, and no other difference was found. These readings were confirmed at the plate: *Participatae* (1059C), *innumeris* (1061A), *Ipsa aqua* (1062B), *taxiarchiae* (1062A), *Ierarchiis* (1062C), *Et sedere vidit* (1062D), *multificum* and *subtus facies* (1063B), *seipsum movens* (1064B), *visibilibus* (1065D), *sunt, fiunt ad actionem propriam* (1066A), *rubeas auriforme* (1068C) and *inque ea* (1069C). The chapter heads XI–XV match the plate. The explicit prints as run-in italic prose, in two sentences, and the English keeps it as one italic run.

## B. Floss's apparatus: sites that need a human call

1. **n571 VL 7** (1066B): the siglum prints **DH** on both copies. The inventory suspected BH. D is not among the sigla S1a recorded. It is carried as printed.
2. **n571 VL 8** (1066B): the foot prints *continuate*, not *continuatae*, on both copies. Carried as printed.
3. **n572 VL 2** (1067C): the foot reads *rectacque* on both copies at 1-bit resolution. A variant must differ from the text's *rectaque*, so it is recorded as *rectaeque* (e and c are indistinct in this italic). Please confirm at higher resolution.
4. **n572 NOTA d** (1067D): the note runs into the right column with no letter of its own (*Apoc. XXI; Apoc. III; Zach. VIII.*), as the inventory says. One row is recorded. *Ezech. XXXXI* is carried as printed and rendered "Ezekiel 41".
5. **n573 NOTA d** (1070A): *Luc. XVI.* The text is the joy over the finding of the lost, which is Luke 15. Carried as printed, "Luke 16" (§ R1, "Floss's slips carried as printed").
6. **n573 VL 4** (S3's row): *Conj.; codd. et textus graec. γελ γελ γελ.* is a judgement that the Hebrew in the text is a conjecture, which reads as `vl-prose` under § R1 ("Floss's judgements"). S3 recorded it as `vl`, so it has no English. If it is reclassed, I propose this `[nt:]`: "A conjecture; the codices and the Greek text have γελ γελ γελ." On the plate, the keys print in the order 4, c after the Hebrew. The TEI and the injected chunk have c before 4.
7. **n573 VL 8** (1069D) belongs to S3's chunk 0014 and is not touched here.

## C. `[gr:]` notes (41), with the PG 3 column of the Greek

| EN col | Latin | Migne's Greek (PG 3) | kind |
|---|---|---|---|
| 1059C | *Participatae … extremae* | ἀμέθεκτοι … τελευταῖαι (284C) | polarity |
| 1060B | *Media … et proportionali* | μερικῆς καὶ ἀναλόγου (292C) | different assertion |
| 1060B | *attente* | προσεχῶς (292D) | different assertion |
| 1061A | *a theologis* | πρὸς ἕνα τῶν θεολόγων (300B) | different assertion |
| 1061A | *innumeris* | ἐνάριθμος (300B) | different assertion |
| 1061A | *igneam et caelestem* | πρηστήριον (300B–C) | addition |
| 1061D | *nullum … primitivae operationis vestigium* | ἢ οὐδὲν ἢ ἀμυδρόν τι τῆς ἐκπυρωτικῆς (301B) | different assertion |
| 1061D | *quae non sunt cognata* | ταῖς συγγενέσι (301B) | negation in the Latin |
| 1062B | *Ipsa aqua nonne …?* | … διαφοιτῶντος θείου φωτός (301D) | test 2 |
| 1062B | *deiformiter et Deo simile* | prints θέσει δὲ καὶ θεομιμήτως; app. θεοειδῶς … (S. Sc.) (301D) | apparatus |
| 1062C | *Ierarchiis* | ἱεράρχαις (304B) | different assertion |
| 1062D | *ante illuminativam … manuductionem* | πρὸς τῆς φωτιστικῆς … χειραγωγίας (304C) | different assertion |
| 1062D | (omission) | ἁπάντων καὶ αὐτῶν ὑπεραῤῥήτως ἐξῃρημένην (304C) | omission |
| 1063A | *secreta singularitate* | ἀδιαλύτου μονῆς (304C) | different assertion |
| 1063A | *Alarum vero expansa* | ἑξαπλῆς (304D) | different assertion |
| 1063B | *multificum et multiforme … intellectualis* | ἀπειρόπουν … πολυπρόσωπον … ἱερὸς (304D) | different assertion |
| 1063B | *subtus facies* | ὑπὲρ τὰ πρόσωπα (305A) | polarity |
| 1063C | *claritatis incognitae* | prints ἁγνότητος; app. ἀγνόητος M. (305B) | apparatus |
| 1063C | *perficiens* | τελετουργουμένη (305B) | voice |
| 1063C | *laudandum ignotum* | ἑνιαῖον ἄγνωστον (305C) | different assertion |
| 1064A | *ante me* | πρὸς ἐμοῦ (305D) | different assertion |
| 1064B | *seipsum movens* | prints κινῶν; app. αὐτοκινῶν M. Ch. (308A) | apparatus |
| 1064B | *aeque verum* | ἴσως τὸ ἀληθές (308B) | different assertion |
| 1064C | *prius recipientibus* | προξενούντων (308B) | different assertion |
| 1064D | *sanitate divina multae scientiae sapientificae* | ἀπειρογνώστου σοφοποιίας (321) | test 2 |
| 1065A | *tanquam inconsequentibus … reflexis* | ὡς ἀπ᾿ εἰκόνων … ἀνακάμπτωμεν (328A) | different assertion |
| 1066A | *naturae custodia* | ζωοπύρῳ θερμότητι (329B) | different assertion |
| 1066A | *circumvelatis* | ἀπερικαλύπτοις (329B) | polarity |
| 1066A | *vindicta* | ζητήσει (329C) | different assertion |
| 1066C | (no "images") | εἰκόνας ἐναρμονίους (332A) | omission |
| 1067A | *praeintellecta* | προνοούμενα (332B) | different assertion |
| 1067D | *oppositionem* | προσθήκην (333C) | different assertion |
| 1067D | *adunare* | ἁρμόσαι (333C) | **CH first-use note for *adunare*** (§ R5) |
| 1068B | *pompose* | ἀνεκπομπεύτως (336A) | polarity |
| 1068B | *excipiens sinus … evocatur* | … ἐκκαλουμένην (336B) | test 2 |
| 1068B | *aëris* | χαλκοῦ (336B) | different assertion |
| 1068C | three colours of stones | four (336C) | different assertion |
| 1068C | *pomposo amictu* | ἀνεκπομπεύτῳ περιστολῇ (336D) | polarity |
| 1068D | (no horns) | καὶ τὰ κέρατα … (337A) | omission |
| 1069B | *significativae* | ἀπεμφαινούσης (337B) | different assertion |
| 1069B | *similitudinum* | prints ὁμοταγῶν; app. ὁμοιοτήτων M. Sc. B. (337C) | apparatus |

The PG columns are given to the column and, where the source marks it, to the band. The Greek was checked by script against `src/greek/dionysius-de-caelesti-hierarchia/0011–0016.md`: every string occurs verbatim. The one exception is the lemma ἑνόω in the *adunare* note, which is the dictionary form the § R2 note form calls for. Sites considered and not fired (lexical, not a different assertion): 1060C *mirabiles* (ἱερούς), 1066A *clare* (ἀμιγῶς), *resiliens* (ἀναλλοίωτον), 1069A *nigri* (κυανῶν), *perfectiva* (διαπορθμευτικῇ), *desiderio* (added), 1070B *reformationibus* (διατυπώσεων).

## D. Translation cruces

- **1059C *Participatae enim extremae excelsissimis sunt universalibus proprietatibus*.** This follows the E3 lemma, "for the extreme are participated by the most exalted in universal properties". The Latin is plate-confirmed. The `[gr:]` gives the polarity.
- **1061A–B *ablationem*.** I give "taking-away", the plain sense, which the Greek ἀναίρεσιν agrees with. The E3 lemma has "offering". ⚑ The harmoniser should weigh whether E3's "offering" binds here.
- **1062A *supernaturalis ipsa omnis boni ornatus … taxiarchiae*.** The genitive *taxiarchiae* (plate-confirmed) leaves *supernaturalis ipsa* without a noun. As E3 does, I render it "the supernatural taxiarchy itself".
- **1062C *Non ergo … habet …?*** The Latin asks a question where the Greek reads Οὐκοῦν ("therefore"). The question is rhetorical and asserts the same thing, so it is kept as a question, with its negative, and no `[gr:]`.
- **1063C *manifestior quomodo est*.** I give "is in some way more manifest" (πώς). E3's "as it is" was not followed.
- **1065B *coadunabit*.** The subject is unexpressed; "he will … co-unify", as in E3.
- **1065C *et ipsos excelsissimos Seraphim caelitus ardentes ex cognominatione significare*.** As in E3: "and that the most exalted Seraphim themselves, burning from heaven, signify [this] from their cognomination".
- **1066A *potens simul omnium, et quaecunque in eis sunt, fiunt ad actionem propriam*.** The plate prints the comma after *sunt*. I give "and whatever things are in them come to be toward its proper action". The Greek's "leading the things in which it comes to be toward its own activity" is near enough in sense, so no `[gr:]`.
- **1067B *fer*.** I give "bring", the same English as *Fer quod restat* at 1064D (E22), here as an interjection before *aperiamus*.
- **1068B *quae excipiens sinus humidis pluviis in vitales partes evocatur*.** It does not construe as printed. The English keeps the words in order, and the `[gr:]` (test 2) shows the Greek construction.
- **1068C–D *in semet restituto itinere*.** I take it as an ablative of its own, "the journey into itself … being restored". The column anchor falls between *semet* and *restituto*.
- **1069C *Rotae … virtutem*.** The sentence has no verb. "[signify]" is supplied from the series (E15).
- **1070A הגלגל.** The English prints the Hebrew unpointed, because the plate's points cannot be read with certainty at 1-bit. The patch is pending.
- **Square brackets for supplied words in running text (E15)**, as in the harmonised 0020/0030. ⚑ S1b's 0004–0009 use parentheses for the same function, and the harmoniser should make one form.

## E. TERMS (new or confirmed in CH XI–XV)

| Latin | English | Greek behind | note |
|---|---|---|---|
| *novissimus* | newest | ἔσχατος | E3 lemmata 25 ("the newest") and the binding E3 phrases. ⚑ S1b (0004, 0007) has "last", which collides with *ultimus* "last" (E22) |
| *ultimus* · *extremus* | last · extreme | τελευταῖος · ἔσχατος | E3 |
| *adunare* | make one | ἁρμόζω, ἐφαρμόζω here | CH first-use note at 1067D (§ R5); also 1069A *adunassemus* |
| *coadunare* | co-unify | — | 1065B, E3 row 189 |
| *discretio* | — | — | the noun does not occur in CH XI–XV (only *discretivus* "discretive", *discretus* "discrete"), so no CH first-use note; still owed if a later CH stint meets it (none remain in CH) |
| *incognitus* · *ignotus* | uncognised · unknown | ἁγνότης/ἀγνόητος · ἄγνωστος | § R2-c (1063C, 1065D · 1063C, 1068A) |
| *virtus* (for ἀρετή) | virtue | ἀρετή | 1062A *divinam … virtutem*, § R2 |
| *ut virtus* | as far as power [goes] | ὅση δύναμις | 1062A, 1068C |
| *aestimo* · *arbitror* · *censeo* | esteem · reckon · judge | οἶμαι | § R4; *censeo* "judge" (E3 row 194, 1065C, 1068C) |
| *reseratio* · *resolutio* | unlocking · resolution | ἀνάπτυξις · ἀνακάθαρσις | E3 lemmata 31 |
| *dijudicatio* · *dijudicare* | dijudication · dijudicate | ἀνακάθαρσις · ἀνακαθᾶραι | |
| *speculamen* · *respectus* · *obtutus* · *conspectivus* · *intuitivus* | spectacle · regard · beholding · conspective · intuitive | θέαμα · ἀνάνευσις · ἀνάτασις · ὀπτικός · ὀπτικός | E3 lemmata 32–33 |
| *quies* | repose | λῆξις | § R4 (1067B *quietes* "reposes") |
| *sophia* | *sophia* (italic) | σοφία | E24, § R3; E3 lemma 254 has it roman ⚑ |
| *chalcus* (*Chalco*) | *chalcus* (italic) | χαλκός | E24 |
| *hypofetica* | *hypophetic* | ὑποφητικός | § R4 (1060C) |
| *imputribilis* | unrotting | ἀκήρατος | |
| *flumen* · *fluvius* | river · stream | ποταμός | E22 (1065C, 1069B · 1069B) |
| *promotus* | advance | ὀχετός | E3 lemma 236 |
| *humaniformis* | humaniform | ἀνθρωπόμορφος | E3 |
| *taxiarchia* | taxiarchy | ταξιαρχία | § R4 |
| *ordinatio* | ordering | διακόσμησις | E3 lemma 159 (1064C) |
| *universitas* | totality | ὁλότης | § R4 (1060A, 1060A) |
| *superposite* | superposedly | — | § R4 |
| *traditio* | handing down / tradition | μετάδοσις · παράδοσις | "tradition" of the oracles (1064C), "handing down" of wisdom (1062C), "handings-on" of fire (1066B) ⚑ three Englishes for three Greeks; the harmoniser may unify |
| *Explicit* | *Here it ends* | — | |

## Harmonisation R3 (2026-12-09)

Final harmoniser; GLOSSARY § R7 governs; every site is logged in `translate/eriugena-versio-dionysii/HARMONISE-R3.md`. No negation, anchor, Latin or frontmatter touched (frontmatter re-copied from the Latin twin where the coordinator asked). Lines above that this section contradicts are superseded by it.

- *sophia* italic → roman 1067B (row 116 superseded).
- *ablatio* 1061A "taking-away" → "ablation" (§ R7; E3's "offering" renders *oblationem*, a different word, so it does not bind; line 85 settled).
- *traditio* → "tradition" at 1062C and 1066B (row 127 settled: one English).
- **Removed** the *adunare* note at 1067D (rows 70, 105 superseded): CH's *adunare* note now stands at 1039B (0003), since *adunare* first occurs there.
- *novissimus* "newest" (row 103) now holds in every work.
- 0013 frontmatter re-copied; the integrator's `[nt:]` for n573 VL 4 stands (`[nt:]` +1).

## Blind fixes A (2026-12-09; `data/briefs/E8-BLIND-READ-A.md`, record `translate/eriugena-versio-dionysii/BLIND-FIXES-A.md`)
- *Est autem … invenire* (1066C), *Est autem et per aliam anagogen dijudicare* (1070A): "it is also … to …", the bracketed "[possible]" removed (F22, E3 row 124).
- 1062A *desiderantes … et praeoperatrices fieri … dignae effectae sunt*: "have been made worthy to become pre-operating" (F61; the Greek chooses, E16). 1062C *mysticam excelsissimam … scientiae*: "the mystic, most exalted [tradition] of the knowledge" (F62). 1064B *Summus autem sacerdos … ipse igitur est*: apposition kept, no supplied "is" (F63; E3's lemma at 9180/0029 stops before *ipse igitur est*, so it does not cover the construction). 1061B *statu* "standing" (ruling 3).
- Not changed: 1059C *Participatae … excelsissimis … proprietatibus* (F60; the E3 lemma governs, § R6). 0013 stamps (F64): the English's seven paragraphs each carry ⟦s1+…+s76⟧; for `align-sentences --write` (coordinator).
- `[gr:]` Greek bare (‹ › removed) in 0003–0013 (ruling 5).
