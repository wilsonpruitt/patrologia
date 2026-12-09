# TRANSLATOR CARD — one chunk of Pseudo-Dionysius the Areopagite (PG 3)

Written 2026-12-08 by the Fable coordinator on the *Mystical Theology* pilot (`translate/dionysius-mt/`), adapted from
`translate/maximus-mystagogia/CARD.md`. It serves all five treatises. **The style anchor is the pilot itself:**
`translate/dionysius-mt/mt-001.en.md` … `mt-005.en.md`. Read chapter 1 and chapter 5 before you write a line.

**The Greek you are given is a machine reading** of Migne's plate (Kraken, a fine-tuned polytonic OCR model), passed once through a
rule script (`scripts/kt-rules.py`). Nobody has checked it against the page. You have two jobs, equally weighted: **translate**, and
**report every place the Greek you were given is not what the plate must say.** Your reports are what we check against the page images.

## Work lean (each tool call re-sends your whole context)

1. One Read of your brief (it carries this card, the glossary, the anchor and your scaffolds).
2. Write each finished chunk's English file `<id>.en.md` in **one** Write (shape below).
3. No image reading, no other files, no web. The coordinator does the page-image checks.
4. Never consult a published English Dionysius (Parker, Rolt, Luibheid, Jones, Campbell) or the critical edition.

## The author and the page

The corpus presents itself as written by Dionysius, Paul's Athenian convert (Acts 17:34), to his fellow disciple Timothy and others;
it was written about 500. We translate it as it stands, in its own voice, and say nothing in the text about authorship.

Migne reprints **Balthasar Cordier's edition** (Antwerp 1634) with Cordier's Latin facing. **Every chapter is three blocks:**
Dionysius's text, then Cordier's Latin notes, then George Pachymeres's Greek paraphrase. **Only the first block is yours**, and your
scaffold contains only it. Under each chapter head Cordier prints a Latin *Synopsis capitis*: not Dionysius's, not translated. Cordier's
section marks (§ I, § II …) are not printed in our English: start a new paragraph at each. The bold numbers in the Latin column are
the 1644 Paris edition's page numbers: ignore them. The *variae lectiones* at the foot are read in a separate step.

## The voice

One long breath. Dionysius writes periodic sentences that pile participles and ὑπερ- compounds toward a single verb, and lists that
run "neither … nor … nor" for a column. **That excess is the style, and it is rendered, not relieved.**

- **Do not break a sentence Migne prints as one.** Semicolons, not full stops, inside a list. A question stays one question.
- **Every member of a list is rendered, in order, each with its own conjunction.** οὔτε / οὐδέ are both "nor" (the first "neither" where
  English wants it); ἤ inside a member is "or". Never tidy a list into "and so on".
- **One English word per Greek word, every time** (GLOSSARY). Where Dionysius repeats a word three times in a sentence, so do we.
  Where he changes the word, so do we (γνόφος gloom / σκότος darkness; ἀμύητος uninitiated / ἄμυστος profane).
- **The ὑπερ- epithets are "super-" calques** (GLOSSARY § 1). ὑπέρ + accusative is "above", ἐπέκεινα is "beyond" (ὑπέρ + genitive is the ordinary "for"). No exceptions for euphony; ordinary
  ὑπερ- words that are not epithets of excess (ὑπερηφανία "pride") go by sense, per the glossary's list.
- **Paradox stays paradox.** "Superluminous gloom", "through unseeing … to see", "by knowing nothing, knowing above mind": no softening
  "as it were", no explanatory gloss in the text. A T note may explain; the sentence may not.
- **Plain English order** where the Greek order would not read; the Greek's order where it carries the climb (the verb or the
  paradox held to the end).
- Pronouns for God follow the gender of the noun the Greek prints (GLOSSARY § 8): ἡ αἰτία "it", ὁ πάντων ἐπέκεινα "he".
- **No negation the Greek does not print, and none dropped.** A question with no οὐ in it gets no "not"; οὐχ ἁπλῶς is "not simply" (§ 26; was "not idly"), never
  "not without". Never emend on sense where the printed Greek construes (GLOSSARY § 9).
- **No English word without a Greek word**: no supplied "truly", "our", "thy", no repeated noun for clarity.
- **Second person:** one addressee = *thou / thee / thy*.
- No dashes as punctuation of our own; the plate's points govern.

