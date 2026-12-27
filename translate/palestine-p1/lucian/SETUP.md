# SETUP: Lucian's letter (7421) and Avitus's covering letter (7420), PL 41 cols 805-817

Done 2026-12-27 by a Sonnet setup stint. Nothing translated, committed, pushed or deployed. Method as in victorine-d3/SETUP.md.

## State
- Scans (raw/scans/pl041/, see ABOUT.txt): g04 = archive.org sanctiaureliiau04augugoog (NYPL copy, 1-bit, no text layer; PDF page = (col+33)/2); pl = item PatrologiaLatina "Patrologia Latina Vol. 41.pdf" (Harvard copy, Google, text layer too poor to use; PDF page = (col+9)/2). Both downloaded under a plain client name, no refusal. Same printing (Migne 1845 series title, Augustini Tomus septimus 1841), same plates. Both maps verified against the corner numbers. Rendered 300 dpi: raw/scans/pl041/pages/g04/c799-c819, pages/pl/c799-c819. PAGE-MAP.tsv here.
- Chunks: src/latin/7421 (7 chunks, 4877 words, 11 column marks) and src/latin/7420 (1 chunk, 438 words, 4 column marks), validated.
- Plate notes: data/plate-notes/7421.tsv 36 rows, 7420.tsv 6 rows, all injected, none skipped. Coverage "full" in coverage.json for both (every foot on cols 805-816 and the top of 817 read; 817 below B 9 belongs to 7417/7418). md5 of data/volumes.json unchanged (7507b16e...), no restore needed.
- Patches: data/tei-patches/7420.json (1: printed title and the missing 0805 mark); 7421.json (6: drop the CC `<note>` wrapper round the Admonitio and put 0807 on it; remove the stray second 0807; remove B's second 0815; amoenitate x2, where the TEI had anroenitate and amaenitate for the printed amoenitate).
- Edit to a shared file: data/chunk-breaks.json now has "7421": "^(EPISTOLA LUCIANI|EX FLORIACENSI)". Without it the chunker put A's end (6-9) and B's head in one chunk.

## What Migne prints
- 805: APPENDIX title page, contents list (Elenchus) at the head; Avitus ad Palchonium begins and ends on 805-807. 807: Admonitio (editor's, full width, ~640 words), then Lucian's title, then the two versions in two columns.
- A = left/odd columns 807, 809, 811, 813, 815 (roman, "EX EDITIS ULIM. ET LOV. ET RECOGNITA AD PLURES MSS.") ends in section 9 at the foot of 815. B = right/even 808-816 (italic, "EX FLORIACENSI CODICE ET ALIIS MSS."), its section 8 end set full width under both at 815/816, section 9 full width at the top of 817.
- 817 then carries a second Admonitio, "IN EPISTOLAM ANASTASII ET IN SUBSEQUENTEM SCRIPTURAM", then Anastasius ad Landuleum (7417; its text begins 818) and, at the foot, "SCRIPTURA DE TRANSLATIONE SANCTI STEPHANI" (7418). No third text follows Lucian; the Admonitio at 817 is in none of our TEI files and belongs to the 7417/7418 session.
- Foot notes: numbered 1-5 restarting each column plus letters (a)-(c). No marginal notes.

## Tables
- NAMES.tsv (persons, places, dates, consuls, inscriptions, Greek; both versions, variant spellings from the foot notes). PAGE-MAP.tsv. VERSIONS.md (section by section). SCRIPTURE.tsv (4 rows: Joan. III 5 and II Cor. XI 14 are the only printed locators; Acts and the Evangelium are allusions).
- Where Augustine, Gennadius and Orosius speak of it (from the Admonitio and notes only; not looked up elsewhere): Augustine, Tract. 120 in Joannem n.4, Sermo 318 n.1, Sermo 319 n.6, and Ep. 166 n.2 (note 806 (a)) and C. Iulianum I n.19 (note 815 n3, on Diospolis); Gennadius, De viris illustribus, on Lucian ("temporibus Honorii et Theodosii Augustorum"), on Avitus (note 805 (a)) and on Orosius (note 806 (a)); Orosius appears as bearer of the relics west in Avitus. Also named: Marcellinus (Chronicon), Bede (De sex aetatibus; Retr. in Acta cap. 8, note 809 (c)), Photius Bibl. cod. 171 (Chrysippus of Jerusalem; Gamaliel detail, note 812 (a)), Ado's Martyrologium.

## Structure
7420: Avitus's letter, 1 chunk. 7421: 0000 Admonitio (472 w, col 0807); 0001 A head to 4 (1006 w); 0002 A 5-8 (1041 w); 0003 A 9 (99 w); 0004 B head to 3 (764 w); 0005 B 4-6 (984 w); 0006 B 7-9 (521 w). A and B never share a chunk. The chunker's size rule leaves A 9 as a 99-word chunk; it was left that way (RULING 4).

## RULINGS needed
1. Contents list on 805 and the Avitus heading's note (a): the contents list is in no TEI; add as a chunk or leave out? The editor's Admonitio at 817 is for 7417/7418.
2. Layer rule I applied: pure variants (readings, sigla, even clause-length MS variants such as 812 n1) = cn; notes that say something (Gennadius, Beda, Photius, dates, glosses, the two long Germanensis notes 808 n1 and 816 n5, the Eustonius correction 815 n3) = fn, and fn needs an English [nt:]. Confirm.
3. B's full-width tail at the foot of 815/816 is filed under col 816 (second 0815 mark removed); Admonitio carries a single 0807 mark. Confirm.
4. 99-word A 9 chunk and the separate 472-word Admonitio chunk; chunk-breaks.json edited.
5. "M." signing the note "Forte, ita audisti." (813 n2): Migne or the Maurists? Printed as read.
6. Printed oddities kept: "Gamuliel" and "bbiba" (816 n3, both copies), "Spiritu saneto" (A 9, TEI and print agree), the numbering of both versions "1."-"9." repeated. No `[sic:]` has been fired on any (plate-gate).
7. Whether to give the two versions one English or translate A and B separately (they are two recensions of one letter; headings must say which).

## Not done
No translation, English, [nt:], or [sic:]. Foot (a) texts and all anchors read at the plate on g04 with pl as the witness for worn sorts, but the word-for-word collation is one eye pass plus frequency and OCR-trigram screens; it found two errors (the two oe words) and a real-word one-letter substitution could still slip. Not recorded in data/plate-reads.json (the stint did not write it). The `lupsibus` reading (809 b, printed so in both copies) is kept as printed. The OCR text of both scans was used only for leads. No modern edition or English translation was opened.
