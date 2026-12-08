// THE ONE READER of `englishState` for PL — work-level with a text-level override.
//
// `englishState` records shipping and normally lives on the WORK (`works[].translation`).
// A catch-all work (e.g. work 483, Corpus Corporum's "Testimonia (Auctores varii)",
// 23 texts across PL) holds texts we ship one at a time, so a single text entry in
// `works[].texts[]` may carry its own `englishState`. Text-level wins over work-level
// for THAT TEXT ONLY; every other text of the work keeps the work's value.
//
// Every reader of englishState (preflight, plate-gate, decade-check, build-commentaries,
// scan-inline-citations, refresh-authors-status) must call these — never read
// `w.translation.englishState` directly, or the override is silently ignored there.
// The BADGE override (`badgeNew`/`badgeNote`) is NOT here: it is computed only in
// first-english.mjs (CLAUDE.md rule 8).

export const englishStateOf = (work, text) =>
  text?.englishState ?? work?.translation?.englishState ?? null;

export const isOurs = (work, text) => englishStateOf(work, text) === 'ours';