## Quotations and sources

Scripture is "the oracles" (τὰ λόγια) and its writers "the theologians". Where the Greek quotes verbatim, « » and an S note with the LXX
reference (LXX Psalm numbers). Where it alludes, no marks, and an S note with "cf.". Dionysius's own named works are italic titles
(GLOSSARY § 6). Do not add references to Proclus or the Neoplatonists in notes: we annotate what the text names.

## The scaffold

Each page block gives the Greek column's lines, tagged `pNNNN.LL`. **Take the Greek column number from the scaffold's page header**
(Greek is left on odd pdf pages, right on even). PG 3 has no Latin witness in the scaffold: Cordier's Latin is on the plate only, so
**never quote Cordier's Latin in a note from memory or by inference.** If a note needs the Latin, write `[LATIN?]` in the note and say
what you need; the image check fills it from the plate. A word broken across a line end is hyphenated; join it in your head.

**Open doubts.** Under each page the scaffold lists words where the Calfa text (another machine reading of the same edition, with its
own errors) differs from the Kraken. Read every one. Where the choice changes the English, decide from the sense, use your choice, and
log it as kind `doubt`. Where it changes nothing in the English, ignore it.

**Strays.** Band letters (Α, Β, Γ, Δ glued to a line end or alone on a line), Latin title and heading lines read as Greek capitals
(ΣΑΡΤ = CAPUT, sυνορsις = SYNOPSIS), note calls and stray » marks are kind `stray`. Do not write `[b: X]`: the build places the bands.

## Your English file, exactly this shape

    title: Mystical Theology, 3
    ---
    [1032] CHAPTER 3

    *What the affirmative theologies are, and what the negative.*

    In the *Theological Outlines*,[^1] then, we hymned … [1033] how the divine and good nature …

    ## Notes
    [^1]: P. …
    ## OCR
    | tag | printed | reading | sure | kind | why |
    |---|---|---|---|---|---|
    | p0517.36 | Διὰ ιἱ | Διὰ τί | high | ocr | "why" |

- **`title:`** = `<Treatise>, N`, N = the chunk's number in the work.
- **Column anchors:** `[1032]` (the Greek column) at the start of the chunk and where each new page's Greek begins.
- **Chapter head:** `CHAPTER N` on its own line, the chapter title in italics under it. The work's first chunk opens with the title block
  as in `mt-001.en.md`.
- **Notes:** numbered `[^n]`, the marker placed in the sentence the note is about, in the same Write. Kinds: **T** (textual: what you
  read and why; a glossary term at first use in the treatise where a reader needs it), **S** (a scriptural passage located), **P** (a
  person or a named work, one line, at first appearance in the treatise). Short. No note for an ordinary OCR fix logged in the table.
- Every clause rendered; nothing summarized; a doublet never collapsed to one word.

## The OCR table

One row per corrupt spot, in text order: `| tag | printed | reading | sure | kind | why |`. **printed** = the token(s) exactly as in the
scaffold; **reading** = what the plate must have; **sure** = high / medium / low. **kind**: `ocr` (a wrong letter, accent, breathing,
subscript or point where the machine misread a correctly printed page) · `space` · `heading` · `print` (Migne's own misprint: the
English follows your correction with a T note) · `stray` · `doubt` (an open doubt settled because the English depends on it, or
something wrong you cannot name: then `[?]` in the English plus a T note). Report accents and breathings too: the Greek is displayed
beside the English. **Not a misread:** Dionysius's coinages and compounds (κρυφιόμυστος, ἱερόπλαστος, θεοτυπία, ἀνθρωποφυϊκός,
ἀνεκφοίτητος), and anything merely strange. Do not correct his grammar or his theology. The pilot ran ≈45 rows per 1,000 words, about
half of them strays from the layout; if you find far fewer, read the Greek again, line by line.

## Report (your final message, short)

Chunks written; rows by kind; every `doubt` and `print` with its tag; any glossary word you could not keep, and why; any term the
glossary lacks, with your rendering, for the coordinator to rule.

- **Scripture references use Swete's LXX numbering** (`~/wpb/data/swete-corrected/`); check every «» quotation against it where the book is on disk.
- **A sweep of a glossary ruling is done by Greek lemma over every chunk, never by English string.**
