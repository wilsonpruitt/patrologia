# BOETHIUS ATTRIBUTION CHECK (Step 0 of BOETHIUS-PRINT-PLAN.md)

Date 2026-12-23. All 29 texts with author "Boetius" in `data/works.json`. A statement is sourced only if I opened the
page. "(snippet)" marks a fact I saw only in a web-search result summary, page not opened: treat as unverified lead.
Anything unsourced is written "not found". Our own Latin (`src/latin/<idno>/`) was used only to match titles, column
ranges and openings.

Abbreviations of sources (all opened unless marked):
- SEP = https://plato.stanford.edu/ENTRIES/boethius/
- IEP = https://iep.utm.edu/boethius
- AL-III = https://www.brepols.net/products/IS-9789004112155-1 (Aristoteles Latinus III, Prior Analytics)
- AL-IV = https://www.brepols.net/products/IS-9789004033177-1 (AL IV, Posterior Analytics)
- AL-V = https://www.brepols.net/products/ON-M1-F1-02CL0050-1 (AL V, Topics)
- AL-VI = https://www.brepols.net/products/ON-M1-F1-02CL0051-1 (AL VI, Sophistical Refutations)
- LM = http://www.logicmuseum.com/wiki/Authors/Aristotle/posteriora
- EC = https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/james-venice-also-known-iacobus-veneticus-grecus
- TRAD = https://www.cambridge.org/core/journals/traditio/article/iacobus-veneticus-grecus-canonist-and-translator-of-aristotle/56E1882B269DAAA3BDE6A35247840AA3 (Minio-Paluello, Traditio; opening extract and notes)
- RE = https://de.wikisource.org/wiki/RE:Marius_70 (Pauly-Wissowa, Marius Victorinus)
- DLT = https://dspace-clarin-it.ilc.cnr.it/items/d14f2373-cf0e-4182-832b-9c3e5603a5fe (digilibLT, De definitionibus, author Marius Victorinus)
- LOC = https://blogs.loc.gov/bibliomania/2024/03/28/career-advice-from-a-concerned-forger/
- GUND-W = https://en.wikipedia.org/wiki/Dominicus_Gundissalinus
- GUND-C = https://ddd.uab.cat/pub/pagweb/gundisalvi/index.html.3 (Correns 1891 entry)
- FOLK = https://personal.math.ubc.ca/~cass/euclid/folkerts/folkerts.html (Folkerts survey, Euclid in the Middle Ages)
- BARK = https://www.cambridge.org/core/journals/harvard-theological-review/article/boethius-fourth-tractate-the-socalled-de-fide-catholica/E2D7EA6DA2CC2D50EB850ED920C47738 (Bark, HTR 39, 1946)
- THOR = Thomsen Thörnqvist, Cahiers 79 (2010), https://cimagl.saxo.ku.dk/download/79/79Thornqvist25-41.pdf (read via pdftotext)
- DISS = https://www.dissertations.se/dissertation/23827c6651/ (Thörnqvist edition of De syllogismo categorico)
- MAR = https://www.cambridge.org/core/books/cambridge-companion-to-boethius/appendix-boethius-works/943D5A4AA56AE43E79FC7F0A2C475CC5 (Marenbon appendix, only the opening and the arithmetic entry were visible)

## 1. Table

Verdict key: G genuine; D doubtful; N not his. PL col = column range in our Latin files.

