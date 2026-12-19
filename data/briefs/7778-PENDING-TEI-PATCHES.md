FOLDED 2026-12-19: ALL 52 rows into data/tei-patches/7778.json (54 patches total with the 2 applied pre-chunk); chunks edited in place, stamps unchanged; regenerated body text identical (chunk-work.mjs --out to scratch compared stamp-stripped: the only differences are the 3 plate-note `[cn:]` injections, a separate step; ten frontmatter `words:` counts differ by 1-3 where a word division was joined, kept to match the English twins); patch-audit OK; verify OK.
1 re-declared at the TEI's own pb column: 1111C -> 1111B (*Aritstoteles* sits before the 1111C pb mark, under 1111B). 2 added by the orchestrator's rulings: 1117C comma and 1157B lemma point. Kept as printed (no patch, per RUN.md): 1122C *patiare*, 1174A *quam*, `[sic:]` sites 1085B, 1097B, 1125C, 1126D, 1165A; the `[cj:]` sites.

# 7778 — pending TEI patches, read at the plate 2026-12-19 (stints 1-19, C12a-s)

| idno | col | chunk | TEI reads | patched to | note |
|---|---|---|---|---|---|
| 7778 | 1042C | 0000 | `admonitore non egis` | `admonitore non eges` | E11: our p528 prints dropped sort eg s; second printing (w2 p514) prints eges; TEI egis is the digitizer's guess. (stint 1) |
| 7778 | 1048D | 0002 | `nunc explicandis locus` | `nunc explicandi locus` | Both printings print explicandi (our p531, w2 p517); TEI explicandis does not construe. (stint 2, 0002 s20) |
| 7778 | 1050A | 0002 | `Ili vero sunt praedicatus` | `Hi vero sunt praedicatus` | Both printings print Hi (our p532, w2 p518); Ili is a non-word of the digitization. (stint 2, 0002 s42) |
| 7778 | 1069D | 0009 | `testamento / mulien argentum` | `testamento / mulieri argentum` | Both printings print mulieri (our p542, w2 p528); mulien a non-word. (stint 5, 0009 p4 s10) |
| 7778 | 1070D | 0009 | `in / quamdam contrabitur portionem` | `in / quamdam contrahitur portionem` | Both printings print contrahitur (our p542, w2 p528). (stint 5, 0009 p6 s4) |
| 7778 | 1074D | 0010 | `quae testamentum confeceret` | `quae testamentum confecerat` | Both printings print confecerat (our p544, w2 p530); confeceret a non-word. (stint 5, 0010 p7 s22) |
| 7778 | 1077D | 0011 | `uxori ancillarum / usum fructum legavit` | `uxori ancillarum / usumfructum legavit` | Word division of the digitization; our p546 prints one word. (stint 6, 0011 p4 s1 lemma) |
| 7778 | 1086B | 0014 | `In hoc igitur quaetio est` | `In hoc igitur quaestio est` | E11: our p550 prints quaetio (s not set); w2 p536 quaestio. (stint 7, 0014 s49) |
| 7778 | 1086D | 0014 | `eum fuerit in usu quaestio` | `cum fuerit in usu quaestio` | Both printings print cum (our p550, w2 p536); eum is the digitization's. (stint 7, 0014 s55) |
| 7778 | 1087A | 0014 | `nupta esset / muner quicum` | `nupta esset / mulier quicum` | E11: our p551 prints muner; w2 p537 mulier. (stint 7, 0014 s62) |
| 7778 | 1087D | 0014 | `ab effectis / Efficitur enim` | `ab effectis. / Efficitur enim` | Both printings print the point (our p551, w2 p537); TEI drops it. English carries it inside s77. (stint 7, 0014 s77) |
| 7778 | 1091A | 0015 | `et convenentia membra` | `et convenientia membra` | E11: our p553 prints convenentia (= TEI); w2 p539 convenientia. (stint 8, 0015 p2 s1) |
| 7778 | 1091C | 0015 | `cautissime exlicat` | `cautissime explicat` | Our p553 prints expli-/cat clear; exlicat is the digitization's. (stint 8, 0015 p2 s14) |
| 7778 | 1095A | 0016 | `libro primo Institutionem de nexu` | `libro primo Institutionum de nexu` | First printing (ours p555) prints Institutionum; TEI follows w2 p541 Institutionem; base-text ruling: patch toward first printing. (stint 8, 0016 s20) |
| 7778 | 1100A | 0017 | `laudem neri potest` | `laudem fieri potest` | E11: our p557 prints neri (fi ligature lost its top stroke); w2 p543 fieri. (stint 9, 0017 s28) |
| 7778 | 1105B | 0019 | `vultis, quarentibus iis` | `vultis, quaerentibus iis` | Our p560 prints quaerentibus clear; TEI quarentibus is the digitization's. (stint 10, 0019 p1 s14 lemma) |
| 7778 | 1108A | 0019 | `quibus lucutenta / oratio` | `quibus luculenta / oratio` | Both printings print luculenta (our p561, w2 p547); lucutenta a non-word. (stint 10, 0019 s41) |
| 7778 | 1108D | 0020 | `comprehensibilesque partes hebent` | `comprehensibilesque partes habent` | E11: our p561 prints hebent (= TEI); w2 p547 habent. (stint 10, 0020 p4 s2) |
| 7778 | 1111A | 0020 | `in meditullio / ullium` | `in meditullio / tullium` | E11: our p563 dropped sort at line start; w2 p549 tullium; Boethius's own 1112A has tullium. (stint 10, 0020 p5 s7 lemma) |
| 7778 | 1111B | 0021 | `qua praedicatur, id Aritstoteles` | `qua praedicatur, id Aristoteles` | E11: our p563 prints Aritstoteles (= TEI); w2 p549 Aristoteles. (stint 11, 0021 p1 s4) |
| 7778 | 1113D | 0021 | `est / interius superiori` | `est / inferius superiori` | First printing (our p564, w3 p563) prints inferius; TEI follows w2 interius; base-text ruling: patch toward first printing. (stint 11, 0021 p5 s13) |
| 7778 | 1114C | 0021 | `persequare partes hoc / modo; Si dolus` | `persequare partes hoc / modo: Si dolus` | Both printings print a colon (our p564, w2 p550); TEI semicolon is the digitization's. (stint 11, 0021 p6 s1 lemma) |
| 7778 | 1117C | 0022 | `non succederet / quae vocatur` | `non succederet, / quae vocatur` | ORCHESTRATOR RULING: first printing (ours, 600 dpi) prints succederet, quae; TEI and w2 have no comma; English already has it. (stint 11, 0022 s19) |
| 7778 | 1120C | 0024 | `neque falsitas in est` | `neque falsitas inest` | Word division of the digitization; our p567 prints inest as one word. (stint 12, 0024 p1 s21) |
| 7778 | 1122B | 0024 | `hic locus ut quaeretur quid` | `hic locus ut quaeratur quid` | Both printings print quaeratur (our p568, w2 p554). (stint 12, 0024 p2 s4 lemma) |
| 7778 | 1124A | 0025 | `priorem posteriorem ve rationem` | `priorem posterioremve rationem` | Word division of the digitization; our p569 prints one word. (stint 12, 0025 p1 s22) |
| 7778 | 1124D | 0026 | `praecedit si id / quod comitatur` | `praecedit et id / quod comitatur` | Our p569 prints et (600 dpi), w2 p555 et; TEI si is the digitization's. (stint 13, 0026 s13) |
| 7778 | 1124D | 0026 | `sed eo distant quod antecedentium` | `sed eo distant, quod antecedentium` | Both printings print the comma (our p569, w2 p555); TEI drops it. (stint 13, 0026 s13) |
| 7778 | 1130C | 0026 | `quoniam dil gentius / explananda` | `quoniam diligentius / explananda` | E11: our p572 dropped i (damaged sort); w2 p558 diligentius. (stint 13, 0026 s99) |
| 7778 | 1130D | 0028 | `si e verbo / autem nulla` | `sine verbo / autem nulla` | E11: our p572 broken n (two dots, e); w2 p558 sine. (stint 14, 0028 s14) |
| 7778 | 1130D | 0028 | `aut non esse d catur` | `aut non esse dicatur` | Our p572 dica-/tur (worn i), w2 p558 dicatur. (stint 14, 0028 s14) |
| 7778 | 1131B | 0028 | `fiunt, al ae ex duabus` | `fiunt, aliae ex duabus` | E11: our p573 prints al ae (i dropped); w2 p559 aliae. (stint 14, 0028 s28) |
| 7778 | 1132D | 0028 | `probatio praedecente propositione` | `probatio praecedente propositione` | Both printings print praecedente (our p573, w2 p559); praedecente a non-word. (stint 14, 0028 s50) |
| 7778 | 1134B | 0028 | `subsequens, u id quod` | `subsequens, ut id quod` | E11: our p574 prints u (t dropped); w2 p560 ut. (stint 14, 0028 s79) |
| 7778 | 1139B | 0030 | `deneganda est Dicam igitur` | `deneganda est. Dicam igitur` | E11: our p577 no point before capital Dicam; w2 p563 prints the point. (stint 15, 0030 s23) |
| 7778 | 1141C | 0031 | `<pb n="1141C"/> / menti, in qua` | `<pb n="1141C"/> / in qua` | Both printings print argu-/menti once across the line break; TEI doubles the second line's menti (hyphen-break class). Anchor stays. (stint 15, 0031 s1 lemma) |
| 7778 | 1145A | 0032 | `non consequitur. ut sit nigrum` | `non consequitur ut sit nigrum` | Neither printing prints a point after consequitur (our p580, w2 p566). (stint 15, 0032 s47) |
| 7778 | 1148A | 0033 | `trabes! nisi enimc ecidissent abiegnae` | `trabes! nisi enim cecidissent abiegnae` | E11: first printing (ours, w3 p580) prints enimc ecidissent; w2 p567 enim cecidissent; Boethius's quotation 1148D agrees. (stint 16, 0033 p3 s6 lemma) |
| 7778 | 1148A | 0033 | `fuit in hic / trabibus efficiendi` | `fuit in his / trabibus efficiendi` | E11: first printing (ours, w3 p580) prints hic; w2 p567 his; hic does not construe. (stint 16, 0033 p3 s6 lemma) |
| 7778 | 1154A | 0035 | `Prior vero ne essitas jam` | `Prior vero necessitas jam` | E11: first printing (ours, w3 p583) blank where c stands; w2 p570 necessitas. (stint 17, 0035 s59) |
| 7778 | 1154B | 0035 | `veluti si tetum manu jaciat` | `veluti si telum manu jaciat` | E11: first printing (ours, w3 p583) te'um, l broken; w2 p570 telum; telum clean twice in same paragraph. (stint 17, 0035 s61) |
| 7778 | 1155C | 0036 | `decipi panitur` | `decipi patitur` | First printing (ours, w3 p584) pa?itur, t broken; w2 p571 patitur; panitur a non-word. (stint 17, 0036 p2 s3) |
| 7778 | 1156C | 0036 | `quos Victorimus` | `quos Victorinus` | E11: first printing damaged n; w2 p571 Victorinus; Victorinus throughout the work. (stint 17, 0036 p2 s16) |
| 7778 | 1157A | 0036 | `Nunc suceptae expositionis` | `Nunc susceptae expositionis` | TEI defect: ours p586 and w2 p572 print susceptae clean; TEI dropped the s. (stint 17, 0036 p2 s29) |
| 7778 | 1157B | 0036 | `parati esse debent / Illi dolum malum` | `parati esse debent. / Illi dolum malum` | ORCHESTRATOR RULING (fold): first printing sets de-/bent Illi with a wide space and no point; w2 p572 prints debent. Illi; without the point it does not construe. (stint 17, 0036 p3 s4 lemma) |
| 7778 | 1157B | 0036 | `aui mandasset, eumve` | `qui mandasset, eumve` | E11: first printing italic a-shaped sort (q without descender); w2 p572 qui; parallel qui negotia aliena curasset. (stint 17, 0036 p3 s6 lemma) |
| 7778 | 1159C | 0037 | `utilibus, proclavia laboriosis` | `utilibus, proclivia laboriosis` | E11: first printing procl.via (loose sort); w2 p573 proclivia; Boethius's commentary 1161B proclivia. (stint 18, 0037 p2 s4 lemma) |
| 7778 | 1163A | 0038 | `videntur es e meliora` | `videntur esse meliora` | E11: first printing blank where second s stands; w2 p575 esse. (stint 18, 0038 s59) |
| 7778 | 1166D | 0039 | `plurimis pro utura conscriberet` | `plurimis profutura conscriberet` | E11: first printing f not set; w2 p576 profutura. (stint 18, 0039 p4 s2) |
| 7778 | 1166D | 0039 | `quae dici ur artis expers` | `quae dicitur artis expers` | E11: first printing t not set; w2 p576 dicitur. (stint 18, 0039 p5 s1 lemma) |
| 7778 | 1168B | 0040 | `damnatus / est Huic simile` | `damnatus / est. Huic simile` | E11: ours sets est and a space before capital Huic, no point; w2 p577 prints the point. (stint 19, 0040 p2 s10 lemma) |
| 7778 | 1172C | 0041 | `de / ut litate, honestate` | `de / utilitate, honestate` | E11: first printing blank where i stands; w2 p579 utilitate. (stint 19, 0041 s75 lemma) |
