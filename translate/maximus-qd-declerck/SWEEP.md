# SWEEP — the 13 chunks of *Quaestiones et dubia* not in Migne (dq-001 … dq-013)

Sonnet, 2026-12-05. Five Opus translators (A–E) wrote the chunks from Declerck's page images. This sweep makes them read as ONE
work and as the same work as Migne's 79 (`../maximus-quaestiones-dubia/*.en.md`, whose sweep is `../maximus-quaestiones-dubia/SWEEP.md`).
You edit the English files in place. You do NOT read page images, retranslate, or change sense. Rules of the run (`RUN.md`) bind:
no Greek runs over 5 words in any file; nothing from Declerck's apparatus.

## 1. Term rulings (apply across all 13 files; T notes that explain a choice keep their wording but match the ruling)
- πρόληψις → **prepossession** everywhere (B wrote "preconception").
- ἀναγωγή → **anagogy** / "anagogical" (C wrote "bringing-up" once in Qu. 122: make it "anagogy", keep its note if it explains the image).
- πρακτική → **practice**; πρᾶξις → **action**, except where paired with knowledge/contemplation (then "practice", as E did): leave each where the translator gave a T note.
- σωφροσύνη → **temperance**; "chastity" ONLY where a T note says the context is sexual (Qu. 27, 183 are; check any other).
- ἔννοια notion · νόημα concept · νοερός noetic · ἀπάθεια passionlessness · ἐνέργεια activity · θυμικόν incensive power · ὁ γνωστικός the man of knowledge.
- ἐκλέγω pick out · συλλέγω gather · ὑπερηφανία pride · τῦφος arrogance · ἀλαζονεία boastfulness · κενοδοξία vainglory.
- ἀγαλλίασις exultation · εὐφροσύνη gladness · ἄφετος unconditioned · αὐτονομία self-rule · ἐνανθρωπέω / ἐνανθρώπησις become man / becoming man.
- ἰσοστάσιος / ἰσοστατεῖν: **of equal standing** (A and B agree; check).
- κατόρθωσις: A "achievement", B "right accomplishment" → **right accomplishment**.
- ἐπίγνωσις → **full knowledge**.
- A term you find rendered two ways that is NOT listed: list it in the report with both renderings and where; change it only if one rendering is clearly a slip.

## 2. House shape
- Heading lines exactly `QUESTION 18`, `QUESTION I,81`, `QUESTION II,6`.
- Answer paragraphs begin `*Answer.*`; alternatives begin `*Otherwise.*` — make «Or otherwise» (C, E) into `*Otherwise.*` unless the
  translator's T note explains a reason for "Or".
- Every paragraph (headings too) begins with a tag `[D<page>.<line>]`. Check that tags rise monotonically through each file and that
  each unit's tags fall inside its page range in `DECLERCK-MAP.tsv` (Qu. 92 ends l. 31, not 30: correct the map row).
- Lacunae: a «[…]» (inline or its own paragraph) + a T note. Cruces: †word† + T note.
- Scripture: italics inside « » + S note; Psalm locator form `Ps 79:14 LXX (80:13 Heb.)` as Migne's 79 use.
- Thou/you: thou for the Greek singular, you for the plural (B's rule); check consistency only, flag doubtful ones.

## 3. Notes
- Every `[^n]` has exactly one definition, numbered in order per file; every definition begins with its kind (`S.`, `T.`, `P.`).
- No note cites Declerck's apparatus or his source notes (look for "Declerck notes", "app.", "cf. ed.", section numbers in his style).
  A note may say that Declerck SUPPLIES or BRACKETS something in his printed text: that is the text, keep it.
- Unchecked identifications to mark "(identification not verified)" at the end of the note, not to delete: Gregory Or. 16 for
  Qu. 101; the Job passage behind Qu. 48; John of Damascus *Exposition* 2.29 and Nemesius for I,82; Dionysius *DN* 4 for II,14;
  Wisd 13:5 for Qu. 191.
- Series II heading crediting "our holy father Maximus the Confessor": not rendered by E; note it for the coordinator, add nothing.

## 4. Checks to run and report (scripted; print counts)
- Units present per `CHUNKS.tsv`, in order, no extra, none missing (160 units total).
- Greek-run check: no run of more than 5 Greek words anywhere (ignore brackets and note markers when counting).
- Words per file and total (body only, tags and notes excluded).

## Report
Changes made per rule (counts + file list), every term listed under §1's last point, tag or map corrections, note fixes, the
three check results, and anything a coordinator must decide. Do not commit, build, delegate, or touch files outside this folder
(except the one map row).
