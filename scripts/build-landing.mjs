#!/usr/bin/env node
// Build the migne.app landing page + resolver data from the registries.
// Usage: node scripts/build-landing.mjs
// Emits site/index.html and site/resolver-data.json.
//
// Productionizes the approved sketch (sketch/index.html, commit 0c149a4) per
// site/landing-resolver-spec.md. The englished set is derived by scanning the
// built work pages — never hardcoded — so a landing rebuild stays correct as
// works ship.

import fs from 'node:fs';
import path from 'node:path';
import { nav } from './lib/chrome.mjs';
import { isFirstEnglishPL, loadPlStatusByIdno, badgeHtml } from './lib/first-english.mjs';

const ROOT = path.join(import.meta.dirname, '..');
const read = f => fs.readFileSync(path.join(ROOT, f), 'utf8');

// Recently Englished is editorial: newest first. Prepend when a work ships.
const RECENT = [
  // — 2026-12-27 session: the Pandect of Antiochus
  'pg/89/pandectes',
  // — 2026-12-26 session: Victorine tier D
  'pg/93/hesychius-sermones',
  'pg/93/martyrium-longini',
  'pl/41/epistola-ad-omnem-ecclesiam',
  'pl/41/epistola-ad-palchonium',
  'pl/177/sermones',
  'pl/177/miscellanea-libri-i-ii',
  'pl/175/allegoriae-in-vetus-et-novum-testamentum',
  'pl/177/excerptiones-allegoricae',
  'pl/176/de-modo-dicendi-et-meditandi',
  // — 2026-12-25 session: Victorine tier C begins
  'pl/176/de-sacramentis',
  'pl/196/in-apocalypsim-joannis',
  'pl/196/adnotationes-mysticae-in-psalmos',
  'pl/176/summa-sententiarum',
  'pl/196/benjamin-major',
  // — 2026-12-25 session: Victorine bundle B14-B18
  'pl/196/de-trinitate',
  'pl/176/eruditio-didascalica',
  'pl/196/benjamin-minor',
  'pl/196/de-emmanuele',
  'pl/176/de-arca-noe-morali',
  'pl/175/adnotationes-in-pentateuchon',
  // — 2026-12-25 session: Victorine tier B, fourth run: Richard on the state of the inner man (PL 196)
  'pl/196/de-statu-interioris-hominis',
  // — 2026-12-25 session: Victorine tier B, third run: Hugh's dialogue on the vanity of the world (PL 176)
  'pl/176/de-vanitate-mundi',
  // — 2026-12-24 session: Victorine tier B, second run: Hugh's Ark and his book for novices (PL 176)
  'pl/176/de-arca-noe-mystica',
  'pl/176/de-institutione-novitiorum',
  // — 2026-12-24 session: Victorine tier B, first run: nine short works of Hugh (PL 175, 176) and Richard (PL 196)
  'pl/176/soliloquium-de-arrha-animae',
  'pl/196/de-quatuor-gradibus-violentae-charitatis',
  'pl/176/de-laude-charitatis',
  'pl/196/de-gradibus-charitatis',
  'pl/196/de-potestate-ligandi-et-solvendi',
  'pl/175/de-v-septenis',
  'pl/176/de-amore-sponsi-ad-sponsam',
  'pl/176/de-artificio-meditandi',
  'pl/196/de-differentia-peccati-mortalis-et-venialis',
  // — 2026-12-24 session: Eriugena's Periphyseon, Book V, PL 122.859D–1022D (piece 90015 of 9177), the last
  'pl/122/de-divisione-naturae-liber-v',
  // — 2026-12-24 session: Eriugena's Periphyseon, Book IV, PL 122.741C–860C (piece 90014 of 9177)
  'pl/122/de-divisione-naturae-liber-iv',
  // — 2026-12-24 session: Eriugena's Periphyseon, Book III, PL 122.619–742B (piece 90013 of 9177)
  'pl/122/de-divisione-naturae-liber-iii',
  // — 2026-12-23 session: Eriugena's Periphyseon, Book II, PL 122.523D–620A (piece 90012 of 9177)
  'pl/122/de-divisione-naturae-liber-ii',
  // — 2026-12-23 session: Eriugena's Periphyseon, Book I, PL 122.439–524B (piece 90011 of 9177)
  'pl/122/de-divisione-naturae-liber-i',
  // — 2026-12-23 session: Boethius, On Music, PL 63.1167C–1300B (7748), five books, with Glareanus's readings, 151 tables and diagrams and the ancient musical signs.
  'pl/63/de-musica',
  // — 2026-12-23 session: Boethius, On Arithmetic, PL 63.1079A–1167A (7746), two books, with Migne's 74 tables and 50 diagrams.
  'pl/63/de-arithmetica',
  // — 2026-12-22 session: Boethius, The Consolation of Philosophy, PL 63.579D–870A (7747), five books, the thirty-nine poems line for line, with Migne's metre notes and the various readings.
  'pl/63/de-consolatione-philosophiae',
  // — 2026-12-22 session: Boethius's second commentary on Aristotle's On Interpretation, PL 64.393A–640A (7770), six books on his own translation: name and verb, affirmation and negation, future contingents, infinite names, transposition, modal propositions and their consequences, contrary opinions.
  'pl/64/in-librum-de-interpretatione-aristotelis-maior',
  // — 2026-12-20 session: Boethius's commentary on Aristotle's Categories, PL 64.159A–294C (7769), four books on his own translation: substance, quantity, relatives, quality, and the opposites, with Migne's five figures.
  'pl/64/in-categorias-aristotelis',
  // — 2026-12-19 session: Boethius's commentary on Cicero's Topics, PL 64.1039D–1174A (7778), five books and part of a sixth: the places of argument on Cicero's civil-law cases, the seven modes of the hypothetical syllogism, then the rest of Cicero's text.
  'pl/64/commentaria-in-topica-ciceronis',
  // — 2026-12-19 session: Boethius's first commentary on Aristotle's On Interpretation, PL 64.293D–392D (7771), two books on his own translation: name and verb, affirmation and negation, future contingents, infinite names, modal propositions.
  'pl/64/in-librum-de-interpretatione-aristotelis-minor',
  // — 2026-12-15 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Adam of St Victor, Epitaphium S. Bernardi, PL 185.568–569 (11328), eight lines on St Bernard of Clairvaux.
  'pl/185/epitaphium',
  // — 2026-12-15 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Adam of St Victor, Sequentiae, PL 196.1423A–1534A (11514), thirty-six proses with Clichtove's introductions and foot commentary, the commentary transcribed from the plate.
  'pl/196/sequentiae',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Walter of St Victor, Excerpta ex libris contra IV labyrinthos Franciae, PL 199.1129A–1172A (11577), Bulaeus's excerpts from Walter's book against Abelard, Gilbert de la Porrée, Peter Lombard and Peter of Poitiers.
  'pl/199/excerpta-ex-libris-contra-iv-labyrinthos-franciae',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Odo of St Victor, Epistolae, PL 196.1399A–1418B (11525), seven letters on rightly performing the observance of canonical profession, from d'Achery's Spicilegium.
  'pl/196/epistolae-odonis',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Guarin, abbot of St Victor, Epistolae, PL 196.1387D–1398B (11518), sixteen items with the editors' numbered notes (33)–(44).
  'pl/196/epistolae-guarini-abbatis',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Ervisius, abbot of St Victor, Epistolae, PL 196.1381D–1388D (11516), thirteen items, mostly letters to him.
  'pl/196/epistolae-ervisii-abbatis',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Letter of Abbot G. (Gausselmus?) to the prior of St Victor of MARSEILLE, PL 166.1335C–1338D (10826), from Martène; not a Paris Victorine.
  'pl/166/epistola',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Achard, abbot of St Victor, Epistolae, PL 196.1381B–1382D (11513), two letters, to Henry II and to the bishop of Lisieux.
  'pl/196/epistolae-achardi',
  // — 2026-12-14 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Gilduin, abbot of St Victor, Epistolae, PL 196.1379A–1382A (11517), two letters.
  'pl/196/epistolae-gilduini-abbatis',
  // — 2026-12-09 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Eriugena's De divina praedestinatione, PL 122.347–440A (9179), written c. 851 at Hincmar's request against Gottschalk; Monitum, Floss's text from St-Germain 1314 with his notes and variants; his Latin rendered as Latin.
  'pl/122/de-praedestinatione',
  // — 2026-12-09 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Eriugena's Versio operum S. Dionysii, PL 122.1025–1194C (9184), his Latin version of the whole Dionysian corpus for Charles the Bald, with the Testimonia, Floss's notes and the variant readings; his Latin rendered as Latin.
  'pl/122/versio-operum-s-dionysii',
  // — 2026-12-09 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Pseudo-Dionysius the Areopagite, Epistulae (PG 3.1065–1120), ten letters (to Gaius ×4, Dorotheus, Sosipater, Polycarp, Demophilus, Titus, John at Patmos); Greek beside English.
  'pg/3/epistulae',
  // — 2026-12-09 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Pseudo-Dionysius the Areopagite, De divinis nominibus (PG 3.585–984), thirteen chapters to Timothy on the names Scripture gives God; Greek beside English.
  'pg/3/de-divinis-nominibus',
  // — 2026-12-09 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Pseudo-Dionysius the Areopagite, De ecclesiastica hierarchia (PG 3.369–569), seven chapters to Timothy on the rites and orders of the Church; Greek beside English.
  'pg/3/de-ecclesiastica-hierarchia',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Pseudo-Dionysius the Areopagite, De caelesti hierarchia (PG 3.120–340), fifteen chapters to Timothy on the nine angelic orders; Greek beside English.
  'pg/3/de-caelesti-hierarchia',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Pseudo-Dionysius the Areopagite, De mystica theologia (PG 3.997–1048), five chapters to Timothy; Greek beside English.
  'pg/3/de-mystica-theologia',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Eriugena's Homilia in prologum Evangelii secundum Joannem (Vox spiritualis aquilae), PL 122.283B–296D (9182).
  'pl/122/homilia-in-prologum-evangelii-secundum-joannem',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Eriugena's Versus, PL 122.1221C–1240C (9185), verse with Greek.
  'pl/122/versus',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Eriugena's Expositiones super Ierarchiam caelestem, lemma-by-lemma commentary on the Celestial Hierarchy, from Floss's text as Migne reprints it.
  'pl/122/expositiones-super-ierarchiam-caelestem-s-dionysii',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Thomas Gale's Latin preface (second part) to his 1681 Oxford edition of Eriugena's De divisione naturae, as PL 122 prints it (Testimonia aliquot veterum de Joanne Scoto Erigena): earlier writers on Eriugena, then Gale on his name, works, edition and death; byline Thomas Gale; Floss's note translated.
  'pl/122/testimonia-aliquot-veterum-de-joanne-scoto-erigena',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): the Expositiones in Mysticam theologiam, a fourteenth-century Textus cum glossis on Dionysius's Mystical Theology that Migne prints under Eriugena's name (byline Ps.-Eriugena: the ascription rests on one Vienna codex's title); the Latin lemmata rendered as Latin.
  'pl/122/expositiones-in-mysticam-theologiam-s-dionysii',
  // — 2026-12-08 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): John Scottus Eriugena's Latin version of Maximus's Ambigua to John, in Floss's fragment (the preface and the first part only, to PG 91 Latin col. 1115); his Latin rendered as Latin, Floss's notes translated.
  'pl/122/versio-ambiguorum-s-maximi',
  // — 2026-12-07 session (LOCAL BUILD, not deployed; Wilson to approve): Maximus the Confessor, the Commemoratio extract from his letter to the abbot Thalassius (Anastasius's Collectanea), on what the Roman legates did at Constantinople; Latin facing English. A PL piece record (idno 90001), first of its kind.
  'pl/129/epistula-ad-thalassium-commemoratio',
  // — 2026-12-07 session (Wilson approved 2026-12-07): the Life of Maximus the Confessor, the anonymous Greek Life that Migne prints before the Acts: his birth and schooling in Constantinople, his years as the emperor's chief secretary and his retreat to a monastery, his resistance to Monothelitism, the trials, the mutilation and the exile in Alania where he died; the Greek is our own OCR, every doubtful reading checked against the page image.
  'pg/90/vita',
  // — 2026-12-07 session (Wilson approved 2026-12-07): the Acts of Maximus the Confessor: the record of his trial at Constantinople, the dispute at Bizya with Theodosius of Caesarea, the letters and tracts of his disciple Anastasius (Latin only in Migne, facing the English), the invective against the Constantinopolitans and two offices of the saint; the Greek and the Latin are our own OCR, every doubtful reading checked against the page image.
  'pg/90/acta',
  // — 2026-12-07 session (Wilson approved 2026-12-07): Maximus the Confessor's Ambigua, his answers on hard passages of Gregory of Nazianzus and Dionysius: five to Thomas and sixty-six to John of Cyzicus, with the long Ambiguum 10, a treatise of its own.
  'pg/91/ambigua',
  // — 2026-12-06 session (Wilson approved 2026-12-06): Maximus the Confessor's Questions to Thalassius, sixty-five questions on hard places of Scripture put by the abbot Thalassius, each answered by a spiritual reading, with the scholia printed alongside.
  'pg/90/quaestiones-ad-thalassium',
  // — 2026-12-06 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Maximus the Confessor's Ecclesiastical Computus: a reckoning of Easter for the patrician Peter (AD 640/41), the tables and wheels of the sun and moon, then the chronological lists from Adam.
  'pg/19/computus-ecclesiasticus',
  // — 2026-12-06 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Maximus the Confessor's Chapters on Theology and the Economy, two hundred short chapters in two centuries on God, the Word's embodiment in Scripture and in creation, the ascent of the mind from the letter to the spirit, the sabbaths and the Transfiguration; Migne prints after them twelve anonymous scholia keyed by numbers in the text (two name the iconoclasts, so the scholiast wrote long after Maximus), and a number of the chapters are also Mark the Monk's, as his notes say; the Greek is our own OCR of Migne's plates, every doubtful reading checked against the page image, with our only scan clipping one column and damaged along many others, where the hidden letters are supplied and marked.
  'pg/90/capita-theologica',
  // — 2026-12-04 session: Boethius's Latin translation of Aristotle, Topics, eight books: the predicables, the places for establishing and overturning, and the conduct of a disputation.
  'pl/64/interpretatio-topicorum-aristotelis',
  // — 2026-12-04 session: Boethius's Latin translation of Aristotle, Prior Analytics, two books: the figures and moods of the syllogism, modal syllogisms, reduction.
  'pl/64/interpretatio-priorum-analyticorum-aristotelis',
  // — 2026-12-04 session: Boethius's second commentary on Porphyry's Isagoge, five books on his own translation: whether genera and species exist, and the five predicables.
  'pl/64/commentaria-in-porphyrium',
  // — 2026-12-04 session: Boethius's Introduction to Categorical Syllogisms and On the Categorical Syllogism (two books): the square of opposition, conversion, the three figures and their moods.
  'pl/64/de-syllogismo-categorico',
  // — 2026-12-04 session: Boethius's first commentary on Porphyry's Isagoge, two dialogues with Fabius on genus, species, difference, property and accident.
  'pl/64/dialogi-in-porphyrium',
  // — 2026-12-04 session: Boethius on hypothetical syllogisms, two books: conditional propositions, their three figures, and which combinations conclude.
  'pl/64/de-syllogismo-hypothetico',
  // — 2026-12-04 session: Boethius's Latin translation of Aristotle, Posterior Analytics, two books on demonstration, scientific knowledge, definition and the first principles.
  'pl/64/interpretatio-posteriorum-analyticorum-aristotelis',
  // — 2026-12-03 session: Boethius, On the Different Topics, four books on the places of argument, dialectical and rhetorical, Themistius's division set beside Cicero's; Migne's diagrams traced, his table transcribed.
  'pl/64/de-differentiis-topicis',
  // — 2026-12-03 session: Boethius's Latin translation of Aristotle, Sophistical Refutations, two books: the fallacies that only seem to refute, and how each is answered.
  'pl/64/interpretatio-elenchorum-sophisticorum-aristotelis',
  // — 2026-12-03 session: Boethius, On Division, the four kinds of division (genus into species, whole into parts, word into meanings, by accident) and the rules for dividing well; printed by Migne as one unbroken paragraph.
  'pl/64/de-divisione',
  // — 2026-12-02 session: Boethius, Against Eutyches and Nestorius, on one person and two natures in Christ, with the definitions of nature and person and their Greek equivalents; three of Migne's notes translated.
  'pl/64/de-persona-et-naturis-duabus',
  // — 2026-12-02 session: Boethius, On the Trinity, to Symmachus: how the Trinity is one God and not three gods, argued from the categories of substance and relation.
  'pl/64/de-trinitate',
  // — 2026-12-02 session: Boethius, the tractate known as De hebdomadibus, to John the Deacon: how substances are good in that they are, though they are not substantial goods.
  'pl/64/quomodo-substantiae-bonae-sint',
  // — 2026-12-02 session: Boethius, whether Father, Son and Holy Spirit are predicated of the divinity substantially, to John the Deacon; with Migne's note on Gilbert of Poitiers at Reims in 1148.
  'pl/64/de-praedicatione-trium-personarum',
  // — 2026-12-02 session: Boethius (as Migne prints it), Geometry, Euclid's first book in Latin with its figures and a book of surveying, the abacus and measures; 137 figures traced from Migne's own plates, two tables transcribed.
  'pl/63/geometria',
  // — 2026-12-02 session: Boethius (as Migne prints it; modern scholars give it to Marius Victorinus), On Definition, a treatise on what a definition is and its fifteen kinds, Greek and Latin, illustrated from Cicero; printed by Migne as one unbroken paragraph.
  'pl/64/de-diffinitione',
  // — 2026-12-02 session: Boethius (as Migne prints it), On the Discipline of Scholars, a medieval treatise on how students and masters should conduct themselves, in six chapters with a closing set of eight verse lines; two printings of Migne's volume compared.
  'pl/64/de-disciplina-scholarium',
  // — 2026-12-02 session: Boethius (as Migne prints it), The Art of Geometry and Arithmetic (plate head: Book on Geometry), a handbook of land-surveying rubrics and of odd and even numbers; two printings of Migne's volume compared.
  'pl/63/ars-geometriae-et-arithmeticae',
  // — 2026-12-02 session: Boethius (as Migne prints it), the Confession of Faith (plate head: A Short Compendium of the Christian Faith), with the editor's note on its authorship and a second note with Greek parallels.
  'pl/64/confessio-fidei',
  // — 2026-12-02 session: Boethius (as Migne prints it), On Unity and the One, a short scholastic treatise: unity as that by which each thing is one, being as form joined to matter, and the ways things are called one.
  'pl/63/de-unitate-et-uno',
  // — 2026-12-02 session: Boethius, the short treatise on the topics of rhetoric (persons, business, circumstances, consequence), with Migne's three foot notes; the Latin and English are shown side by side.
  'pl/64/distinctio-locorum-rhetoricorum',
  // — 2026-12-02 session: Boethius, a short outline of the art of rhetoric in thirteen sections (its three species, five parts and instrument), with Migne's fourteen manuscript-variant notes.
  'pl/64/speculatio-de-rhetoricae-cognatione',
  // — 2026-11-29 session: Maximus the Confessor's Chapters on Love, four centuries (four hundred short chapters) with a prologue to Elpidius, sent along with the Ascetic Discourse: love of God and of neighbour, the passions and the thoughts, the powers of the soul, pure prayer, knowledge; Migne prints after them fifty anonymous scholia from a Paris manuscript (one mentions iconoclasts burning images, so the scholiast writes long after Maximus). Our scan clips four columns and is ink-damaged along many others (hidden letters supplied and marked); English exists (Sherwood, Berthold, the Philokalia); this is a new translation.
  'pg/90/capita-de-caritate',
  // — 2026-11-28 session: Maximus the Confessor's Ascetic Discourse, a dialogue in forty-five sections between a brother and an old man on the aim of the Lord's becoming man, keeping the commandments through love (of enemies too), unceasing prayer and the war with the demons, ending in a long lament and call to compunction woven from the prophets and Paul; Migne prints after it Photius's notice of the work from the Bibliotheca; the Greek is our own OCR of Migne's plates, checked against the page image (our only scan has ink damage over parts of six columns, 912, 941, 945, 949, 953 and 956, where the hidden letters are supplied and marked), with the editor's notes and bracketed readings shown with working translations. English translations exist (Sherwood, 1955; Berthold, 1985), so the badge is the weak one.
  'pg/90/liber-asceticus',
  // — 2026-11-28 session: Maximus the Confessor's exposition of the Lord's Prayer, addressed to a lover of Christ: seven mysteries the Prayer holds in outline (theology, adoption by grace, equality of honour with the angels, participation in eternal life, the restoration of nature, the abolition of the law of sin, the overthrow of the tyranny of the evil one), then the Prayer petition by petition, with eight Greek scholia; the Greek is our own OCR of Migne's plates, checked against the page image (two columns, 877 and 881, are clipped in our only scan and their line openings come from another transcription), with the editor's notes and bracketed readings shown with working translations. An English translation exists (Berthold, 1985), so the badge is the weak one.
  'pg/90/oratio-dominica',
  // — 2026-11-23 session: Maximus the Confessor's Questions and Doubts, seventy-nine questions and answers that Migne prints under his name: hard sayings of the Old and New Testaments read literally and spiritually, the Fathers (Gregory of Nyssa on the restoration, Dionysius), the monastic habit and the liturgy, the passions; the work breaks off in Question 79, and in Questions 68–70 Migne prints rows of points where a question or an answer is wanting. The Greek is our own OCR of Migne's plates, checked against the page image, with the editor's notes shown with working translations. An English translation exists (Despina D. Prassas, 2010), so the badge is the weak one.
  'pg/90/quaestiones-et-dubia',
  // — 2026-11-22 session: Maximus the Confessor's Various Chapters on Theology and the Economy, five centuries (500 chapters) that Migne prints under his name, a Byzantine compilation largely from the Ad Thalassium and the Ambigua: the Trinity and the principles of beings, providence and judgement, the incarnation and deification, the Law and the Gospel read anagogically, practice and contemplation, the passions; the Greek is our own OCR of Migne's plates, checked against the page image (one column is clipped in our scan and supplied from another transcription), with the editor's notes shown with working translations. An English translation exists (the Philokalia, vol. 2), so the badge is the weak one.
  'pg/90/diversa-capita',
  // — 2026-11-21 session: Maximus the Confessor's Other Chapters, 243 short ascetic and contemplative chapters that Migne prints from a Vatican manuscript, opened by four dedicatory verses; the practice and the word, voluntary and involuntary hardship, the passions and the thoughts, prayer, and the laws of nature; the Greek is our own OCR of Migne's plates, checked against the page image, with the editor's Greek scholia and Latin comments shown with working translations.
  'pg/90/capita-alia',
  // — 2026-11-21 session: Maximus the Confessor's short letter to Theopemptus the scholasticus, answering three Gospel sayings (the unjust judge, the blow on the right cheek, "Touch me not"), each read contemplatively; the Greek is our own OCR of Migne's plates, checked against the page image, with one passage Migne's editor marks as obscure and perhaps corrupt. No published English translation found (a translation by Andrew Psarommatis was announced in 2019, unconfirmed), so the badge is the weak one.
  'pg/90/ad-theopemptum',
  // — 2026-11-21 session: Maximus the Confessor's exposition of Psalm 59 (LXX), his only work on the Psalms, an anagogical reading of the title (of Christ and of the change "unto the end") and then verse by verse; the Greek is our own OCR of Migne's plates, checked against the page image, with the editor's Latin notes shown with working translations. An English translation exists (Blowers, 2015), so the badge is the weak one.
  'pg/90/psalm-59',
  // — 2026-11-15 session : Maximus the Confessor's Mystagogia, his interpretation of the church building and of the liturgy (c. 628–630), in twenty-four short chapters; as Migne prints it (after the Augsburg edition), Greek our own plate reading, variants as notes.
  'pg/91/mystagogia',
  // — 2026-11-15 session: the three Hymni printed among Maximus the Confessor's works (PG 91.1417–1424) but by Maximus Margunius, bishop of Cythera, from his 1601 Hymni Anacreontici; anacreontic verse, English one line per Greek line, Greek our own plate reading.
  'pg/91/hymni',
  // — 2026-11-15 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Maximus the Confessor's Disputation with Pyrrhus, the record of the debate at Carthage in July 645 on the one will and the two wills of Christ; the Greek is our own Kraken reading, plate-checked in three passes; Combefis's notes recovered; Clarke 2026 and Farrell 1990 exist in English.
  'pg/91/disputatio',
  // — 2026-11-06 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Maximus the Confessor's Theological and Polemical Opuscula (twenty-seven pieces from Combefis's edition, on the two wills and two operations of Christ); the Greek is our own OCR of the plates, every doubtful reading checked against the page, and Opusculum 12, which survives only in Anastasius's Latin, is translated from it.
  'pg/91/opuscula',
  // — 2026-11-06 session (DRAFT line, Wilson to read before any deploy; LOCAL BUILD): Maximus the Confessor's forty-five Letters, from a Migne volume with no transcription; the Greek is our own reading of the plates (a vision read checked line by line against the page), with Combefis's variant notes set into it.
  'pg/91/epistulae',
  // — 2026-11-05 session (DRAFT line, Wilson to review before any deploy; LOCAL BUILD): Sophronius of Jerusalem's Synodical Letter to Sergius and his festal orations (Annunciation, Cross, John the Baptist, Peter and Paul, and three that survive only in Latin); the Greek is our own Kraken reading, plate-checked.
  'pg/87/orationes',
  // — 2026-11-04 session (DRAFT line, Wilson to review before any deploy): John Moschus's Spiritual Meadow, some 220 short chapters on the monks of Palestine and Egypt, from a Migne volume with no transcription; the Greek is our own Kraken reading, plate-checked, with Migne's own variant notes set into it.
  // — 2026-11-05 session (DRAFT line, Wilson to review before any deploy): Procopius of Gaza's Panegyric on the emperor Anastasius, with the two pieces on Hagia Sophia Migne prints after it; the Greek is our own Kraken reading, plate-checked.
  'pg/87/rhetorica',
  'pg/87/pratum-spirituale',                                     // John Moschus — The Spiritual Meadow (chapters I–CCXIX; the dedication to Sophronius)
  // — 2026-10-27 session: Dorotheus of Gaza's Instructions to his monks, the sixth-century Palestinian handbook of humility, from a Migne volume that had no transcription at all. The Greek is our own reading of the plates, checked line by line; the translators then flagged every place the sense would not stand, and each was looked up on the page: 199 are Migne's own misprints and are marked as printed, 8 were our slips and are corrected. Migne's foot notes, including his corrections to the Greek, were read off every page.
  'pg/88/doctrinae',                                             // Dorotheus of Gaza — The Spiritual Instructions (Doctrinae I–XXIII, with the prologue and the questions to his elders)
  // — 2026-10-05 session: the first Byzantine pilot from the theological queue. Symeon of Thessalonica, the last great liturgical teacher of Byzantium, explaining to his clergy the seven mysteries and the rite of baptism gesture by gesture. Our Greek source drops whole lines where Migne sets the text across the page; every page was read at the plate and nine lost passages restored. Ten places where Migne's Latin column says something the Greek does not are marked, two of them reversals.
  'pg/155/de-sacramentis',                                       // Symeon of Thessalonica — On the Sacred Rites (the seven mysteries; baptism step by step)
  // — 2026-09-25/26 session: Wolbero of St Pantaleon's Song of Songs, from the list of commentaries Jean-Louis Chrétien studied in *Symbolique du corps*: a twelfth-century abbot of Cologne writing for nuns on an island in the Rhine. Every page was read at the plate while it was translated, which recovered Migne's four foot notes (among them his own 'something is missing' and 'an obscure passage') that the digital source omits. The volume's scan fills c and e with ink, so every place the English accuses Migne's type was read again on a second copy: one accusation turned out to be ours and was withdrawn, and thirteen misprints our source had silently corrected were restored. Twelve readers then went through Latin and English side by side, and found one 'not' our English had dropped and two places where it had quietly translated the word the sense wants instead of the word Migne prints.
  'pl/195/commentaria-in-canticum-canticorum',                   // Wolbero of St Pantaleon — Commentary on the Song of Songs, for the nuns of the Rhine island, with Gravius's 1630 front matter
  // — 2026-09-24 session: Innocent I, the first long run of papal decretals, in Coustant's edition with his lettered foot notes, and the four letters Coustant refused to admit.
  'pl/20/epistolae-et-decreta',                                  // Innocent I — Letters and Decrees, with Coustant's foot notes, each with an English twin
  'pl/20/decreta',                                               // Innocent I — the Nicene-canons epitome from the Lucca codex and the Gaulish canons (Labbe)
  'pl/20/epistolae',                                             // Ps.-Innocent I — four letters after Chrysostom's death, forged on Coustant's showing; Greek and Latin each translated
  // — 2026-09-22 session: Usuard's martyrology, the ancestor of the Roman Martyrology, one work across two of Migne's volumes: a monk of Saint-Germain-des-Prés writing for Charles the Bald, a line or two on each saint for every day of the year. On Migne's pages Usuard's own text is a thin band at the foot, under the commentary of the Bollandist Sollerius, which is left untranslated and said so on each page. The day headings keep Usuard's Roman calendar with the modern date beside it. The harder half of the work was an apparatus nobody had: Bouillart, who printed the book at Saint-Germain in 1718, keyed notes to the text recording which lines of the abbey's own manuscript stand on an erasure or in a later hand, and our digital source carries none of them. A first pass found forty of them by sampling; reading every one of the six hundred pages found a hundred and one, so two thirds would have been lost. Each was then read a second time word for word, which is how one note that had quietly lost four printed lines was caught, and how two places came to light where a transcriber had improved Migne's spelling instead of copying it. The volume for May to December exists in two printings that differ in a handful of letters, and where one is a misprint the English follows the other. Five readers came after without the notes; they found the martyr Cyril beheaded 'a second time' where the Latin says only 'again', a governor turned from host into guest at his own banquet, and Saint Silas printed under a genitive that had been mistaken for his name.
  'pl/123/martyrologium-1',                                      // Usuard of Saint-Germain — the Martyrology, part one: his dedication to Charles the Bald, a prologue from Augustine on honouring the saints, and January to April
  'pl/124/martyrologium-2',                                      // Usuard of Saint-Germain — the Martyrology, part two: May to December, with the Christmas proclamation and the closing verse
  // — 2026-09-19 session: the first canon-law penitential. Its Latin is an early-modern rendering of an Old English original, and Migne's first note says so. Years are counted in winters. Seven of Migne's foot notes (Wilkins and Mansi) were missing from our digital source and were put back from the printed page, one of them found mid-page by a translator after the survey had missed it. Every column was read at the plate as it was translated, and 20 errors in the digital Latin were corrected.
  'pl/89/poenitentiale',                                         // Egbert of York — the Penitential: how a priest receives a penitent, and the fast for each sin in days, Lents and winters
  // — 2026-09-16 session: John Scottus Eriugena, four works done slowly instead of all of him. His commentary on John survives in three fragments from one Laon manuscript, and Floss's 1853 edition, which Migne reprints, carries its own apparatus, so the site learned two new markers to keep Floss's voice apart from Migne's: his variant readings and his notes, some of which scold Eriugena on original sin and the Eucharist. Every column was read on the printed page as it was translated, and the page turned out to come from two printings of the volume, so where they differ the English follows the one that makes sense. The fragment on the Ecclesiastical Hierarchy had lost its last column in our digital source; it was put back from the page. Six readers came after without the notes and found a dropped *non* ('unless a man … do not perceive the spirit'), a solstice figure misread so that Christ was 'born to increase' rather than born as the light begins to increase, and Douay's 'The next day' sitting over a lemma whose whole gloss turns on the second day.
  'pl/122/commentarius-in-evangelium-secundum-joannem',          // John Scottus Eriugena — Commentary on the Gospel of John, the three fragments: the Word and the Baptist, Nicodemus and the Samaritan woman, the loaves; every verse read for the letter and then for the theoria
  'pl/122/expositiones-super-ierarchiam-ecclesiasticam-s-dionysii', // John Scottus Eriugena — prologue to his exposition of the Ecclesiastical Hierarchy of the Pseudo-Dionysius, with the chapter list restored from the page
  'pl/122/de-egressu-et-regressu-animae-ad-deum',                // John Scottus Eriugena — fragment on the soul's going out from God and return, in his Latin of Maximus the Confessor
  'pl/122/commentarii-in-evangelium-secundum-joannem',           // John Scottus Eriugena — fragment on the four kinds of prayer, Ambrose against Augustine, and the prayers of the Mass
  // — 2026-09-16 session: the five pieces Migne sets before the Glossa itself, which our source had never carried as more than bare catalogue titles. Every one had lost the heading the printer gave it, and all five were put back from the page before a word was translated. Four translators then read every leaf of the fifty columns as they went. What the page gave back was mostly our own file's errors — a *poena* that is really a *poeta*, a whole word dropped from a sentence of Burgos — and one fact about the volume itself: across these columns the two surviving copies are not two photographs of one printing but two printings, set differently even in their titles. The three readers who came after, seeing neither the apparatus nor each other, found eight faults and seven were ours. None was a lost *not*. Lyra's singular *this* had become a plural *these* inside the sentence that calls it singular; a proverb about praising those who blame themselves had become a man praising himself; and at one place the English had made the prophets read in the book of God's foreknowledge where Migne's page says they are read in it, mending a real clash so smoothly that nothing but a second reader could have seen it. The same readers also noticed that when Burgos quotes Lyra's own words about the literal sense being the *more open* one, Migne's page has him say *more powerful* —
  'pl/113/additiones',                                          // Paul of Burgos — the Additions to Nicholas of Lyra's Postill; a rabbi of Burgos turned bishop writing to his son the dean of Compostela, the question whether the literal sense of Scripture is the worthiest, argued in articles against Lyra, then a Franciscan master's letter defending Lyra in flattering Latin with a sting in it, and Burgos's reply taking its points one by one
  'pl/113/prologus-in-moralitates-bibliorum',                   // Nicholas of Lyra — the prologue to his moral exposition of the Bible; the book written within and without, the four senses and the verse that schoolboys learned them by, Littera gesta docet, quid credas allegoria
  'pl/113/prologus-de-intentione-auctoris',                     // Nicholas of Lyra — his second prologue, on what he means to do and how; why the literal sense had been obscured by scribes and correctors and translation, his resolve to follow the Hebrew truth and Rabbi Solomon where they are sound, and the seven rules of Tyconius for reading Scripture
  'pl/113/prologus-de-commendatione-sacrae-scripturae',          // Nicholas of Lyra — his first prologue, in praise of Holy Scripture; These things are the book of life, the book that is a mirror, Scripture set above every science the philosophers made, and the letter that carries more senses than one because its author can make things signify as well as words
  'pl/113/ad-lectorem',                                         // The theologians of Douai — their letter to the Catholic reader, 1617; a defence of reprinting the old gloss and Lyra's Postill against those who scorn them as barbarous, with what can be known of Walafrid, of Lyra and of Paul of Burgos, and how they have left the sacred text as the old editions printed it
  // — 2026-09-08 session: nine translators took the book five chapters at a time and opened the plate as they went rather than after, and between them they read a hundred and thirteen of its hundred and fourteen columns against the printed page. What that bought was thirty-six corrections, and every one of them was to our own file and not to his: a word our source had doubled that he never set, a word it had split that he prints whole, a hyphen it invented at a line break where he prints none, and four places where a translator had the printer's error in hand and found on opening the page that the error was ours. The two copies of the volume were caught lying in both directions inside one book — four accusations withdrawn when the better copy showed him clean, and three faults that really are his which that same copy had quietly mended into good words, so that trusting it would have cleared him of what he did and convicted him of what he did not. Then four readers who could see neither the apparatus nor each other read the whole of it again and found six faults, two of them ours: a sentence that dropped the word *except*, so that a gloss saying nothing is ever made but out of what it was not came out denying it, and a *because* read for a *that*, which made the apostle say that likenesses are nothing on a page whose next four sentences argue that they are not. In the first of them the count of negatives matched on both sides, which is the entire reason that reading is done by people and not by machines. And the foot of the page had the last word: six leaves were opened before the work began, all six were clean, and it was set down that this book carries nothing at the foot — until a translator on a seventh found a long note there on the division of the ten commandments, answering the very question the columns above it were arguing about —
  'pl/113/liber-exodus',                                       // Anselm of Laon and his school — the gloss on Exodus; the midwives who feared God and did not do the king's bidding, the ark of bulrushes daubed with slime and pitch, the bush that burned and was not consumed and the name I AM WHO AM, the rod that became a serpent, the water turned to blood and the frogs and the flies and the darkness that could be felt, the lamb of the first year whose bones were not to be broken and the blood on the two side posts, the pillar of cloud by day and of fire by night, the sea divided and the horse and his rider thrown in, the song of Moses and Miriam with her timbrel, the bitter water made sweet by a tree cast into it, the manna that bred worms when kept overnight and the water struck out of the rock, Amalek fought while the hands were held up, Jethro's counsel about rulers of tens and fifties, the mountain that burned to the midst of heaven, the ten words and the judgments that follow them, the pattern shown in the mount, the ark and the propitiatory and the lampstand beaten out of one piece, the vestments and the breastplate of judgment, the calf of gold and the tables broken at the foot of the hill, the face that shone so that they could not look upon it, and the veil — with a page where the printer sets the book's Hebrew name in a line under its title and our source dropped the line entire, and another where the metal he gives the altar of incense is brass on a page whose own verse says gold
  // — 2026-09-07 session: eight translators took the book five chapters at a time and read the plate as they went rather than after, and then four readers who could see neither the apparatus nor each other read the whole of it again. The second reading found sixteen faults and only two were ours, and neither was the thing the rulebook says to hunt. The rule this edition has written and rewritten is that every *not* the printer sets must survive into the English and none may be added; here nothing was dropped and nothing added. What went wrong was placement. In one sentence a single negative was rendered twice, so that a gloss warning a man to fear prosperity because it may be a blinding instead of the comfort the good are given came out fearing that it was *not* a blinding; in the other the negative slid off the object and onto the participle, so that a devil who knew perfectly well what adversity proves was made not to know it. Both sentences read smoothly, passed every check the machine has, and said the opposite of the page. Meanwhile the plate withdrew four accusations against the printer before they could be made — a word our file had doubled that he never set, a word our file had split that he had hyphenated at a line end, a word he had broken across a line with no hyphen at all, and a whole column where one translator's confidence ran nought for four — and one accusation went the other way that nobody expected: at a single letter the two copies of the volume disagreed, and it was the *better*-behaved copy that was wrong, its encoder having quietly mended one of the printer's own misspellings into a word, which is the first time in this corpus that copy has been caught repairing him rather than damaging him. And the mark that opens a quotation turned out to mean three different things on his page, one of them merely that a quotation had run onto a new line —
  'pl/113/liber-job',                                          // Anselm of Laon and his school — the gloss on Job; the man in the land of Hus and the sons of God presenting themselves before the Lord, Satan come from going to and fro in the earth, the oxen ploughing and the asses feeding beside them, the fire of God fallen from heaven and the great wind from across the desert, the Lord gave and the Lord hath taken away, the potsherd and the ashes and the wife who said bless God and die, the three friends who sat with him seven days and seven nights and none spoke a word, let the day perish wherein I was born, the vision in the night when the hair of his flesh stood up, man is born to labour as the bird to fly, though he slay me yet will I trust in him, the hope of the hypocrite like a spider's web, I know that my Redeemer liveth and in the last day I shall rise out of the earth, the mine where silver has its beginnings and the place where gold is refined and the wisdom that is not found in the land of them that live in delights, and the covenant he made with his eyes that he would not so much as think upon a virgin — and then the exposition simply stops at the thirty-third chapter, because Migne says the rest of it repeats Gregory word for word and he leaves it out for brevity, which is his own decision and not a gap
  // — 2026-09-07 session: the book was read twice, once by the seven who translated it and once by four who could see neither the apparatus nor each other, and the second reading found seventeen faults, every one of them ours and not one of them a missing *not*. That matters because the rule this edition has written and rewritten is about negation, and on this book the rule caught nothing. What the readers found instead was agency: a gloss built on the words *not his own, but strange* whose English made the strange work proceed from him, one line after the sentence that denies it; two identifications with the two terms changed places, in sentences whose only business was to identify; a dative read as a demonstrative, which deleted God from a sentence about what is counted to him; and, three times, a lemma quietly conformed to the version everyone knows — the plate saying *thy holy mountain* and the English saying *my*, the plate printing no *king* and the English supplying Douay's. Meanwhile the two copies of the volume were caught lying in opposite directions again, seven accusations against the printer withdrawn on opening the other one; five defects that wore the printer's face turned out to be a hyphen at a line break in our own file, one of them a doubling he never set; and a corrupted column anchor, printed fifty-four columns from where it belongs, was found to have been quietly breaking the tool that checks where corrections land, so that it refused three good ones and would have accepted a bad one —
  'pl/113/liber-isaiae-prophetae',                              // Anselm of Laon and his school — the gloss on Isaiah; the ox and the ass that know their owner, the vineyard that brought forth wild grapes, the coal from the altar and the lips touched, the virgin conceiving and the child whose name is God-with-us, the rod out of the root of Jesse and the wolf dwelling with the lamb, the burden of Babylon and of Moab and of Tyre, Lucifer fallen from heaven, the key of the house of David laid upon his shoulder, the sun going back on Hezekiah's dial, the comfort ye and the voice in the wilderness, the servant who opened not his mouth and was numbered with the transgressors, the fast that looses the bands of wickedness, and the new heavens and the new earth where the worm dieth not — with a page where the plate says *thy holy mountain* and the version everyone remembers says *my*, and the difference had to be read at the plate to be seen at all
  // — 2026-09-07 session: the book was read twice over, once by the six who translated it and once by six more who could see neither the apparatus nor each other, and the second reading is the one worth recording. What it found was not what the rulebook told it to look for. The rule this edition has written and rewritten is about negation — that every *not* the plate prints must survive into the English and none may be added, because a sentence quietly mended leaves nothing behind for anyone to find. Six faults of our own came out of thirty chapters and not one of them was a missing *not*. They were all agency: a verb whose doer had been changed, a relative pronoun fastened to the nearer noun instead of the right one, a lemma given a word the plate does not print. In the sharpest of them the same translator had rendered the identical construction correctly three sentences earlier on the same page, which is how one can tell a slip from a reading. And the reader who was most confident was wrong: it reported, as the gravest finding of the run, that a word had been silently mended — and the word was sound, in a sense the same page uses one column earlier. Meanwhile the two copies of the volume were caught lying in opposite directions inside one book, the first dropping letters at eight places and the second losing a letter and supplying a hyphen to cover it, so that three citations we were about to publish as the printer's errors turned out to be our own —
  'pl/113/liber-leviticus',                                     // Anselm of Laon and his school — the gloss on Leviticus; the whole burnt offering and the peace offering and the fire that was never to go out, the strange fire of Nadab and Abiu, the beasts that part the hoof and chew the cud, the woman's purification and the leper shut up seven days and seven days again, the two birds of which one is killed over running water and the other let go, the scapegoat sent into the wilderness, the blood that is the life, the holiness code and its refrain that a man shall not glean his field to the edge, the priest whose blemish keeps him from the altar, the feasts and the sabbath of the land, the jubilee in which every man returns to his possession, and the valuation of a vowed soul in sicles of the sanctuary — with a page where the plate says the flux of blood twice over and the gloss four paragraphs above has just explained that the first of them must be the flux of seed
  // — 2026-09-06 session: the run began by opening one page of the book at the plate, which is a step that has never yet paid for itself, and this time it did twice over. Migne opens every book of the gloss with a line under the title giving the book's name in Hebrew, and our source has dropped that line in all five books of the Pentateuch — two of them already published, one of them at the very page an earlier session had read and recovered a footnote from, having gone to the foot and not looked at the head. Then the second copy of the volume was measured rather than merely consulted, and it turned out that the copy on our disk is not a photograph at all but a one-bit reconstruction, encoded by a method that replaces a letter with a different letter of similar shape. That is why almost every reading it alone supported had died: not because the ink was heavy, but because the codec's mistakes are well-formed words. Of a hundred and five such readings the other copy refuted ninety-nine, and of the six that survived not one was the printer's fault. Four readers who could see neither the apparatus nor each other then found thirteen faults, every one of them ours and none of them findable by machine — including one the notes had already diagnosed correctly and then translated the opposite way, and one that this session had introduced an hour earlier while tidying a word —
  'pl/113/liber-numeri',                                        // Anselm of Laon and his school — the gloss on Numbers; the numbering of the tribes and the Levites exempted from it, the tabernacle carried on the shoulders of some and in the waggons of others, the bitter water and the blessing the bishop still makes with two fingers raised, the twelve spies and the grapes of Eshcol, the earth opening on Korah, the rod that budded and the serpent lifted up, Balaam's ass and the star out of Jacob, the daughters of Zelophehad, the forty-two stations from Rameses to the Jordan read one by one as the soul's ascent, and the six cities to which a man who had killed without meaning to could run — with a page where the plate names a station one way in the verse and another way in the gloss upon it, and Migne prints both
  // — 2026-09-05 session: the last gospel in the gloss, and the run turned on a thing nobody had checked in three previous books of the same volume — whether we owned a second copy of it. We did. Calibrating it took one page render, and it changed the work: across eight ranges the stints raised about a hundred and ten letter-level readings from the copy on our disk and the other copy refuted almost every one, in six independent measurements that never fell below twelve to one. Our copy is over-inked, and over-inking does not merely corrupt a word — it fills the counter of a 1 so that a verse number reads 24, it puts a raised asterisk where the plate has a colon, and once it turned a perfectly sound Latin word into a scripture divergence complete with corroboration from the very next line of the gloss. Three of those traps were sprung and caught in the act. Then the copies changed sides: at one lemma ours is the better witness and the other prints a word that is simply wrong, which means the second copy had been silently clearing a line nobody would ever have gone back to — and a false clearance, unlike a false finding, leaves nothing behind for anyone to notice —
  'pl/114/evangelium-secundum-matthaeum',                        // Anselm of Laon and his school — the gloss on Matthew; the genealogy and the star, the temptation in the wilderness, the beatitudes and the Lord's Prayer, the sower and the mustard seed, the keys given to Peter, the ten virgins and the talents, and the passion from the ointment at Bethany to the guard set on the tomb — with a page where Migne's type gives the woman in travail justice instead of sorrow, four words before he quotes the verse that would have corrected him
  // — 2026-09-05 session: the book was translated in nine stints and then most of what they found was taken away from them. Six ranges filed a hundred and twenty-five corrections to our source, each one read at the plate, many of them arguing a pattern: that the digitization had quietly repaired Migne's grammar, tidied his overlapping verse numbers into neat ones, balanced his quotation marks, and in one place dropped a negation. Every claim of that kind was then put to a second copy of the same volume, and about a hundred of them died — our own copy is over-inked across several gatherings, and it had been manufacturing readings that construe. Four separate stints had corroborated the verse-number pattern and all four were reading the same photograph. The dropped negation is not on the page either: the word is real but stands in the next clause, and the reader had moved it to where the argument wanted it, which is the very fault this edition hunts in its translators, found this time inside a plate read. What survived two witnesses was narrow and dull and true — eleven Hebrew words Migne prints that our source had lost, seven places where our own transcription had split or joined his words, and two broken types that are his —
  'pl/113/liber-genesis',                                        // Anselm of Laon and his school — the gloss on Genesis; the six days and the light made before the sun, paradise and the tree, the serpent and the coats of skins, Cain's city and the ark's three decks, Babel and the scattering of tongues, Abraham's covenant and the knife raised over Isaac, Jacob's ladder and the stolen blessing, Joseph sold and exalted, and the blessing of the twelve sons to the lion's whelp and the fruitful bough — with a page where Migne's own lemma has lost the one word the gloss then argues from four sentences running, so that Jacob is made to say he built the tomb he is elsewhere shown to have dug
  // — 2026-09-05 session: the largest book in the block, run in three bands, and the last of them opened every one of its seventy columns at the plate before it shipped, so nothing in it rests on the digitization alone. The number that mattered was not what the stints fired but what they could not: across six ranges they confirmed about seventy of Migne's own defects that no mark could reach, because our source had quietly repaired the type first and a sic may only wrap what the facing Latin still carries — restoring his readings moved the band from three such marks to forty-two. Then three readers who could see neither the apparatus nor each other found the thing the apparatus had itself got wrong: at nineteen places the English had printed our conjecture and left Migne's own word with no English at all, and the repair for every one was already sitting in the patch file, written out word for word, passed over because a plausible principle had been allowed to outrank a written instruction. The same readers confirmed what the band had done right — the fifteen steps of the gradual psalms still climb in order, and the one that is missing is missing from Migne —
  'pl/113/liber-psalmorum',                                      // Anselm of Laon and his school — the gloss on the whole Psalter, from the tree planted beside the running waters to the last breath that praises the Lord; the Miserere, deep calling unto deep, the table spread in the presence of enemies, the songs of degrees sung step by step going up, and the harp and organ and well-sounding cymbals of the final Alleluia taken one by one as figures — with a page on which Migne disposes of the longest psalm in the Psalter in a single line of italic, sending the reader to Ambrose and Cassiodorus and Augustine instead, and another where his type has the choir praise the Lady in place of the Lord
  // — 2026-09-04 session: the largest gospel in the block, and the run was built on a finding rather than a hope — the translators were told, before they wrote a line, that on the previous book every correction had come from the words the stints declined to accuse Migne of, and not one from the markers they fired. So none of the eight fired a single [sic:] in forty-four thousand words; they logged about a hundred and forty suspect words instead and named the plate leaf that would settle each. Seventeen corrections followed and twelve came from those declined lists or from a reader's eye falling on something else while a page stood open — five of them places where our digitization had quietly repaired Migne's own broken type, two of which nobody had noticed at all. The lemma checker cleared six divergences that were real, because in a gospel commentary the harmony's own parallels answer a whole-Bible search: one of them is the nativity song, which Migne's page prints in the words of the entry song he is expounding eight lines further down —
  'pl/114/evangelium-secundum-lucam',                            // Anselm of Laon and his school — the gloss on Luke; Gabriel at the altar of incense and the Magnificat, the shepherds and the child in the temple, the good Samaritan, the prodigal son, Dives and Lazarus, the publican who would not lift his eyes, and the road to Emmaus — with a page where the abridgment drops the question mark from Luke's own question, so that the sentence which promises God will avenge his elect reads, until you look at the plate, as a flat denial that he will
  // — 2026-09-03 session: every one of the 23 [var:] and all three [cj:] stood at the plate as Migne's own printing, and no stint had fired a single [sic:] in thirty thousand words — so all seventeen corrections this work needed came instead from the oddities the translators had logged and pointedly refused to attribute, which is the discipline paying for itself. Five of those corrections turned out to be one mechanism, our digitization mis-rejoining a word Migne had broken at a line turn, found by four readers who could not see each other; and five more ran the opposite way, places where the digitization had quietly repaired Migne's own broken type and so hidden a defect that is really his. The non-word prior collapsed inside the single book: four suspect words in one range were every one Migne's, five in another were every one ours. Then the blind polarity read overturned two rulings the apparatus had already closed, including one where the note recorded the right decision and the translation carried the wrong one —
  'pl/114/evangelium-secundum-joannem',                          // Anselm of Laon and his school — the gloss on John; the Word in the beginning and the light no darkness overtakes, the Samaritan woman at the well, the man born blind sent to wash in Siloe, Lazarus called out of the tomb four days dead, the washing of the feet, and the Farewell Discourse through to the empty tomb and the charge to Peter — with a page on which Migne quotes the same verse of John two different ways eight lines apart, each departing from the received text and from the other
  // — 2026-09-03 session: the plate was read before the work shipped, and the split by marker class came out at full strength — all 19 [var:] and both [cj:] stood as Migne's own, while 7 of 8 [sic:] were our digitization's. But the stints had already declined to accuse Migne of the non-words they were surest of, and when those six were put to the plate too they were ours six times out of six; the one [sic:] that survived is a genuine non-word Migne really prints, the first counter-example to a rule that had held ten times for ten. Two defects nobody had marked were found by reading the whole line while checking something four words away, and the blind polarity read sent the plate back a third time — one of its readers saw that an English phrase was smoothed, and was right about that and would have been wrong about the cause, since the corruption was ours and its proposed marker would have accused Migne of a word he never set —
  'pl/114/evangelium-secundum-marcum',                            // Anselm of Laon and his school — the gloss on Mark; the four evangelists as one Gospel, the paralytic let down through the roof, the Syrophoenician woman and the crumbs, the transfiguration, the widow's two mites, and the empty tomb — with a proof-text from which Migne's own page has lost the negation, so that Paul is made to say the opposite of what the gloss quotes him for
  // — 2026-09-01 session: the whole apparatus read at the plate before the work shipped — 73 markers over 25 pages — and the result split cleanly by marker class: every one of the 46 [var:] stood as Migne's own, while 8 of 27 [sic:] were our digitization's, each a single broken word and not one a quoted clause. Two of the eight are the same letter-pair in opposite directions inside one work. The stints' own guesses about whose defect each was were right five times and wrong nine, every failure resting on the internal corroboration that reads as decisive; and the blind polarity read found no dropped negation anywhere, but seven references silently re-bound to the easier noun — one of which had made God the maker of man's mortality in a sentence whose whole point is that the devil was —
  'pl/114/expositio-in-quatuor-evangelia',                       // Walafrid Strabo — the four Gospels expounded together, and one of the two works in this set that is not a book of the Bible; why there are four and not twelve, by the four elements and the four rivers of paradise, then Matthew, Mark, Luke and John each in turn and a closing Capitulatio — with two verses of John from which Migne's own page has lost the negation, so that the stranger is followed and the husband owned
  // — 2026-08-31c session: six of nine owed [sic:]/[var:] candidates turned out to be Corpus Corporum's own corruption, not Migne's — a dropped letter, a wrong ending, a broken l, an inserted syllable, a word split in two, and a letter substitution, five of them landing in one tight span; three candidates were Migne's own printing, including his own inconsistent spelling of Cadesbarne two lines apart. The polarity read caught the session's one real defect on our side, a verb rendered as its near-opposite (exspectat, "awaits," mistranslated as "looks after") in a sentence that had already been touched once for its withdrawn marker —
  'pl/113/liber-deuteronomii',                                    // Anselm of Laon and his school — the gloss on Deuteronomy; the shoe of the Gospel of peace, the phylacteries enlarged and the fringes magnified, the threefold flame that answers nothing in its own argument, and the Song of Moses through his death on Nebo — with a gloss on the new gods Israel found that appears to say the opposite of the verse it explains
  // — 2026-08-31b session: seven of eight owed [sic:] candidates turned out to be Corpus Corporum's own corruption, not Migne's — dropped and doubled letters, one fused word-pair, one split word, one lost to the archive scan's margin clipping and recovered clean on a second witness; only one candidate was Migne's own printing. The polarity read caught the session's one real defect on our side, a collapsed philosophical distinction (Augustine's de ipso / ex ipso) that had left one sentence flatly contradicting its neighbor —
  'pl/114/epistola-ad-romanos',                                   // Anselm of Laon and his school — the gloss on Romans; justification by faith without the works of the law, the wild olive grafted contrary to nature, the whole creation groaning and travailing, and the man who wills what he cannot perform — with grace that goes before the man who wills, where Migne's own compositor had dropped the negation that makes the sentence say the opposite
  // — 2026-08-31 session: all fourteen [var:] stood at the plate, and the gate CREATED five markers instead of destroying any — every one a real word of Migne's that a stint or a blind reader had correctly refused to accuse him of while the column was unread; one of them neither method could have reached alone, since the plate proved the full stop was Migne's and only a reader saw that our English had then given a genitive a dative's job —
  'pl/114/epistola-i-ad-corinthios',                              // Anselm of Laon and his school — the gloss on 1 Corinthians; the foolishness of the cross and the wisdom of this world, the temple that you are, all things to all men, the one body of many members, charity that never falleth away, and the last enemy destroyed — with a lemma where Migne's own note sends you to Luke and his words are Matthew's
  // — 2026-08-30 session: fourteen [var:] stood 14 of 14 at the plate, and the read withdrew TWO [cj:] instead — both conjectures right about the reading and wrong about whose error it was, since Migne had printed neither word our file blamed him for; a stint predicted one of the corruptions without the plate, from the same fault in a second work, and on that reasoning withheld four accusations that would all have been false —
  'pl/114/epistola-ad-hebraeos',                                  // Anselm of Laon and his school — the gloss on Hebrews; the Son as the brightness of glory and figure of the substance, Melchisedech without beginning of days, the two tabernacles and the blood that speaks better than Abel's, and the cloud of witnesses — with a rest that Migne's own page says all heard and not all heard
  // — 2026-08-30 session: the plate gate closed 7 of 7 with no false marker at all, and returned eleven defects our Latin had been reading correctly — five of Migne's own, silently tidied by the digitization, and six it had broken; one dropped letter had manufactured the work's hardest crux, which the translator had reasoned about at length and rightly refused to repair —
  'pl/114/epistola-ii-ad-corinthios',                             // Anselm of Laon and his school — the gloss on 2 Corinthians; the treasure in earthen vessels, the third heaven and the thorn in the flesh, the ministers of God in honour and dishonour — with Isaias's tavern-keepers watering the wine, which Migne prints against the Vulgate because the gloss is aiming it at the false apostles
  // — 2026-08-29 session: the plate gate run in full BEFORE a work shipped — 36 of 37 markers stood where the volume's own prior said two in three would fall, and twelve defects of Migne's came back that the digitization had repaired out of our text before we ever saw them —
  'pl/114/prophetia-jeremiae',                                    // Anselm of Laon and his school — the gloss on Jeremiah; the almond rod of the watcher, the linen girdle rotted by the Euphrates, the potter's house and the oracles against the nations, with a lemma where Migne's own gloss four lines down quotes the verse against itself
  // — 2026-08-29 session: the plate gate's first full run on a new work — nine of thirteen [sic:] markers turned out to be false accusations against Migne, and four of Migne's own defects had been silently repaired out of our text before we ever saw them —
  'pl/113/liber-ecclesiasticus',                                  // Anselm of Laon and his school — the gloss on Ecclesiasticus (Sirach); Wisdom praising herself among the trees and spices of Lebanon, the fear of the Lord as the beginning of wisdom, and the Praise of the Fathers from Enoch to Simon son of Onias — with a lemma where the Vulgate's "plough a lie" is printed "love a lie"
  // — 2026-08-28 session: the first work in the corpus collated against Migne's plate page by page, all 22 of them — 63 patches, five false public claims against Migne withdrawn, and eight real Vulgate divergences recovered that the digitization had quietly erased —
  'pl/114/expositio-in-xx-primos-psalmos',                        // Walafrid Strabo (so Migne) / Anselm of Laon and his school — the gloss on Psalms 1-20, printed from Pez's Thesaurus; Pez cut it at twenty because the rest was already in the Gloss, and the plate showed our transcription departing from Migne about three times a page
  // — 2026-08-28 session: the Glossa's ninth cadence batch, Apocalypse and the Song of Songs, and the one where a single plate page recovered three dropped Hebrew words and settled two identical-looking single-letter divergences in opposite directions —
  'pl/114/apocalypsis-b-joannis',                                 // Anselm of Laon and his school — the gloss on the Apocalypse of John; the seven churches, the seals opened and the New Jerusalem, with a Douay "shortly" that had swallowed Migne's own next lemma
  'pl/113/canticum-canticorum',                                   // Anselm of Laon and his school — the gloss on the Song of Songs; Bride and Bridegroom read as Church and Christ, and a page that had given the Bridegroom's answer to the Bride's own question until the work's own words settled it back
  // — 2026-08-25 session: the Glossa's eighth cadence batch, and the one where three blind reads found not one polarity defect in six books and every repair was a referent instead —
  'pl/114/actus-apostolorum',                                     // Anselm of Laon and his school — the gloss on Acts; Pentecost with the fire's four natures, Stephen's speech and Paul's road, and a line where the plate proved the broken sentence was our full stop and the lost colon Migne's
  'pl/113/liber-proverbiorum',                                    // Anselm of Laon and his school — the gloss on Proverbs; Wisdom read as Christ calling the persecutors back after the passion, and a note citing Isaias for a verse of Ecclesiasticus, caught from the words and never the numeral
  'pl/113/liber-iii-regum',                                       // Anselm of Laon and his school — the gloss on 1 Kings; Solomon's temple as the Church built of living stones, and a citation that names not just the wrong book but the wrong Testament, for the very verse the gloss is expounding
  'pl/113/liber-paralipomenon-i',                                 // Anselm of Laon and his school — the gloss on 1 Chronicles; the ark brought up to Sion, and a page where a relative bound to the nearest noun had handed the Incarnation and the harrowing of hell to the company of the saints
  'pl/113/liber-paralipomenon-ii',                                // Anselm of Laon and his school — the gloss on 2 Chronicles; Solomon's dedication and the reforming kings, with Athalia restored to her own sex and the grace of baptism held apart from the grace of confirmation
  // — 2026-08-24 session: the Glossa's seventh cadence batch, the historical books, and the one where the plate went against our own transcription fifteen times out of fifteen —
  'pl/113/liber-i-regum',                                         // Anselm of Laon and his school — the gloss on 1 Samuel; Hannah's song read as the Church's, Saul rejected and David chosen, and a clause where God, not Phalti, is the one who keeps him from touching Michol
  'pl/113/liber-ii-regum',                                        // Anselm of Laon and his school — the gloss on 2 Samuel; David's lament over Saul and Jonathan, Absalom's revolt, and a page that had said Absalom was cast out for the sins his father was punished for
  'pl/113/liber-iv-regum',                                        // Anselm of Laon and his school — the gloss on 2 Kings; Elisha and the axe-head, Hezekiah's prayer and the fall of Jerusalem, with the crown that was set on Joachaz against Pharao's will and not his own
  'pl/113/liber-i-esdrae',                                        // Anselm of Laon and his school — the gloss on Ezra, from Bede; the temple rebuilt among enemies, and an editorial note in which Migne slipped into his own French and our source quietly translated him back
  // — 2026-08-23 session: the Glossa's sixth cadence batch, and the one where the plate went against our own transcription seven times —
  'pl/114/epistola-ad-galatas',                                   // Anselm of Laon and his school — the gloss on Galatians; the law as schoolmaster and the freedom of the sons, with the negative displaced onto God's own name at 584D and rendered where Migne set it
  'pl/113/liber-sapientiae',                                      // Anselm of Laon and his school — the gloss on Wisdom, translated from Greek and never in the Hebrew canon; the souls of the just in the hand of God, and a reward that surpasses rather than one that is won
  'pl/113/liber-josue-ben-nun',                                   // Anselm of Laon and his school — the gloss on Joshua, read through Origen; the whole commentary turns on the name Jesus, which Migne alternates with Josue and which is left standing in both
  'pl/114/prophetia-baruch',                                      // Anselm of Laon and his school — the gloss on Baruch, which is a preface and nothing else, because the old copies carried the text of Baruch with no exposition at all, and Migne says so himself
  // — 2026-08-19 session: the Glossa's fifth cadence batch, two epistles and two Old Testament histories —
  'pl/114/epistola-i-b-joannis',                                  // Anselm of Laon and his school — the gloss on 1 John; God is love, and a lemma whose own gloss corrects it by naming the verse it belongs to
  'pl/113/liber-judicum',                                         // Anselm of Laon and his school — the gloss on Judges, read largely from Augustine's LXX-based Latin rather than the Vulgate; Gideon's fleece, and a number the text's own reckoning refutes
  'pl/113/liber-nehemiae',                                        // Anselm of Laon and his school — the gloss on Nehemiah, from Bede; the wall rebuilt as the Church repaired, and a sentence restored from the plate after our source skipped a whole line of it
  'pl/114/epistola-ad-ephesios',                                  // Anselm of Laon and his school — the gloss on Ephesians; the armour of God, and three lemmata whose divergence from the Vulgate is what the gloss is arguing from
  // — 2026-08-19 session: the Glossa's fourth cadence batch, three epistles and a wisdom book —
  'pl/113/liber-ecclesiastes',                                    // Anselm of Laon and his school — the gloss on Ecclesiastes, on Jerome's text; vanity read as the creature subjected to it unwilling, and Migne's lemmata carrying Old-Latin readings the Vulgate does not
  'pl/114/epistola-i-b-petri',                                    // Anselm of Laon and his school — the gloss on 1 Peter; the living stones and the chosen race, with a gloss whose note cites Matthew for a sentence of Luke's
  'pl/114/epistola-canonica-b-jacobi',                            // Anselm of Laon and his school — the gloss on James; faith without works and the tongue as a fire, with Migne's plate denying at one turn what its own next clause requires
  'pl/114/epistola-i-ad-timotheum',                               // Anselm of Laon and his school — the gloss on 1 Timothy; Paul first among sinners by rank and not by time, the gloss's own point and one our first English had reversed
  // — 2026-08-18 session: the Glossa's third cadence batch, two Pauline epistles and two Old Testament books —
  'pl/113/liber-esther',                                          // Anselm of Laon and his school — the gloss on Esther, read with Vasthi as the synagogue put away and Esther as the Church taken in; Migne's lemmata diverge from the Vulgate more here than in most books
  'pl/113/liber-judith',                                          // Anselm of Laon and his school — the gloss on Judith, read throughout as the Church against the devil; her beauty her doctrine, and the sword taken from his own bedside
  'pl/114/epistola-ad-colossenses',                               // Anselm of Laon and his school — the gloss on Colossians; the fulness of the Godhead bodily, the handwriting of the decree blotted out, and a lemma built on a word the Vulgate does not print
  'pl/114/epistola-ad-philippenses',                              // Anselm of Laon and his school — the gloss on Philippians; the hymn of Christ's self-emptying, closely argued, and a lemma whose gloss expounds a crown the lemma has lost
  // — 2026-08-18 session: the Glossa's second cadence batch, four epistles and its first Old Testament book since Ruth —
  'pl/113/liber-tobiae',                                          // Anselm of Laon and his school — the gloss on Tobit, read from Bede as an allegory of the Church; lemmata in guillemets, and Migne abridging his source seventeen times with etc., usque ad
  'pl/114/epistola-ii-b-petri',                                   // Anselm of Laon and his school — the gloss on 2 Peter; the false teachers and the day that comes as a thief, with Migne's lemma printing indoctas where the Vulgate has doctas
  'pl/114/epistola-ii-ad-timotheum',                              // Anselm of Laon and his school — the gloss on 2 Timothy; the deposit guarded, the soldier unentangled, and a lemma that drops the patience its own exposition rests on
  'pl/114/epistola-ii-ad-thessalonicenses',                       // Anselm of Laon and his school — the gloss on 2 Thessalonians; the man of sin and the restrainer, with Migne's refuga for the Vulgate's discessio — a deserter, not a departure
  'pl/114/epistola-i-ad-thessalonicenses',                        // Anselm of Laon and his school — the gloss on 1 Thessalonians; the dead in Christ and the day as a thief, and a lemma preserving an Ore the Vulgate does not print
  // — 2026-08-18 session: the Glossa's first cadence batch, five short New Testament books —
  'pl/114/epistola-ad-titum',                                     // Anselm of Laon and his school — the gloss on Titus; presbyters and bishops held apart, and the identification left as Migne's own act
  'pl/114/epistola-catholica-judae',                              // Anselm of Laon and his school — the gloss on Jude; the fallen angels, Cain and Balaam and Core, and a verse Migne misnumbers
  'pl/114/epistola-ad-philemonem',                                // Anselm of Laon and his school — the gloss on Philemon; Onesimus asked back as Paul's own viscera, with the debt charged to Paul
  'pl/114/epistola-iii-b-joannis',                                // Anselm of Laon and his school — the gloss on 3 John; Gaius, Diotrephes who loves the first place, and Demetrius
  'pl/114/epistola-ii-b-joannis',                                 // Anselm of Laon and his school — the gloss on 2 John; a warning against heretics, down to the refusal of the ordinary greeting
  // — 2026-08-18 session: the Glossa ordinaria opens, one small book first —
  'pl/113/liber-ruth',                                            // Anselm of Laon and his school — the standard medieval gloss on Ruth, read throughout as the calling of the Gentiles; the conventions pilot for the whole Glossa block
  // - 2026-08-18 session: the seventh Song commentary, and the first work carrying Migne's own conjecture notes -
  'pl/202/expositio-in-cantica-canticorum',                       // Gilbert Foliot - the Song verse by verse; 72 of Migne's foot-of-page conjectures recovered from the plate and printed on its cruces page
  // — 2026-08-17 session: Nebuchadnezzar's dreams read as the map of a soul's decline and repair —
  'pl/196/de-eruditione-hominis-interioris',                     // Richard of St Victor (attrib.) — the statue, the tree and the four beasts as stages of ruin; breaks off unfinished
  // — 2026-08-17 session: the sixth Song commentary, and the first work whose lemma words were named per agent —
  'pl/196/explicatio-in-cantica-canticorum',                     // Richard of St Victor (attrib.) — the Song verse by verse, 42 chapters, closing on a rhymed Marian laus
  // — 2026-08-15 session: the corpus's first liturgical ordo (Fable mini-pilot) —
  'pl/138/ordo-ad-regem-benedicendum',                           // Auctor incertus — a coronation rite from a 12th/13th-c. Vienna codex
  // — 2026-08-14 session: Ambrose enters the Song queue —
  'pl/15/commentarius-in-cantica-canticorum',                    // Ambrose of Milan — the Song read through an Old Latin / LXX text, not the Vulgate
  // — 2026-08-09 session: the largest work yet englished, and the same author twice running —
  'pl/203/commentaria-in-cantica-canticorum',                    // Philip of Harvengt — the full Song commentary, six books, 126,797 Latin words
  // — 2026-08-08 session (later): back to the PL Song-of-Songs queue —
  'pl/203/moralitates-in-cantica-canticorum',                    // Philip of Harvengt — the moral sense of the Song, seven Tomes
  // — 2026-08-08 session: first Dorotheus work; PG 88 opens —
  'pg/88/epistolae-ad-diversos',                                 // Dorotheus of Gaza — eight letters of spiritual direction, our own plate OCR
  // — 2026-08-05 session: third of the four Glabas sermons —
  'pg/139/sermo-iii-in-annuntiationem',                          // Isidore Glabas — the Annunciation, Sermon III of the set
  // — 2026-08-04 session: the Palestine block opens; FIRST PG work whose Greek is
  //   our own OCR of the plate rather than Calfa (PG 89 has no Calfa text) —
  'pg/89/the-letter-of-antiochus-the-monk-to-eustathius',        // Antiochus of Mar Saba — the 614 massacre of the Laura, to Eustathius of Ancyra
  // — 2026-08-01 session (later): first §8a.C queue addition after the PG gate opened —
  'pg/139/sermo-ii-in-praesentationem',                          // Isidore Glabas — Entry of the Theotokos into the Holy of Holies, Sermon II of the set
  // — 2026-08-01 session: the PG paired pilot ships, three works, three genres —
  'pg/118/commentarius-in-epistolam-ad-philippenses',            // Oecumenius catena — on Philippians, lemma-and-gloss (first PG 118 work)
  'pg/139/sermo-i-in-nativitatem',                               // Isidore Glabas — Nativity of the Theotokos, high Byzantine homily
  'pg/139/dialogi-de-processione-spiritus-sancti',               // Nicetas of Maroneia — Greek-Latin dialogue on the procession of the Spirit
  // — 2026-07-31 session (later) —
  'pl/115/enarrationes-in-cantica-canticorum',                   // Angelomus of Luxeuil — on the Song of Songs, dedicated to Emperor Lothair I
  // — 2026-07-31 session —
  'pl/112/commentaria-in-cantica',                               // Rabanus Maurus — on the ten canticles sung at Lauds
  // — 2026-07-30 session: the 53-chunk tier, largest single work in the corpus —
  'pl/70/expositio-in-cantica-canticorum',                       // ps.-Cassiodorus — on the Song of Songs
  'pl/175/homiliae-in-ecclesiasten',                             // Hugh of St Victor — nineteen homilies on Ecclesiastes
  // — 2026-07-29 session: 2 works, the 19- and 22-chunk tier —
  'pl/196/in-visionem-ezechielis',                               // Richard of St Victor — on Ezekiel's vision of the temple
  'pl/175/adnotatiunculae-in-threnos',                           // Hugh of St Victor — brief notes on Lamentations
  // — 2026-07-28 session (fifth): 3 works, 16- and 17-chunk tier —
  'pl/164/expositio-in-cantica-canticorum',                      // Bruno of Segni — on the Song of Songs (first of the Song commentaries)
  'pl/196/de-exterminatione-mali-et-promotione-boni',            // Richard of St Victor — the driving out of evil and the advancement of good
  'pl/176/expositio-in-regulam-s-augustini',                     // Hugh of St Victor — on the Rule of Augustine
  // — 2026-07-28 session (fourth): 4 works, 5- to 15-chunk tiers, smallest-first —
  'pl/175/adnotatiunculae-in-joelem',                            // Hugh of St Victor — brief notes on Joel
  'pl/196/expositio-de-tabernaculo',                             // Richard of St Victor — on the tabernacle, with the concordance of regnal years
  'pl/175/expositio-in-abdiam',                                  // Hugh of St Victor — on Obadiah
  'pl/196/sermo-de-missione-spiritus-sancti',                    // Richard of St Victor — on the sending of the Holy Spirit
  // — 2026-07-28 session (later): 6 works, 6- to 9-chunk tiers, smallest-first —
  'pl/176/de-sacramentis-legis-naturalis-et-scriptae',          // Hugh of St Victor — on the sacraments of the natural and written law
  'pl/196/de-verbo-incarnato',                                  // Richard of St Victor — on the Word incarnate
  'pl/175/adnotationes-in-libros-regum',                        // Hugh of St Victor — notes on the books of Kings
  'pl/176/de-virginitate-b-mariae',                             // Hugh of St Victor — on the virginity of the Blessed Mary
  'pl/196/explicatio-aliquorum-passuum-difficilium-apostoli',   // Richard of St Victor — some difficult passages of the Apostle explained
  'pl/175/de-scripturis-et-scriptoribus-sacris',                // Hugh of St Victor — on the sacred writings and their writers
  // — 2026-07-28 session: 6 works, 4- and 5-chunk tiers, smallest-first —
  'pl/196/de-gemino-paschate',                                 // Richard of St Victor — on the twofold Passover
  'pl/196/de-differentia-sacrificii-abrahae-a-sacrificio-b-mariae-virginis', // Richard of St Victor — Abraham's sacrifice vs. the Virgin's
  'pl/196/de-sacrificio-david-prophetae',                      // Richard of St Victor — on the sacrifice of David the prophet
  'pl/176/de-modo-orandi',                                     // Hugh of St Victor — on the manner of praying
  'pl/176/de-sapientia-animae-christi',                        // Hugh of St Victor — on the wisdom of Christ's soul
  'pl/145/de-dignitate-sacerdotii',                            // Peter Damian — on the dignity of the priesthood
  // — 2026-07-24 session: 9 works, 3-chunk tier, smallest-first —
  'pl/145/de-picturis-principum-apostolorum',                  // Peter Damian — on the pictures of the chief apostles
  'pl/173/epistolae',                                          // Peter the Deacon — letters
  'pl/190/vita-et-passio-s-thomae-cantuariensis',              // (Elias of Evesham?) — life & passion of Thomas of Canterbury
  'pl/204/annales',                                            // Annals of Saint-Vanne, Verdun
  'pl/150/liber-qualiter-adventus-domini-celebretur',          // Berno of Reichenau — how Advent is to be celebrated
  'pl/13/addenda',                                             // Various — addenda to the Damasus volume
  'pl/47/sermones',                                            // ps.-Augustine — sermons
  'pl/83/norma-vivendi',                                       // Anonymous — a rule of living
  'pl/101/dubia-alia',                                         // ps.-Alcuin — miscellaneous dubia
  // — 2026-07-20 session (Set A): 10 works, 2-chunk tier —
  'pl/17/philosophorum-aliquot-epistolae',                     // Various — letters of the Seven Sages
  'pl/87/analecta',                                            // Various — analecta
  'pl/90/de-computo',                                          // (Bede?) — on the computus (numeral dialogue)
  'pl/94/chronicon-breve',                                     // Anonymous — a short chronicle
  'pl/96/tractatus',                                           // Anonymous — tractate on the descent to hell
  'pl/98/appendix-ad-epistolas',                               // Various — appendix to the letters
  'pl/134/testamentum',                                        // Atto of Vercelli et al. — testament
  'pl/137/appendix-ad-translationem-corporis-s-hunegundis',    // Anonymous — appendix to the translation of St Hunegund
  'pl/138/de-prandio-monachorum',                              // Anonymous — on the monks' meal
  'pl/141/de-monasterio-fructuariensi',                        // Anonymous — on the monastery of Fruttuaria
  // — 2026-07-18/19 session: 19 works, smallest-first across the whole frontier —
  'pl/18/exhortatio-ad-monachos',                               // Anonymous — exhortation to monks
  'pl/184/in-festo-s-andreae',                                  // Nicholas of Clairvaux — for the feast of St Andrew
  'pl/144/vita-s-mauri',                                        // Peter Damian — life of St Maurus
  'pl/144/passio-ss-florae-et-lucillae',                        // Peter Damian — passion of SS. Flora and Lucilla
  'pl/104/de-modo-regiminis-ecclesiastici',                     // Agobard of Lyon — on the manner of church governance
  'pl/150/de-celanda-confessione',                              // Lanfranc of Canterbury — on keeping confession secret
  'pl/145/de-castitate-et-mediis-eam-tuendi',                   // Peter Damian — chastity and the means of guarding it
  'pl/125/quae-exsequi-debeat-episcopus',                       // Hincmar of Reims — what a bishop must carry out
  'pl/59/sermo-in-rogationibus',                                // Avitus of Vienne — sermon for the Rogations
  'pl/42/de-unitate-sanctae-trinitatis',                        // Anonymous — the unity of the Holy Trinity
  'pl/184/in-parabolam-de-decem-virginibus',                    // Anonymous — the parable of the ten virgins
  'pl/125/instructio-ad-ludovicum-balbum',                      // Hincmar of Reims — instruction to Louis the Stammerer
  'pl/112/de-passione-domini',                                  // Rabanus Maurus — on the Lord's passion
  'pl/101/vita-s-martini-turonensis',                           // Alcuin — life of St Martin of Tours
  'pl/207/de-divisione-et-scriptoribus-sacrorum-librorum',      // Peter of Blois — division and authors of the sacred books
  'pl/183/flores-seu-sententiae-ex-s-bernardo',                 // Anonymous — florilegium of Bernard
  'pl/162/epistola',                                            // Anselm of Laon — letter
  'pl/160/homilia-de-villico-iniquitatis',                      // Odo of Cambrai — homily on the unjust steward
  'pl/155/de-primordiis-et-inventione-sacrae-religionis-hierosolymorum', // Anonymous — origins of the Hospitallers
  'pl/196/declarationes-nonnullarum-difficultatum-scripturae',  // Richard of St Victor — resolving scriptural difficulties
  'pl/175/adnotatiunculae-in-librum-judicum',                   // Hugh of St Victor — notes on Judges
  'pl/196/de-judiciaria-potestate-in-finali-et-universali-judicio', // Richard of St Victor — judiciary power at the last judgment
  'pl/176/institutiones-in-decalogum',                          // Hugh of St Victor — instruction on the Decalogue
  'pl/176/de-fructibus-carnis-et-spiritus',                     // Hugh of St Victor — the fruits of flesh and spirit
  'pl/196/de-superexcellenti-baptismo-christi',                 // Richard of St Victor — the surpassing baptism of Christ
  'pl/176/epistolae',                                           // Hugh of St Victor — letters
  'pl/196/de-spiritu-blasphemiae',                              // Richard of St Victor — the spirit of blasphemy
  'pl/176/de-quatuor-voluntatibus-in-christo',                  // Hugh of St Victor — the four wills in Christ
  'pl/196/epistolae-et-miscellanea',                            // Richard of St Victor — letters & miscellany
  'pl/196/quomodo-christus-ponitur-in-signum-populorum',        // Richard of St Victor — Christ set as a sign
  'pl/196/de-tribus-appropriatis-personis-in-trinitate',        // Richard of St Victor — the three appropriations in the Trinity
  'pl/176/de-potestate-et-voluntate-dei',                       // Hugh of St Victor — the power and will of God
  'pl/196/quomodo-spiritus-sanctus-est-amor-patris-et-filii',   // Richard of St Victor — the Spirit as love of Father and Son
  'pl/196/de-comparatione-christi-ad-florem-et-mariae-ad-virgam', // Richard of St Victor — Christ the flower, Mary the rod
  'pl/175/adnotatiuncula-in-librum-ruth',                       // Hugh of St Victor — note on Ruth
  'pl/50/commonitoria',                                         // Vincent of Lérins — Commonitorium (fresh rendering of a translated classic)
  'pl/175/quaestiones-in-epistolas-pauli',                      // Hugh of St Victor (Victorine school) — Pauline questions
  'pl/175/expositio-in-hierarchiam-coelestem-s-dionysii',       // Hugh of St Victor (Victorine school) — Ps.-Dionysius commentary
  'pl/67/explicatio-in-cantica-canticorum',                     // Justus of Urgell — earliest Latin Song commentary
  'pl/100/in-cantica-canticorum',                               // Alcuin
  'pl/184/commentatio-in-cantica-canticorum-ex-bernardo-contexta', // William of St-Thierry
  'pl/175/explanatio-in-canticum-b-mariae',                     // Hugh of St Victor — Magnificat
  'pl/40/expositio-cantici-magnificat',                         // Anonymous (ps.-Augustine) — Magnificat
  'pl/150/commentaria-in-cantica-canticorum',                   // Robert of Tombelaine
  'pl/162/enarrationes-in-cantica-canticorum',                  // Anselm of Laon
  'pl/117/commentarium-in-cantica-canticorum',                  // Haimo
  'pg/139/chronographia',                                       // Joel (live)
  'pl/139/canones',                                             // Abbo (live)
];

