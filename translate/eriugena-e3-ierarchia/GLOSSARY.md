# GLOSSARY: E3, Eriugena, *Expositiones super Ierarchiam caelestem* (text 9180)

Harmonised 2026-12-08 from the round-1 TERMS tables (stints A 0000–0004, B 0005–0009, C 0010–0014). **This file BINDS stints D–G.**
Round 1's English was brought into line with it; the changes are listed per chunk in `RUN.md` § Harmonisation.

**Order of authority:** `translation-style.md` E1–E13 (E4's fixed vocabulary first), then E23 (λόγος), then this table.
Where the sister work **9181** (*Expositiones super Ierarchiam ecclesiasticam*, `src/english/9181/`) has the word, 9181 is followed
and cited. Where it does not, the cited sources are E1 (21405, `translate/eriugena-e1-mystica/BLIND-FIXES.md`) and E6 (9183,
`translate/eriugena-versio-ambiguorum/GLOSSARY.md`). A word with two senses keeps two renderings, **each with its test** (the model
is E6 GLOSSARY §8 *absolutus*). ⚑ marks a row where the stints disagreed: the ruling stands, and round 1 was changed to it.

**Floss's VL layer (coordinator ruling, 2026-12-08).** A Floss note is **`vl-prose`** (Latin `[vl: n+ | …]`, plus a translated English
`[nt:]` at the same point) when it SAYS something:
- the codex-B correctors' (B, B\*, B\*\*, "recens manus") marginal **sentences and questions**, including summary or cross-reference
  sentences (*quod similitudines … fiunt ministerio angelorum*, *utrum angeli habeant corpora*, *De quo agitur in libro sequenti, qui est de …*);
- Floss's **spelled-out verb notes**, abbreviated or not: *addidi / add. ex conj.*, *supplevi*, *supple*, *fortasse legendum*, *quod sensu caret*,
  *ita ut legendum sit*, and a sentence describing erasures or marks (*punct. indicat, ex delendum esse*; *quae vox ita scripta est, ut …*).

