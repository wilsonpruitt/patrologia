# 7764 · pending figure fixes (for the orchestrator: tsv row edits + re-trace; stints do NOT edit the tsv or re-trace)

## Stint 2 (A8b, 2026-12-02), figures f95–f110 (our scan `raw/scans/pl063/pl063.pdf`, pp. 670–675)

Every trace in range was rasterized (`sips`) and viewed against the plate. Two items; the rest (f95–f102, f104–f107, f109, f110) are
correct in crop and caption.

### f103 (p674, 1337A, *Rectum.*): CROP CUTS THE RULE

- tsv bbox `620,1420,1790,1500`. On the 400-dpi render the rule under *Rectum.* runs from x ≈ 635 to x ≈ 1775 and lies at
  y ≈ 1495–1510, sloping slightly down to the right; the bbox's bottom edge (y = 1500) cuts through it, so the trace keeps only the left
  ≈ 65 % of the rule (the trace is 799 px wide where the figure is ≈ 1160), ending in a false taper where the line leaves the crop.
- The plate prints *Rectum.* centred ABOVE a single rule the width of the column (as the tsv note says).
- **Fix:** bbox `620,1420,1790,1520` (y1 between ≈ 1515 and the top of the next text line, *Planum est …*, at y ≈ 1530; check the crop), then
  `python3 scripts/trace-figure.py 7764 f103`. Caption unchanged.

### f108 (p675, 1339B): CAPTION `?` RESOLVABLE

- tsv caption `25, ?, 2, 4, Area, 168, Basis 14`. Read on our plate at 600 dpi: the right-side numeral, set sideways and worn, is
  **25** (a 2 and a 5 turned, the mirror of the left side's 25); the text gives both equal sides as 25. (The second printing's figure sets
  it at the crop edge of my view; stint 1 thought it perhaps 24 there.)
- **Fix:** caption `25, 25, 2, 4, Area, 168, Basis 14` (and the English twin `25, 25, 2, 4, Area, 168, Base 14` in
  `src/english/7764/0005.md` p16, which today carries `?` to match the Latin). Inventory §2 row f108 to be updated with it.

## Stint 3 (A8c, 2026-12-02), figures f111–f137 (our scan pp. 675–681; second printing pp. 677–683)

Every trace f111–f137 was rasterized (`sips`) and viewed beside its plate crop (300 dpi, and 400 dpi where a detail mattered); every caption
read on our plate and, at the items below, on the second printing. Four items; the rest (f111, f113–f116, f119–f137) are correct in crop and
caption. f137's table transcription is now at `data/plate-figures/7764/f137.html` (no tsv change needed).

### f112 (p675, 1340D): CROP CLIPS THE FOOT OF THE "4"

- tsv bbox `2195,3830,2880,4125`. On the 400-dpi render the numeral 4 under the base spans y ≈ 4085–4130, so y1 = 4125 clips its foot (a few
  px). The unkeyed foot note's first line begins at y ≈ 4160.
- **Fix:** bbox `2195,3830,2880,4140`, re-trace. Caption unchanged.

### f117 (p677, 1344B, the oxygonius): CAPTION NUMERALS 9 and 4 ARE 13 and 12

- tsv caption `15, 9, 4, 5, 84, 14`. The two numerals set sideways (left side, and beside the perpendicular) read, rotated upright at 400 dpi
  on our plate, **13** (left side; the 3 partly closed on our copy) and **12** (by the perpendicular); the second printing p679 (600 dpi) has
  the same two numerals, 13 and 12. They are the text's lesser side (13) and cathetus (12) (1343D–1344A: sides 13, 15, base 14, cathetus 12,
  cutting-off 5, area 84). Stint 1's 9 and 4 appear to be the second digit of each, read turned.
- **Fix:** caption `15, 13, 12, 5, 84, 14`; English twin in `src/english/7764/0007.md` p4 (today `15, 9, 4, 5, 84, 14`, mirroring the tsv).
- **Also the §2 / tsv `note` descriptions of f117 and f118 are swapped:** f117 (1344B) is the OXYGONIUS (acute, sides 13/15/14, perpendicular
  inside), f118 (1343C) the AMBLYGONIUS (base 18, sides 9 and 10, perpendicular 14 drawn inside the wide triangle).

### f118 (p677, 1343C, the amblygonius): CROP CUTS THE BASE; CAPTION 11 IS 14

- tsv bbox `880,3010,1620,3290`. On the 400-dpi render the outer base and the two lower vertices lie at y ≈ 3300–3325 and the numeral 18 under
  the base at y ≈ 3330–3365; the head *De oxygonio rubrica.* begins at y ≈ 3395. The bbox's y1 = 3290 cuts away the base line, both lower
  corners (so the trace shows two open sides) and the 18. **Fix:** bbox `880,3000,1620,3375`, re-trace, view.
- The numeral set sideways beside the perpendicular is **14** on our plate (rotated upright at 400 dpi: a 1 and a closed 4) and **14** on the
  second printing p679 (600 dpi), not 11. (The text gives the cathetus as 4; the figure prints 14: recorded, not corrected.)
- **Fix:** caption `9, 10, 14, 36, 18`; English twin in `src/english/7764/0006.md` p20 (today `9, 10, 11, 36, 18`).

### f137 (p681, 1352C): NOTE FOR THE tsv `note`

- Our scan's table is a separate 150-ppi grayscale insert in the PDF (`pdfimages -list` p681: image 1, 316×464, jpx), extracted natively; it
  is fully legible and is the CLEARER witness here. The second printing p683 has no insert (one 1-bit JBIG2 page image) and its row-5 marks are
  blobs. The tsv note's "from row 4 down marks with overbars or dots" holds only for ROW 5 (see cruces T-f137). Suggested `note` replacement:
  "the counter table (figura unciarum): 12 by 12 cells, the letters A–M in cyclic order, with value marks under the letters from the cell where
  the cycle reaches A (i, x, c, i, X with a bar and a dot above, c, xc, cc, mc, xc, cc; row 12 none); row 5 prints A for X under F; transcribed
  in f137.html". Kind, bbox, trace unchanged.

## ✅ APPLIED 2026-12-02 by the orchestrator (tsv edited, f103/f112/f118 re-traced, English captions mirrored).
