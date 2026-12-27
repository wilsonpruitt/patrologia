# REPORT S-H: Hesychius of Jerusalem, Sermons I-VIII and Martyrdom of Longinus (2026-12-27)
All seven chunks done. Every Greek line was read on the plate (600 dpi, half-column crops; full-width lines and doubtful words again at larger scale). 385 rows in `hs-00N.ocr.tsv` (columns of `IMAGE-CHECK.tsv`, verdicts R 362, M 23; the same rows stand in each `.en.md`). The English was read once more against the corrected Greek.

## 1. What each piece is, and what to read
| piece | cols | what it is |
|---|---|---|
| I | 1449-50 | an extract, a page of chronology: Christ came in the year 6000 of the world, the sixth of the thousand-year days |
| II | 1449-52 | a small question: the third hour (Mark) is the sentence, the sixth (John) the nailing |
| III | 1452 | title and first words only |
| IV | 1453-60 | on Mary: Gabriel and the Virgin; the magi who did not ask "how"; then a long attack on the Jews and a chain of prophets |
| V | 1460-68 | on Mary: titles, the prophets' figures one by one, Isaiah questioned, the manger |
| VI | 1467-77 | on the feast of the Meeting (Purification), a running exposition of Luke 2:22-35 |
| VII | 1477-80 | an extract from an encomium of Andrew (the title says Thomas) |
| VIII | 1479-80 | an extract from a sermon on James the brother of the Lord and David |
| Martyrdom | 1545-60 | Longinus the centurion: the bribe, Cappadocia, the executioners as his guests, the head on the dunghill of Jerusalem, the blind widow, the author's own note |

**Passages most worth reading.**
- VIII, 1480 A-B: Bethlehem and Sion compared ("In Sion I greet Bethlehem as present; in the daughter I see the mother"). The best page.
- V, 1464 C - 1465 A: "Arise, O Lord, into thy rest", and 1468 A, the beasts who look for chaff in the manger and find wheat.
- V, 1461 A-B: the hails of the Virgin, the ark of Noah and the ark of life.
- VI, 1469 A: the charges against woman and her right action (first to welcome Jesus from the dead, first to proclaim); VI, 1476 A-B: Judas and Peter; VI, 1476 C-D: the sword as doubt.
- IV, 1456 B-D: the magi's silence.
- Martyrdom 6-8 (1549 B - 1552 C): Longinus sets a table for his killers, and they cannot lay hands on him; 12-14 (1553 D - 1557 B), the widow; 16 (1560 A), Hesychius in the library of the Resurrection.

## 2. What Migne says of authorship
- IV: published by Combefis from an old royal codex under this name; "the greatest part" came out in Gallandi under the name of Severus of Antioch; it also stands among the works of Gregory of Nyssa (PG 46, 627-652). Migne does not decide.
- On III: some hold this Hesychius to be the Leviticus commentator, called bishop of Jerusalem by Strabus, and the 59th bishop in Nicephorus's list, in the time of Gregory the Great. That would put him about 600. Migne reports it as others' opinion. **An introduction should say plainly that these notes confuse different men**, and give our date on other authority than this page.
- VII and VIII: extracts in Photius's *Bibliotheca* (Geneva 1612, pp. 1486, 1522). VII: "Thomas" in Greek, "[Andrew]" in the Latin title; the text is on Andrew from its first line.
- V is headed only "of the same", so its authorship hangs on IV's heading. I and II, VI: nothing is said.
- Martyrdom: no doubt voiced. The author names himself in 16 and says he found the story in a sheet of notes and composed it himself. The notes set beside it other Acts "ascribed to Metaphrastes". One Vatican manuscript (1190); the notes also cite a Medicean, a Venetian and a "Berodian".

## 3. What is hard for a reader today
- **IV, 1457 A-D**: the preacher praises his people's hatred of the Jews and lists the crimes of the prophets' killers as the Jews' nature. The Martyrdom makes the Jews buy Longinus's death. Both are given at full weight; the introductions must name this before the reader meets it. VI is gentler: "The good things are common to the Jews and to the nations, and undivided" (1473 C).
- The argument from the closed womb in IV, V, VI is bodily and long; and VI's double days of uncleanness for a girl, with Eve as "the cracked vessel" (at once answered by the praise of woman).
- I needs a line on world-chronology. Its sum is out by 1900 years in the Greek as printed.