const fmt = n => n.toLocaleString('en-US');

// ---------- scan built work pages: the englished set ----------

// pair partner of a Migne PG column (Greek|Latin spread): 223|224, 287|288 …
const partner = n => (n % 2 === 0 ? n - 1 : n + 1);

const works = [];
for (const series of ['pl', 'pg']) {
  const seriesDir = path.join(ROOT, 'site', series);
  if (!fs.existsSync(seriesDir)) continue;
  for (const vol of fs.readdirSync(seriesDir)) {
    if (!/^\d+$/.test(vol)) continue;
    for (const slug of fs.readdirSync(path.join(seriesDir, vol))) {
      const page = path.join(seriesDir, vol, slug, 'index.html');
      if (!fs.existsSync(page)) continue;
      const html = fs.readFileSync(page, 'utf8');
      let t = html.match(/<title>(.*?), (.*?) — P[LG] \d+, \d+–\d+ · Migne<\/title>/);
      if (!t) { const bare = html.match(/<title>(.*?) — P[LG] \d+, \d+–\d+ · Migne<\/title>/); if (bare && /<meta name="migne-pg-key" content="maximus-confessor-vita">/.test(html)) t = [bare[0], 'Auctor incertus', bare[1]]; }   // the anonymous Life: a bare title (build-work-page-pg), author as the registry holds it
      if (!t) { console.error(`cannot parse <title> of ${page}`); process.exit(1); }
      const anchors = [...new Set([...html.matchAll(/id="c(\d+[a-d]?)"/g)].map(m => m[1]))];
      if (!anchors.length) { console.error(`no column anchors in ${page}`); process.exit(1); }
      const nums = anchors.map(a => parseInt(a, 10));
      let colFirst = Math.min(...nums), colLast = Math.max(...nums);
      if (series === 'pg') {
        // anchors are the Greek columns only; the citable range spans the pair
        colFirst = Math.min(colFirst, partner(colFirst));
        colLast = Math.max(colLast, partner(colLast));
      }
      // the page states its own identity; the title never identified it (see
      // scripts/lib/first-english.mjs on the 176 colliding volume+title keys).
      const idno = (html.match(/<meta name="migne-idno" content="(\d+)">/) || [])[1] ?? null;
      works.push({
        series, vol: parseInt(vol, 10), slug, path: `/${series}/${vol}/${slug}/`,
        title: t[2], author: t[1], colFirst, colLast, anchors, idno,
      });
    }
  }
}

