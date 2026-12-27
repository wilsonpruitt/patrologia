# RUN: *Sermones centum* (11103, PL 177.901-1210)
**GO: Wilson 2026-12-27 ("keep going", to the question): Opus, Sonnet for setup, about 13M tokens, STOP LINE 15M.** Nothing deployed or pushed without asking; the introduction is shown in full first. Stints from S154. At most 3 agents at once.
- Badge: some of the sermons are in English (Victorine Texts in Translation 8, 2018; seen only in a search summary: nos. 5, 81, 89, 100 named): "New", never "First".
- Attribution to be tested by the setup: which sermons can be the tenth book promised by the *Book of Selections*. Do not claim "his whole plan" before that.

## Log and spending (agents, M tokens)
- Test chunking OK: 120 chunks, 127.6K words. a54 reaches the end. **SETUP RUNNING** (Sonnet).
- **SETUP DONE** (.23M; `SETUP.md`, `ATTRIBUTION.md`): 120 chunks, S154-S172 (19), 23 patches, title page restored, no foot notes on any of 156 sheets, no lost line; 8.6% already in our English (90021 5,454 words). **The text breaks after sermon XXVII**, and the review of Chatillon's edition says the tenth book of the *Liber exceptionum* is exactly the first 27. Rulings: byline Richard; soft window YES; heads as printed YES. **Readers A, B and S154, the PILOT, RUNNING; reader C next.**
- **S154, PILOT, DONE** (.46M; 0000-0007; 1 `[cj:]`; 4 patches wait). Coordinator read sermon II and half of V: right, sayable. **Tenth book = I-XXVII: confirmed by Javelet's review (`ATTRIBUTION.md` § 5).** **S155 and readers A, B RUNNING; reader C next.** Spending .71M.
- **READER B DONE** (.23M; 1009-1105: 18 patches, a lost *se* at 1016D, a doubled clause at 1010A; `SETUP2-B.md`), applied with three of S154's by the new `translate/victorine-bundle/apply_pass.py`; re-chunked, 120 as before. **S155, readers A and C RUNNING.** Spending .94M.
- **READER A DONE** (.2M; 899-1009: 26 patches, applied, re-chunked; `SETUP2-A.md`; *pertrabuntur* 0942B is a54's slip: read *pertrahuntur*). **S155, S156 and reader C RUNNING.** Spending 1.2M.
- **S155 DONE** (.42M; 0008-0013; 5 `[cj:]` with the coordinator's at 0920D). Read sermon XV and the markers: right. **S156, S157 and reader C RUNNING.** Spending 1.62M.
- **S156 DONE** (.43M; 0014-0019; 1 `[var:]`; 3 patches applied, one of them, 0937A *in justitia*, turned the sense round). Coordinator read sermon XXIII in part: right. For the About: XXIII, to priests at a synod. **S157, S158 and reader C RUNNING.** Spending 2.05M.
- **S157 DONE: THE TENTH BOOK (I-XXVII) IS TRANSLATED**, and XXVIII (.49M; 0020-0024; 1 `[cj:]`). **S158, S159 and reader C RUNNING.** Spending 2.54M.
- **READER C DONE** (1106-1210: 35 patches, applied; `SETUP2-C.md`). Every column and the foot of every sheet read: **THE LATIN IS READY**, 106 patches, 120 chunks as before. **S158, S159, S160 RUNNING.** Spending 2.75M.
- **S158 DONE** (.49M; 0025-0030; 7 `[cj:]`; 1 patch applied). `rechunk.sh`, `show_marks.py`, `add_patch.py` in `../victorine-bundle/`. **S159, S160, S161 RUNNING.** Spending 3.16M.
- **S159 DONE** (.49M; 0031-0035; 2 `[cj:]`; no patch). **FOUND: XXXVI claims XVII as the preacher's own (`ATTRIBUTION.md` § 6).** **S160, S161, S162 RUNNING.** Spending 3.65M.
- **S160 DONE** (.47M; 0036-0041; 2 `[cj:]`; no patch). For the About: the ape on the pinnacle of the temple (XL, 1003C-1004B), with Bernard's *On Consideration* (a date: after about 1150). **S161, S162, S163 RUNNING.** Spending 4.12M.
- **S161 DONE** (.48M; 0042-0047; 5 `[cj:]`; no patch). The house: Augustine's Rule in its own words (1018D). **S162, S163, S164 RUNNING.** Spending 4.60M; forecast 19 stints 9.1 + setup .9 + harmonise 1.4 + blind 1.1 = 12.6M, and the coordinator.
- **S162 DONE** (.45M; 0048-0053; 2 `[cj:]`, 2 `[var:]`; 1 patch applied, the locator at 1029C left). **"According to the assertion of our masters" = Hugh's teaching (`ATTRIBUTION.md` § 9).** **S163, S164, S165 RUNNING.** Spending 5.05M.
- **S163 DONE** (.55M; 0054-0060; 4 `[cj:]`, 3 `[var:]`; 1 patch applied). For the About: the priest and the toad in the chalice (L, 1042D-1043B), "our abbot". **S164, S165, S166 RUNNING.** Spending 5.60M.
- **S165 DONE** (.49M; 0066-0072; 4 `[cj:]`; 2 commas). LVIII (1077B) cites LII. **S164, S166, S167 RUNNING.** Spending 6.09M.
- **S164 DONE** (.52M; 0061-0065; 4 `[cj:]`; 2 commas). LVII on bad prelates (1072D-1073A). **S166, S167, S168 RUNNING.** Spending 6.61M, 12 of 19 stints: about .47M each; forecast 6.61 + 7 x .49 + harmonise 1.4 + blind 1.1 = 12.5M, and the coordinator.
- **S166 DONE** (.50M; 0073-0078; 4 `[cj:]`, 1 `[var:]`; 2 patches applied). **"Would that he may be Gideon, not Abimelech" (LXIII, 1095C), beside the letters on abbot Ervisius (`ATTRIBUTION.md` § 11).** **S167, S168, S169 RUNNING.** Spending 7.11M.
- **S167 DONE** (.54M; 0079-0085; 4 `[cj:]`; 3 patches applied). **S168, S169, S170 RUNNING.** Spending 7.65M; 14 of 19 stints. Forecast 7.65 + 5 x .50 + 1.4 + 1.1 = 12.7M, and the coordinator: inside 15M.
- **S168 DONE** (.44M; 0086-0092; 3 `[cj:]`; 3 patches applied). For the About: LXXII (1129B-1130D), the abbot and the eggs. **Hugh's definition of contemplation, the one Richard quotes (`ATTRIBUTION.md` § 13).** **S169, S170, S171 RUNNING.** Spending 8.10M.
