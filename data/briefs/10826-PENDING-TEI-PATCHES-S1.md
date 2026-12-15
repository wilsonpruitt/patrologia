# 10826 *Epistola G. abbatis* — pending TEI patches (stint S1)

Sites where this stint read the column at the plate (PL 166 archive `patrologiaecurs11goog.pdf` pp. 675–676, 300 dpi,
corners 1335/1336 and 1337/1338 read first; clean copy) and Migne's type differs from our Corpus Corporum twin. The English
already renders the plate. Do not edit from here; the orchestrator merges into `data/tei-patches/10826.json`. Find strings
checked against `sources/pl/tei/10826.xml` (note the TEI's hard line breaks inside the finds): each matches once.

## 1337A — `coeli` in our twin, **`crudeli`** on the plate
- Plate p. 676, L col line 5: `tam crudeli a vestra paternitate feriri sententia`.
- Proposed: `find` `tam\ncoeli a vestra paternitate` → `tam\ncrudeli a vestra paternitate`
- English: "to be struck by your paternity with so cruel a sentence".

## 1337B — `eoram` in our twin, **`coram`** on the plate
- Plate p. 676, L col: `injuria,coram metropolitano circumstantibus suffraganeis`.
- Proposed: `find` `eoram metropolitano` → `coram metropolitano`
- English: "in the presence of the metropolitan".

## Lacuna leader dots — plate counts (compact dots) vs TEI (spaced)
The English carries the plate's counts. Proposed (each find unique):
- 1337B `tunc . . . . supersedeo` → `tunc . . . supersedeo` (plate `tunc... supersedeo`, 3)
- 1337C `gratia . . . sive` → `gratia . . . . sive` (plate `gratia....sive`, 4)
- 1337C `Et ne . . . . . . . a vestra` → `Et ne . . . . a vestra` (plate `Et ne.... a`, 4)
- 1338A `corpora . . . . . . tumulari` → `corpora . . . . tumulari` (plate `corpora.... tumulari`, 4)
- (1337B `manifeste . . . . .` = plate 5: no change.)

## Foot note (1) — not a TEI patch: `data/plate-notes/10826.tsv`
- The plate prints **`se reclusit`**; the TSV (and the injected `[fn: 1 | …]`) read `se recluserit`. Correct the TSV and
  re-inject at the next re-chunk. English unaffected ("he shut himself up").

## Not patched (single witness, TEI construes)
- 1338B plate `lacui` / TEI `tacui`; 1338A plate prints no point before `Verumtamen`. Gallica `ark:/12148/bpt6k56967414`
  would settle both; until then the TEI stands.
