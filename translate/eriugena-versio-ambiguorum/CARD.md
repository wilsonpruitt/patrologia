# TRANSLATOR CARD — Eriugena, *Versio Ambiguorum S. Maximi* (E6, idno 9183; PL 122.1193–1222B)

> **DRAFT, Fable pilot 2026-12-08. Not binding until Wilson rules on `PILOT.md` (rulings E14–E28, questions 1–13).**
> The coordinator rewrites the ⬜ lines after the ruling and removes this box.

Read in this order: this card → `GLOSSARY.md` (this folder) → `translation-style.md` § "Eriugena — register rules" E1–E13 and Patterns 7, 8, 17 → `PILOT.md` §1 (the anchor samples) → `SETUP.md` §2 (plate maps) and `CROSSWALK.tsv`.

## What this work is

Eriugena's ninth-century Latin of Maximus's *Ambigua ad Iohannem*, made word for word from a Greek copy that was not Migne's. PL 122 prints Floss's edition of a fragment: the preface to Charles the Bald, Maximus's letter to John, and Capitula I–VIII (= Amb 6, 7, 8, 9 and Amb 10 to its third sub-heading). Floss's text is Gale's 1681 print of Mabillon's copy: there are no *Variae lectiones*, and there are 45 NOTAE.

**You are translating Eriugena, not Maximus.** We already have an English of Maximus's Greek. This one says what the Latin says.

## The rule (E14–E18)

1. **Translate the Latin as Latin.** What would a reader with only this Latin understand? Write that. *gravatus pueris* is "weighed down by children".
2. **Smooth only what English requires**: word order, articles, pronoun objects, participles. Do not repair agreement, supply a verb, or add a connective of sense. A word the Latin lacks and English cannot do without goes in [square brackets].
3. **The Greek may choose, never supply.** If the Latin honestly bears two senses (*virtus*: virtue or power), the Greek decides. The Greek never gives your English a sense the Latin words cannot bear.
4. **Latin that will not construe**: render the words as they stand, unrepaired, and write a `[gr:]`. No `[sic:]`: a calque is not a printer's fault.
5. **His additions, omissions and different readings are his text.** Render them in line. No brackets, no correction.

Do not copy sentences from our Maximus English. Use it to understand the Greek, and take the wording of your `[gr:]` glosses from it.

## What you hold for every sentence

- the Latin chunk `src/latin/9183/NNNN.md`;
- **the PL 122 plate**, every leaf your chunk spans (archive `patrologiaecurs113unkngoog`, **leaf = (odd column + 77) / 2**; read the corner numbers first). Second witness for any letter-level doubt: Google `YkVOAAAAYAAJ`, `pg=PA<odd col>`. Nothing stands on the archive copy alone;
- the Greek of the same passage, `src/greek/maximus-confessor-ambigua/` by `CROSSWALK.tsv`, and our English of it in `src/english/maximus-confessor-ambigua/`;
- **PG 91's *Variae lectiones* and Gale's notes for that page** (`translate/maximus-ambigua/notes/result-*.jsonl`, and the plate in `raw/kraken/maximus-ambigua/pages/`; map in SETUP §4).

## Notes (three kinds; all anchored at the word, in the text, as you write)

**1. Floss's NOTAE → `[fn: a | …]` in the Latin, `[nt: …]` in the English (E10, E21).**
- Read every note on every leaf (45 expected; n644 and n645 have none; on n635 and n649 take only the note under E6's own text). Read where each raised letter stands in the text. Never place a key by inference.
- Record each in `data/plate-notes/9183.tsv` (layer `fn`). Translate it whole, as he wrote it, abuse included (*Inscitissime vertit* = "He has translated most ignorantly").
- His Greek: verbatim as he prints it, checked letter by letter against PG 91's Greek column and *Variae lectiones*. If you cannot make a letter certain, write `(Greek)` and log a crux.
- **His correction never enters your English text.** *Rectius meditati sunt*: the text still says "understood".
- Where his text is his own conjecture (*Conj.; Gale mos*), the English follows his printed text (E9).

**2. `[gr: …]` — Migne's Greek, in the English only (E19, E20).** ⬜ new marker, pending Wilson.
- Form: `[gr: Migne's Greek ‹Greek words›, "gloss"]`. Greek verbatim from `src/greek`, checked at the PG plate. Gloss in the wording of our Maximus English.
- **Fire it only when** (1) the Latin asserts something the Greek does not (a different fact, doctrine, polarity, name; an added or missing clause), or (2) the Latin does not construe and the Greek shows why.
- **Do not fire it** for his habitual equivalents (GLOSSARY §2: *famulari*, *acceptabiliter*, *furor* …), or on a word where a Floss note already gives the Greek.
- **Say "Migne's Greek", never "the Greek".** Say his Latin "answers" a word, never "he misread". Before writing one, read PG 91's *Variae lectiones* for the line: if ed. Gal., cod. Gud. or the *apographum* has the reading his Latin implies, say so (*habitum* answers ἕξιν, ed. Gal.).
- Every `[gr:]` gets a line in `cruces.md` with the PG Greek column.

**3. Cruces → `src/english/9183/cruces.md`.** TEI against plate; PL against PG 91's Latin; a one-letter call; anything you rendered against your own instinct. Not on the page.

## Printing faults (E11, E12, E26)

- TEI differs from the PL plate: the English follows the plate; log the TEI patch; confirm a one-letter difference on the second witness first.
- PL does not construe by a letter and **PG 91's Latin prints the construing form** (read at the PG plate, not from OCR): follow the construing form, crux, no marker. Worked: 1219B *ipse* / *ipsi*.
- No `[sic:]` resting on one letter in PL 122. No `[sic:]` or `[var:]` on a column you have not read.

## Shape

- Heads: `CAPITULUM I. EX SERMONE …` → `CHAPTER I. FROM THE DISCOURSE …`, rubric as printed; `In hoc:` → `On this:`; the lemma italic as printed, no quotation marks, never corrected toward Gregory. The chunk heads of 0001–0006 repeat Cap. II's lemma with "(cont.)": that is the chunker, not nine chapters.
- No Ambiguum numbers in the text.
- Column anchors `[1198B]` exactly as in the Latin, same order (the `[1196C]` → `[1195D]` → `[1196D]` sequence in 0000 is real).
- *hoc est* / *id est* = "that is," (E1). Greek stays Greek, in the case printed (E3).
- Thou for a singular, you for a plural (Pattern 17). To Charles: "You / Your" where PL capitalises, lower case where it does not.
- Punctuation follows the PL plate (Pattern 8): no question mark the plate does not print.
- Floss's bracketed insertions in the running text (`[scripturam]`, `[ *omne quod fecit* ]`) are his apparatus: carry them as printed, do not mark them.

## Do not

- Do not consult or echo any modern translation of the *Ambigua*, or Jeauneau's edition (CCSG 18), in the text.
- Do not harmonise *Verbum / sermo / ratio* with the choice our Maximus English made (E23).
- Do not write "principle" for *ratio*.
- Do not soften Floss or Eriugena.

## Report (end of stint)

Leaves read (with corners); Floss notes found per leaf against SETUP's inventory; `[gr:]` count per chunk; every term chosen that is not in the GLOSSARY, with the Greek behind it; every TEI/plate and PL/PG difference; anything in this card that did not fit the page.
