# PLAN: C5 = 11082, Hugh of Saint Victor, *De sacramentis Christianae fidei* (PL 176.173-618B)
Written 2026-12-26 (Opus). **Not a go.** Numbers are from `survey.py` on `sources/pl/tei/11082.xml`, unless marked as estimates.

## 1. The work
183,424 words, 1,781 column marks, about 500 chapters, 605 foot notes, nearly all Bible references (1,332 words of notes in all). Two Books:

| | words | what |
|---|---|---|
| Front | 4,377 | short preface, list of the Prologue, table of Book I, Prologue |
| Book I, parts 1-12 | 73,906 | six days · why man was made, the first causes · knowing God, the Trinity · God's will · angels · man before the fall · the fall · the restoring · what a sacrament is · faith · natural law · written law |
| Front of Book II | 2,357 | prologue, list of parts, table |
| Book II, parts 1-18 | 102,793 | the Incarnation (19,665) · the Church · orders · vestments · dedication · baptism · confirmation · the Eucharist · lesser sacraments · simony · marriage (16,623) · vows · vices and virtues · confession and penitence · anointing · the dying · the end of the age · the life to come |

Hugh's authorship is not in question. A complete English exists (Deferrari, 1951, in copyright): we do not open it. Badge "New English translation".

## 2. What the survey found
1. **Hugh reused his own drafts, and says so** in the preface: he changed, added and cut, and wants the earlier versions corrected to this one. About 7,000 words stand word for word in five works we already have live:
   11081 *De sacramentis legis naturalis et scriptae* (2,554; most in I.8) · 11089 *Institutiones in Decalogum* (1,794; I.12) · 11062 on the *Magnificat* (1,158; I.2, II.13) · 11064 on the *Celestial Hierarchy* (913; II.8) · 11085 *De virginitate B. Mariae* (829; II.1).
   RULE: same Latin, same English, except where a later glossary row overrules it; every difference in the Latin is kept and shown, never smoothed. The live works are not changed in this run; any real error found in them is listed for Wilson.
2. **A second witness for a seventh of the text.** Werner of St Blasien, *Libri deflorationum* (10602, PL 157), copies 27,327 words of it, nearly all from Book II: Incarnation 5,639, penitence 3,986, virtues 3,551, the dying 3,400, the end 3,200, Eucharist 3,064. Set it against our Latin by script at setup; use it for `[var:]` and to support `[cj:]`. It is a witness, not a judge.
3. **The *Summa sententiarum* (C2) shares far less than I expected:** 825 words in runs of nine or more. Its glossary carries over; its sentences mostly do not.
4. **Quoted Fathers:** Augustine above all (*City of God* 3,823, letters 2,729), much of it also in Ivo's *Decretum* (3,719). 917 words agree with Bernard's *De baptismo* (11192; I.10, II.6). Lombard repeats 3,873 words of the work. These help to find where a quotation starts and stops, and to mend it.
5. **The table of Book I is out of order in our file.** At 178A-B lines are carried across the column (chapter XIII stands between VI and VII, and its end comes later). Tables are read whole on the plate at setup and set against the chapter heads.
6. Column marks step back at nearly every Part head. In C4 the plate did the same; to be checked here, not assumed.
7. Plate: `raw/scans/pl176-1854/bim1854v176.pdf` (first printing, page = (odd column + 1)/2, checked for 41-175 only; recalibrate to 618). Three 1879 reprints on disk for doubtful letters.

## 3. Words
Nearly everything is settled, and holds: Wilson's ruling (love / dilection / charity, *diligere* cherish) and GLOSSARY §§ R1-R15, later over earlier. The rows that carry this work:

| Latin | English | from |
|---|---|---|
| *sacramentum* | **sacrament, always**, also where he uses it of the Incarnation, of the old Law, of a holy sign | new: see § 6 |
| *res sacramenti · virtus sacramenti* | the thing of the sacrament · the power of the sacrament | C2 |
| *opus conditionis · opus restaurationis* | work of creation · work of restoration | R4 |
| *creatio · conditio* | creating · creation | R8. So 183B: "the work of creation is the creating of the world" |
| *similitudo · institutio · sanctificatio* | likeness · institution · sanctification | the three parts of his definition (317D), fixed word for word everywhere |
| *repraesentare · significare · continere* | represent · signify · contain | with the row above |
| *beneplacitum · signum beneplaciti* | good pleasure · sign of the good pleasure | C2 |
| *causae primordiales* | primordial causes | Didascalicon |
| *conjugium · matrimonium · nuptiae* | marriage · matrimony · wedlock | R13 |
| *poenitentia, poenitentiam agere* | penitence, do penitence | R2 |

§ R16 is opened with these and with the C2 definitions before the first stint. New to settle by the pilot: *dispensatio, dispensator · remedium · observantia · clausula* (his word for a Part).

## 4. Where it can go wrong
- **Negatives.** God's will and permission (I.4), power to sin (I.5-6), penitence and the keys (II.14): one lost "not" reverses the teaching. The negative census is taken at setup and every one is checked by the stint and by the blind reader.
- **Who speaks.** "Some say" and "they ask" are frequent (112 hits in a rough search), and his answer often begins without a mark. Same handling as C2.
- **Marriage and virginity (II.11), Jews, unbaptized infants, the damned.** Left as he says it. No softening, no comment beyond one sentence in the About.
- **Thirty stints drift.** So: a pilot, a glossary fixed before volume, harmonising per Book and then across both.

## 5. The run (Opus; setup Sonnet; at most 3 agents at once)
| step | what | est. tokens |
|---|---|---|
| Setup | chunks (about 175), page map, tables, censuses, shared-text map, Werner collation; then every column line by line on the plate, six agents in two rounds; `lost_lines.py` | 2.5M |
| Pilot | two stints: Prologue with I.1, and I.9 (his definition) with II.8 (the Eucharist). I read both whole, then fix § R16 | in stints |
| Stints | about 29 in all (S89-S117), Book I first; tables last, from the finished heads; I read at least two chunks of each against the Latin | 10.8M |
| Harmonise | Book I in two halves, Book II in two or three; then the definitions and shared passages across both | 2.5M |
| Blind reads | four readers, each a quarter | 1.7M |
| My own reading, fixes, build | | 0.9M |
| **Total** | at C4's measured rate per word | **about 18.4M** |

C1-C4 cost 88-100K tokens per 1,000 words, which gives 16-18.4M. **Expected 17-19M (projection after 19 stints: about 21M). Stop line 25M (Wilson 2026-12-26; was 21M):** if spending nears it with work open, finish the work in hand, stop, report.

**After Book I** (about 8M): a short written report to Wilson with the cost so far. It does not wait for an answer, unless the projected total passes 21M.

**At the end:** built locally, all checks, then ONE request for the About, "ours", one deploy, push.

## 6. Decided unless Wilson says otherwise
1. **One work, one page, one deploy.** Hugh made two Books so that readers would not tire and so that those who could not copy both, or wanted them apart, could have one; but it is one argument, from creation to the end. It will be our longest page (183K words; the longest now is 124K). If it proves slow in the browser, I report that before asking for the deploy.
2. ***Sacramentum* is always "sacrament".** His whole argument is that one word covers the Incarnation, the rites of the old Law and those of the Church; "mystery" stays for *mysterium*.
3. **Title:** *On the Sacraments of the Christian Faith*.
4. **Both printed tables of chapters are translated** and kept where Migne has them.
