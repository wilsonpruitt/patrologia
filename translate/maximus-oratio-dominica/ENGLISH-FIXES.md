# ENGLISH FIXES — Maximus *Expositio orationis dominicae*, after the image check and the apparatus (coordinator 2026-11-28; Opus fixer)

Edit ONLY `od-00N.en.md` in `~/patrologia/translate/maximus-oratio-dominica/` (English + `## Notes`; never the `## OCR` tables). Targeted Edits; preserve every other word;
renumber a file's notes in order if you add or remove one (markers and definitions; every marker stays in its sentence). Read `CARD.md` first. For each row, read the Greek in the
scaffold `od-00N.md` (find the tag) and the verdict here; the plate verdicts are FINAL (read at 600 dpi). The apparatus is in `notes/result-{1,2}.jsonl` (the editor's notes, transcribed
from the plate, with working English in `en`). **No images, no web, no agents, no other files.**
Final message: each row, what you changed (old → new) or why nothing, and any row where the printed Greek does not construe.

**Bracket rule (the plate now read):** Migne's square brackets in this work are **his apparatus set into the Greek**, with Latin sigla: «[Cat. X]» / «[in cat. X]» (the Catena), «[Fr. X]», «[Venet. X]»,
«[Ven. et Fr. X]», «[Venet. et Fr. X]», «[alter codex X]» (printed once «cudex»), «[Fr. alterque Reg. X]», «[marg. X]», or a bare/clipped «[…]». The English follows the PRINTED word (outside the bracket);
the bracket goes in a T note that quotes it EXACTLY as printed (siglum included: take it from here and from the `bracket-inline` lines of the result files) and says what kind it is.
**Exception:** a bracket that SUPPLIES something (a «[marg. … δηλονότι]» gloss) may stand in the English in [square brackets], T note «Migne prints [marg. X], a marginal gloss; the English gives it in brackets.»
Do not name the editor (say «the editor», «Migne prints»). Sigla are quoted, never expanded into names.

## A. Brackets — every bracket T note quotes the plate
1. od-001/002 **p0442.02–03**: the plate prints «ἧς ἐν | […l. σὺν Θεῷ]» — σὺν Θεῷ is INSIDE Migne's bracket (its opening letters, prob. «[al.», are clipped in our scan); the running text is ἐν. **English «with God» → «in God»**
   (check the sentence: ἧς ἐν [Θεῷ] φυλακή … — the object of ἐν is the clipped word; if the English needs «God», keep it and say so); T note: «Migne prints a bracketed variant «[…l. σὺν Θεῷ]» ("with God"); its opening is clipped in our scan.»
