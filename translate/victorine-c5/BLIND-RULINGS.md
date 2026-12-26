# Rulings of the coordinator on the four blind reads, C5 = 11082 (2026-12-26)
YES = apply the replacement of the report as it stands (keep every `[column]` mark, `[n:]` and italics in place; the marker's printed words must stand unbroken in the Latin chunk). Log each in the cruces file of the stint that owns the chunk, under "## BLIND READ".

## C (`data/briefs/VICC5-BLIND-READ-C.md`)
- **English, all YES:** 0103 442B · 0091 414B · 0089 407A · 0089 406D · 0089/0090 "has it ... that it is a person" (four) · 0114 471C · 0093 420B · 0095 423D · 0111 462A · 0117 476A · 0120 484C (gloss).
- **New markers, YES:** 0122 489A *conservandam* · 0118 479C *unde* · 0093 420A *ii qui* · 0108 454B *conversionem* · 0108 452B *possint* · 0112 464D *habet* (Werner).
- **NO, crux only:** 0122 489A *magnum malum* · 0095 424C · 0099 431D · 0091 415A · 0123 496B (but take out "even": "is taken in this way").
- 0096, 0112 464B, 0130 515A, 0131 517A: markers and text stay.
- **H, the ten hard sentences: YES, all ten,** each checked once more against the Latin when it is applied; nothing added, nothing lost.

## D (`data/briefs/VICC5-BLIND-READ-D.md`)
- **English, all YES:** 0162 588B (*in eo ... tormento*) · 0141 541A "ought not to have this" · 0144 547A "or" · 0141 540D: "Let them call their conscience to account, and moderate their knowledge" · 0167 603D · 0162 589D · 0138 532A · 0139 536A · 0150 562C "lesser means" (only there; *facultas* in the singular stays "ability").
- **New markers, YES:** 0135 526B *vero* · 0137 530D *Qui* · 0137 531A with WERNER's reading, as section F gives it · 0139 534C *ipso* · 0140 538B *hoc homo* · 0153 570B *asserendum* (first place only) · 0159 581B *vita ejus* · 0162 588B *qua nunc* · 0166 602B *resurrecturos* · 0167 604B *facilitas quanta felicitas* · 0168 607A *obtineat ille* · 0168 608B *jam proprie* · 0169 609D *Prima mors* · tables 0076 (*Quanto tempore*), 0075 (*a jejunis*); then `tools/tables.py`.
- **0159 583C *etsi / et si*:** English "and, if no other way is given", no marker (a word division; crux).
- **NO, crux only:** 0135 527C *effectus* · 0147 556A · 0166 602D · 0169 609B · no `[ed:]` at 0162 (*Si viventis* is Gregory: crux; the About warns the reader).
- **H, ten hard sentences: YES, all,** checked again against the Latin.

## A (`data/briefs/VICC5-BLIND-READ-A.md`)
- **English, all YES:** 0030 258A (a) and (b) · 0006 192D "the corporeal / the spiritual" · 0014 213A · 0010 203A · 0012 205C · 0041 286B "likewise" · 0028 249D (gloss).
- **0021 234A *ad se*:** YES to the reciprocal sense, both places, as the report has it ("in regard to one another", "each of the other"); no marker; the crux says why.
- **New markers, YES:** 0014 212A *et qui non scit* · 0014 213D *quod sunt* · 0019 228B *aliud* · 0023 239D *sive his* (gloss "nor have") · 0027 249B *conciperet* · 0009 198B *rursum* · 0036 273C *surgit* (the marker of S95 put back: an independent reader came to it alone).
- **Bare letters: English changed, NO marker, crux:** 0006 190C "as I judge" · 0009 198B "judges" · 0030 257C "the rational will" · 0022 236A "because this was done" · 0025 244B "that this good should be" · 0026 245C "These things we have said".
- **NO, crux only:** 0004, 0005 187C, 0012 207C, 0017 221C, 0029 254B.
- **F, ten hard sentences: YES, all,** checked again against the Latin.

## How the fixes are applied (all four)
One agent, exact replacements, in the order of the chunks. Before each: the Latin sentence. After each: columns, notes, italics, paragraphs unchanged. A `[cj:]`: its printed words stand unbroken in the Latin chunk; its gloss can stand in the place of the English words before it. Then, over the whole work: "afterward" > "afterwards"; heads: *modis* "manners" in I.5.XXVIII and II.2.VIII, *supradictorum* "the things said above" in I.10.VIII and II.5.III (chunk heads and tables; `tools/tables.py` must end "0 to look at"); `verify-english.mjs 11082`.

## B (`data/briefs/VICC5-BLIND-READ-B.md`)
- **English, all YES:** 0086 394C "not two at all" · 0081 383A "when" · 0079 378D: "the man whom he assumed" (no marker; crux: 7424 *quem non tota Trinitas*) · 0085 393A · 0067 346B (the comma) · 0078 374C "in one" · 0056 322C, both · 0088 404B · 0047 303D "ought not to change" · 0087 400C · 0068 351B · 0046 300D "sown" (crux: *satis*).
- **New markers, YES:** 0070 352D *praeveniris* · 0086 398B *Deus* · 0086 396A *pro te* (and the comma) · 0068 350B *de quo* · 0073 362C *cultum* · 0063 336D *sententiam* · **0061 332B: `[cj: *fides ejus*; read *spes ejus*, "its hope"]`** (the sentence before says that faith without cognition could not rouse *spem suam*), the English else as it stands.
- **NO, crux only:** 0080 381B (Werner has it) · 0053 316B.
- **H, ten hard sentences: YES, all,** checked again against the Latin (9 above all: 395D).
- Then "afterwards" and the two heads in this range too.
