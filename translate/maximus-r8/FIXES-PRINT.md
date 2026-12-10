# FIXES-PRINT — the blind read of the R8 print-only pieces, finding by finding

Opus fixer, 2026-12-10. Source: `BLIND-PRINT-REPORT.md` (23 findings). Every change to the English was checked at the Canart /
Devreesse page image first. Negatives recounted in each sentence touched: none flipped, added or dropped (the new note 15 reports the
manuscript's negative at l. 81; it does not put one in the text).

**Renumbering:** a new Thomas note 15 (finding 16) moves old notes 15–44 to 16–45. Note numbers below are the report's (old);
the new number follows in brackets where it differs.

| # | finding | done | what / why |
|---|---|---|---|
| 1 | Ep2 §15 brine / waves (must) | applied | "set free from the brine and, *as fishers*, to deliver from passions and temptations as from the waves of life" (image p. 441, ll. 195–196). n. 28 [29] last sentence matched. |
| 2 | Ep2 §13 αὐτουργικῶς (should) | applied | "by his own working", as the shipped *Ambigua ad Thomam* 5 (image p. 439, l. 174). |
| 3 | Ep2 §17 Rom 10:10 italics (should) | applied | only *with the heart* / *with the mouth* italic (image p. 445, ll. 251–253); n. 38 [39] → "cf. Rom 10:10". Negation μὴ μόνον … ἀλλὰ καί kept. |
| 4 | Ep2 n. 21, n. 40 workshop wording (should) | applied | rewritten in the source (no "page image", no "transcription"); n. 40 [41] drops "not a misprint of a verb of corrupting". The build's `NOTE_SUBS` for these two removed. |
| 5 | Ep2 n. 40 anchor (should) | applied | marker moved to "have pierced through[^41]". |
| 6 | Ep2 n. 12 Ταύτην (consider) | applied | softened: "may pick up … or a word lost with the leaf"; the μέν promising a second citation (presumably the Irenic of §4) added to n. 12 itself rather than n. 11, so the crux is in one place. |
| 7 | Ep2 n. 8 Gregory lemma (consider) | applied | adds Maximus's own lemma at *Ambigua ad Thomam* 1 (PG 91.1033D, checked in `src/greek/maximus-confessor-ambigua/0001.md`): the omission is this letter's manuscript's. PG 36.76 check of Gregory's text stays a PRINT-PROOF item (RUN.md), not in the note. |
| 8 | Ep2 self-quotations vs shipped Ambigua (consider) | **applied 2026-12-10** | Wilson ruled "lets align"; see the section "Alignment with the shipped Ambigua" below. |
| 9 | Ep2 n. 36 "coinage" (consider) | applied | "The house rendering of Maximus's term, as in the *Ambigua*, held in both places." |
| 10 | Ep2 §15 "entrusted with the ministry of the word" italics (consider) | applied | "entrusted with *the ministry of the word*" (Acts 6:4 has only the noun phrase; image p. 441, l. 200). |
| 11 | Ep2 n. 28 [29] scripture (consider) | applied | "cf. 1 Cor 5:7–8 («the unleavened bread of sincerity»); cf. Matt 5:3; cf. Matt 4:19". |
| 12 | Ep2 n. 5, n. 43 [44] (consider) | applied | n. 5 "S. cf. 2 Cor 5:7"; n. 44 "cf. Col 2:11; 3:9–10". |
| 13 | Ep2 "unfalsifiable", "unfalsely" (consider) | applied | "the most truthful character of both"; "thou walkest without falsehood" (α-privative kept as "without"). |
| 14 | Ep2 §3 "God-imitating" (consider) | applied | "thy self-emptying to the utmost, imitating God" (glossary §IV; κατ᾽ ἄκραν stays with the self-emptying). |
| 15 | Ep2 §18 εὖγε (consider) | applied | "But well, head precious to me:" (approval / assent, not an exhortation; image p. 445, l. 255). |
| 16 | Ep2 l. 81 editor's corrections (consider) | applied (a); (b) left | (a) new T note 15 at "storing it away": the edition's text is the editor's correction; the manuscript has a different reading, with a negative (Canart p. 433, apparatus to l. 81). A reported fact, no Greek, per the 2026-12-08 ruling. (b) ll. 165–166: same sense, the report itself says not needed. |
| 17 | Ep2 n. 32 [33] manuscripts (consider) | applied | "Here the main manuscript breaks off; §§17–18 survive only in an excerpting manuscript." |
| 18 | Ep2 n. 23 anchor (consider) | applied | moved to "making deficiencies[^23]". |
| 19 | transcription query 5 (consider) | withdrawn | marked withdrawn in the queries list of `print/ep2-thomas.en.md`; greek.txt unchanged. |
| 20 | Ep8 n. 8 page (should) | applied | "pp. 34–35 n. 3" (the Easter dating is on p. 35, image pdf-12). |
| 21 | Ep8 n. 18 + the join (should) | applied | n. 18 now: "Devreesse's text stops with points after «all those with you»; Migne's continues the greeting as printed here, from «asking»." No file names, no typesetting instruction; the build's `NOTE_SUBS` for it removed. The build already splices: the new matter ends at "as great as never yet", the ending's own greeting is dropped, Migne's greeting prints once. **Checked in the rebuilt PDF text: the 14-word greeting prints once, whole, with n. 18 after «all those with you;».** |
| 22 | Ep8 n. 4 *Doctrina Jacobi* locator (consider) | declined | no text of the *Doctrina Jacobi* on disk to verify a section number; not hunted (finish-before-starting). The note already says the identification is an inference. Left for the proof list. |
| 23 | Ep8 "modes devised for righteousness" (consider) | applied | "the ways devised for righteousness": the ethical τρόπος (glossary: mode technical · manner ethical); "manners" in the plural reads as etiquette in English, so "ways". |

**Build:** `~/wroot-press/maximus-confessor/build/vol1rev.py` reads these files directly; only `NOTE_SUBS` changed (three entries
removed). Rebuilt revised Vol. I: 388 pp, spine 0.97 in (unchanged), all gates green, epubcheck 0/0.

## Alignment with the shipped Ambigua (2026-12-10; Wilson: "lets align")

Rule: where the letter quotes the Ambigua ad Thomam (or the Gregory lemma exactly as the Ambigua lemma has it) and the Greek is the same
word for word (checked by a word-level diff of the Canart working text against `src/greek/maximus-confessor-ambigua/0001–0003.md`), the
English takes the shipped Ambigua wording. Only quoted stretches change; Maximus's own words (§2 "blended together with longing", §6 "the
dyad is passed beyond", "movement" everywhere outside the quotes, §10 "the prevailing") stay under the Epistulae glossary. Brackets of
the Ambigua (supplied words) are dropped in the print text. Negatives recounted in every sentence touched: none flipped, added or dropped.

| § | old | new | Greek check |
|---|---|---|---|
| 4 (2nd lemma, Ambigua 1) | "A Monad being moved because of its richness, a dyad being passed beyond (… from which bodies come), a Trinity being defined" | "A Monad having been moved, because of its richness, and a dyad overpassed (… from which bodies are made), and a Trinity defined" | identical (26 words) |
| 6 (quote 1, Ambigua 1) | "For it is the same thing for the dyad to be passed beyond and for the Monad's movement not to stop at a dyad, and again for the Trinity to be defined and for the Monad's movement to stop at a Trinity, if indeed we hold in honour a monarchy not ungenerous, as circumscribed in one person, nor again disordered, as poured out into the infinite, but one which a Trinity equal in honour by nature, Father and Son and Holy Spirit, constitutes" | "For the dyad's being overpassed and the Monad's motion not coming to rest at a dyad are the same thing; and again, the Trinity's being defined and the Monad's motion coming to rest at a Trinity — since we honour a monarchy that is not ungenerous, as though circumscribed by one person, nor again disordered, as though poured out to infinity, but one which a Trinity equal in honour by nature constitutes, Father and Son and Holy Spirit" | identical (50 words; ταὐτὸν/ταυτὸν is spelling). Negatives 3 → 3 |
| 6 (quote 2, Ambigua 1) | "If indeed the Godhead is a Monad but not a dyad, and a Trinity but not a multitude, as being without beginning, and incorporeal, and free of faction." | "Since the Godhead is a Monad and not a dyad, and a Trinity and not a multitude, as being without beginning, bodiless and without faction." | identical (18 words). Negatives 2 + 3 α-privatives → same |
| 8 (lemma, Gregory, as Ambigua 3 lemma) | "Having had converse with flesh through the medium of mind … since it was blended together with God and became one, the better having prevailed." | "Having consorted with flesh by means of mind … since it was blended with God and became one, the better prevailing." | identical (20 words). "it" kept for the unexpressed subject (the Ambigua brackets "[man]"); n. 16 now reads «was blended» |
| 9 (quote, Ambigua 3) | "He himself, then, the Word, … toward what in us is passible by nature … was called visible God and God below, having made manifest through flesh passible by nature his more than infinite power, since the flesh was manifestly blended together with God and became one, the better having prevailed, the Word …" | "The Word himself, then, … unto what is by nature passible in us … was called God visible and God below, having made manifest his more-than-infinite power through flesh passible by nature; since the flesh was manifestly blended with God and became one, the better prevailing, the Word …" | identical except κυρίως (see below) |
| 10 (own words recalling the §9 clause) | "I said that flesh was blended together with God and became one, the better having prevailed;" | "… blended with God and became one, the better prevailing;" | the clause itself is word for word the Ambigua's (only σάρξ without the article, no προδήλως); "the prevailing" later in §10 is Maximus's own noun, unchanged |
| 13 (quote, Ambigua 5) | "… he moved by his own working the assumed nature as his own, which both had truly become his and was called so — or, to speak properly, he himself, having become without change really this very thing which the nature is, fulfilled without phantasm the economy on our behalf." | "… he moved by his own working the assumed nature, as having truly both become and been called his; or, to speak properly, having himself, without change, become in fact that which the nature is, he fulfilled the economy on our behalf not as an image." | identical except ἀφαντασιάστως (see below). Negation: α-privative "without phantasm" → "not as an image": one negation each |
| n. 14 | "Both quotations that follow are Maximus quoting himself." | "Here Maximus cites his own *Ambigua ad Thomam* (again in §§9 and 13); the quoted sentences are given in the wording of the Ambigua in this edition (vol. IV). The letter's own words are rendered as elsewhere in the letters." | no renumbering (note extended, not added) |

**Left as is, with reasons**
- §4, first lemma («a Monad, moved from the beginning, came to rest at a Trinity»): the letter's Greek lacks the words *to a dyad* that Maximus's lemma in Ambigua 1 has (already reported in n. 8); different Greek, so the letter's English stays.
- §9 κυρίως: the letter's Greek puts it before "without change" (κυρίως δίχα τροπῆς), the Ambigua after it (δίχα τροπῆς κυρίως); the letter's English order "having been properly emptied, without change" is kept; everything else in that sentence is aligned. (Note the Ambigua English reads "emptied properly and without change".)
- §13 ἀφαντασιάστως (letter) vs ἀφαντάστως (Ambigua text): not word for word. Aligned anyway to "not as an image" as the brief names it: it is the same adverb, the Ambigua's own apparatus keys the Gale reading ἀφαντασιαστῶς to ἀφαντάστως, and the sense is identical. **One-line revert if Wilson prefers the strict rule:** "without phantasm" (the letter's §16 «made a phantasm» then still agrees).
- §5 Gregory quotation (Or. 29.2, «identity of movement …»): Gregory, not the Ambigua; "movement" stays. §5 and §6 own words ("the movement of the Monad", "the cause of the movement", "the dyad is passed beyond, so that …"): Maximus's own, Epistulae glossary.
- §2 "blended together with longing for and fear": own words.
- Echoes in Maximus's free prose, not quotation (shared Greek of five words or more, but no lemma or quotation marks): §10 "became the seed of his own flesh" (Ambigua 2), §12 "the natures of which he himself was the hypostasis … their essential movements; of which he himself was the union" (Ambigua 4), §17 "the things from which, and in which, and which he is" (Chalcedonian formula, Ambigua 5). Not harmonised (rule 2).
- Opening address (lines 1–3) is identical to the Ambigua's address in Greek; the English differs by punctuation only ("Thomas: Maximus" vs "Thomas, Maximus"; "an unworthy servant" vs "unworthy servant"): left, as a heading-form of the letter.

**Rebuild** (revised Vol. I proof): 388 pages, spine 0.97 in (unchanged); margin gate 0 violations; notes 1363 = items 1363; scripture index 543 = PDF 543, 0 marks missing; epubcheck 0 fatals / 0 errors / 0 warnings.
