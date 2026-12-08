# 9183 Eriugena, *Versio Ambiguorum S. Maximi*: pending TEI patches (stint C, chunks 0006–0009, cols 1212B–1222B)

Sites where this stint read the column at the plate and the type differs from our Corpus Corporum
twin. Under E11 the English already renders the plate at both sites; this file records the
divergence so the Latin converges on it when the patch pass lands. Do not edit
`sources/pl/tei/9183.xml` or `data/tei-patches/9183.json` from here; the coordinator merges.

Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9183.xml`.

Opened by: stint C, E6, 2026-12-08. Working plate: archive.org
`patrologiaecurs113unkngoog/page/n<leaf>.jpg` (4309×6684), leaves n644–n649, printed corners read
FIRST on every leaf (n644 = 1211/1212, n645 = 1213/1214, n646 = 1215/1216, n647 = 1217/1218,
n648 = 1219/1220, n649 = 1221\*/1222). Map `leaf = (odd column + 77)/2` held on all six.
Second witness: Google Books Princeton `YkVOAAAAYAAJ` (not `q2mQHvy4_usC`), PA1213 and PA1215,
signed src, 1508–1558 × 2500 px.

Both proposals are one-letter sites and both rest on **two witnesses**. Both are toward the plate,
and the plate is the sound reading at each (E11).

---

## 1213C: our twin reads `reliquens`, the plate reads `relinquens` — PROPOSED

- **Our twin prints:** `irrationabilem opinionem reliquens, nobiscum credat Domino`
- **The plate prints:** `irrationabilem opinionem relinquens,` | `nobiscum credat Domino`
- **Plate:** archive leaf **n645**, corners **1213 / 1214**, LEFT column, band C, the fifth line
  below the marginal C (*pora subsistant, irrationabilem opinionem relinquens,*).
- **Second witness:** Princeton PA1213, same line: `irrationabilem opinionem relinquens,`. Clean.
- **Why it matters:** *reliquens* is a non-word; *relinquens* ("leaving") construes and answers
  Migne's Greek ἀφεὶς.
- **English as written** (`src/english/9183/0006.md`): "And, leaving the irrational opinion about
  this, that souls subsist before bodies".
- **Proposed patch:** `find` `irrationabilem opinionem reliquens` → `replace` `irrationabilem opinionem relinquens`

## 1216C: our twin reads `syncere`, the plate reads `sincere` (Cap. V lemma) — PROPOSED

- **Our twin prints:** `beatus iste ascensione hinc, et illinc deificatione, de qua syncere philosophari donatur`
- **The plate prints:** `… illinc deificatione, de qua sincere` | `philosophari donatur,` (italic lemma)
- **Plate:** archive leaf **n646**, corners **1215 / 1216**, RIGHT column, band C, Cap. V head,
  lemma line 6. The second letter has no descender: *i*, not *y*.
- **Second witness:** Princeton PA1215, same line, 4× crop: `de qua sincere`. No descender.
- **Why it matters:** orthography only; the English ("sincerely") is identical. Filed so that our
  Latin matches the plate. The same string stands in chunk 0008's frontmatter `heads` (copied
  verbatim into the English), so the head changes on re-chunk.
- **English as written** (`0008.md`): "of which it is granted to philosophize sincerely".
- **Proposed patch:** `find` `de qua syncere philosophari` → `replace` `de qua sincere philosophari`

---

## Noted, NOT proposed

- **1218A `ministrum` with no terminal stop.** Plate n647 right col. line 5 has none; the TEI has
  none. The TEI is right. Not a patch (see cruces A).
- **1222A `Quid enim … poterit.`** The full stop is on the plate (n649). The TEI agrees. Not a patch.
- **1215A, 1215B Floss's brackets** `[ *omne quod fecit* ]`, `[ *videlicet animam* ]`: the TEI's
  spaces inside the brackets are not on the plate; no word differs. Not proposed.
- **1219B `ipse`** (PL plate, and TEI) against PG 91's *ipsi*: a difference between the two
  printings, not between our twin and the PL plate. Handled under E26 in the English; no patch.