| idno | title | verdict | author / date | sources | conf. |
|---|---|---|---|---|---|
| 7747 | De consolatione philosophiae | G | Boethius | SEP | high |
| 7746 | De arithmetica | G | Boethius, adapted from Nicomachus, c. 500-6 | MAR; SEP (bibliography) | high |
| 7748 | De musica | G | Boethius | SEP (bibliography); no source contesting found | medium |
| 7769 | In Categorias | G | Boethius | SEP | high |
| 7770, 7771 | In De interpretatione, Maior and Minor | G | Boethius (two commentaries) | SEP | high |
| 7777, 7789 | Commentaria in Porphyrium; Dialogi in Porphyrium | G | Boethius (two Isagoge commentaries; which is which in PL: not found) | SEP | high |
| 7778 | Commentaria in Topica Ciceronis | G | Boethius | SEP | high |
| 7781 | De differentiis topicis | G | Boethius | SEP | high |
| 7784 | De divisione | G | Boethius | SEP | high |
| 7788 | De syllogismo hypothetico | G | Boethius | SEP | high |
| 7787 | De syllogismo categorico (PL prints two works, see 2.1) | G, both | Boethius | THOR; DISS; SEP | high |
| 7780, 7786, 7791, 7785 | De Trinitate; De praedicatione trium personarum; Quomodo substantiae bonae sint; De persona et naturis duabus | G | Boethius (Opuscula sacra I, II, III, V; which idno is which number: not found beyond SEP's descriptions) | SEP; BARK (others "almost universally accepted") | high |
| 7779 | Confessio fidei (= De fide catholica, Opusc. sacra IV) | G, now accepted | Boethius | IEP (accepted as original); SEP; BARK (1946: "still uncertain"); Wikipedia lists with no caveat | medium-high |
| 7782 | De diffinitione | N | Marius Victorinus (4th c.), title in modern editions De definitionibus | IEP; RE; DLT | high |
| 7783 | De disciplina scholarium | N | anonymous, 13th c. | LOC; ISTC and Polain via snippet | high (not his), author not found |
| 7749 | De unitate et uno | N | Dominicus Gundissalinus, 12th c. | GUND-W; GUND-C | high |
| 7764 | Geometria (PL 63, 1307-) | D, probably not his | transmitted under his name; true author not found | FOLK; IEP | low |
| 7745 | Ars geometriae et arithmeticae (PL 63, 1353-) | D, probably not his | as above | FOLK; IEP | low |
| 7773 | Interpretatio Posteriorum analyticorum | N (a translation, not his) | James of Venice, c. 1125-50 (the medieval vulgate) | EC; AL-IV; LM; Wikipedia James of Venice | high |
| 7774 | Interpretatio Priorum analyticorum | G (translation), PL text uncertain | Boethius; two versions; PL's recension not found | AL-III; TRAD; THOR | medium |
| 7775 | Interpretatio Topicorum | G (translation), PL text uncertain | Boethius; two recensions, second only a fragment | AL-V; TRAD | medium |
| 7772 | Interpretatio Elenchorum sophisticorum | G (translation), PL text uncertain | Boethius (vulgate); not James | AL-VI; TRAD | medium |
| 7790 | Distinctio locorum rhetoricorum | D, status not found | not found | own comparison with 7781 only | none |
| 7792 | Speculatio de rhetoricae cognatione | D, status not found | not found | own comparison with 7781 only | none |

## 2. Cases

### 2.1 7787 De syllogismo categorico: PL 64 prints both works
Our 7787 runs from col 761C to 832A. Its own headings show two works: "AN. MANL. SEV. BOETII INTRODUCTIO AD SYLLOGISMOS CATEGORICOS"
first (opening "Multa veteres philosophiae duces..."), then, from about col 793C, "DE SYLLOGISMO CATEGORICO LIBRI DUO"
(Book I the categorical proposition, Book II the syllogism, per DISS). So the idno title names only the second work;
the volume holds both. Scholarship treats them as two separate Boethian monographs, each with its own critical edition
(Thörnqvist 2008a De syllogismo categorico; 2008b Introductio; THOR bibliography, DISS). Which was written first: not found.
Both are genuine as far as I found; no source I opened doubts either.
Note: "The Introductio ad syllogismos categoricos and the De syllogismo categorico are two different works of Boethius; the Patrologia prints both under one heading."

### 2.2 7782 De diffinitione: Marius Victorinus
IEP: "refuted as original and attributed to Marius Victorinus." RE (Pauly-Wissowa): the work survives partly under Victorinus's
name (a Vatican manuscript Mai used, Avranches 229), partly anonymously, often appended to Boethius's writings, hence wrongly
given to Boethius; Boethius criticises it in his Cicero Topics commentary, and Cassiodorus and Isidore draw on it (Usener is the
authority cited). DLT lists the text as De definitionibus by Marius Victorinus. Title and Migne column (64, 891-910) per our file.
Lead not opened: a German article (snippet) says part of Migne's printed text is missing from the surviving manuscripts.
Note: "This treatise on definition, printed by Migne under Boethius's name, is the work of Marius Victorinus (fourth century), whom Boethius himself criticises elsewhere."

### 2.3 7783 De disciplina scholarium: 13th-century pseudonymous
LOC: written anonymously in the 13th century, likely by a teacher, falsely given to Boethius; over 130 manuscripts. ISTC (snippet; page
timed out): the false attribution to Boethius is treated in Weijers's 1976 edition (Brill); older catalogues (Polain) give Thomas of Cantimpre,
and the printed commentary goes under Thomas Aquinas's name (pseudonymous). I found no source naming the author with certainty.
Note: "This handbook for students, printed under Boethius's name, was written in the thirteenth century by an unknown author."

### 2.4 7749 De unitate et uno: Gundissalinus
GUND-W: one of Gundissalinus's five treatises, "often misattributed to Boethius." GUND-C: Correns's 1891 edition is titled as the
treatise "wrongly attributed to Boethius." Snippets only: Gundissalinus, 12th c.; the attribution to Boethius arose after his death
(Routledge chapter, page blocked). Migne column (63, 1075-1078) per our file; a PL 63 mention was not found on either page.
Note: "This short treatise, printed by Migne as Boethius's, is by Dominicus Gundissalinus, in the twelfth century."

### 2.5 7764 Geometria and 7745 Ars geometriae et arithmeticae: unresolved
FOLK (Folkerts): two medieval Latin geometries go under Boethius's name and are Euclid-derived. Geometry I (Euclid extracts, Corbie, 8th c.)
and Geometry II ("compiled in Lorraine in the first half of the eleventh century"); both are called "attributed to Boethius". The lost
authentic Boethian Euclid (c. 500) survives only in four fragments of the 8th-11th c. IEP lists geometry among his works but says
what we count as his geometry "does not correspond to Cassiodorus' description." Folkerts's 1968 article ("Das Problem der pseudo-boethischen Geometrie")
and 1970 book ("Boethius" Geometrie II) are the key studies; I could not open them. Which of our two is Geometry I and which II: NOT FOUND.
(Our 7745 opens "Geometria est disciplina magnitudinis immobilis"; an Einsiedeln codex catalogue (snippet) opens its De geometria with that definition; no page
I opened ties it to Geometry I or II. Our 7764 opens "Quia vero, mi Patrici..."; no source found.) "Not his" therefore has only one opened source
beyond doubt about transmission, so I rate it "doubtful, probably not his" rather than "not his".
Note (each): "The geometry printed here under Boethius's name belongs to a medieval group of Latin geometry texts whose attribution to him is doubted; Boethius's own translation of Euclid survives only in fragments."

### 2.6 7773 Posterior Analytics: James of Venice
EC: Boethius's version "if it was ever made" seems unknown to anyone; James's version was anonymous until 1500, "wrongly ascribed to Boethius"
from 1503 to 1891; the modern critical edition attributes it to James; John of Salisbury cites it in 1159. AL-IV: James's authorship of the
vulgate is "certain"; LM repeats this; Wikipedia (James of Venice) dates it c. 1125-50. TRAD: James translated "anew, after Boethius";
a note says Boethius's version was probably not fully available in the 12th c. SEP says Boethius's translation of the Posterior Analytics "was lost";
IEP says translations of every Organon work "have been found": these conflict, and I record SEP and EC as the more specific. Snippet only: the PL text
is Lefevre d'Etaples's revision of James, PL 64, cols 711-762; our file runs 0711C-0762B, which fits.
Note: "The Latin Posterior Analytics printed here under Boethius's name is the version by James of Venice (c. 1125-50); Boethius's own translation is lost or was never made."
(Softer if wanted: "...Boethius's own translation is not known to survive.")

### 2.7 7774, 7775, 7772: Boethius's translations, PL's text not the critical text
They are genuine Boethian translations (the "vulgate"): AL-V and AL-III give Boethius; AL-VI says the SE vulgate "stems from Boethius", with fragments of a
James version and Moerbeke's revision as separate texts; TRAD (note 36) says Boethius's Prior Analytics, Topics and Elenchi circulated as the vulgate.
Recensions: Boethius made two versions of the Prior Analytics (AL-III; second version in the Florence MS, THOR/Minio-Paluello) and of the Topics (AL-V;
only a fragment of the second survives). Which recension PL prints: NOT FOUND. Contamination: TRAD note 67 says a 1545 Lyons edition of Topics and Elenchi
issued "Boethio Severino interprete" reproduced Lefevre's text, and note 37 cites PL 64 for "revised Boethian texts"; a snippet (philarchive article, page blocked)
says Migne's SE text differs from the AL text. So these are Boethius's translations as printed in a Renaissance revised text, not the AL critical text. I did not
establish how much was revised, and did not check PL's Prior Analytics at all. (AL-III also notes the Latin scholia on the Prior Analytics, disputed between Boethius and James of Venice;
not in our PL text, as far as the file shows. Not checked.)
Note: "This is the Latin Aristotle in Boethius's translation, but in a sixteenth-century printed text that departs from the critical edition."