// ---------- registries: volumes, counts, queue ----------

const volReg = JSON.parse(read('data/volumes.json'));
const volumes = { pl: {}, pg: {} };
for (const v of volReg.volumes) {
  const series = v.series.toLowerCase();
  const num = String(parseInt(v.tome, 10)); // split tomes (PG 7-1, 7-2 …) share a number
  const arch = v.links.find(l => l.source === 'archive');
  // every real volume gets an entry (the resolver validates ranges against
  // this map); scan only where an archive.org copy exists
  if (!volumes[series][num]) volumes[series][num] = arch ? { scan: arch.id } : {};
  else if (arch && !volumes[series][num].scan) volumes[series][num].scan = arch.id;
}
volumes.pg['162'] = { ghost: true };
const plCount = new Set(volReg.volumes.filter(v => v.series === 'PL').map(v => parseInt(v.tome, 10))).size;
const pgCount = new Set(volReg.volumes.filter(v => v.series === 'PG').map(v => parseInt(v.tome, 10))).size;
if (plCount !== 221 || pgCount !== 161) {
  console.error(`unexpected shelf counts: PL ${plCount}, PG ${pgCount}`); process.exit(1);
}

const worksData = JSON.parse(read('data/works.json'));
const counts = worksData.counts;

// PG works live outside the PL-derived works.json, so they are looked up in their
// own register. This READS data/pg-works.json rather than hardcoding a list: that
// file already carried `translationStatus` + `translationStatusVerified` per work
// and no script read either field, so the status was being maintained by hand and
// then ignored (2026-07-28). A PG work claims "first" only on an explicit verified
// none — never by defaulting, so a lookup miss cannot inherit the claim.
const PG_FIRSTS = (() => {
  const p = path.join(ROOT, 'data/pg-works.json');
  if (!fs.existsSync(p)) return new Set();
  const out = new Set();
  for (const w of (JSON.parse(fs.readFileSync(p, 'utf8')).works ?? [])) {
    if (w.translationStatus === 'none' && w.translationStatusVerified)
      out.add(`/${w.series}/${w.volume}/${w.slug}/`);
  }
  return out;
})();

