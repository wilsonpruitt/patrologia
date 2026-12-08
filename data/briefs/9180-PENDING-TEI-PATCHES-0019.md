# 9180 Eriugena, *Expositiones super Ierarchiam caelestem*: pending TEI patches (stint E, chunks 0019–0022, cols 0198B–0219B)

These are sites where the stint read the column at the plate and the type differs from our Corpus Corporum twin.

Per "What the English translates" and E11, **the English already renders the plate** at every site proposed below, wherever the difference touches the English at all.

Do not edit `sources/pl/tei/9180.xml` or `data/tei-patches/9180.json` from here; the orchestrator merges.

Every `find` below was checked and matches **exactly once** in `sources/pl/tei/9180.xml`. Each sits on a single TEI line.

**Working plate:** archive.org `patrologiaecurs113unkngoog/page/n<leaf>.jpg`, leaves n135–n146. The corners were read on each leaf, and the map `leaf = (odd column + 73)/2` holds throughout.

**Second witness: Google Books Princeton `YkVOAAAAYAAJ`, PA197–PA219, read 2026-12-08** (`data/briefs/9180-GOOGLE-READS-0019.md`). The stint's own fetch at PA201 had been refused by its session's permission classifier; the coordinator arranged the read. **All five patches below are CONFIRMED on Princeton** (same setting, no press variant).

At every site the plate prints a real Latin word where our twin has a non-word. None asserts a defect in Migne's type.

---

## 0209A *possible* → *possibile*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (CONFIRMED on Princeton PA209).

- **Find:** `quantum possible, reformari`
- **Replace:** `quantum possibile, reformari`
- **Why:** plate n141, left column, band A, lemma, prints *quantum possibile,*. Our twin has dropped a letter. There is no effect on the English ("as far as is possible").
- ⚑ The Floss row for VL key 2 on n141 anchors on the CURRENT twin. If this patch lands before injection, re-check that anchor; it does not contain the patched word, so it should be unaffected.

## 0213C *santificatur* → *sanctificatur*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (CONFIRMED on Princeton PA213).

- **Find:** `ordinatur et santificatur vel sacrificatur`
- **Replace:** `ordinatur et sanctificatur vel sacrificatur`
- **Why:** plate n143, left column, band C, prints *et ordinatur et sanctificatur vel sacrificatur*. Our twin has dropped the *c*. There is no effect on the English ("is sanctified").

## 0215C *illum nationes* → *illuminationes*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (CONFIRMED on Princeton PA215).

- **Find:** `in divinas illum nationes`
- **Replace:** `in divinas illuminationes`
- **Why:** plate n144, left column, band C, lemma (§ 3), prints *solus in divinas illuminationes* as one word. Floss's VL 13 on the same page quotes the phrase as *Solus in divinas illuminationes*.
- The English renders the plate ("into the divine illuminations").
- No Floss anchor contains the patched words.

## 0218A *altenigenae* → *alienigenae*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (CONFIRMED on Princeton PA217).

- **Find:** `non altenigenae quidam`
- **Replace:** `non alienigenae quidam`
- **Why:** plate n145, right column, band A, lemma, prints *pelagus, non alienigenae quidam imperabant dii*. Gloss five lines below on the same page repeats *alienigenae quidam*.
- The English renders the plate ("foreign gods").

## 0219A *contemplation* → *contemplatione*: PROPOSED

- **COORDINATOR (E3 harmoniser, rounds 2–3, 2026-12-08):** APPLY, as filed (CONFIRMED on Princeton PA219).

- **Find:** `et contemplation. Pulchre`
- **Replace:** `et contemplatione. Pulchre`
- **Why:** plate n146, left column, first line, prints *et ¹ contemplatione.*, with Floss's VL key 1 between *et* and the word. Our twin has lost the final *e*.
- The English renders the plate ("and contemplation").
- ⚑ The Floss row for key 1 on n146 anchors on the CURRENT twin (`fide videlicet et actu et (1) contemplation`). This works whether or not the patch lands first, because the patched form only extends the last word. Re-check it after merge.

---

## Considered and NOT proposed (E11 / E12)

- **0202B lemma *secures*.** The plate n137 shows *secure.* with a speck where the *s* should stand. The twin's *secures* ("axes") construes; the plate's apparent form does not. Under E11 there is no patch toward a defective printing. Princeton shows the same *secure·* with a faint broken mark (9180-GOOGLE-READS-0019.md, PA201): two copies agree, which points to a weak sort in the setting, but it is a single letter. The English follows the twin. Crux.
- **0215A *in cum omnia convertuntur*.** On plate n144 the first letter is broken (`ꞁum`): it could be *eum* or *cum*. Princeton shows the same broken sort (PA215), so neither copy decides it. Under E12 the English gives the sense ("into him all things are turned back"). Crux, no marker, no patch.
- **0218C lemma *ad veram et solam divinitatem*.** Both copies appear to print *verum* (archive n145; Princeton PA217, 9180-GOOGLE-READS-0019.md). It is still one letter, so no patch, and *veram* agrees with *divinitatem*. The gloss on the same page prints *ad veram et solam Divinitatem*. Under E11 the twin construes and the English follows it. Crux, no patch.
- **0203A lemma *dare regnum*.** Both plate n138 and the twin print *regnum*, although the gloss discusses a *signum*. There is no divergence to patch; Princeton PA203 confirms *regnum* (six letters, clear *g*). Crux.