It stays **`vl`** (Latin only, nothing in the English) when it is:
- a bare reading, omission or correction;
- a collation formula: *Sic C*, *Corr.*, *Conj.*/*Emend.* with nothing more, *Ex vers.*, *om. text. graec. et versio*, *sic ubique*;
- the parenthetical hand formula **"(punct. B\* adj. videtur)"** / **"(rad. delevisse videtur B\*)"**;
- a **word gloss**, including one with a copula (*i. e. thearchiae*, *epygrama est i. e. superscriptio*);
- a **heading or rubric** in *De …* form (*De motu patris*, *De prophetica visione … et quare sic fit revelatio*, *De superbia laudabili*);
- a corrector's tag that only repeats the verse in the text (*Ego sum vermis et non homo*).

**Rounds 2–3 clarifications (2026-12-08), applied to D–G:**
- A correction reported as marks (*B\* voci* quae *puncta subj., et supra scr.* per; *punct. insignivit et ad marg. adscr.*) is a bare correction: **`vl`**. It becomes **`vl-prose`** only when Floss adds a clause that interprets it (*ut legas …*, *ita ut legendum sit*, *falso huc inserenda esse indicavit*, *uno hoc loco excepto*).
- A collation against the Greek or the version (*in Graeco* Θεός *deest*; *in textu graeco legis* …; *extat in versione*) is a formula: **`vl`**. *versio habet … quae cum textu graeco ad verbum conveniunt* argues, so it is `vl-prose`.
- A *De* heading that goes on to assert (*De justificatione impii, quod exigitur gratia …*) is `vl-prose`, with the *Quod …* sentences; one that only names a topic stays `vl`.
- An *i. e.* gloss offering alternative glosses (*i. e. singillatim vel ut expressius dicatur unam uni …*) is still a word gloss: `vl`. One that gives a reason (*… quia ierarchia visibilibus figuris utitur …*) is `vl-prose`.
- Floss's *forte* / *Forte leg.* / *Exspectes* / *supervacaneum esse videtur* are proposals: `vl-prose`, even when short (*Sic AB, forte* ut).

⚠ An anchor must be unique **in the whole work**, not only in the stint's range. The injector searches every chunk, so a short
phrase that recurs later in the work is skipped as ambiguous (n101 ¹³ *Qua autem ratione* recurs at 0238A). Take enough left context to
make the anchor unique.

| Latin | English | test / note | source |
|---|---|---|---|
| ierarchia, ierarcha; ἱεραρχία | hierarchy, hierarch; Greek kept where printed | Floss's spelling stays in the Latin | E4; 9181 |
| specialis / generalis ierarchia | special / general hierarchy | | C 0173B |
| episcopatus · pontificatus | episcopate · pontificate | | A; C; 9181 *ierarcha* |
| theophania (θεοφανία) | theophany | lower case unless Migne prints a capital (0165C *Theophaniae* → Theophany) | E4 |
| theoria | *theoria*, italic | *contemplatio* = contemplation | E4; 9181 |
| contemplatio · speculatio · contuitus | contemplation · speculation · gaze | | E4; B; C |
| deificatio / deificare; θέωσις | deification / deify; Greek kept | never "divinization", never "theosis" | E4 |
| symbolum · sacramentum · mysterium · figura | symbol · sacrament · mystery · figure | never "sign" for *symbolum* | E4; 9181 |
| superessentialis, -iter; superessentialitas | superessential, -ly; superessentiality | | E1 brief; E4 |
| humanatio / humanatus | humanation / humanated | apart from *inhumanatio* and *incarnatio* | E4 |
| anagoge · anagogicus · anagogice | anagoge · anagogic · anagogically | | A; B; C agree |
| deiformis | deiform | never "godlike" | E6 §1 |
| intellectualis · intelligibilis (-iter) | intellectual · intelligible (-ly) | kept apart everywhere | A; B; C agree; 9181 *intelligibiliter* |
| ⚑ intellectus (1) | **intellect(s)** | names a **mind**: the faculty (*solo intellectu*, *super omnem sensum et intellectum*), or the minds that are the heavenly beings. This includes the plural **beings that the symbols figure** (*divini / sancti / supermundani / veri intellectus*, *symbola sanctorum intellectuum*, *ipsis intellectibus per eam significatis*) | E4; B 0006 (*ipsis intellectibus, quorum symbola sunt*) |
| ⚑ intellectus (2) | **understanding** | names the **sense of a text, letter, symbol or sacrament** (*litterae intellectus*, *spiritualis / mysticus intellectus*, *aperitur intellectus*, *nullum augent intellectum*, *paupertas intellectus*). Also what the Thrones *receive* (0014 *divinorum intellectuum receptiones*) | E4 |
| mens · animus | mind · mind | both "mind" (E6 has the same question open for Wilson). *animi caelestes / divini* "heavenly / divine minds" | E6 §4; B; C |
| anima | soul | | E6 §1 |
| ⚑ virtus (1) | **power(s)** | a heavenly being or beings (*caelestes virtutes* "heavenly powers"); the Lord's mighty works (*virtutes, quas Dominus peregit*, 0142C, 0167B); an efficacy or capacity (*gnostica virtus* "gnostic power", *virtus discretionis*). ⚑ **Also the Virtues passage, 0196B–0197A** (ruled rounds 2–3): the order's name is expounded from Dionysius's δύναμις, so *virtus* there is "power" (*superessentialem et potentificam virtutem* "the superessential and power-making power", *virtuti similem* "like to power", *virtutis datricem* "giver of power"), the order alone is "Virtues", and Eriugena's coinage *virtutiformis* stays "virtutiform". Ch. XI (0228–0230) does the same: the shared name of all the orders is "powers" | E4; F ch. XI; D changed |
| ⚑ virtus (2) | **virtue(s)** | moral virtue, opposite *vitia*; the native potency of a natural thing (the mustard seed's *virtus*, 0150C) | E4; A 0139A; B |
| ⚑ virtus (3) | **Virtues** | **only** as the NAME of the fifth order, in a list of the orders or of the middle hierarchy | 9183 Col 1:16; the orders' row below |
| potestas | authority; **Powers** as the name of the sixth order | 9183 has *potestas* (Eph 1:21) "authority" and *Potestates* (Col 1:16) "Powers" | E6 §8 |
| ⚑ the nine orders | Seraphim · Cherubim · Thrones · Dominations · Virtues · Powers · Principalities · Archangels · Angels | capitals when the order is named. *principatus* is "principalities" for the order and "principate" for *sacer principatus* (the calque of ἱεραρχία). Floss's forms (*Cherubin*) stay in the Latin | 9181 cruces (*principatus*); 9183 0003 (Col 1:16) |
| angelicus / angelus | angelic / angel | | |
| ⚑ similitudo | **likeness**; pl. likenesses | everywhere, including *dissimilis similitudo* "dissimilar likeness" and *typica similitudo* "a typical likeness". Never "similitude". *assimilatio* stays "assimilation" | 9181 0265D; 9176, 9183, 21405, 9178 (no "similitude" anywhere in the corpus) |
| imago · imaginatio · imaginare | image · imagination · imagine | | B; C |
| ⚑ species (1) | **sight** | **only** *per speciem* set against *per fidem*, faith against sight (0140C, 0167D) | E4 |
| ⚑ species (2) | **species** | every other use: logical kind (*genera et species*), and the visible form a creature or symbol bears (*in specie aquilarum*, *in specie vermis*, *leonis speciem*, *clarissima species … Theophaniae*). Never "appearance": *apparitio* and *aspectus* need English words of their own | E6 §2 (*species* "species"); A; B |
| forma · figura · figuratio · formatio / reformatio · effigies | form · figure · figuration · formation / re-formation · effigy | | B; C |
| figmentum · descriptio · compositio | figment · description · composition | | B |
| phantasia · phantasma · phantastice | phantasy · phantasm · phantastically | | A; B |
| essentia · substantia · subsistentia | essence · substance · subsistence | | E4; B; C |
| Deitas · Divinitas | Deity · Divinity | kept apart | B |
| θεαρχία · thearchicus | Greek kept · thearchic | | B |
| ⚑ scientia · notitia · cognitio | knowledge · **notion** · cognition | three words kept apart (0174B *in notitia, hoc est, in scientia*). ⚑ **Exception:** *notitia* in an idiom of coming-to-know (*in notitiam descendere / venire*, *ad notitiam*) is "knowledge" | E6 §1 (*notitia* "notion", RULED); E1 F1 (*ad communem notitiam* "common knowledge") |
| ⚑ claritas | clarity | Eriugena's word for φωτοδοσία at 0133C; he discusses the choice | 9181 0267A; A |
| ⚑ luculentia · luculentus · luculenter | **brilliance** · brilliant · (adverb) clearly | his other word for φωτοδοσία (0139B). The noun pairs with the adjective, and "brightness" is kept free | C; A changed |
| lumen · lux · illuminatio · illuminare | light · light · illumination · illuminate | **never "illumine"** (F's range had drifted; 18 sites fixed) | A; R3 |
| purgatio · illuminatio · perfectio; purgare · illuminare · perficere · erudire | purgation · illumination · perfection; purge · illuminate · perfect · instruct | the hierarchic triad; *purgativus* "purgative". "cleanse" is reserved for *mundare* (0148B) | A; B; C agree |
| ordo · dispositio · ordinatio | order · disposition · ordering | | A; B |
| ratio | reason; "account" only in *rationem reddere* | never "principle" | E23 |
| operatio · actio | operation · action | | E6 §2 |
| ⚑ Verbum · verbum · sermo | the Word (the Son, capital) · word · **speech** | *sermo* is "speech" where it is an utterance (0131A *sermo ejus*, Jn 14:24), and "discourse" where it is a treatise or a speaker's argument (*convertit sermonem*, *Dux sermonis*, *hunc sermonem lecturi*) | E23; E1 brief (*verbum*); E1 TERMS |
| ⚑ eloquia (divina, sacra) | **oracles** | the Scriptures as Dionysius's τὰ λόγια. Never "utterances" | 21405 (E1) 0000–0002; B |
| theologia · theologus | theology · theologian | for the Psalmist and James alike | A; B; C agree |
| ⚑ theosophi | **theosophers** | *divini sapientes* "the divine wise men" is a different phrase and keeps its own words | C |
| practica · physica · Theologia | practice · physics · Theology | the Maximian three stages, capital as printed | C 0166A |
| gnosticus | gnostic | | B; C |
| ⚑ substitutio · substituere | **establishment** · establish | the founding of a thing in being; never "substitution". *conditio* "condition", *creatio* "creation" | A 0127–0128 (×8); B 0157C changed |
| ⚑ adunatio · coadunatio · adunare | **unification** · co-unification · **make one** (passive "be made one") | *unificus / unificare* "unifying / unify" is a different word, and no Latin has "unification" as its own English | A; C changed (9183 has *adunare* "unite": E6 only) |
| simplus · simplicare | simple · make simple | | A |
| contemperantia | tempering together | | A |
| ⚑ manuductio · manuducere | **manuduction** · lead by the hand | one Latin noun, one English noun (a calque, like *humanatio*) | B 0151A; A changed |
| reductio · revocatio | reduction · recall | | B; C |
| proportio · analogia | proportion · analogy | | A; B |
| velamen · circumvelare · peripetesmata (Latinised) | veil · veil round · coverings | | A |
| datio · donatio · datum · donum | giving · gift · thing given · gift | the Jas 1:17 distinction (0127B–C) | A |
| arbitrari · arbitrans | reckon · reckoning | the lemma's governing verb, constant | A |
| disciplinae liberales | liberal disciplines | | A |
| τελετάρχις ἱεροθεσία; *teletarchicum* (Latin letters) | Greek kept; teletarchic | *sacrorum positio* "placing of sacred things" | A |
| ⚑ hostia | **sacrifice** | Eriugena's etymology turns on it (0137C, 0175–0176). Never "victim" (*victima*), never "host" | C; A 0137C changed |
| eucharistia | eucharist | lower case, as printed | A; 9181 |
| ⚑ archistrategus | archistrategus, pl. archistrategi (roman) | kept because Eriugena etymologises it (Ἀρχιστρατηγός in Greek) | B 0145C |
| supermundanus / supermundalis · supercaelestis | supermundane · supercelestial | | B |
| passibilis · passibilitas · passibiliter | passible · passibility · passibly | | B; C |
| absolutus | absolute (bare predicate) · loosed (with an ablative of separation) | never "absolved" | E6 §8; E1 F20 |
| ⚑ mitis · immitis | meek · unmeek | one pair, because the argument turns on *Beati mites* against *immitem quietem* (0161B–C) | C |
| quies · quietudo | repose · quietude | | C |
| furor · ira | fury · wrath | | C; E6 §2 *furor* |
| concupiscentia · concupiscibile · desiderium | concupiscence · the concupiscible · desire | kept apart. E6 has *concupiscentia* "desire" because it shares the Maximus English; here the pair with *concupiscibile* decides | C 0161C–0162B |
| rationabilis · irrationabilis · rationabilitas | rational · irrational · rationality | | C |
| insensualitas · inconversibilis | insensibility · inconvertible | | C |
| depulsio · intentio · negatio · affirmatio | depulsion · intention · negation · affirmation | the Greek ἀποφάσεις / καταφάσεις kept | B 0155B |
| resonantiae · resultationes | resonances · reboundings | | C 0164C |
| agalma | *agalma*, kept | the passage etymologises it | C |
| angulositas · angularitas | angulosity · angularity | | C |
| pardalis · ursa · pantheri | leopard · she-bear · *pantheri* (kept) | | C |
| suggestum · sedile | platform · seat | | C |
| deiferus · deigerus · deivida | God-bearing · God-carrying · the deivid (coinage kept) | | C; E6 §8 *deiferus* |
| poetria · aenigma | a kind of poetry · enigma | | B |
| Judaei perfidi | the faithless Jews | | E4 |
| hoc est · id est · videlicet · scilicet | that is, | FIX-RULINGS 1. **Exceptions, "namely":** (a) where it follows a copula and names the predicate (0150D *causam esse, nostram videlicet proportionem*); (b) where *videlicet* stands inside an ablative absolute (0249C *Deo videlicet dante*); (c) *scilicet* directly before *i. e.* (0202C B\*'s note), since both cannot be "that is," | E1; R1; R3; R2 |
| subaudis / subauditur | thou understandest / it is to be understood: | | A 0139C; E1 |
| ⚑ Ac si diceret · Ac si aperte / plane diceret · Veluti diceret · Veluti aperte diceret | As if he said: · As if he openly / plainly said: · As though he said: · As though he openly said: | the adverb comes before "said". No quotation marks | E2; B (*Veluti*) |
| Notandum quod · Sequitur | It is to be noted that · There follows: | | E5; A, B, C agree |
| *Est* + infinitive (lemma) | It is … to … | Eriugena glosses the bare *Est* (*hoc est oportet*, 0164B) | C |
| *velut expressius transfertur* | as it is translated more expressly | Eriugena's notes on his own version are rendered as his | B; C |
| *J. Scotus* (in Floss's notes) | John Scotus | the banner is JOHN SCOTTUS. B\*'s *J° Scoti* stays "J°" | E1 F8 |
| Floss *om. ABC* · *addidi ex conj.* · *supplevi ex vers.* · *supple* · *fortasse legendum* · *ad fidem* | is omitted by ABC · I have added it by conjecture · I have supplied it from the version · supply · perhaps one should read · on the authority of | inside a `[nt:]` | B; C |
| B\* / B\*\* / B / *recens manus in B* + *marg. adscr.* | "The second hand of codex B writes in the margin: *…*" / "The third hand …" / "Codex B writes …" / "A recent hand in codex B writes …" | the lead formula of a `[nt:]` whose WHOLE content is a marginal sentence. Inside a longer Floss note the sigla stay as printed ("B\* writes in the margin *…*") | B; C |

## Rounds 2–3 additions (stints D–G, harmonised 2026-12-08)

Every ⚑ term from the D–G TERMS tables, with the ruling. D–G's English was conformed to it (list in `RUN.md` § Harmonisation (rounds 2–3)).
**General rule for the coinages:** a Latin word that is a Greek compound in Latin letters (*-archia*, *-doch-*) or a Latin calque on one (*-ficus*, *-formis*, *super-*, *-ivus*) is carried as an English calque of the same shape, the way *deiformis* is "deiform" and *humanatio* "humanation". Greek printed in Greek stays Greek. A word Eriugena glosses keeps its gloss rendered as his.

| Latin | English | test / note | source |
|---|---|---|---|
| thearchia · kyriarchia · exusiarchia · theletarchia · taxiarchia | thearchy · kyriarchy · exusiarchy · theletarchy · taxiarchy | Latin letters → "-archy" calque; θεαρχία in Greek stays Greek (row above). *taxiarches* "taxiarches", *taxis* "taxis" kept | D; E; F |
| teletarchis · teletarchia · teletarchicus · ⚑ teletharchicus · theletarchicus | teletarchis · teletarchia · teletarchic · **teletharchic** · **theletarchic** | Floss prints three spellings; each keeps its own English (they are not corrected toward one another: E11). *theletarcis* (B\*, 0004) belongs with *theletarchicus* | A; E; F |
| ⚑ theodochus | **theodoch** | Latin-letter Greek (θεοδόχος) kept as a coinage. *susceptorius (Dei)* "God-receptive" is a different word | D; F |
| ⚑ monas · enas | *monas* · *enas* (italic, as words discussed); **monad · henad** (predicated) | the test is whether the word is mentioned or used | D |
| ⚑ supercollocare · superfirmatus · superponere · superordinatus · superpositus, -e | **superplace** · superfirmed · superpose · superordinated · superposed, superposedly | *collocatio* "placing" | D; F; G |
| ⚑ superprincipalis · principativus · princificus · eductivus | superprincipal · principative · princific · eductive | | E; F |
| ⚑ substantificus · potentificus · deificus · unificus / unificare | substance-making · **power-making** · deific · **unifying** / unify | *unificus* follows the round-1 row ("unifying", never "unific"; D changed). *potentificus* keeps "power-making" because Dionysius's δυναμοποιὸς δύναμις really is "power-making power" | A; D; G; round-1 row |
| ⚑ virtutiformis · ⚑ humaniformis · igniformis | virtutiform · **humaniform** · **igniform** | *-formis* → "-form", like *deiformis*; G changed from "human-formed", "fire-formed" | D; G changed |
| ⚑ Principes (the order, ch. IX title and lemmata) | **Princes** | kept apart from *Principatus* "Principalities" (order) / "principate" (otherwise), because the text has both side by side (B\*'s *de principibus et principatibus*) | E |
| ⚑ Seraphim · Cherubim (singular use) | **a Seraphim**, **one Cherubim** | never "Seraph", "Cherub": the Latin uses the plural form for one | F; G |
| orders named in a lower-case list (*ierarchia virtutum, potestatum, et dominationum*; *thronus thronum, virtus virtutem …*) | capitals: Virtues, Powers, Dominations; a Throne, a Virtue … | the order row's "capitals when the order is named" holds even where Migne prints lower case | F 0024 changed |
| ⚑ intuitus · contuitus · respectus · aspectus | **look** · gaze · **regard** · aspect | four words kept apart. E had "regard" for *intuitus* (0022); G has "regard" for *respectus* (0032), so *intuitus* became "look" | E changed; G |
| ⚑ speculamen · speculatio | **spectacle** · speculation | kept apart (D 0018). E 0019 and G 0033 changed (the latter had "contemplations" in a lemma) | D |
| ⚑ conditus (*universitas condita*, *natura condita*) · conditor | **founded** · **founder** | keeps "establish" for *substitutio*, "create" for *creare*. D 0017 changed ("established" → "founded") | E; F; G |
| dissimilitudo · dissimilis | **dissimilitude** · dissimilar | as round 1 (0007, 0012, 0013) throughout; the ban on "similitude" is for *similitudo* only. G 0033 "unlikenesses" changed | round 1; D |
| ⚑ apparitio · superapparitio | appearance · **super-appearance** | F 0028 "super-appearing" changed | D 0015; F |
| claritas | clarity | (row above) applied in D–G: F 0024, 0028 "brightness" changed | round-1 row |
| ⚑ manifestativus · manifestivus · manifestator | manifestative · manifestive · manifester | both adjectives printed; kept apart | E; F |
| ⚑ communicativus, -e · distributivus · ⚑ exercitativus · custoditivus · sessivus | communicative, -ly · distributive · exercising · guarding / guardian (of) · sessive | | E; F; G |
| ⚑ praeoperatrix · praeoperari · anteperfectus · superconsummativus · superincognitissimus | pre-operating · pre-operate · anteperfect · superconsummative · most super-unknown | | C; F |
| ⚑ superexpansus · superextentus · fontalis | superexpanded · superextended · fontal | | E |
| ⚑ incasualis · intransmutabilis · specialitas | unfalling · untransmutable · speciality | | D |
| ⚑ formositas · decor · deiformosissimus | shapeliness · comeliness · most deiform-beautiful | | D |
| ⚑ negotiatio · fusio · praeventa · pontificata | business · outpouring · anticipated · pontificated | *pontificata*: Eriugena's "more unusual" rendering of *sanctificata*, carried as his | D; F |
| ⚑ cognominatio · nominatio · univocatio · aequivocus | cognomination · nomination · univocation · equivocal | | D–G agree |
| ⚑ corrationabiliter · conversibiliter · subjecte / subdite | co-reasonably · convertibly · subjectly | | E; G |
| ⚑ sublimare · restitutorius · viritim | sublimate · restoring · man by man | | F |
| ⚑ diagnosticus · analytice / analytica · resolutio · reseratio | diagnostic · analytically / analytic · resolution · unlocking | ἀναλυτικὴ Greek kept | G |
| ⚑ sociabilis processio · conformare / conformatio · tectonicus | sociable procession · conform / conformation · tectonic | Eriugena's gloss *fabricativus* "building" | G |
| ⚑ organa · vasa · amictus · zona · virga · secures · tela · dolatilia arma | instruments · vessels · garments · girdle · rod · axes · spears · hewing weapons | | E; G |
| ⚑ podere · perizomata · femoralia · succinctoria | podere · perizomata · breeches · girdles | | E |
| ⚑ metalepsis · amphibolia | metalepsis · amphibology | | E; G |
| ⚑ humanitas (*divina et paterna*, for φιλανθρωπία) | humanity | literal, as Eriugena glosses it with *clementia* | E |
| ⚑ filietas | filiation | Floss's spelling of *filiatio*, no marker | E |
| ⚑ εὐπάθεια · κακοπάθεια · εὐεργεσία · εὐλάβεια | Greek kept; Eriugena's Latin glosses rendered as his | | D; E |
| *Ordo verborum* · *Ordo dictionum* · *Ordo (simul) et sensus* · *ordo et intellectus verborum* | The order of the words: · The order of the words: · The order and the sense (together): · The order and understanding of the words: | *dictio* is the grammarians' "word" | E; F; G |
| *subaudi* · *subaudis* / *ut subaudias* · *subauditur* / *subaudiatur* · *a superioribus subauditur* | understand: · thou understandest: / so that thou understandest: · it is to be understood: · from the preceding it is to be understood: | D 0018 *subaudis* "understand:" changed | D–G |
| *Tanquam (si) diceret* | As though he said: | with *Veluti diceret* | F |
| ⚑ *Explicit* | *Here it ends* | the closing banner | G |
| Floss *Exspectes* | One would expect | inside a `[nt:]` (vl-prose) | F |


## Round 4 additions (blind-read fixes R1–R3, merged by the consolidator 2026-12-08)

Merged from the three `## GLOSSARY proposals` (coordinator accepts them). Two existing rows were amended in place (*illuminare* "never 'illumine'"; *videlicet* exceptions). Conflicts and open questions are listed at the foot, unresolved.

| Latin | English | test / note | source |
|---|---|---|---|
| obtutus | **beholding(s)** | kept apart from *contuitus* "gaze", *intuitus* "look", *respectus* "regard", *aspectus* "aspect" (0133B, 0159C) | R1 F17 |
| vacillare · titubare | waver · falter | 0133B *vacillantis*; 0133D *non titubantibus* "unfaltering" | R1 F17 |
| *a superioribus* in every formula (*subauditur, subaudis, subditur, aperitur intellectus*) | **from the preceding** | extends the *a superioribus subauditur* row; 0000–0011 had "from above" and now conform | R1 F22, F31 |
| *a superioribus subditur* | it is supplied from the preceding: | *subditur* is not *subauditur* (0139A) | R1 F22 |
| coadunare | **co-unify (to)** (dative) | pairs with *coadunatio* "co-unification"; *adunare* keeps "make one". 0167C; 0031 ×7 (0254C–0255A) | R1; R3 |
| paradigma | paradigm | 0129B, 0153B, 0167A | R1 F39 |
| intimus | inmost | 0128B, 0129B, 0143B, 0169A | R1 F5 |
| *velut significantius transfertur* · *velut expresse transfertur* | as it is translated more significantly · as it is translated expressly | the shape of the *velut expressius* row, by degree of the adverb | R1 F41, F42 |
| conficere (the eucharist, *ex materia*) | make | 0140B. *conficiuntur* of chrism/incense (0139B) stays "performed" | R1 F26 |
| *aestimare* · *aestimandum* | **esteem** · to be esteemed | kept apart from *arbitrari* "reckon", which stands beside it (0199B). Applied 0015, 0018–0021 | R2 F51; D |
| *medietas* · *immedietas* | **mediacy** · immediacy | the pair the work sets against each other (0188B); "mediation" sits next to *mediator*. 0016, 0019, 0021 | R2 F50 |
| *piissimus* · *sanctissimus* · *valde laudabilis* | **most pious** · most holy · very praiseworthy | 0191D–0193A (×4) | R2 F35 |
| *traductio* · *traducere* | **leading-across** · lead across | Eriugena glosses *traductione* with *manuductione* (0201A); 0200B, 0200D | R2 F54 |
| *praecipere* · *praeesse* | **command** · preside (over) | 0214B–C (s70–71) | R2 F69 |
| *obnoxius* · *noxius* | guilty · **culpable** | 0201B play on the two words | R2 F55 |
| *potestas* (plural, generic) | authorities | 0197C *potestates facit* / *potestatum princeps*: "Powers" only where the order is named | R2 F48 |
| *numerus* (of the orders: *in numeris*, *essentialibus numeris*) | **number(s)** | never "rank" (0234A, 0234B) | R3 |
| *conspectivus* | **conspective** | coinage rule (0259B) | R3 |
| *reponere* · *referre* | **lay back** · refer | kept apart wherever Eriugena glosses one by the other (0242C–D; 0247C–D, 0248A) | R3 |

### Open: conflicts and questions for Wilson / the coordinator (NOT resolved by the consolidator)
1. ***sacrificium* vs *hostia*:** both are "sacrifice" at 0175A–0176A (R2 F14: *hostia* is fixed by the etymology row; if *sacrificium* needs its own English, "offering"? is the coordinator's choice).
2. ***existimare*:** R2 notes it is "reckon" at 0170D–0171A (x2) and "deem" at 0179C, 0182C, colliding with *arbitrari* "reckon". Left unchanged; no row decided.
3. ***infimitas* vs *humilitas*:** both "lowliness" at 0177C (s10, s11). R2 suggests "lowness?" for *infimitas*. Not changed.
4. ***aestimamus* at 0012 s12:** is "judge" (stint C); the new *aestimare* "esteem" row would conform it. Not changed.
5. ***concupiscere* (0245C):** R3 asks whether it wants "covet" or "desire"; left "desire". With the existing row (*concupiscentia* "concupiscence", *concupiscibile*, *desiderium* "desire") this puts the verb and *desiderium* on one English.
6. ***videlicet* exceptions:** R1 proposed "namely" after a copula naming the predicate; R3 proposed it inside an ablative absolute; R2 (0202C) uses it for *scilicet* before *i. e.* These are three different exceptions, all entered in the amended row; not strictly contradictory, but one general test ("where 'that is,' would not construe") might replace the list.
7. **R1's "extend row 173" vs R3/F's "so that thou understandest":** row 173 (*ut subaudias* "so that thou understandest:") stands; R3 only drops F's stale TERMS row, which departs from the *subaudis* "thou understandest:" row at 121. Not a conflict in the GLOSSARY, noted for completeness.