// The priority badge. Rule, sets and lookup all live in
// scripts/lib/first-english.mjs — imported, never re-implemented, because this
// claim has already failed twice by being written in two places at once.
const plStatus = loadPlStatusByIdno(ROOT);
const isFirstEnglish = w => w.series === 'pg'
  ? PG_FIRSTS.has(w.path)
  : isFirstEnglishPL(w.idno, plStatus, m => console.warn(`  (${w.path}: ${m})`));

// ⛔ THE CHECK THAT WOULD HAVE CAUGHT BOTH FAILURES. The badge is written on two
// surfaces — this landing page and the work page one click below — and twice now
// they have disagreed in production, each time invisibly: status codes are 200 on
// both, and no reader compares them. Every built page is already in hand here, so
// assert that what a page SAYS about itself equals what this build COMPUTES for it.
// Sharing the helper makes divergence unlikely; this makes it loud.
const claimDrift = [];
for (const w of works) {
  const html = fs.readFileSync(path.join(ROOT, 'site', w.path, 'index.html'), 'utf8');
  const m = html.match(/<span class="first( fresh)?">([^<]+)<\/span>/);
  const onPage = m ? m[2] : '(no badge)';
  const computed = isFirstEnglish(w) ? 'First English translation' : 'New English translation';
  if (onPage !== computed) claimDrift.push(`  ${w.path}  page says "${onPage}", landing computes "${computed}"`);
}
if (claimDrift.length) {
  console.error(`${claimDrift.length} work page(s) disagree with the landing about the priority claim:`);
  console.error(claimDrift.join('\n'));
  console.error('Rebuild the work pages (node scripts/build-work-page.mjs <idno>) — do NOT deploy this.');
  process.exit(1);
}