## 4. Jerusalem
- VIII: "In Sion I greet Bethlehem": the preacher speaks as one standing in Sion; the Upper Room, Pentecost, Thomas, the Supper. James is "commander of the new Jerusalem".
- VII: the risen Lord greets the disciples "in Sion".
- VI: the feast "called of the Purification", "the feast of feasts"; "In Jerusalem a man!" plays to a Jerusalem audience.
- V: the cave, manger and swaddling clothes as the "rest" in Bethlehem; IV: the magi come to a *cave*.
- Martyrdom: 12 "here" (ἐνθάδε) = Jerusalem; pilgrims venerating the holy places and gathering their dust; the gate and dunghill; 16 the library of the holy Resurrection. Feast day: October 16.

## 5. The text: for the coordinator
1. **One whole line was lost** and is not yet in `text/` or `ruled/`: after p0780.44, `σαρι, ὅτι τῆς Ῥωμαίων βασιλείας ἀλλότρια φρονεῖ,` (col. 1548 D, "that he is minded against the empire of the Romans"). `kt-lost` did not see it. The row has kind `lost`; insert it as its own line (it shifts later line numbers on p-0780: apply the other rows first). No other line is lost. The piece numerals Αʹ-Εʹ, Ηʹ (and "VII." over the Greek of VII) are not in the scaffold either.
2. **SETUP and OCR-DOUBTS are wrong on p0731.10**: the plate has ,γ (3000), not ,ε (5000). The 5000 is the Latin's.
3. The rule pass did harm in 17 rows, all reversed in rows: Ἱερουσαλήμ made smooth, εἰς made εἷς, the article made ἢ (p0733.18), ὦ made ᾧ (p0739.13), δίψη made dative, Εὔα, ζώων.
4. Corrections that change the sense: p0735.39 οὐκ ("they did *not* know"); p0742.01 Οὐκ ("*no* inn"); p0731.10; p0745.38 Ἥξει ("he shall come", not "have"); p0740.51 Γυνή; p0737.25 Πατήρ; p0739.54 Μονογενής; p0744.02-04 "Christ's", "Peter"; p0743.23 εἰ; p0781.03 ἀκοάς; p0785.02 νυμφίου.
5. Migne's own misprints (M, 23 rows). With weight: p0743.59 πίστεως for πτώσεως (the Latin follows it); p0741.21 νοῦ νόμου; p0744.21 Σταύμωσον; p0746.09 ὑπήκυος; p0782.04 θυῤῥηθέν for θαῤῥηθέν; p0782.53 ἔδοσεν for ἔδυσεν; p0785.17 οἶδεν for εἶδεν; p0738.37 ἥ τι for ἥτις. Latin side: "Isa. ii, 1", "Joa. vii, 14", "Psal. ii, 7", "Luc. xxiii", "Ezech. xxiv et xxvi", 5000 and 55 in I.
6. Conjectures and guesses, marked in T notes: IV πρὸς οὗ ... πρὸς ὃν (1456 A) and "let it be granted thee" (1457 D); V κλάδος, perhaps κάδος (1464 C), and Ἡ γὰρ οὐχὶ ... ἔσχου (1464 D); VI a noun lost after τῆς (1468 B), ἐμβάλλειν for ἐκβάλλειν (1476 D); Martyrdom 3 προκρίνει, 7 μισαρχίας, 9 παρεῖτο.
7. Breathings marked "(medium)" cannot be settled on this scan (Ἱερ- at p0741.28 and p0742.08, ἠθισμένον p0742.53), nor ἔτρεχε p0738.04 and ἠνέσχετο p0780.21 with certainty; Ἔβερ p0731.10.
8. Notes run in one series per chunk; Migne's own mark is named in the note.

## 6. Not done
`kt-apply.py` was not run and `IMAGE-CHECK.tsv` not made (the `.ocr.tsv` files have its columns and can be joined). `RESTORED-LINES.tsv` was not touched. No Latin twins. No English translation or modern edition was consulted.
