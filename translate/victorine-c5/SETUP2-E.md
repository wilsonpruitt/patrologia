# SETUP2-E: reader E, idno 11082 De sacramentis, columns 173-186 and 467-540 (b54 sheets c0173-c0185 and c0467-c0539)

All 7 front-matter sheets and all 37 main sheets read, both columns, first line to last, with the flag rows; doubtful places enlarged x2 to x10. Files: `tools/pass2-E.json` (16 rows = 12 distinct finds; the head finds at 0470A and 0480B each have a second row for the chunk `heads:` line, same tei_find, apply the TEI side once), `FLAGS2-E.tsv` (769 original rows with verdicts, plus 30 appended rows for finds and plate faults not among the flag rows), `PASS-LOG-E.md`.

## Patches (col, chunk, what the plate shows)

- 0467D, 0113: `causa tertii; tertio vero virtus` -> `...; in tertio vero virtus`. Plate has IN (x2.2); ours lost it.
- 0468B, 0113: `et vini nihilum redactam` -> `et vini in nihilum redactam`. Plate "vini in nihilum re-|dactam".
- 0468B, 0113: `quia eoepit esse aliud` -> `quia coepit esse aliud`. Plate cœpit, c round and open.
- 0470A, 0114 (two rows): head CAP. XII `indigne` -> `indigna` ("quae in corpore Christi indigna videntur").
- 0480B, 0118 (two rows): head CAP. V `sota corporalia` -> `sola corporalia`.
- 0481C, 0119: `(I Cor. I). ubi virum` -> comma after the parenthesis, not a stop (x2.6).
- 0485A, 0120: `cujus-consensus` -> `cujus consensus` (line-end hyphen cu-|jus wrongly kept).
- 0486A, 0121: `usque ad tompus` -> `tempus` (plate tem-|pus, blotted; reprint tempus).
- 0502D, 0125: `sicut superius, diximus` -> `sicut superius diximus` (line ends "sicut superius", no comma, x4).
- 0509D, 0128: `dum fidem fugium,` -> `fugiunt,` (f-u-g-i-u-n-t, x3). Left column of sheet 509.
- 0515C, 0130: `ad religionem. Christianitatis` -> no stop (x3).
- 0516A, 0130: italic ends at `Augustinum.`; `(Cap. 37.` is upright roman (x3).
- 0527B, 0135: `vel liguratur,` -> `vel figuratur,` (worn f: stem with a hook, no crossbar visible, x10; reprint figaratur).
- 0528C, 0136: `perfactio` -> `perfectio` (second letter worn to two specks, reads as a broken e, x6; reprint perfectio).

## Plate faults of b54 itself (PLATE in verdict, not patched)

- 0173/0174 narrranda (three r); 0173 aeducit; 0468A "substantia in et substantiam"; 0471D "constet. tamen" (stop, lower case).
- 0479D/0480A library stamp BIBLIOTHEK ZU GRATZ over the lower left of sheet 479; 0482C "uqa" for qua; 0483B "Ilas"; 0486A blot over tem-|pus.
- 0490A "est. etiamsi", 0490C "potest. sed" (stop, lower case); 0496D head CAP. X "habueru"; 0500D blot and 0504C speck between words.
- 0512C "siquiden"; 0513D head "ae ara-|dibus"; 0514C "abavi frater et filia"; 0514D "occulata"; 0516A "(Cap. 37." no closing paren; 0517A speck after alterius.
- 0518B "judicimus" (vowels ink-filled; reprint judicamus; ours kept) and "mucl-|tetur"; 0522A head "aa-|mittat" (ours admittat); 0523A "zabolo"; 0524D "ei vide"; 0525B "quantun" (x4); 0526A "concuicatur"; 0526B "blandem".
- 0529B "Quemadmo lum" gap; 0530B "et dotes"; 0530D "Quid idcirco a nobis"; 0536B ink stroke before Quaerunt; 0538D "huod" for quod; 0540A underline stroke under a line; 0540D blot "amlttant". Greek at 514A read as consistent in letters, accents indistinct, not patched.

## Not patched, for the coordinator

- House conventions: roman numerals in citations upper case (plate lower case); cites inside italic spans; chapter heads placed before the column anchor (e.g. PARS TERTIA DECIMA at the end of 0524D, printed at the top of 525).
- No missing paragraph indent was seen that changed sense.

## Not done

Nothing in my columns left unread. No translation, commit, push, deploy, paid API, sub-agent or chunker; no file outside the four with letter E was written. Columns 541 onward belong to another reader. The reprint u176 was used only through the OCR already in the flag rows.