const authorsReg = JSON.parse(read('data/triage/authors-status.json'));
const queueAuthors = authorsReg.authors.filter(a => a.status === 'none' && a.verified).length;

// ---------- shelves, server-rendered ----------

function shelfHtml(series, count, { ghost } = {}) {
  const S = series.toUpperCase();
  const spines = [];
  for (let i = 1; i <= count; i++) {
    const tall = i % 9 === 0 ? ' tall' : '';
    const w = works.find(x => x.series === series && x.vol === i);
    if (w) {
      spines.push(`<a class="spine englished${tall}" href="${w.path}" title="${S} ${i} — ${w.author}, ${w.title}"></a>`);
    } else {
      spines.push(`<span class="spine${tall}" title="${S} ${i}"></span>`);
    }
  }
  if (ghost) spines.push(`<span class="spine ghost" title="${S} ${ghost} — destroyed in the fire of 1868"></span>`);
  return spines.join('');
}

// ---------- recently englished ----------

const recent = RECENT.map(p => {
  const w = works.find(x => x.path === `/${p}/`);
  if (!w) { console.error(`RECENT lists ${p} but no built page found`); process.exit(1); }
  return w;
});
for (const w of works) {
  if (!RECENT.includes(w.path.slice(1, -1))) {
    console.error(`built work ${w.path} is not in the RECENT list — add it (newest first)`);
    process.exit(1);
  }
}
const recentHtml = recent.map(w => {
  const badge = badgeHtml(isFirstEnglish(w));
  return `    <li>
      <span class="work"><a href="${w.path}">${w.author}, <i>${w.title}</i></a>${badge}</span>
      <span class="cite">${w.series.toUpperCase()} ${w.vol}, ${w.colFirst}–${w.colLast}</span>
    </li>`;
}).join('\n');

