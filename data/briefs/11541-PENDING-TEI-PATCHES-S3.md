# 11541 pending TEI patches (stint S3, 2026-12-24)

Both read on s262 (1855, the printing our file follows) and on u0196 (1880). Each `find` matches exactly once in `sources/pl/tei/11541.xml`.
The English already renders the plate. No anchor, note or chunk boundary moves.

## 1218B `pareantque` -> `pereantque`
- Plate, both copies (p1217/1218, right column): *Prius subjugentur Aegyptii pereantque mores perversi, ne degenerem convivam*.
- Sense-changing: "let perverse ways perish", not "obey". 1218B has *Aegyptios in aquis perire* just above.
- **find** `Aegyptii pareantque` -> **replace** `Aegyptii pereantque`

## 1219B `iterum iterum que` -> `iterum iterumque`
- Plate, both copies (p1219/1220, left column): *iterum iterumque fiduciam recipit*. Our file splits the word.
- **find** `iterum iterum que fiduciam` -> **replace** `iterum iterumque fiduciam`

## Not patches
*miseran a* (1212D), *con tantiam* (1216B), *oculos* (1219B), *praeumptionem* (1224C): s262 prints them so; `[sic:]` in the English.
If the coordinator prefers to patch *miseran a* and *con tantiam* (a fallen sort, the gap visible), the two markers come out with the patch.