### 2.8 7779 Confessio fidei (De fide catholica)
IEP lists it among five theological treatises "now accepted as original"; SEP calls Treatise IV "a straightforward statement of Christian doctrine, a sort of confession of faith." BARK (1946):
authenticity "still uncertain"; late 19th/early 20th c. scholars (Schurr, Rand) rejected it; Bark thought the case against it incomplete. Wikipedia (Boethius) lists it without caveat. The identification of PL's "Confessio fidei" (incipit
"Christianam fidem Novi ac Veteris Testamenti pandit auctoritas") with Treatise IV rests on SEP's description and the "so-called De fide catholica" label; I did not open a page giving the incipit.
Migne's own editorial note (in our Latin) says it is first published from manuscripts, and defends it as Boethius's on style.
Note: "Ancient testimony does not name this short confession of faith, and it was doubted in the nineteenth and early twentieth centuries; it is now generally accepted as Boethius's."

### 2.9 7790 and 7792: unresolved
No source found on authorship or status of either (four searches, nothing). Own comparison (6-word windows, ours vs our 7781 De differentiis topicis): about 22 % of 7792 and
19 % of 7790 recur verbatim in 7781, scattered through the text, none in 7778. So neither is a simple excerpt of De top. diff. IV, and neither is wholly independent: they treat the same matter
(7792 on the relation of rhetoric's parts and kinds of case) and share phrases. This is a finding about the texts, not about authorship. Migne's note on 7790 says the
manuscript title reads "Mallii" then "Boecii" (so, a form of his name), spelling corrected from Vat. lat. 3363.
Verdict: doubtful, status not found. Note: "The authorship of this short rhetorical piece is not established; much of its subject is treated in Boethius's De differentiis topicis."

## 3. Differences from the plan's section 3
- 7782 Victorinus: confirmed (3 sources).
- 7783, 7749: confirmed (7783 author unknown, "13th c." fits; 7749 Gundissalinus).
- Geometries: plan says "pseudonymous"; I find only "doubtful" with one solid source; the two are separate medieval pseudo-Boethian geometries (Folkerts) but which is which is not found.
- Posterior Analytics: confirmed James; Boethius's own version lost or never made.
- Added: PL 64 7774, 7775, 7772 are genuine translations but in a revised printed text (plan lists none of this).
- Added: 7787 holds two works (Introductio and De syllogismo categorico), both genuine; title names one.
- 7779 not suspect in the plan: now accepted.
- 7790, 7792: plan silent; status not found.

## 4. Counts and gaps
Searches: 29. Pages opened and read: 27 (SEP, IEP, Logic Museum, Encyclopedia.com, RE Wikisource, digilibLT, LOC, Wikipedia Gundissalinus/Boethius/James of Venice, Correns page,
Folkerts page, Brepols AL III/IV/V/VI, DISS, Cambridge pages for Bark, Traditio, JHS Prior Analytics article, Classical Quarterly, Marenbon appendix, CUP core-reader, Gutenberg Hindu-Arabic Numerals,
NDPR review, Thörnqvist PDF, Ebbesen PDF). About 11 more failed (403, timeout, blank, unreadable): Bodleian x2, MPG chapter, PhilArchive, ISTC, ULB PDF, Cologne article, e-codices, AGROMA (no content), CUP excerpt PDF, DNS error.
Unresolved:
1. Which geometry is 7745 and which 7764 (Geometria I or II); an authorship verdict stronger than "doubtful".
2. Author of 7783 (not found); date known only as 13th c.
3. Which Boethian recension PL prints for Prior Analytics and Topics, and how far PL's text is Lefevre's.
4. 7790 and 7792: no source at all.
5. Whether Boethius's Posterior Analytics translation existed (SEP "lost", EC "if ever made", IEP "found").
6. Marenbon's Companion appendix section F ("works misattributed") would answer several; only its opening was visible. Folkerts 1968/1970, Weijers 1976, Thörnqvist 2008a/b, Minio-Paluello's AL prefaces are the books to consult.
