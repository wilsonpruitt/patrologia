# Cruces: 9183 Joannes Scotus Erigena, *Versio Ambiguorum S. Maximi* (PL 122, cols 1193–1222B)

Merged 2026-12-08 (E6 merge, Sonnet) from the three stint files, which are deleted: **A** = chunks 0000–0002 (cols 1193–1203C), **B** = 0003–0005 (1203C–1212B), **C** = 0006–0009 (1212B–1222B). §0 is the merge layer and **overrides** the stints' own wording where they differ; §§A–C below are the stints' sections verbatim (headings demoted one level, nothing else touched).

## 0. Merge layer

### 0.1 Plate reads and apparatus
- **Plate reads.** 17 read ranges (leaves n635–n649, cols 1193–1222B, all `full`; n640 and n644 each read by two stints at the boundary) are merged into `data/plate-reads.json` under `works.9183`. `plate-gate 9183` passes (1 `[var:]`, 1215B Rom 8:20, on a read column; no `[sic:]`). Corners were read first on every leaf; map `leaf = (odd column + 77)/2`.
- **Witnesses.** Stint A opened no Google copy (refused by the permission classifier; archive 1-bit alone, PG 91 plates as a second printing). Stints B and C read Princeton `YkVOAAAAYAAJ` at their one-letter sites.
- **Floss's NOTAE.** 45 `fn` rows in `data/plate-notes/9183.tsv` (A 23, B 8, C 14); 0 `vl` (no VARIAE LECTIONES on any 9183 column; checked zeros at n644, n645). All 45 placed once by the injector; the English `[nt:]` count equals the Latin `[fn:]` count in every chunk (0000 9, 0001 4, 0002 10, 0003 4, 0004 4, 0005 0, 0006 0, 0007 2, 0008 8, 0009 4). Coverage 9183 is `full`. Floss n637 d (keyed in the CAPITULUM I head lemma) lands once, in the body head, not in the frontmatter `heads:` (the injector has searched the body only since 2026-09-19; this was confirmed, not changed).
- **TEI patches applied** (`data/tei-patches/9183.json`, both witnesses read): 1208C *quidesse* → *quid esse* (B); 1213C *reliquens* → *relinquens* (C); 1216C *syncere* → *sincere* (C; also the Cap. V head, so 0008's frontmatter `heads` changed on re-chunk and was re-copied into the English). Re-chunk: 10 chunks, 111 column marks, 10285 words conserved, 45/45 notes injected.
- **Sentence stamping.** `mark-sentences` 27 paragraphs / 237 sentences; `align-sentences --write` 26 of 27 paragraphs sentence-level, 1 paragraph-level fallback; verify-english OK.

### 0.2 OPEN items for Wilson
1. ✅ **Settled 2026-12-08 by the Google-witness read** (Wilson authorized; `data/briefs/9183-GOOGLE-READS.md`): 1194C *archiepiscopo* and 1198B *eum vero* CONFIRMED on archive + Princeton → patched (`data/tei-patches/9183.json`). 1201A: Princeton prints *Moyses quidem.* (full stop, like the TEI) against the archive's colon and PG 91's colon — a press variant: NOT patched, crux only; the Latin pane shows the full stop.
2. **1196A *καταφατικὴ*** (last of the three): worn iota on the archive copy; the Google page is too soft at the available resolution (UNSETTLED). The English writes καταφατικὴ on PG 91's authority (E12/E26), no marker.
3. **Floss n636 c (1196D)** *?obis*: UNSETTLED on both copies (Google slightly v-like, not decidable). Stays recorded as illegible; Gale's parallel reads *vobis*.
4. **1204B *intelligibilis* (PL) vs *inintelligibilis* (PG 91 Latin)**: English "ineffable and intelligible" with a polarity `[gr:]` in place (Migne's Greek ἀκατανόητον). Wilson to rule: if a PL printing fault, the English becomes "unintelligible" and the `[gr:]` falls away (stint B §A.1).
5. **1210A ἄφετον breathing** (stint B, `[gr:]` 29): our Greek file prints ἅφετον; the PG plate is too heavy to settle it; the `[gr:]` writes ἄφετον. Check at the PG plate before ship.
6. **The Gale/Mabillon banner line** above the PRAEFATIO (n635) is absent from the TEI and the Latin chunk; a proposal only (stint A §Plate against TEI). **Not touched** (open question).
7. **1193C / 1194C label collision with 9184** (the neighbour work shares n635's foot and the column labels). Still open from setup.
8. **`src/greek/maximus-confessor-ambigua/0006`, 1069A**: *μόνην* where the Latin and the sense want *μονήν*. A Maximus-file defect, not E6's; for that file's owner.
9. Smaller human calls the stints flagged and left standing: 1218A *ministrum* with no stop (C §A); 1222A *Quid enim … poterit.* with a full stop (C §A); 1217C *rationem faciens* → "making no account" (C §F); Floss's bracketed supplements translated in the English (C §D); 1201A *ligno, | vitae* pointing (A).

### 0.3 Harmonization, coordinator's rulings (applied 2026-12-08; every change logged)
- **Cap. II running head / lemma** = stint B's form everywhere (*ut non* stays on the verb: "so that we may not, exalted through dignity …, despise the Creator"). Replaced in the `## CHAPTER II` heads of **0001, 0002, 0006** (A's "What wisdom is this toward me … we are a part of God, and flowing from above … wrestling and battle … for always looking to him … the conjoined weakness will be", and C's "so that, not lifted up through dignity and contemplating heavenly things, we may despise the Creator": that variant had also lost the negation from the verb). 0003, 0004, 0005 already had B's form. The lemma is not a head in the body of any chunk (commentary phrases elsewhere left alone). 3 heads changed.
- ***notitia* = "notion"; *notio* = "conception".** Latin *notiones* (1207C, 0004; 1217D, 0008) → "conceptions" (2 changes). *notitia* stays "notion" (0001 1198A, 0002 ×2, 0004 1208C, 0008, 0009: 6, unchanged). Resolves stint B's flagged collision.
- ***dilectio* = "dilection"; *amor / amare* = "love".** The one *dilectio* in the work, Eph 4:16 *in aedificationem suimet in dilectione* (1212A, 0005), "in love" → "in dilection" (1 change; B had written "love" and flagged the collision with *amor*). First-use note, as the verifier forbids an extra `[nt:]` (marker parity): Latin *dilectio*, kept apart from *amor* "love" and *caritas* "charity". It stands here and in the GLOSSARY. (*dilectissimum*, *dilectata* are other words and unchanged.)
- ***conversatio* = "way of life" everywhere.** Stint C's 0008 *conversationis* (1217C) "deiform conversation of men who love God" → "deiform way of life of men" (1 change). 0000 and 0002 already read "way of life" (A). *conversio* is a different word, untouched.
- ***habitudo* = "relation" everywhere.** Stint A's 0000 *habitudinem* (1196D area, the preface) "singular habit" → "singular relation", with a new `[gr:]` (Migne's Greek τὴν ἕξιν, "the habit", glossed in the Maximus English's wording "habit"; 1 change plus 1 `[gr:]`). The six other *habitudo* sites (0003 ×1, 0008 ×4, plus C's 1218B `[gr:]` already in place) already read "relation". *habitus* stays "habit" (kept apart, E22).
- **Totals changed:** 3 Cap. II heads, 2 *notio*, 1 *dilectio*, 1 *conversatio*, 1 *habitudo* (+1 `[gr:]`). `[gr:]` now stands at 103 (A 33: 0000 5, 0001 17, 0002 11; B 34; C 36). Stint A's own count of 32 (0000 = 4) predates the new habitudo `[gr:]`.
- **Blind-read fixes (2026-12-08): see `translate/eriugena-versio-ambiguorum/BLIND-FIXES.md`** (R1 26 + R2 18 findings, each with decision and reason). Where a ruling there differs from a stint line below, BLIND-FIXES overrides. Cruces consequences:
  - **4 new `[gr:]`** (total now 107): 0001 1199A *ad illud habitum a virtute separari praesumens* — PG 91 1068C, ὡς τὴν πρὸς αὐτὸ σχέσιν τοῦ δι᾿ ἀρετῆς χωρισμοῦ προελόμενος, tests 1 and 2; 0001 1200B *generationem ab eo necessario dixerint* ("a generation from it") — 1072A, καὶ γένεσιν αὐτὸ ἀναγκαίως εἴποιεν ἂν ("call it a genesis"), test 1; 0007 Cap. IV head *quam omnino habet* — 1105C, Οὐ γὰρ ἔχει τι ὑψηλότερον ἢ ὅλως ἕξει ("or ever will have"), test 1; 0008 1217B *et ipsos laudent* (object: "and them too") — 1108C, καὶ αὐτοὺς ἀνυμνῆσαι ("they too may hymn"), test 1.
  - **Moved out of the 1197C `[gr:]` (E19 form):** the stint's comment "the zeal moves the readers to both" (i.e. Migne's Greek offers two aims, transposing the text or correcting the whole sense, where the Latin has *nos … erigimus*). It is commentary, not Greek or gloss.
  - **Considered, not fired:** 1195D salutation (*humilis monachus* added, ἐν Κυρίῳ χαίρειν absent) — an epistolary formula, no change of assertion.
  - **Floss n636 a** is now rendered "That is," (*Scil.* = *scilicet*), not "Evidently" (stint A §Floss line superseded).
  - **0003 1203D** direction corrected to "the one cause [to be] many causes … the many [to be] one", matching 1205B–C; the standing `[gr:]` gloss now agrees with the English.
  - **0006 1214D** sentence stamps corrected (s28/s29/s30/s31 now match the Latin); the `[gr:]` at s28 now stands before the question mark so the aligner sees the boundary. `align-sentences` still 26/27 sentence-level; the one paragraph-level fallback is 0001 ¶4 (z 3.18), not 0006.


---

## Stint A (chunks 0000–0002), verbatim


These are the stint's cruces, to be merged into `cruces.md`. Every column of this range was read at the archive plate (n635–n640, corners first). The reads are recorded in `data/briefs/9183-PLATE-READS-0000.json`. Floss's NOTAE are in `data/briefs/9183-PLATE-NOTES-0000.tsv`, and TEI divergences are in `data/briefs/9183-PENDING-TEI-PATCHES-0000.md`.

⚠ **No second PL witness was opened.** The Google copy `YkVOAAAAYAAJ` was refused by the session's permission classifier, and the stint did not work around it. Every letter- or point-level call below therefore rests on the archive copy, and is a candidate. The partial control was PG 91's Latin column, read at the local plates. It is a second printing (E26), but in the preface and the letter it was collated with Floss.

⚠ **The Greek inside each `[gr:]` is quoted from `src/greek/maximus-confessor-ambigua/0005–0007`, the Maximus run's own transcription of these PG 91 plates.** The stint did not re-read each quoted phrase at the PG plate. It read PG's *Variae lectiones* (from `translate/maximus-ambigua/notes/result-*.jsonl`, pdf pp. 585–593) for every site. Columns below are PG 91's **Greek** columns (PILOT ruling 12).

### Conventions followed

- Rulings E14–E28 are followed as adopted.
- The PILOT §1 English is the base.
- Address follows E28:
  - Charles is "You / Your" where PL capitalises (*Vobis*, *Vestrorum*, *Vestrae*) and "you / your" where it does not (*servulo vestro*, *injunxistis*).
  - John of Cyzicus is "you".
  - *arbitreris, probatissime* is "thou".
- *magister* is lower-case in the print at 1199C and 1203A ("the master"). It is capitalised only in Cap. VI, which is outside this range.
- *Deus verbum* (1198C) and *occultum verbum* are lower-case as printed: "God the word" and "the word". *Verbum perfectum* (1198C) and *Verbum … verbum* (1197A) are "the Word" where capitalised.

### `[gr:]` fired (32): each with its PG 91 Greek column

| chunk | PL col | Latin | PG 91 col | test |
|---|---|---|---|---|
| 0000 | 1196D | *dubiorum vobis* (after Floss e, E21) | 1064B (VL 61: ἡμῖν ed. Gal.) | Floss's Greek is ed. Gal.'s, not Migne's ὑμῖν |
| 0000 | 1197A | *hospitalitatem* | 1064B (VL 63: ed. Gal. also πτωχείας) | 1 |
| 0000 | 1197A | *in nullo temerarius aestimabor … faciens sermonem* | 1064C | 1 |
| 0000 | 1197C | *nos magis quam totum intellectum erigimus* | 1065A | 1 and 2 |
| 0001 | head | *ex sermone de hospitalitate* | 1065B | 1 |
| 0001 | 1198A | *ullo modo disceptandi relinqueretur* | 1065C | 2 ("would answer ὑπολειφθῇ": inference, labelled) |
| 0001 | 1198B | *applicans … per cognitionem similitudine* | 1068A | 1 |
| 0001 | 1198B | *eam … in caritatem, eum … in gaudium* | 1068A | 1 |
| 0001 | 1198D | *possibili … in divina summitate* (no verb; *transitoriam*) | 1068B | 2 |
| 0001 | 1199A | *dehonestans* | 1068C | 1 |
| 0001 | 1199A | *laborando pro virtute … servus esse passionum eligens* | 1068C | 1 (the Latin has him choose slavery *by* labouring for virtue) |
| 0001 | 1199B | *ut oportet* (ὡς ἔοικεν) | 1069A | 1 |
| 0001 | 1199C | *Deumque noscens praeparatam gratiam, ligare* | 1069A (Gale l, PG p. 589) | 2 |
| 0001 | 1199D | *novissimo nondum fortassis viso* | 1069B | 1 (*fortassis* answers τυχόν as the adverb) |
| 0001 | 1199D | *permanenti dato* (and *largito*, 1199C) | 1069C | 1 |
| 0001 | 1199D | *permotata*, after Floss b (E21) | 1069C (VL 73: περικινηθέντα ed. Gal.) | Floss's Greek is ed. Gal.'s |
| 0001 | 1199D | *in infinitum habitum … sustinebunt* | 1069C (VL 74: ἕξιν ed. Gal.) | 1 |
| 0001 | 1200A | *A nullo … corroborantur … corroboratum iri* | 1069C | 1 and 2 |
| 0001 | 1200B | *fixuram … habere poenitentes* | 1072A | 1 (repenting of fixity vs learning it anew) |
| 0001 | 1200B | *sibimet generationem astruere noverunt* | 1072A | 1 |
| 0001 | 1200B | *omnium pretiosior possessio* | 1072A | 1 (evil made the possession, not its begetter) |
| 0002 | 1200D | *non efficeretur jure plenum* | 1072C | 2 |
| 0002 | 1201A | *neque amatur ab alio* | 1072C | 1 (voice: loved vs yearns) |
| 0002 | 1201A | *sparsor … arbitratus est* | 1072C–D | 2 |
| 0002 | 1201C | (omission) after *impassibilitas* | 1073B (VL 83: "Verba ὡς—ἀπαθοῦς non transtulit Scotus") | E18 omission |
| 0002 | 1202B | *igne ferrum … liquefactum* | 1076A | 1 (melted vs made fiery) |
| 0002 | 1202B | *summa visionis … et auditus et intellectus* | 1076A | 1 (highest of vs beyond) |
| 0002 | 1202B | *hoc utique est* | 1076A | 1 (ἴσως hedge removed) |
| 0002 | 1202B–C | *utpote corruptionis potentia … qui per se potens est, adjuvante secundum nos* | 1076A–B | 2 |
| 0002 | 1202D | *operatorem Jesum* | 1076C | 1 (a different name: Migne's Greek has God) |
| 0002 | 1203B | *mansione et participatione* | 1077B | 1 (*mansione* answers μονῆς for μόνης) |
| 0002 | 1203C | *quod non sit dispertita unitas* | 1077B | 1 |

Per chunk: 0000 = 4, 0001 = 17, 0002 = 11.

#### Considered and not fired

- **Habitual or lexical equivalents (GLOSSARY §2 and the terms list below):**
  - *immutabilis* / *incommutabile* for ἀκίνητος;
  - *oblique* for ἑλικοειδῶς;
  - *eadem ratione* for τῷ καθ᾿ αὑτὸ λόγῳ (1200B);
  - *per generationem* for the genitive after ἐπι- (1200C);
  - *expecto* for διώκω, inside the Philippians quotation;
  - *gaudiis* for χάρισι (1198C);
  - *curae … magnitudinem non constituens* and *multiplici versu … honorificando* (1197B).
- **The plural *constituunt* (1198A, "they establish") against Migne's singular.** PILOT did not fire this, and the stint kept that.
- ***immoderatus* (1199A) and *non immensum* (1201C), both for ἄσχετος.** Our Maximus English says "without relation". But ἄσχετος also means "unrestrained", and his Latin renders that sense consistently. Test 1 is not met.

### Plate against TEI

- **1194C *archiepiscopo*.**
  - The plate reads *archiepiscopo* (n635); the TEI reads *archiepiscopi*.
  - PG 91 p. 585 also has *archiepiscopo*.
  - The English follows the plate (E11). A patch is filed as a candidate.
- **1196A, the last *καταφατ.κὴ*.**
  - The plate is worn, so the iota cannot be settled.
  - PG 91 p. 585 prints καταφατικὴ at all three places.
  - The English writes καταφατικὴ (E12/E26) with no marker. No patch, since there is no sound plate to patch toward.
  - Reopen this when the Google page is read.
- **1198B *eum vero*.**
  - The plate reads *eum* (n637); the TEI reads *cum*.
  - PG 91 p. 588 Latin also has *eum vero*. This was read at the PG plate, not taken from OCR as in the PILOT.
  - The English follows *eum*. A patch is filed.
- **1201A *Moyses quidem:*.**
  - The plate has a colon; the TEI has a full stop.
  - PG 91 p. 591 also has *quidem :*.
  - The English uses a colon. A patch is filed as a point-level candidate.
- **1201A *Ne gustet ex ligno,* | *vitae primum parentem describens*.**
  - In PL the italic ends after *ligno,*, with a comma. That leaves *vitae* with *parentem*, and as Latin it construes: "describing the first parent of life".
  - PG 91 p. 591 prints *Ne gustet ex ligno vitæ*, followed by a comma, and *primum parentem* after it. That gives *vitae* to *ligno*, as the Greek does (τοῦ ξύλου τῆς ζωῆς).
  - The English follows PL's pointing: "*Lest he taste of the tree,* describing the first parent of life". This is the editor's call (italics and pointing), so it is recorded, with no marker.
  - **For a human:** whether E26 should carry PG's pointing here. Our PL construes, so by E26 it does not.
- **1203A *solius Dei, utpote*.**
  - The archive plate shows *Dei.*; PG 91 p. 592 has *Dei,*.
  - Read as a worn comma. The English keeps the comma. No patch.
- **The Gale/Mabillon banner line: TEI PATCH PROPOSAL, not filed as a patch.**
  - n635, above the PRAEFATIO, the plate prints: *A Mabillonio acceptam edidit Thomas Gale in Appendice ad Joannis Scoti opus de divisione Naturae p. 1-45.*
  - Our TEI lacks it, and so does the Latin chunk 0000.
  - The English chunk does not carry it, because the English frontmatter and body follow the Latin chunk.
  - Proposal: insert it in the TEI as a `<p>` (or `<note type="source">`) before the `<pb n="1193C"/>` paragraph, and translate it on re-chunk: "Received from Mabillon, edited by Thomas Gale in the appendix to John Scotus's work *On the Division of Nature*, pp. 1–45."
  - This touches the 1193C/1194C label question that is still open from setup, so it is the coordinator's call.

### Floss's NOTAE: readings to flag

- **n636 c (1196D, keyed after *vestrum*).** The plate reads "Ex more Graecorum; pro *[n or v?]obis*.":
  - The first letter of the last word is worn on the archive copy and cannot be told as *n* or *v*. It is recorded as illegible, both in the TSV and in the English ("for *(n- or v-)obis*").
  - Gale's note at the same place (PG 91 p. 586 note d, anchored at *quis*) reads "Verte *vobis*". Sense also favours *vobis*: *vestrum* is a Greek-style genitive of comparison, standing for *vobis*, "than you".
  - **For a human, on the Google copy:** settle the letter, then update the TSV and the `[nt:]`.
  - The English body renders the Latin as Latin ("if any of you is at all superior"). Floss's note carries the point.
- **n636 a.** "Sc l Joannes": a sort has dropped after *Sc*. It is recorded as `Sc[i?]l` and rendered "Evidently".
- **n636 d.** "Cre o legerat": the *d* has dropped (spacing shows the gap). It is recorded as `Cre[d]o`, the only possible word; Gale's parallel (PG p. 586 e) has "Credo legerat ἀσέμνους".
- **n638 a.** Floss's conjectured Greek after *Legerat J. Scotus*:
  - The breathing and accent are worn on the 1-bit copy.
  - The word is controlled to Gale's ἕποντος (PG 91 p. 589 note m), per E21.
  - The plate's letters ε-π-ο-ν-τ-ο-ς agree.
- **n638 c.** *in s[uo] exemplari*: the letters after *s* are worn. Recorded as `s[uo]`.
- **n638 b.** *Forte legerat προκινηθέντα Omnino*: no point is printed after the Greek. Kept as printed.
- **n637 d is keyed in the CAPITULUM I head lemma at *pueris*.**
  - The lemma recurs in the body at 1198A, and again as *gravatus pueris, id est curis* at 1198D.
  - The TSV anchor includes `DE HOSPITALITATE. In hoc: *Parco ut cooperatori, …` so that it matches the head only.
  - ⚑ **Injector check:** the same head text also stands in the chunk's frontmatter `heads:` array. Confirm that `inject-plate-notes.mjs` searches the body only.
- **n640 c and d are stint B's.**
  - Their keys fall after 1203C, so they were observed but not placed.
  - Read at 0.5x: c "I. e. *coexistentem*."; d "In Graeco διανοούμενον, verte *pertransiens*." The Greek of d was not controlled.

### English-side notes

- **Markers inside the `##` heads (0001).** The CAPITULUM I head carries a `[gr:]` and Floss's `[nt:]` (n637 d), as in the PILOT. The verifier accepts them. The page builder must render a marker inside a head.
- **1198C *in matre* … *ex matre* … *matris*.** Rendered "mother" throughout, Latin as Latin (E14). The Greek is μήτρα, "womb", which Floss's note e gives.
- **1198B *sicut praeexultavit ex matre Joannes*: "as there leapt for joy beforehand from his mother John".** The PL anchor `[1198C]` falls between *matre* and *Joannes*, and the English keeps that order.
- **1200A *quomodo non ex natura aut proprie, quod est amabile, est*.** Rendered "how that which is lovable is not [so] by nature or properly". The Latin's *quomodo* answers ὡς, so the sentence reads as an assertion and not as a question, as the plate's pointing (a full stop) shows. No marker.
- **1201C *et pati, sed non esse, aut non fieri secundum essentiam non est delectabile*.** Rendered unrepaired. Floss's note d gives ἄποιον.
- **1202B *voluntarie accepturi subjectos esse*.** *accepturi* has no expressed noun. Rendered "[those] willingly about to accept that they are subjected", with one supplied word in brackets (E15).
- **Our Greek source, 1069A, reads τὴν ἐν αὐτῷ μόνην ἔχομεν καὶ ἵδρυσιν.** The Latin (*mansionemque … habebamus*) and the sense both want μονήν. This looks like a transcription slip in `src/greek/maximus-confessor-ambigua/0006` and was not quoted in any `[gr:]`. It is for the Maximus file's owner, not this stint.

### PILOT English changed (§1 S1–S3)

- **S1:** unchanged except that column anchors are placed and *archiepiscopo* stands as the plate reads.
- **S2:** unchanged.
- **S3a (1199D):**
  - The PILOT's "(not to say superfluous things: what sort of proof is there?)" is now "that I may not speak superfluous things, what sort of proof [is there],". The plate has commas, not parentheses or a colon (Pattern 8).
  - The PILOT's added "then" is dropped, because the Latin has none.
  - The clause now runs in the Latin order: "and [that], from settlement and abiding, namely in the last and abiding thing given, the rational beings, moved right out, received dispersion". This lets Floss's key b fall after *permotata*, as printed, and drops the PILOT's supplied "their".
- **S3b (1200C):**
  - Put back into the Latin order, with the Latin's commas in place of the PILOT's semicolons: "Now such motion they call a natural power, hastening to its own end, they who sacredly brought in for us the sacred knowledge of the divine mysteries, or a passion, …".
  - Floss's key c now falls after *introduxerunt*, as printed.
- **The PILOT's G-notes became `[gr:]` markers** in the E19 form, with glosses in our Maximus English's wording. Brackets inside those glosses became parentheses, because the verifier forbids nesting.

### Terms not in the GLOSSARY (chosen by the E22 test; Greek behind each)

| Latin | Greek | English here |
|---|---|---|
| habitudo (1195D) | ἕξις | habit (GLOSSARY has *habitudo* = relation for σχέσις; here the Greek is ἕξις) |
| excessus (1202A, 1202D) | ἔκστασις | ecstasy |
| excessus intellectualis (1202C) | ἐκχώρησις γνωμική | an intellectual withdrawal |
| corrationabiliter (1202A, 1203A) | ἀναλόγως | in proportion |
| conversatio (1196D, 1203A) | βίος, πολιτεία | way of life |
| bombus (1197B) | τομή (Floss b) | booming |
| immoderatus (1199A) | ἄσχετος | immoderate |
| immensum (1201C) | ἄσχετος | unmeasured |
| sparsor (1201A) | σκεδασμός | scatterer |
| dispertita (1203C) | (θρυλουμένην) | divided |
| fixura (1200A–B) | παγιότης, πῆξις | fixity |
| cognatus (1199B) | συμφυής | akin |
| deiferus (1197C, 1203C) | θεοφόρος | God-bearing |
| mater (1198C) | μήτρα | mother |
| magister, lower-case (1199C, 1203A) | διδάσκαλος | the master |

### Clean chunks

None of the three chunks is free of open items:

- **0000** carries two TEI candidates (*archiepiscopo*, *καταφατικὴ*), one illegible Floss letter, and the banner proposal.
- **0001** carries one TEI candidate (*eum*) and the head-anchor injector check.
- **0002** carries one point-level candidate (*quidem:*) and the *ligno, | vitae* pointing question.

Apart from those, the text is collated word for word on every leaf.


---

## Stint B (chunks 0003–0005), verbatim


Stint-scoped file; the coordinator merges it into `cruces.md`. Not on the page.
Greek columns are PG 91, with bands as `src/greek/maximus-confessor-ambigua/` marks them. Our Maximus
English for the same text: `src/english/maximus-confessor-ambigua/0007.md` (from ⟦s8⟧), `0008.md`,
`0009.md` (to ⟦s11⟧).

### A. Needs a human

1. **1204B *intelligibilis* (PL) / *inintelligibilis* (PG 91's Latin, p. 594).** Both PL copies (archive
   n640, Princeton PA1203) print *dum sit ineffabilis et intelligibilis*. PG 91's Latin plate prints
   *inintelligibilis*. Migne's Greek has ἀκατανόητον, "incomprehensible". PL construes as it stands, so
   E26 (which repairs a PL form that fails to construe) does not apply, and Pattern 7 forbids supplying a
   negation. English: "ineffable and intelligible", with a polarity `[gr:]`. **Question:** is PL's
   *intelligibilis* Floss's (or the printer's) loss of *in-*, which Gale's print kept? If Wilson rules it
   a PL printing fault, the English becomes "unintelligible" and the `[gr:]` falls away.
2. **1208D *sistis motu* (PL) → *sistit* (PG 91's Latin, p. 599). E26 applied.** Both PL copies print
   *sistis*, which does not construe (second person in a third-person clause). PG 91's Latin plate prints
   *sistit motu*, which construes and answers ἔστη. English follows *sistit* ("ever stands still in
   motion"). No marker. Logged because it is a one-letter call made on PG's plate.

### B. Standing decisions in this range

3. **causa = λόγος, 1203C–1205C.** Through this passage his Latin has *causa* where Migne's Greek has
   λόγος (*non multas cognosceret causas unam causam* = πολλοὺς … λόγους τὸν ἕνα λόγον; *Causam …
   Angelorum* = Λόγον … ἀγγέλων; *multae causae una causa* = πολλοὶ λόγοι ὁ εἷς λόγος; also 1206B *in Deo
   antecedentes causas*, *causae bonorum*). Elsewhere in the same paragraphs he writes *ratio* for λόγος
   (*rationem hominum*, *essentiae nostrae rationes*). Rendered "cause" / "reason" as he chose (E23); one
   `[gr:]` at the first occurrence (1203C–D) says so for the stretch. Not in the GLOSSARY: report.
4. **pars / portio.** *pars Dei* (lemma and throughout) = "a part of God"; *Dei portionem* (1211C) =
   "a portion of God". Both answer μοῖρα. Two Latin words kept as two English words. The chunk head is the
   lemma: stint A's heads (0000–0002) should be harmonised with "a part of God" if they chose otherwise.
5. **Lemma negation.** *ut non per dignitatem exaltati … despiciamus Creatorem* = "so that we may not,
   exalted through dignity …, despise the Creator": the *non* attaches to the verb (ἵνα μὴ … καταφρονῶμεν
   chooses, E16). Same wording in all three heads and at 1209C (where PL prints a semicolon after
   *contemplantes*, kept).
6. **1206B *theosin* → *theosis* (E24).** Declined in Latin letters, unglossed: carried as *theosis*,
   italic, nominative. Its first-use note lives here (an extra `[nt:]` would break marker parity): *theosis*
   is the Greek θέωσις, "deification", which he elsewhere writes in Greek letters (1208B θεώσεως, kept in
   Greek script, E3) or renders *deificatio*.
7. **1207A Pantaenus / φίλον.** *magni Clementis amicum* answers φίλον, which in Migne's Greek belongs to
   the next clause (θεῖα θελήματα τῇ Γραφῇ φίλον καλεῖσθαι, "Scripture is fond of calling"; PG 91, 1085A).
   Floss's note a on n642 corrects the sentence, so no `[gr:]` fires here (E19: not where a Floss note
   covers the word); the note is translated whole.
8. **Floss's brackets.** 1208C *capitulum [hoc est consummationem]* and 1208D *per [scripturam] Patres*
   carried as printed: "the head [that is, consummation]", "through [scripture] the Fathers". Both are
   Floss's, not ours. At 1208D PG 91 records for ed. Gal. that τε καὶ Γραφικῶς is absent (VL 17, p. 599),
   which agrees with a Latin lacking the word; Gale's own Latin note h (p. 599) says *et* is missing in his
   edition. Within n643 a, Floss's *[unitatem]* is written *(unitatem)* in the TSV and the `[nt:]`
   (a marker may not nest brackets).
9. **1211C *animam*.** The archive copy (n644) looks like *animum*; Princeton PA1211 and our twin read
   *animam*. Nothing filed; English "soul".
10. **1203D *ad eum*.** The plate prints *eum* (PG 91's Latin prints *eam*; Gale's note: *lege eum*).
    English "to him".
11. **1211B *artifex verbum*, 1211C *novit verbum*.** Lower-case *verbum* as printed: "the artificer word",
    "the word knows" (E23; Gregory's τεχνίτης λόγος). *creatoris Verbi* (1211B) has the capital: "the
    creator Word".
12. **E1 / E3.** *id est nativitates* (1211B), *hoc est baptismata* (1211C) = "that is, nativities",
    "that is, baptisms"; γενέθλια, φῶτα, θεώσεως kept in Greek script as printed.
13. **No `[var:]`.** The Scripture in this range (Col 1:16, Ps 30:3, 1 Cor 1:30, Acts 17:28, Ex 33:17,
    2 Tim 2:19, Matt 7:23, Eph 1:17–23, Eph 4:11–16) is his Latin of Maximus's Greek, not the Vulgate;
    its departures from the Clementine (*omnia ex ipso*, *ut sciatis vos*, *ad cognitionem Sanctorum*,
    *ad artem erroris*, *unuscujusque*, *suimet in dilectione* …) are his text (E18). Plate read at each:
    as our twin.

### C. Every `[gr:]` (34), with PG 91 Greek column

#### 0003 (16)
1. 1203D *causas … causam* — Greek 1077B–C, οὐχὶ πολλοὺς εἴσεται λόγους τὸν ἕνα λόγον (see 3).
2. 1204B *intelligibilis* — 1080A, ἄφραστον ὄντα καὶ ἀκατανόητον (polarity; see 1).
3. 1204B *omnis summa creaturae* — 1080A, πάσης ἐπέκεινα κτίσεως ("summit" for "beyond").
4. 1204B *ostendens* — 1080B, δεικνύμενόν; follows Floss's n640 d (his Greek διϊκνούμενον is Gale's
   proposal, PG 91 Latin note c, p. 594; no VL at the word). The diaeresis in Floss's διϊκνούμενον cannot be
   seen on the 1-bit archive copy: taken from Gale's note.
5. 1204B *sive essentialem, et habitum opportunitatem* — 1080B, ἢ οὐσιώδη καὶ ἑκτικὴν ἐπιτηδειότητα
   (does not construe; *habitum* answers ἑκτικήν).
6. 1204D *in divino … desiderio … divinam visionem* — 1080C, τῆς ἐπὶ τῷ θείῳ δηλονότι σκοπῷ κινήσεως
   αὐτοῦ αὐτὸν πέρας λαβούσης τὸν θεῖον σκοπόν (σκοπός as "longing" and "vision").
7. 1204D Basil, *manifestat summa Sabbatha* — 1080D, καὶ φθάνει γε ἐπ᾿ ἐκεῖνα τὰ Σάββατα τῆς ἀναπαύσεως.
8. 1205C *pie amare eorum, quae sunt, causam* — 1081C, τῷ εὐσεβῶς ἐπιβάλλειν τοῖς τῶν ὄντων λόγοις
   δεδιδαγμένῳ.
9. 1206A *quasi securus Deum constituens concionator* — 1084A, ὡς ἀνόθευτος Θεοῦ τυγχάνων συνήγορος (does
   not construe).
10. 1206A *qui in seipso videt* — 1084A, εἴπερ παντὸς πράγματος ἀρχὴ καὶ τέλος ὁ ἐπ᾿ αὐτῷ σκοπὸς ὑπάρχειν
    πεπίστευται.
11. 1206A *per excellentiam* — 1084B, διὰ προσοχῆς (*excellentia* would answer ὑπεροχῆς; no VL).
12. 1206C *vocetur per se homo* — 1084C, καλεῖσθαι δι᾿ αὐτὸν ἄνθρωπον (the note says *per se* would answer
    δι᾿ ἑαυτόν; no VL at the line on p. 596).
13. 1206D *expulsionem suam peragens* — 1084D–1085A, τῇ πρὸς τὸ χεῖρον | ἑκουσίῳ ῥοπῇ τὴν ἀποτυχίαν
    ἑαυτοῦ καταπραξάμενος (split across our Greek files 0007/0008).
14. 1206D *valido potentiae* — 1085A, ἐπ᾿ αὐτῷ κειμένης … ἐξουσίας (does not construe; Floss's n641 a gives
    only ἀδηρίτως, so the `[gr:]` covers the construction, not that word).
15. 1207A *Respondemus* — 1085B, ἀπεκρίναντο.
16. 1207A *ut ostendit ratio* — 1085B, added clause; Migne's Greek has none (Οὐ γὰρ εἶναι δυνατὸν …).

#### 0004 (13)
17. 1207C *Oportebat enim* — 1085D, ᾜδει γὰρ; the note adds that *ingredi* answers εὐθυπορῆσαι μὲν, the
    reading PG 91 records for ed. Gal. (VL 12, p. 598; the same VL says ed. Gal. lacks κατὰ φύσιν, which his
    *per rationem et naturam* has).
18. 1207D *Et nos quidem* — 1088A, Καὶ τοὺς μὲν.
19. 1208A *universa liberam cognitione* — 1088B, παντὸς ἐλευθέραν γνωρίσματος.
20. 1208B *bene nominaverim* — 1088D, καλῶς ὠνόμασαν.
21. 1208D *reprehendi firmitatem* — 1089A, ὡς ἀμήχανον τῆς ἐν τῷ Θεῷ μονιμότητος τῶν ἀξιουμένων
    παρεγκλιθῆναι τὸ βάσιμον (does not construe: *per mansionis*).
22. 1209B *quorum desiderium id, quod incommutabile est, tenere non potuit* — 1089C, ὧν τὴν ἔφεσιν
    ἀκίνητον κρατεῖν οὐ δεδύνηται (subject and object reversed). VL 22 (οὐδὲ δύνηται ed. Gal.) does not
    bear on it.
23. 1209B *in quo non solum se … dicentes consequenter possunt* — 1089C, ἐφ᾿ ᾧ μὴ μόνον αὐτοὺς …
    φρονεῖν ἐπ᾿ ἀδείας δύνασθαι (does not construe); *dicentes* answers φωνεῖν ed. Gal. (VL 23, p. 599).
24. 1209C *ingenitae ei miseriae* — 1092A, τῆς ἐπιγενομένης αὐτῇ ταλαιπωρίας.
25. 1209C *et quod amo dedi* — 1092A, καὶ ὃ στέργω, δέδοικα (*dedi* would answer δέδωκα; no VL).
26. 1209C *quibus dehonestamur … contra eam … disputans* — 1092A, περὶ τῆς αἰτίας τῶν οἷς ἐνεσχήμεθα κακῶν
    καὶ τῆς κατ᾿ αὐτὴν σοφωτάτης προνοίας.
27. 1209D *in hoc meditabitur* — 1092B, ἐφ᾿ ᾧ τὴν δοθεῖσαν αὐτῷ λογικήν τε καὶ νοερὰν ψυχὴν … θεωθῆναι.
    The unnumbered VL on p. 600 (παρὰ τοῦ Θεοῦ ὁ ἄνθρωπος γέγονεν ed. Gal.) is word order only.
28. 1210A *factorem faciet possessurum … conjuncturum* — 1092B–C, δι᾿ ἑαυτῆς μεσιτευούσης τὸν ποιητὴν
    ἔνοικον, καὶ τῆς δοθείσης ἀθανασίας ἄλυτον δεσμὸν αὐτὸν ποιησομένην αὐτῷ τὸν συνδήσαντα.
29. 1210A *nullum … sinitur possidere motum* — 1092C, διὰ τοῦ μηδὲν ἔτι τῶν ὄντων ἄφετον κεκτῆσθαι τὴν
    κίνησιν ("is allowed" for "unbridled": the Latin denies all motion). ⚑ Our Greek file prints
    **ἅφετον** (rough breathing); the PG plate p. 600 is too heavy at that letter to settle the breathing.
    The `[gr:]` writes ἄφετον (the lexical form). Check at the plate before ship. VL 27 (ἔτι lacking in
    ed. Gal.): his *amplius* has it.

#### 0005 (5)
30. 1210B *dum esset Deus gratia, terra fieri … praehonorans* — 1092D, τοῦ Θεὸς εἶναι χάριτι τὸ χοῦς
    γενέσθαι καθ᾿ αἵρεσιν προτιμήσας (the Latin says Adam *was* God by grace).
31. 1210C *per passionem quandoque poenitentiam agentes* — 1093A, διὰ τοῦ πάσχειν ποτὲ μαθόντες.
32. 1210D *Quid enim faceremus in praesenti, dum … non permaneat, tantum ei attribuimus* — 1093B, Τί γὰρ ἂν
    ἐποιήσαμεν ἑστῶτος τοῦ εὖ πράττειν ἡμῖν, ὁπότε οὐ μένοντος τοσοῦτον αὐτῷ προσδεδέμεθα (the
    counterfactual is gone; *in praesenti* answers ἑστῶτος read as "present").
33. 1211A *sed ipse usque post generationem nostram aggravat vitam infelicitatis* — 1093C, ἀλλὰ τῆς κατὰ τὴν
    γένεσιν ἐπεισαχθείσης τῇ ἡμετέρᾳ ζωῇ διὰ τὴν παράβασιν ταλαιπωρίας (does not construe as a
    continuation of *causae … declarationem*).
34. 1211D *laudans* — 1096B, κομισάμενος.

Not fired (habitual or too slight; listed so the coordinator can see the line drawn):
*speculatio* for σκοπός (1208D, 1210B); *voluntas* for σκοπός (1211B); *merito* for ὡς (1203D, 1205B,
1206A–B); *incommutabilis* for ἀκίνητος (1206B); *notiones* for ἐμφάσεις (1207C); *per formas*
(1205B); *in habitu* for ἐν σχέσει (1205B); *divinum / humanum amorem* for φιλόθεον / φιλάνθρωπον
(1206C); *incorporatione operari mysterium* (1206C); *meatu … fluxili* for περιφορᾷ … δεινῇ (1206D);
*addentes ex causa ratiocinationem* (1207A); *in spiritum / in corpus* without ἓν (1210B);
*silentes laudabant … magnivoci praedicatores* (1211B); *non … judicanti* (1211C; Migne's μὴ can govern
both participles).

### D. Terms chosen that are not in the GLOSSARY (with the Greek behind them)

| Latin | Greek | English here |
|---|---|---|
| causa (for λόγος, 1203C–1206B) | λόγος | cause (see 3) |
| pars · portio | μοῖρα | part · portion |
| merito | ὡς | rightly |
| abdicativa (theologia) | ἀποφατική | abdicative |
| concionator | συνήγορος | preacher |
| speculatio | σκοπός | speculation |
| notio (*notiones*, 1207C) | ἔμφασις | notion (kept apart from *notitia*, also "notion" by GLOSSARY: ⚑ collision, coordinator to rule) |
| notitia (1208B) | κατανόησις | notion (GLOSSARY §1 reports each non-ἔννοια use) |
| principale exemplar / exemplum | ἀρχέτυπον | principal exemplar / principal example |
| inconversibiliter, inconversibilitas | ἀπαρατρέπτους; ἀτρεψία | unconvertibly, unconvertibility |
| circumspirans | περιφύς | breathing around |
| impassibilis (*impassibilem valde habitum*) | ἀπαθεστάτην | very impassible |
| unitas (rationabilium) | ἑνάς | unity |
| discissio | σκεδασμός | cleaving (GLOSSARY has *dispersio* "dispersion" for σκεδασμός; *discissio* is another Latin word) |
| perseverantia | μονιμότης | perseverance |
| nutritura (lemma) | παιδαγωγία | nurture |
| dilectio (Eph 4:16) | ἀγάπη | love (⚑ shares "love" with *amor*; Douay "charity" would collide with *caritas*) |
| potestas (Eph 1:21) | ἐξουσία | authority (beside *virtus* = δύναμις "power"); Col 1:16 *Potestates* = "Powers" as an angelic order |
| magistri (Eph 4:11) | διδάσκαλοι | masters (lower case; *Magister* of Gregory = "the Master") |
| collocatum (Eph 4:16) | συμβιβαζόμενον | settled (GLOSSARY *collocatio* "settlement") |
| aggravare | (no word; see C 33) | aggravate |


---

## Stint C (chunks 0006–0009), verbatim


Stint C, E6, 2026-12-08. Governed by `translation-style.md` E1–E28 and Patterns 7, 8, 17; `CARD.md`,
`GLOSSARY.md`, `PILOT.md` §1 (S4 adopted for 0008). **Every column of this range was read at the
plate**: archive `patrologiaecurs113unkngoog`, leaves n644–n649, corners read first on each
(n644 = 1211/1212, n645 = 1213/1214, n646 = 1215/1216, n647 = 1217/1218, n648 = 1219/1220,
n649 = 1221\*/1222; map `leaf = (odd col + 77)/2` held on all six). Second witness Google Princeton
`YkVOAAAAYAAJ` PA1213 and PA1215 for the two letter-level calls. PG 91's Latin (second printing,
E26) read at the plate on pdf p. 610 for *ipse*/*ipsi*; PG 91's Greek checked at the plate on
pp. 605, 608, 610, 611 for the Greek of the polarity notes. Reads:
`data/briefs/9183-PLATE-READS-0006.json`. Floss rows: `data/briefs/9183-PLATE-NOTES-0006.tsv`.
TEI divergences: `data/briefs/9183-PENDING-TEI-PATCHES-0006.md`.

Markers fired: **36 `[gr:]`** (0006: 13, 0007: 9, 0008: 8, 0009: 6), **1 `[var:]`** (1215B),
**14 `[nt:]`** twins of Floss's NOTAE (0007: 2, 0008: 8, 0009: 4). No `[sic:]`, `[cj:]`, `[d:]`,
`[ed:]`.

---

### A. Plate and TEI

#### 1213C (0006) — plate `relinquens`, TEI `reliquens`: PATCH FILED, English follows the plate
`irrationabilem opinionem relinquens`. Archive n645 left col. and Princeton PA1213 both print
*relinquens*; the TEI's *reliquens* is a non-word. English: "leaving". One letter, both witnesses.

#### 1216C (0007/0008 head) — plate `sincere`, TEI `syncere` (Cap. V lemma): PATCH FILED
`de qua sincere philosophari donatur`. Archive n646 right col. (italic, no descender on the second
letter) and Princeton PA1215 both print *sincere*. Orthographic only; the English ("sincerely")
is the same either way. The string also stands in 0008's frontmatter `heads`, which is copied
verbatim from the Latin and so still reads *syncere* until the patch lands and the work is
re-chunked.

#### 1218A (0008) — *ministrum* with no stop: Migne's, carried
The paragraph ends `… et solummodo divinarum intelligentiarum et disputationum ministrum` with no
full stop on the plate (n647 right col., line 5) and none in the TEI. **Carried without a stop**
(Pattern 8: punctuation follows the plate). ⚑ Human: whether the English may close the paragraph
with a full stop. *ministrum* (Gale in PG 91, note u: *Lege ministram*) construes as a noun in
apposition, "the minister", so no E26 question arises.

#### 1222A (0009) — *Quid enim … poterit.* printed with a full stop
The direct question ends with a full stop on the plate (n649 right col.) and in the TEI; Migne's
Greek ends it with `;`. Carried as a sentence ending in a full stop, no question mark (CARD: no
question mark the plate does not print). ⚑ Human, if the English should read as a question.

#### 1214A, 1214D (0006) — question marks present on the plate
*Nonne igitur possibile, … speciem?* (n645 right col.) and *quomodo ut alicujus auscultandum?*
(n645) are on the plate; carried.

#### Collated clean against the TEI
Apart from the two patches above, the running text of every column 1212B–1222B matched the TEI
word for word at the plate, including the heads of Caps. III–VIII, the italic runs (1213A
*primum testamentum … locus.*, 1213C *Omnis, qui vivit … aeternum.*, 1215B *et ipsa creatura … in
spe;*, 1216A *dum a seipsa materies fert inordinatum,*, 1218C *Cui igitur … cum Deo fieri*), and
Floss's bracketed supplements at 1215A and 1215B (spaces inside the brackets in the TEI are not on
the plate; not a word difference, no patch).

---

### B. Two printings (E26) and PL/PG differences

#### 1219B (0008) — PL *ipse*, PG 91 Latin *ipsi*: English "themselves"
PL plate n648 left col.: *ipse magis per mediam animam*. PG 91 pdf p. 610 (Latin col. 1111),
read at the plate: *ipsi magis per mediam animam*. *ipse* does not agree with *sancti …
intellexerunt*; English follows the construing form, "themselves" (E26). No marker.

#### Other PL/PG Latin differences noted (from PG 91's printed notes; not read at those PG plates)
- 1215D *copula* (PL plate n646) — PG 91's Latin prints *copia* with Gale's note m *Lege copula*.
  English follows PL: "bond".
- 1215A Floss's bracket *[omne quod fecit]* — Gale's note k in PG 91: *Omne quod fecerat (sic
  Gale in adnot., non fecit).* PL prints *fecit*; English "[ *all that he made* ]".
- 1219B PL *caritate*, PG 91 *charitate* (spelling).
- 1218D PL *Cur autem … dicit Magister,* (no `?`); PG 91 prints `?` after *magister* (PILOT S4).

---

### C. Scripture

- **1215B Rom 8:20 — `[var:]` FIRED.** *et ipsa creatura subjecta est corruptioni nolens, sed
  propter subjicientem in spe*; Clementine *Vanitati enim creatura subjecta est non volens, sed
  propter eum, qui subjecit eam in spe*. *corruptioni* for *vanitati* changes the sense (it is
  Maximus's τῇ φθορᾷ). Column read (n646). `[var: Vulg. *vanitati*, "to vanity"]`. *nolens* / *non
  volens* and *propter subjicientem* / *propter eum, qui subjecit eam*: no sense change, not marked.
- 1213A Heb 8:7 (*si … primum testamentum maneret incontaminatum, non quaereretur secundi locus*)
  against Clementine *si illud prius culpa vacasset, non utique secundi locus inquireretur*: wording
  differs, sense does not. Not marked.
- 1213C Jn 11:26 *Omnis, qui vivit et credit in me, non morietur in aeternum*: identical to the
  Clementine. Not marked.
- 1212B *Quia et membra et corpus et plenitudo sumus …* is Maximus's paraphrase of Eph 1, not a
  quotation. Not marked.

---

### D. Floss's NOTAE (14 in this range, all keys read at the plate)

| leaf | key | col | at | chunk |
|---|---|---|---|---|
| n646 | a | 1215D | *distributam* | 0007 |
| n646 | b | 1216A | *exaltentur* | 0007 |
| n646 | c | 1216D | *eam* | 0008 |
| n646 | d | 1216D | *manifestans* | 0008 |
| n647 | a | 1217A | *inconsequentiam* | 0008 |
| n647 | b | 1217A | *ostendens* | 0008 |
| n647 | c | 1218D | *principali* | 0008 |
| n648 | a | 1219A | *muniens* | 0008 |
| n648 | b | 1219A | *modus* | 0008 |
| n648 | c | 1219B | *intellexerunt* | 0008 |
| n648 | d | 1219B | *docuerunt* | 0009 |
| n648 | e | 1220B | *inditi* | 0009 |
| n648 | f | 1220D | *habitos* | 0009 |
| n649 | a | 1222A | *docentes* | 0009 |

n644 and n645: **checked zero**, no NOTAE and no VARIAE LECTIONES rule (foot read full width).
No page in the range prints VARIAE LECTIONES (E9).

His Greek, controlled against PG 91's Greek column: νεμομένην, αὐτὸν, ἀποφηνάμενον, ἀτοπίαν,
δεικνυούσης, θεωρίας, ἀποτειχίζουσα, τρόπος, φωτισθέντες, καὶ σαρκὸς ἀνθολκαῖς, ἐχομένους,
διδάξαντες all agree with Migne's Greek; no `[gr:]` follows any `[nt:]`.
- n647 b: the ρ of θεωρίας is broken on the archive copy; the word is certain from PG 91 col. 1108.
- n648 f: Floss sets θεοῦ in lower case; the accent of μονου cannot be settled on the 1-bit copy
  and is taken from PG 91 (μόνου). Not a difference from Migne's Greek in any letter.
- n646 b: *cursum in offensum* is spaced so on the archive copy; Gale (PG 91 note n) prints
  *inoffensum*. Translated in the sense of *inoffensum*, "unhindered". ⚑ Human, low stakes.
- n648 d: Floss writes *ascenderunt*; the text has *transcenderunt* (Gale's note a in PG 91 says
  *transcenderunt*). Carried as printed.
- Floss's corrections never enter the English text: *ostendens* stays "showing", *intellexerunt*
  stays "understood", *docentes* stays "teaching", *eam* stays "it".

#### Floss's bracketed supplements (1215A, 1215B)
`[ *omne quod fecit* ]` and `[ *videlicet animam* ]` are his apparatus in the running text. Carried
in brackets and italic, **translated** ("[ *all that he made* ]", "[ *namely, the soul* ]"),
following the 9176 English's practice with Floss's brackets (`[me]`, `[for]`). ⚑ Human: CARD says
"carry them as printed"; if that means the Latin words, two strings change. Floss's *animam* is
his gloss: Migne's Greek αὐτὴν there is the material essence. That is Floss, not Eriugena; no
`[gr:]`.

---

### E. `[gr:]` lines (E19): PG Greek column, and why each fired

Greek verbatim from `src/greek/maximus-confessor-ambigua/`; glosses in the wording of
`src/english/maximus-confessor-ambigua/`. PG 91 *Variae lectiones* read for every line (pp. 603–612).

**0006 (Amb 7, end)**
1. 1212C *secundum substantiam* — καθ᾿ ὑπόστασιν, col. 1097B. Doctrine: substance for hypostasis.
2. 1212D *non accipiendam … mirabiliorem modum* — col. 1097C. The Latin makes *secundum propriam
   rationem* positive ("but according to its own reason came") and has "more wonderful" for
   "newer". VL 36 (πανάγαθον ed. Gal.) does not touch it.
3. 1213A *praevaricationis … approbatio et consummatio* — παρεθέντος ἀπόδειξις, col. 1097D. The
   Latin makes the mystery the consummation *of the transgression*. (Our Greek file prints
   ἁποπλήρωσίς with a rough breathing; the note quotes around it.)
4. 1213A *et animam et membrorum modum acceperit sic dictam vocem* — col. 1100A. Does not
   construe (two objects for one verb). VL 37 (ἄρα οὖν ed. Gal.) does not touch it.
5. 1213C *qui quietam et bene facilem … intelligentiam creavit* — col. 1100B. Polarity: an
   unsteady understanding becomes a quiet one, and "let him be guided" becomes "it has been
   introduced".
6. 1213C *jure novissimi dati* — ἐσχάτου ὀρεκτοῦ, col. 1100B. *dati* for ὀρεκτοῦ (cf. PILOT S3
   n. 13); **ed. Gal. ὡς ἐσχάτου** (PG 91 VL, p. 604) is said in the note.
7. 1213D *divinitus admirans* — θεσπίζων, col. 1100C.
8. 1214A *coincorporari … coinanimari* — μετενσωματοῦσθαι / μετεμψυχοῦσθαι, col. 1100D.
   Transmigration becomes co-embodiment.
9. 1214A *Nonne igitur possibile …?* — Οὐκ ἔστιν οὖν δυνατὸν, col. 1101A (read at the PG plate,
   p. 605). Polarity: the denial becomes a question expecting "yes".
10. 1214B first *habitum* — κατὰ τὴν σχέσιν, col. 1101B. Fired once; *habitus* = σχέσις
    throughout the rest of the argument (1214C, 1214D, 1216B, 1218B) is then his habit, not marked.
11. 1214C *mortuum* — θνητὸν, col. 1101B (read at the plate, p. 605). "Dead" for "mortal".
12. 1214D *quomodo ut alicujus auscultandum?* — ὡς τινὸς προσυπακουστέον, col. 1101C. Statement
    becomes question; does not construe.
13. 1214D *vos reformate rationis diligentiam* — ὑμεῖς ἂν εἰδείητε τοῦ λόγου τὸ ἀκριβὲς, col.
    1101C. "Reform the diligence" for "know the exactness".

**0007 (Amb 8, Amb 9)**
14. 1214D *praetermisit* — Διεξελθὼν, col. 1101D. Polarity: "passed over" for "gone through".
15. 1215A *sententia dignum … administrat … colligitque fructum* — col. 1104A. Does not construe
    (Floss's bracket is an attempt at it; Gale's note k reads *omne quod fecerat … oblitus
    fuerat*); the reaping subject changes.
16. 1215B *mortalium in paradiso pellium … amictus* — νεκρῶν σωμάτων περιβολὴ, col. 1104B. Adds
    *in paradiso*; **cod. Gud. δερμάτων** (VL 45, p. 606: corrected by the same hand to σωμάτων) is
    said in the note, since *pellium* answers it.
17. 1215B *in consensum … inseparate … affectum* — συναίσθησιν … ἀσπασίως … ἀποδιάθεσιν, col.
    1104B. Polarity: detachment becomes affection.
18. 1215C *medicamentum ponitur* — col. 1104C. A remedy is applied *to* the disorder, where
    Migne's Greek makes the disorder the remedy.
19. 1215D *ad habitum futurae vitae* — πρὸς ἀναστολὴν τῆς μελλούσης, col. 1104D. Not covered by
    Floss's note a (which is on *distributam*).
20. 1216A *ne ab invicem separemur* — μὴ κατ᾿ ἀλλήλων ἐπαιρώμεθα, col. 1105B. Floss's note b
    covers *exaltentur* (1216A, earlier sentence), not this.
21. 1216A *inaequalitatem plane faciamus* — ἐξομαλίσωμεν, col. 1105B. Does not construe.
22. 1216C *immensam* — Ἄσχετον, col. 1105C. "Immeasurable" for "without relation".

**0008 (Amb 10, opening; sub-heads 1–2)**
23. 1216C *non possum deficiens habere* — οὐκ οἶμαι ἐλλιπῶς ἔχειν, col. 1105D. "Cannot" for "do
    not think"; Gale's note p (*Verte imperfectam existimare*) is a Latin *verte*, not the Greek,
    so E19 does not bar it. VL 48 (ἐλλειπῶς ed. Gal.) is spelling.
24. 1216D *compactam actioni* — διηρμένην τῇ πράξει, col. 1108A (read at the PG plate, p. 608).
    **ed. Gal. διῃρημένην** (VL 50) said in the note.
25. 1217B *qui bene agere deprecaretur* — ὁ εὖ παθεῖν δεόμενος, col. 1108C. Passive need becomes
    active asking.
26. 1217C *non vituperantur* — οὐκ ἀναινομένους, col. 1109A.
27. 1217D *comparationes* — συγκαταθέσεις, col. 1109A.
28. 1218A *quippe habet ea quae sunt* — ὡς ἔχει τὰ ὄντα, col. 1109B. "For it has" for "how beings
    are".
29. 1218B *habitudinem* — ἕξιν, col. 1109C. Here *habitudo* answers ἕξις; at 1218C it answers
    σχέσις. English keeps one word for one Latin word, "relation" (GLOSSARY), so the note fires.
30. 1219A *vincens* — ἐπερείδουσα, col. 1112B (PILOT S4 n. 17; *vinciens* is one letter away,
    both printings read *vincens*).

**0009 (Amb 10, sub-head 3)**
31. 1219B *a caritate* — ὑπὸ τῆς χάριτος, col. 1112D. Charity for grace. Floss's note d gives the
    Greek of *docuerunt* only.
32. 1219B *secundum animam* — τὴν κατὰ νοῦν, col. 1112D. Fired once; *ad animam referentes*
    (1219C, πρὸς τὸν νοῦν) is the same equivalence and not marked; from *animo adunantes* on he
    writes *animus*.
33. 1220A *consecravit* — ἀπεθέωσε, col. 1113B (read at the PG plate, p. 611).
34. 1220A *ad incognitum* — πρὸς τὸ γνωστὸν, col. 1113C (read at the plate, p. 611). Polarity; no
    VL on the line.
35. 1221A *ipsa non utente ratione* — αὐτοῦ βοῶντος τοῦ λόγου, col. 1116C. An added negation;
    carried (7a).
36. 1222A *animum … intelligi* — διανοεῖσθαι, col. 1116D. Passive "be understood" for active
    "think".

**Considered and not fired** (habitual or no change of assertion): 1212D *acuta insignia*
(ἀκριβῆ), *videntem* (σκοπήσαντος); 1213A *portio … pars* (he keeps *pars* = μοῖρα and *portio* =
μέρος consistently, and his conclusion agrees with Migne's); 1213D *coitu* (συνόδῳ); 1215C
*erudite* (παιδευτικῶς); 1215C, 1216A, 1222A *aeque* for ἴσως (three times: a habit); 1216B
*deifer* (θεόφρων); 1216D *post Deum* (κατὰ Θεὸν); 1218C *concretus* (κεκρατημένος); 1219D
*contineri* (ἐγκραθῆναι); 1222A *addici* without ἀγνώστως. Not fired where Floss's note already
gives the Greek: *distributam*, *exaltentur*, *eam*, *manifestans*, *inconsequentiam*,
*ostendens*, *muniens*, *modus*, *docuerunt*, *inditi*, *habitos*, *docentes*.

---

### F. Renderings against instinct, and vocabulary

- **1217C *nullius … rationem faciens*** → "making no account". E23 allows "account" only in
  *rationem reddere*; *rationem facere* is the same idiom and "making no reason" is not English.
  ⚑ Human: confirm the extension.
- *potentia* → "potency" throughout (GLOSSARY ⬜ proposal), including *naturalibus potentiis*
  (δυνάμεων); *virtus* where Migne's Greek has δύναμις → "power" (1216C, 1220C, 1222A; E16).
- *habitus* → "habit", *habitudo* → "relation", kept apart (E22) though both answer σχέσις.
- *deifer* → "God-bearing" (not in the GLOSSARY).
- *copula* → "bond"; *conversatio* → "conversation"; *peregrinatio* / *peregrinans* → "sojourn" /
  "sojourner"; *aeque* → "equally".
- 1216A Floss's note b is on *exaltentur*; the English keeps *exaltentur* as "be exalted" and
  puts the `[nt:]` there, though "through their defects" follows it in English order.
- 1221B *unde simpliciter eis est esse et vere esse, quandoque adjectum accipiant*: the plate's
  comma after *vere esse* puts both infinitives in the *unde* clause; rendered so ("whence they
  have being and true being simply, they may receive [it] added at some time"). Migne's Greek makes
  true being the thing received. Not fired: the comma is the only difference.
- `[1218D]` stands alone as its own paragraph after the Cap. VI head, as in the Latin chunk.

### G. PILOT S4 (0008) changes
1. 1218D–1219A: "For the cloud is the carnal passion overshadowing the principal [part] of the
   soul" → "For the cloud is, overshadowing the principal [part] of the soul, [1219A] the carnal
   passion", to keep `[1219A]` between *superobumbrans* and *carnalis passio* where the Latin has
   it.
2. The PILOT's numbered notes became markers: n647 c, n648 a, b, c as `[nt:]`; the *vincens* note
   as `[gr:]`; the *ipse* and *voluptas/delectatio* notes moved here (B, and below).
3. Otherwise unchanged; re-checked at the plate (n647, n648) and against PG 91 p. 610.

Cap. VII head: *voluptas* in the head, *delectatio* in the text; Migne's Greek ἡδονή for both. Two
Latin words, two English words: "pleasure", "delight" (E22).