// ---------- the landing page ----------

const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Migne — Patrologiæ Cursus Completus, open</title>
<meta name="description" content="Every column of Migne's Patrologia Latina and Graeca, readable and citable — and, work by work, for the first time in English.">
<link rel="canonical" href="https://migne.app/">
<!-- Open Graph -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="Migne">
<meta property="og:title" content="Migne — Patrologiæ Cursus Completus, open">
<meta property="og:description" content="Every column of Migne's Patrologia Latina and Graeca, readable and citable — and, work by work, for the first time in English.">
<meta property="og:url" content="https://migne.app/">
<meta property="og:image" content="https://migne.app/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Migne — a shelf of Patrologia volumes in vert-empire green and gilt, with PG 162 shown as a ghost.">
<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Migne — Patrologiæ Cursus Completus, open">
<meta name="twitter:description" content="Every column of Migne's Patrologia Latina and Graeca, readable and citable — and, work by work, for the first time in English.">
<meta name="twitter:image" content="https://migne.app/og.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=GFS+Didot&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script defer src="/_vercel/insights/script.js"></script><script defer src="https://wrootpress.com/shelves.js"></script>
</head>
<body>

<header class="bar">
  <a class="wordmark" href="/">MIGNE<span class="tld">.APP</span></a>
${nav()}
</header>