2. p0444.10 «[alter cudex ἐπιζητεῖ]» (sic) · p0444.19 «[Cat. Fr. Venet., …» (the rest clipped: say so; the translator's «[r. ῥήματα]» came from the witness) · p0445.06 «[Venet. et Fr. γυμνάζοντες]» · p0445.41 «[in cat. ἐπειγόμεθα]» ·
   p0446.09 «[cat. ἐξορία]» · p0447.05 «[alter codex, γῆν, μέσην]» · p0448.16 «[Fr. alterque Reg. τὸν Χριστοῦ μαθητὴν]» · p0448.23 «[alter codex, καὶ ἀλλοκότων]» · p0450.17 «[Venet. συλλέγουσαι· Fr. συνάγουσαι]» ·
   p0454.10 «[Ven. et Fr. ἀποκναιόμενος]» · p0454.30 «[Fr. μνήμην]» · p0454.55 «[Fr. ἥτις ἔσται]» · p0456.10 [ἄμωμον] (siglum: see result-2) · p0456.48–49 «[marg. Fr. Ἄκουε, Νεῖλε]»:
   variants; English = printed; T notes quote exactly (the translators saw garbled sigla «r.», «v.», «vel Fr.»: fix every quotation).
3. Supplied glosses: p0453.34 «[marg. ζωῆς δηλονότι]» and p0457.14–15 «[marg. ὁ Θεὸς δηλονότι, καὶ ὁ διάβολος]»: the English already gives them in [ ]; T notes say «a marginal gloss» and quote.

## B. The two marginal glosses in parentheses (p0449)
4. od-004: the plate prints **«(Marg. Ἑλληνικὸς λόγος)»** and **«Ὁ δὲ, (Marg. ὁ Ἰουδαϊκὸς λόγος)»** — Migne's marginal glosses identifying the two accounts. Keep them OUT of the running English (as now); rewrite notes 2–3
   to quote them exactly: «Migne prints in parentheses "(Marg. Ἑλληνικὸς λόγος)", a marginal gloss: "the Greek account".»

## C. Plate readings that bear on the English
5. **p0449.29**: the plate prints **οὐχ ὃν** (rough breathing, relative). The translator read ὂν with the Latin. If the printed relative construes, follow it; if not, keep the participle and T: «Migne prints ὃν; the sense and the facing Latin need ὂν.» Report which.
6. **p0449.48**: the plate prints **ἀνθύπαρκτος** (M). English «self-existent» (αὐθύπαρκτος) stands; T: «Migne prints ἀνθύπαρκτος, a misprint for αὐθύπαρκτος.»
7. **p0453.33–34**: the plate prints «πρὸς τὴν αὐτὴν κτῆσιν» (P): no αὐτῆς. English «its acquisition» → follow the printed «the same acquisition» if it construes (report), and drop or rewrite the T note that supposed αὐτῆς.
8. **p0445.37 συνενδείξεων** (M; sense -εως): English as is; T «Migne prints συνενδείξεων; the sense needs συνενδείξεως.» **p0446.03 υἱεθεσίας** (M): no note needed unless one exists (then say Migne's misprint).
9. **p0447.38 «τῆς νοουμένων»** and **p0455.20 «ῥητῶν δύναμιν»**: no τῶν / τὴν on the plate (M): the translators' notes that a word was «dropped» → say Migne prints it so (his omission), the English supplies the sense.
10. **p0446.05 / p0446.17**: NO Greek lemma lines on the plate; the facing Latin sets its own heads. od-003 notes 1 and 3 → rewrite: «The facing Latin sets *Sanctificetur nomen tuum* as a head here; the Greek runs on without one.»
11. **p0454.11 μὴ φυλάττων**: the μή IS printed (R). The English stands; keep the T note on the Latin's positive reading, shortened to say the plate prints μή.
12. **p0444.36**: before περὶ the plate shows a note key «…)·», not «Κυρίῳ·» (line opening clipped). Check the English of that sentence and its note: the reconstruction «Κυρίῳ» came from the witness; say so.
13. Scholia (od-006): the keys after the numerals are **sources**: αʹ Fr. · βʹ — · γʹ Ven. et Fr. · δʹ Fr. · εʹ Fr. · ϛʹ Fr. · ζʹ Fr. · ηʹ —. Add ONE T note at the heading `SCHOLIA`: «After each numeral Migne prints the source
    of the scholion: "Fr." (1, 4–7), "Ven. et Fr." (3); 2 and 8 have none.» Nothing in the scholia's English changes.

## D. The editor's lettered and asterisk notes (now read: `notes/result-1.jsonl`, `result-2.jsonl`, series `lettered` / `asterisk`)
14. Read EVERY lettered and asterisk note in both result files. Where one bears on a word the translators flagged or a T note discusses (a variant, a misprint, a conjecture, the sense of a phrase), make the
    English and the T note agree with what the editor says, quoting him («the editor notes: …», his Latin translated). Known: **(l) p0446 «Τὴν παγίαν καὶ ἀμετάθετον»** (the Catena's παναγίαν and εὐτερψίαν are wrong:
    our text's παγίαν and ἀτρεψίαν stand) — check od-003's notes on that sentence; **(m) p0450 «Χαροποιοῦ διαθέσεως»** (another Reg. codex χάριτι; Venet. and Fr. χαρτῆς, a misread abbreviation) — od-004.
    Do NOT add a note for every editorial note: they are placed on the page separately at the build. Only correct the English or an existing T note that their content contradicts, or add a T note where a note settles a crux.
15. Report every lettered/asterisk note you read and whether it changed anything.
