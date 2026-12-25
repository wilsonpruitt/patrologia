# SETUP, C2 = 11091 Summa sententiarum (PL 176 cols 41-174A)
Chunks: 56 (src/latin/11091/0000-0055), 56,237 words conserved after 46 TEI patches (+6 title words +1 salutem dare; 0 lost); validation OK, 519 column marks, 347 notes, 2 plate notes injected. Stints S57-S66 in STINTS.tsv (S66 short, 2,170w). volumes.json restored, md5 7507b16e.

## RULINGs
1. b54 (1854) is the control; u0176/u176/g05 are one 1879 impression, never counted as independent votes.
2. Title = plain head (page builder drops text before the first plain head), anchored 0041B (sheet prints only A,B).
3. Capitula list stays a list (one inline "CAP. I." paragraph per tract), merged into chapter I's div so no chunk ends on a list.
4. Band A: pb goes before the chapter head when the head is the first text line (12 patches). Unlettered tract-top pb 0043/0089/0117/0127 kept before the title; stray pbs 0079/0125/0137/0153 removed.
5. Tr. II heads print "CAP. I. - De ..." with a dash after the numeral (plate, compared line by line): kept.
6. Cruxes printed by b54 are never patched, only FLAGS: 0054C Matth. V), 0061C scientia twice, 0062D no verb, 0062A pullicum, 0064D cantalo, 0072B "CAP, XVI.", 0044B "Hebr. II", 0075D averet, 0077A seqnitur, 0122D testimoninm, 0152D ligetur.
7. Patched only where plate OR three reprints plus sense agree: dixerant>dixerunt, hcorporeus>corporeus, salutemdare>salutem dare, fotendum>fatendum, Aliae>filiae, angere>augere, praecptis>praeceptis.
8. Reader's pencil/ink marks and the handwritten "Waltero de Mortagne" note are not Migne's and are not carried.
9. Foot notes: only two exist, (1*) at 73/74 as [cn: * | ...] (English twin [nt:] needed) and (2) at 141/142 numbered [cn:], Latin-only. Coverage recorded "full" with the scope caveat below.
10. Capitula lists vs heads: counts agree in all seven tracts (19,6,17,8,13,15,21); 28 wording differences in LIST-VS-HEADS.tsv, kept as printed (e.g. omni potentia / omnipotentia; solvatur for salvatur Tr. VI XI is a head/list variant, flag).
11. No authorship byline beyond "pseudo-Hugh as Migne prints" (ATTRIBUTION.md).
12. Last stint is short; a 9-stint plan would need 6,500+ stints.

## Not done
- (Done in the second pass, see SETUP2.md: cols 81-174A compared line by line, 14 patches.) Original note: lines of cols 81-173 were not compared line by line in the first pass.
- Flags: 707 total, 300 viewed at the plate (216 b54-differs, 40 negatives, 27 nonword, 18 other; overlaps removed), 407 NOT viewed (b54 OCR = TEI, reprint-only variants), in FLAGS.tsv and FLAGS-S57..S66.tsv.
- Reprint corner check at 300 dpi not run (contact sheets only).
- The 101 Scripture collation mismatches are not adjudicated beyond two (CENSUS.md).
- Attribution from one encyclopaedia page; Luscombe, Grabmann not opened; Migne's volume preface not read.
- No translation, commit, push, deploy, stamping, paid API.