<section class="titlepage">
  <hr class="rule-heavy">
  <hr class="rule-light">
  <h1>PATROLOGIÆ<br>CURSUS COMPLETUS</h1>
  <p class="series">OMNIUM SS. PATRUM, DOCTORUM SCRIPTORUMQUE ECCLESIÆ</p>
  <p class="fleuron">❦</p>
  <p class="thesis">Every column of the Latin and Greek Fathers, readable and citable — and, work by work, <b>for the first time in English.</b></p>
</section>

<section class="resolver" aria-label="Citation resolver">
  <form action="/resolve/" method="get">
    <select name="s" aria-label="Series">
      <option value="pl">PL</option>
      <option value="pg">PG</option>
    </select>
    <input type="text" name="vc" placeholder="139 : 473 A" aria-label="Volume and column">
    <button type="submit">RESOLVE</button>
  </form>
  <p class="hint">Any Migne citation is an address here — <a href="/pl/139/473a">PL 139, 473A → Abbo of Fleury, <i>Canones</i></a></p>
</section>

<section class="shelves" aria-label="The corpus, volume by volume">
  <div class="shelf-head">
    <h2>The Shelf</h2>
    <span class="legend"><span class="gilt-dot"></span>gilt label — carries English &nbsp;·&nbsp; dashed — PG 162, burned 1868</span>
  </div>
  <div class="shelf" id="shelf-pl-sec">
    <div class="shelf-inner" id="shelf-pl"><span class="shelf-label">PL&nbsp;1–221</span>${shelfHtml('pl', 221)}</div>
  </div>
  <div style="height:6px"></div>
  <div class="shelf" id="shelf-pg-sec">
    <div class="shelf-inner" id="shelf-pg"><span class="shelf-label">PG&nbsp;1–161</span>${shelfHtml('pg', 161, { ghost: 162 })}</div>
  </div>
