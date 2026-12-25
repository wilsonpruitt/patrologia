# 11544 *De statu interioris hominis*: pending TEI patches, stint S15 (2026-12-25), cols 1144C-1160B
Our file differs from the 1855 plate (`s262`), seen on the 300 dpi image, enlarged; the 1880 copies agree with the plate.

| col | find | replace | plate |
|---|---|---|---|
| 1154A | `dessiccando efficacissimus` | `dessiccandos efficacissimus` | s262 and u0196 *humores dessiccandos efficacissimus*. English: "for drying up the harmful humors" |
| 1158A | `est cum veraciter accepisse` | `est eum veraciter accepisse` | s262 and all three reprints *eum* (subject of *accepisse*). English: "that he truly received" |

The TEI may break a line inside a find: check each in `sources/pl/tei/11544.xml` before writing the JSON.

**To look at again:** the setup patch at 1155C (*spiritate* to *spiritale*). I read *spiritate* on s262: `src/english/11544/cruces-S15.md`, "For the coordinator".

**Not proposed, Migne's own type:** *efficassime* 1154B, *ei si* 1155A, *nominis*, *spem*, *gratiae* 1156B, *in poenitenti* 1156D, *laborovi* 1157C, *delibatus* 1157D, *utilitatisque*, *eleo* 1160B, and the rest under MARKERS in the cruces.