</section>

<section class="ledger" aria-label="The corpus in figures">
  <div class="entry">
    <div class="figure">${fmt(counts.words)}</div>
    <div class="gloss">Latin words in the Patrologia Latina — ${fmt(counts.works)} works across ${fmt(plCount)} volumes, every one mapped and citable here from the start.</div>
  </div>
  <div class="entry">
    <div class="figure">387 volumes</div>
    <div class="gloss">PL 1–221 and PG 1–161, published 1844–1866 at Petit-Montrouge. Volume 162 of the Greek series burned before publication; its ghost keeps its place on the shelf.</div>
  </div>
  <div class="entry">
    <div class="figure">${fmt(queueAuthors)} authors</div>
    <div class="gloss"><em>verified never translated</em> — millions of words with no English in 180 years. That is the queue this site exists to work through.</div>
  </div>
</section>

<section class="recent" id="recent" aria-label="Recently Englished">
  <h2>Recently Englished</h2>
  <ol>
${recentHtml}
  </ol>
</section>

<section class="support" aria-label="Support the translation">
  <h2>Support the Translation</h2>
  <p>The Patrologia has never been Englished, and at 387 volumes it never will be by hand. This site translates it work by work: the map of every column is built and citable; what remains is a compute bill. Contributions go directly to the queue — ${fmt(queueAuthors)} authors with no English in 180 years.</p>
  <div class="support-tiers">
    <a href="https://buy.stripe.com/6oUcN4fPfb5cfQS6Lh4gg06" target="_blank" rel="noopener">$10 &mdash; a column</a>
    <a href="https://buy.stripe.com/fZu14mdH74GObAC4D94gg07" target="_blank" rel="noopener">$300 &mdash; a work</a>
    <a href="https://buy.stripe.com/cNi5kC8mN2yG5ce6Lh4gg0b" target="_blank" rel="noopener">$10/mo &mdash; patron</a>
  </div>
  <p class="support-fine">Migne ran his press as a funded enterprise; the translation runs the same way. Everything here is free and stays free whether you give or not. Wroot Press is a small independent press — an imprint of Wroot Labs LLC, not a charity. Contributions aren't tax-deductible; they buy compute.</p>
</section>

<footer class="colophon">
  <p class="motto">Du bon, à bon marché — carried to its limit: <span class="free">the good, free.</span></p>
  <p class="migne-line">“I confess to you in closing that my ambition is to die as the priest who will have been the most useful to the Church.” — J.-P. Migne to Dom Pitra, 1863</p>
  <p class="fine">A WROOT PRESS WORK · THE TEXTS ARE THE CHURCH'S · THE SITE IS YOURS</p>
  <p class="fine rights">The Latin and Greek are public domain. The English translations, notes, and structured text are &copy; 2026 Wilson Pruitt, licensed <a href="/rights/">CC BY&#8209;NC&nbsp;4.0</a> &mdash; free to share and build on, not to sell. <a href="/rights/">Commercial use, ask.</a></p>
</footer>

<script>
/* The URL scheme IS the product: submit navigates to the citation address
   itself; the form action stays as a no-JS fallback to /resolve/. */
document.querySelector('.resolver form').addEventListener('submit', function (e) {
  var m = this.vc.value.trim()
    .match(/^(?:p\\.?\\s*[lg]\\.?\\s*)?(\\d{1,3})[\\s.:,;·]+(\\d{1,4})[\\s.]*([a-dA-D]?)\\.?$/);
  if (!m) return;
  e.preventDefault();
  location.assign('/' + this.s.value + '/' + parseInt(m[1], 10) + '/' +
    parseInt(m[2], 10) + (m[3] || '').toLowerCase());
});
</script>

</body>
</html>
`;

fs.writeFileSync(path.join(ROOT, 'site/index.html'), html);

// ---------- resolver data ----------

const resolverData = {
  works: works.map(w => ({
    series: w.series, vol: w.vol, slug: w.slug, path: w.path,
    title: w.title, author: w.author,
    colFirst: w.colFirst, colLast: w.colLast, anchors: w.anchors,
  })),
  volumes,
};
fs.writeFileSync(path.join(ROOT, 'site/resolver-data.json'), JSON.stringify(resolverData));

console.log(`built site/index.html (${works.length} englished works, PL ${plCount} + PG ${pgCount}+ghost spines, queue ${queueAuthors}) + site/resolver-data.json (${Object.keys(volumes.pl).length} PL / ${Object.keys(volumes.pg).length} PG volume scans)`);
