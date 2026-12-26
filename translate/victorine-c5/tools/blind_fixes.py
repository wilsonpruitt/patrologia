#!/usr/bin/env python3
"""blind_fixes.py: the coordinator's rulings on the blind reads A, C, D, B of 11082 (BLIND-RULINGS.md), as exact replacements.

  python3 translate/victorine-c5/tools/blind_fixes.py           test only: every old text stands once, every [cj:] printed text stands in the Latin
  python3 translate/victorine-c5/tools/blind_fixes.py --apply   write chunks and cruces (refuses if any test fails)

F = (reader, chunk, column, [(old, new), ...], note for the cruces). NO = (reader, chunk, column, note)."""
import csv, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
E = os.path.join(ROOT, 'src', 'english', '11082'); L = os.path.join(ROOT, 'src', 'latin', '11082')
HEAD = '## BLIND READ, 2026-12-26'
F = [
# ---------------------------------------------------------------- A
('A', 6, '190C', [('as I therefore judge', 'as I judge')], '*ut ergo arbitror*: "as I judge" (*ego*, his standing form); bare letter, no marker'),
('A', 6, '192D', [('on this account the former, while', 'on this account the corporeal, while'), ('but the latter received its being', 'but the spiritual received its being')], '*illa ... haec*: "the corporeal ... the spiritual"; "former / latter" made the spirit come out of matter'),
('A', 9, '198B', [('and which those above are, that hold out', 'and which those above are [cj: *qui sursum illi sint*; read *qui rursum illi sint*, "and which again are those"], that hold out')], '`[cj:]` *sursum* / *rursum*: false movements against true; nothing "above" has been named'),
('A', 9, '198B', [('For the spiritual man judged all things', 'For the spiritual man judges all things')], '*dijudicabat*: "judges", as the same verse a few lines above; bare letter, no marker'),
('A', 9, '199A-B (hard sentence 1)', [('For there was light before the sun was made; this is what the water was before it was changed into wine, so that what was set forth as the better [0199B] should not be made something other; but out of that very thing which before was held the viler.',
   'For there was light before the sun was made, and the light was what the water was before it was changed into wine, so that what was set forth as the better [0199B] should not be made some other thing, but should be made out of that very thing which before was held the viler.')], '*hoc erat aqua*: "the light was what the water was"; the report\'s "as there was water before" loses *hoc*'),
('A', 10, '203A', [('on the last day of the earth and on the earth', 'on the last day, out of the earth and on the earth')], '*novissimo die factus est de terra*: not "the last day of the earth"'),
('A', 12, '205C', [('because with those for whose sake it was, it was not the same.', 'because those for whose sake it was were not the same.')], '*idem non erat propter quos erat*: the persons served, God and man, are not the same'),
('A', 12, '208A (hard sentence 2)', [('that God by eternal goodness willed that there should be made partakers of his blessedness, which he saw both could be communicated, and could not at all be lessened.',
   'that God, by eternal goodness, willed that his blessedness, which he saw both could be communicated and could not at all be lessened, should have partakers.')], 'order only; "both" of *et ... et* kept'),
('A', 14, '212A', [('he who knows something, knows nothing.', 'he who knows something, knows nothing [cj: *et non qui scit aliquid, nihil scit*; read *et qui non scit aliquid, nihil scit*, "and he who does not know something, knows nothing"].')], '`[cj:]` displaced *non*: the next sentence gives the reason for the converse (no object, no knowledge)'),
('A', 14, '213A', [('the foreknowledge of this future thing have been changed', 'the foreknowledge of this thing which is now future have been changed'), ('because the thing would not have been future', 'because this thing would not have been future')], '*hujus futuri*: the thing in fact future, not the one just supposed'),
('A', 14, '213D', [('from the arrangement above what they are, because', 'from the arrangement above what they are [cj: *non habent quae sunt*; read *non habent quod sunt*, "that they are"], because')], '`[cj:]` pair of *quod sic sunt*, as *ut sint / ut sic sint* of the good'),
('A', 19, '226C (hard sentence 3)', [('Which is eternal to him who is given in time and is received, lest', 'And this, to him who in time is given and received, is eternal, lest')], 'order only'),
('A', 19, '228B', [('the begetter is not another from the begotten, because', 'the begetter is not another from the begotten [cj: *non alius est*; read *non aliud est*, "is not another thing than the begotten"], because')], '`[cj:]` in person the begetter IS another (*alter ab altero*); in substance not another thing'),
('A', 21, '234A', [('are said according to relation are said in regard to themselves;', 'are said according to relation are said in regard to one another;'), ('they have been said in regard to themselves, and therefore cannot be said of one another.', 'they have been said in regard to one another, and therefore cannot be said each of the other.')], '*ad se* is reciprocal here, "toward each other": only so does *ideo ad invicem dici non possunt* follow. "In regard to themselves" is his formula for what is said absolutely. No marker: every letter stands'),
('A', 22, '236A', [('that there should be good here, and', 'that this good should be, and')], '*ut esset hic bonum*: *hoc*; no place is in question; bare letter, no marker'),
('A', 22, '237B (hard sentence 4)', [('he always wills to be done; what he wills, which is not always, is at some time.', 'he always wills to be done; and what he wills, though it is not always, is at some time.')], 'link only'),
('A', 23, '239D', [('without those things which are from him', 'without [cj: *sine his*; read *sive his*, "nor have"] those things which are from him')], '`[cj:]` one letter; the three members stand a few lines above (*cum eo quod ab ipso est, et cum eo quod simile sibi est*)'),
('A', 24, '240D (hard sentence 5)', [('And the evil will itself is the fault, by which they will another thing; but just is the ability by which they are not able to do another thing.', 'And the fault is the evil will itself, by which they will another thing; but the ability, by which they can do no other thing, is just.')], 'order only'),
('A', 24, '242B (hard sentence 6)', [('Nor do evil things on that account bestow, since from them there is good; but', 'Nor, because there is good from evil things, is it they that bestow it; but')], 'order only; *idcirco ... quoniam*'),
('A', 25, '244B', [('because it was done here, and', 'because this was done, and')], '*quia factum est hic*: *hoc*; bare letter, no marker'),
('A', 26, '245A (hard sentence 7)', [('how God indeed in one case wills this which the thing itself is; but in another only this, that it itself is.', 'how God in one case wills the very thing which is, but in another only this, that it is.')], 'the words of the next sentence ("he wills the very thing which is")'),
('A', 26, '245C', [('Here we have spoken of the will of God,', 'These things we have said of the will of God,')], '*Hic ... diximus*: *Haec*; bare letter, no marker'),
('A', 27, '249B', [('and should grant order and arrangement;', 'and should grant [cj: *concederet*; read *conciperet*, "should take on"] order and arrangement;')], '`[cj:]` matter receives order; over against the angel\'s form which it *acceptura erat*'),
('A', 28, '249D', [('read *neque similis ipsa*, "nor is it like that"]', 'read *neque similis ipsa*, "nor is it itself like"]')], 'gloss mended: *cujus* hangs on *ipsa*, the spiritual nature'),
('A', 28, '250C (hard sentence 8)', [('those rational essences which were spirits; and simple in nature, and immortal in life, were created of one subtlety or purity or of the same vigor, or by whatever other name', 'those rational essences, which were spirits, simple in nature and immortal in life, were created of one subtlety or purity, or of the same vigor, or by whatever other name')], 'stops only; "by whatever other name" kept (*quolibet alio nomine significandum sit*), the report\'s "of" leaves "is to be signified" without its "by"'),
('A', 28, '251B (hard sentence 9)', [('there is no one who can meet him out of reason.', 'there is no one who can bring a reason against him.')], '*qui ex ratione occurrat*'),
('A', 29, '255A-B (hard sentence 10)', [('and there is there a this and a that; and it is from this to [0255B] that which the will went before, the will out of which the willing was, when as yet', 'and there is in it a this and a that, and a passing from this to [0255B] that; and before it went the will, out of which the willing was, when as yet')], '*de hoc in illud quod praecessit voluntas*: "passing" from *motum habet, et de hoc in illud* just before'),
('A', 30, '257C', [('in the movement of the will of reason stood', 'in the movement of the rational will stood')], '*rationis voluntatis*: *rationalis*, as the chapter opens; bare letters, no marker'),
('A', 30, '258A (a)', [('And there the evil for it was not to be moved according to measure. Nor was the evil for it to be moved toward that toward which it was moved; but not to be moved according to measure toward that toward which it was not moved, because',
   'And there its not being moved according to measure was the evil for it. Nor was its being moved toward that toward which it was moved the evil for it; but its not being moved according to measure toward that toward which it was not moved, because')], 'the negation tied to its infinitive: sin is a not-being'),
('A', 30, '258A (b)', [('And yet the evil for it was not to be moved toward that toward which it was moved, but not to be moved according to measure according to that in which it was not moved.',
   'And yet its being moved toward that toward which it was moved was not the evil for it, but its not being moved according to measure according to that in which it was not moved.')], 'as (a); the English could be read as the opposite'),
('A', 36, '273C', [('sometimes flees through nature', 'sometimes flees [cj: *fugit*; read *surgit*, "rises"] through nature')], '`[cj:]` *surgit* put back over the note of the coordinator above: an independent reader came to it alone'),
('A', 41, '286B', [('do not at once gather', 'likewise do not gather')], '*simul*: not of time; atoms never do'),
# ---------------------------------------------------------------- C
('C', 89, '406D', [('Lastly, they think, all the things', 'Lastly they think all the things')], 'the infinitive hung on nothing'),
('C', 89, '407A', [('nor his justice recompensed, the soul only being in judgment, so that the man should receive according to his merit either punishment or glory, until', 'nor his justice recompensed, so that the man should receive according to his merit either punishment or glory (the soul only is in judgment), until')], '*ut ... recipiat* lies under *nec puniri nec remunerari*; the man receives nothing while he is not'),
('C', 89, '409B, 410D-411A', [('has from itself and by itself to be a person', 'has it from itself and by itself that it is a person'), ('the soul has from itself to be a person', 'the soul has it from itself that it is a person'), ('properly has [0411A] to be a person', 'properly has it [0411A] that it is a person')], '*habere esse personam*: "has it that it is a person" (three places here, one in 0090); "has to be" is "must be"'),
('C', 90, '411C', [('has to be a person, yet not', 'has it that it is a person, yet not')], '*persona esse habet*, as in 0089'),
('C', 91, '414B', [('to another part; but equal parts to equal; but to a less a less and to a greater a greater.', 'to another part; equal parts to equal, or to a less a less and to a greater a greater.')], 'the one *non* governs the whole list'),
('C', 91, '414C-D (hard sentence 1)', [
  ('as this light through the entrances and windows of houses, but rather, if any sound (although it is a bodily and passing thing) a deaf man does not take in, one who is hard of hearing does not take in whole, and among',
   'as this light does through the entrances and windows of houses. Rather, take any sound, although it is a bodily and passing thing: a deaf man does not take it in, one who is hard of hearing does not take it in whole, and among'),
  ('so much the more than another, as he is of keener hearing, but so much the less, [0414D] as he is of duller, although the sound does not sound variously more and less, but in that place in which all are is equally at hand: how much more excellently is God,',
   'so much the more than another as he is of keener hearing, and so much the less [0414D] as he is of duller; yet the sound itself does not sound variously, more or less, but is equally at hand to all who are in that place. How much more excellently is God,')], 'the long condition made into sentences; "variously" (*varie*), which the report drops, kept'),
('C', 93, '420A', [('and can grant in it only', 'and [cj: *ii quidem largitores*; read *ii qui largitores*, "those who are the givers of the gift"] can grant in it only')], '`[cj:]` two main verbs without a link; the gloss stands for "they indeed are the givers of the gift, and"'),
('C', 93, '420B', [('yet it cannot exercise the power of exercising justice through ecclesiastical persons, or secular judgments;', 'yet it cannot through ecclesiastical persons exercise the power of doing justice, or secular judgments;')], '*judicia saecularia* is a second object of *exercere*'),
('C', 95, '423D', [('all of which the Lord', 'and all these degrees the Lord')], '*quos* is *gradus*, not the grace'),
('C', 103, '442B', [('since a work of man can be without the divine help, it cannot be fruitful.', 'since a work of man without the divine help can be, but fruitful it cannot be.')], 'both clauses hang on *quoniam*, against each other'),
('C', 106, '450B (hard sentence 2)', [('what baptism was along with circumcision, from its own beginning up to the passion of Christ; this circumcision was along with baptism after', 'what baptism was beside circumcision from its own beginning up to the passion of Christ, that circumcision was beside baptism after')], '*quod ... hoc*'),
('C', 107, '451B (hard sentence 3)', [('it seems to me that this is to be thought of them; which is to be thought also of those who,', 'it seems to me that the same is to be thought of them as of those who,')], '*hoc ... quod et*'),
('C', 108, '452B', [('And although he cannot show', 'And although he [cj: *ostendere non possit*; read *ostendere non possint*, "they"] cannot show')], '`[cj:]` the same persons cannot show it and do not dare to deny it'),
('C', 108, '454B', [('that true faith and confession of heart can', 'that true faith and confession [cj: *confessionem*; read *conversionem*, "conversion"] of heart can')], '`[cj:]` his conclusion from *fidem et cordis conversionem*, three times above'),
('C', 111, '462A', [('that they may receive the gift of the Holy Spirit clean.', 'that, being clean, they may receive the gift of the Holy Spirit.')], '*mundi* is of those who receive'),
('C', 112, '463B-C (hard sentence 4)', [('not by necessity, the property of that mortality, according as the reason and order of the time required, before he should put it off whole through death, he at times [0463C] laid down in part when he willed, and again took up when he willed,',
   'not by necessity, he at times laid down in part, when he willed, the property of that mortality, according as the reason and order of the time required, before he should put it off whole through death, [0463C] and again took it up when he willed,')], 'order only; the column mark goes with *recepit*'),
('C', 112, '464D', [('let custom hold that', 'let custom hold [cj: *consuetudo habeat*; read *consuetudo habet*, "custom has it"] that')], '`[cj:]` Werner *habet*; he tells where a standing custom comes from'),
('C', 113, '468B-C (hard sentence 5)', [('and that very thing which it began to be did not receive being from it, because it was bread; [0468C] but it itself received the being of that thing when',
   'and that very thing which the substance began to be did not receive its being from the substance, because this was bread; [0468C] but the substance itself received the being of that thing when')], 'the pronouns named from the Latin (*ea, ipsa* = *substantia*); the report\'s "the body ... the bread" says less than *panis et vini*'),
('C', 114, '471C', [('where he also was before, through his sacrament, he began to be bodily with thee,', 'where he was also before he began, through his sacrament, to be bodily with thee,')], '*prius ... quam*'),
('C', 117, '475D-476A', [('before the consecration after the hymn *Holy', 'before the consecration, after the hymn, *Holy')], 'commas: the *Sanctus* is what is sung'),
('C', 118, '479C', [('hast thou these from that?', 'hast thou these from that [cj: *inde haec habes*; read *unde haec habes*, "whence hast thou these"]?')], '`[cj:]` stands between two questions that ask for the giver; the gloss stands for "hast thou these from that"'),
('C', 120, '484C', [('which [cj: *quod*; read *quod si*, "which, if"] would be manifest to the judgment of the Church, the marriage', 'which would be manifest to the judgment of the Church [cj: *quod Ecclesiae judicio manifestum esset*; read *quod si Ecclesiae judicio manifestum esset*, "and if this were manifest to the judgment of the Church"], the marriage')], 'gloss recast so that it can be put in'),
('C', 122, '489A', [('the marriage that ought to be preserved, which', 'the marriage that ought to be preserved [cj: *auctoritatem Ecclesiae conservandum*; read *auctoritatem Ecclesiae conservandam*, "to preserve the authority of the Church the marriage"], which')], '`[cj:]` *propter* with the gerundive is his way; 492D *Ecclesiae tuae auctoritatem conservare*'),
('C', 122, '490B (hard sentence 6)', [('to another wedlock; even if afterwards it happens, that the same man, after the celebration of the second wedding, having come back to himself and being penitent of the deed, confesses',
   'to another wedlock. Even if it happens afterwards that the same man, after the celebration of the second wedding, comes back to himself and, penitent of the deed, confesses')], 'new sentence'),
('C', 123, '496B', [('is taken even in this way', 'is taken in this way')], '"even" was not in the Latin'),
('C', 124, '498A (hard sentence 7)', [('they can prove that, because it pertains to the power of the conjugal sacrament, that an undivided fellowship be kept by both, as long as each lives; on this account that was not a marriage which at some time could be dissolved.',
   'they can prove that what could at some time be dissolved was not a marriage, on the ground that it pertains to the power of the conjugal sacrament that an undivided fellowship be kept by both as long as each lives.')], 'order only'),
('C', 124, '498B-C (hard sentence 8)', [('that these things pertain to those, and yet at times will find those without these, nor for that reason do these the less pertain to those when those are without these;',
   'that these effects pertain to those sacraments, and yet at times shall find the sacraments without the effects, nor for that reason do the effects the less pertain to the sacraments when the sacraments are without them;')], '*haec ... illa* named; future and *ideo*, which the report drops, kept'),
('C', 128, '510A-B (hard sentence 9)', [('This also can be asked, if, when the one who came first to the faith has been bound by a believing matrimony, the one who remained in unbelief follows to the faith equally with that person to whom he had joined himself by an adulterous tie, whether the Church ought to tolerate that, after they have received the faith, they remain together, who, set in unbelief, were ill joined.',
   'This also can be asked: the one who came first to the faith has been bound by a believing matrimony, and the one who remained in unbelief then follows to the faith together with the person to whom he had joined himself by an adulterous tie; ought the Church to tolerate that they who, set in unbelief, were ill joined should remain together after they have received the faith?')], 'two sentences; a question mark more than the Latin'),
('C', 130, '515C-D (hard sentence 10)', [('From men asserting it from the parts of Germany I have learned, that Pope', 'I have learned from men of the parts of Germany who assert it, that Pope'),
  ('in the fourth generation, and this indeed, that it is not licit for Christians, so long, that is, as they know themselves to be kin, but was so while they were untaught and had to be invited to the faith, although we by no means find it written, let us not doubt.',
   'in the fourth generation; and although we by no means find it written, let us not doubt that this is not licit for Christians, so long as they know themselves to be kin, but was so while they were untaught and had to be invited to the faith.')], 'order only'),
# ---------------------------------------------------------------- D
('D', 133, '523B (hard sentence 1)', [('For the soul, with the soul, it is loved, for the soul without the soul it is not accepted.', 'Given for the soul, with the soul, the money is loved; given for the soul, without the soul, it is not accepted.')], 'subject named: *ipsam pecuniam sic datam* in the next sentence'),
('D', 135, '526B', [('true pride in its swelling', 'true pride [cj: *superbia vera*; read *superbia vero*, "but pride"] in its swelling')], '`[cj:]` Werner *vero*'),
('D', 137, '530A (hard sentence 2)', [('because it is nothing other than God, that is both cherished in the one because it is, and cherished in the other that it may be.', 'because what is cherished in the one because it is, and in the other that it may be, is nothing other than God.')], 'order only'),
('D', 137, '530D', [('Because from that good, for the sake', 'Because [cj: *Quid idcirco a nobis amplius diligendi non sunt; quia*; read *Qui idcirco a nobis amplius diligendi non sunt, quia*, "And these for this reason are no longer to be cherished by us, because"] from that good, for the sake')], '`[cj:]` Werner *Qui*. The marker set after "Because" and the gloss widened: the report\'s place left "Who ... by us? Because" as a question'),
('D', 137, '531A', [('and wish for him, since', 'and wish for him [cj: *in eis Deum diligimus et optamus*; read *eis bonum diligimus et optamus*, "we cherish and wish good for them"], since')], '`[cj:]` Werner; *optamus* gets its object, *cum* stands'),
('D', 138, '532A', [('if he cherishes in it that in which', 'if he cherishes it in that in which')], '*in eo ... in quo*, the respect in which'),
('D', 139, '534C', [('something in that which thou lovest. Otherwise', 'something in that [cj: *in eo ipse*; read *in eo ipso*, "in that very thing"] which thou lovest. Otherwise')], '`[cj:]` pair of *pro eo*. Set after "in that", where the gloss can stand, not after "thyself" as in the report'),
('D', 139, '535D (hard sentence 3)', [('his highest, in which thou shouldst stand fast for this reason, as though', 'his highest, that thou shouldst for this reason stand fast in it, as though')], 'order only'),
('D', 139, '536A', [('why is the whole not cherished?', 'why should the whole not be cherished?')], '*diligatur*'),
('D', 140, '538B', [('that this man might long', 'that this man [cj: *hic homo*; read *hoc homo*, "man"] might long')], '`[cj:]` *quod* wants its *hoc*, which the English already had ("the same")'),
('D', 141, '540D', [('Let them come to terms with their conscience,', 'Let them call their conscience to account,')], '*convenire* with the accusative: take to task'),
('D', 141, '541A', [('this life is not bound to have this,', 'this life ought not to have this,')], '*non habere debet*: it would not be just'),
('D', 142, '544D (hard sentence 4)', [('will not suffice for thee, not for this reason, that thou supposest that what the Apostle says is to be so understood [cj: *propterea non quod ita existimes*; read *propterea quod non ita existimes*, "for this reason, that thou dost not suppose"], that he',
   'will not suffice for thee. And this not because thou supposest [cj: *propterea non quod ita existimes*; read *propterea quod non ita existimes*, "And this because thou dost not suppose"] that what the Apostle says is to be so understood, that he')], 'new sentence; the marker moved to "supposest", where its gloss can be put in'),
('D', 144, '547A', [('Does he not remain both in those and with those whom, when they fall,', 'Does he not remain also in those, or with those, whom, when they fall,')], '*et in illis sive cum illis*: 547B denies the one and affirms the other'),
('D', 148, '559C-D (hard sentence 5)', [('As for me, him who says that there is no place', 'As for me, I think that he has found an easier way out, and has avoided the trouble of the question without a scruple, who says that there is no place'),
  ('he does evil: him who says in this way that there is no place for a second penitence, I think to have found an easier way out, and to have avoided the trouble of the question without a scruple.', 'he does evil.')], 'main clause first; *Qui sic dixerit ... ego illum* only takes up the opening again'),
('D', 149, '561A (hard sentence 6)', [('Yet when he wills is said to be in man himself for this reason, that from outside the willing of man cannot be hindered.', 'Yet it is said to be in man himself when he wills, for this reason, that the willing of man cannot be hindered from outside.')], 'order only'),
('D', 150, '562C', [('She brought lesser abilities,', 'She brought lesser means,')], '*facultates*, plural: her property; the singular stays "ability"'),
('D', 153, '569A (hard sentence 7)', [('Yet that a man is made a cooperator for this reason, because the salvation of the sinner is in that manner more suitably completed.', 'Yet we ought to know that a man is made a cooperator for this reason, that in that manner the salvation of the sinner is more suitably completed.')], 'the infinitive hangs on *scire debemus*'),
('D', 153, '570B', [('it is not to be put forward, but to be feared.', 'it is not to be put forward [cj: *afferendum*; read *asserendum*, "asserted"], but to be feared.')], '`[cj:]` long s and f; here only, the same print stands twice in 571B-C'),
('D', 157, '579A (hard sentence 8)', [('Each works as each works on both sides and each cooperates with the other, and each has one effect.', 'Each works in such a way that each works on both sides, and each cooperates with the other, and the two have one effect.')], 'as the report has it'),
('D', 159, '581B', [('the sap in it is in its life.', 'the sap in it is in its life [cj: *in vita ejus*; read *vita ejus*, "is its life"].')], '`[cj:]` Werner; the second *in* repeats the first'),
('D', 159, '583C', [('even if no other way is given', 'if no other way is given')], '*etsi* read as *et si*, "and, if"; a word division, no marker'),
('D', 162, '588B', [('only of that punishment, because now, before', 'only of that punishment, because now [cj: *quia nunc in spiritu*; read *qua nunc in spiritu*, "by which now"], before')], '`[cj:]` Werner; *illa* wants its relative'),
('D', 162, '588B', [('so also, in that it is sharper and more vehemently tormenting than all the rest, is not unreasonably thought to be a torment.', 'so also is not unreasonably thought to be in that torment which is sharper and more vehemently tormenting than all the rest.')], '*in eo ... tormento* is one phrase'),
('D', 162, '589D', [('by that very thing by which it sees,', 'by the very fact that it sees it,')], '*eo ipso ... quo*'),
('D', 166, '602B', [('that those have risen again which', 'that those have risen again [cj: *resurrectos*; read *resurrecturos*, "will rise again"] which')], '`[cj:]` the resurrection is to come (*resurrecturam*, *resurrecturos* beside it)'),
('D', 167, '603D', [('that in his own semblance the property of each one whatsoever and a discernible likeness be kept;', 'that the property of each one whatsoever, and a likeness by which he can be discerned, be kept in his own semblance;')], 'each man\'s own look, not the Creator\'s'),
('D', 167, '604B', [('so great a happiness, on account', 'so great a happiness [cj: *tanta felicitas erit*; read *tanta facilitas quanta felicitas erit*, "as great an ease as happiness"], on account')], '`[cj:]` Enchiridion and Julian; ease is what makes a body spiritual'),
('D', 168, '607A', [('and those hold the highest place', 'and those hold [cj: *obtineant illi*; read *obtineat ille*, "the former holds"] the highest place')], '`[cj:]` City of God; fire above, earth (*haec*) below'),
('D', 168, '608B', [('which time, already near, is called', 'which time, already near [cj: *jam prope*; read *jam proprie*, "now in the proper sense"], is called')], '`[cj:]` City of God'),
('D', 169, '609D', [('First, death drives', 'First, death [cj: *Primo mors*; read *Prima mors*, "The first death"] drives')], '`[cj:]` City of God; first death against second'),
('D', 171, '615B (hard sentence 9)', [('What therefore I have not so shown that it is held', 'If therefore I have not shown a thing in such a way that it is held'), ('which must be either true indeed or false,', 'which must be either true or false,')], '*Quod ... non sic ostendero*'),
('D', 171, '616A (hard sentence 10)', [('with the body, which neither canst thou, nor with the mind, which thou canst, as I can mine, which thou canst not.', 'with the body, and neither canst thou; nor with the mind, and thou canst, as I can see mine, and thou canst not.')], 'relatives undone'),
('D', 75, '367B, table, II.7.V', [('to be celebrated after fasts.', 'to be celebrated after fasts [cj: *a jejuniis*; read *a jejunis*, "by those who are fasting"].')], '`[cj:]` the chapter\'s own head (0111) has *a jejunis*'),
('D', 76, '370B, table, II.17.V', [('At what time the last tribulation', 'At what time [cj: *Quando tempore*; read *Quanto tempore*, "For how long a time"] the last tribulation')], '`[cj:]` the chapter\'s own head (0165) has *Quanto tempore*'),
# ---------------------------------------------------------------- B
('B', 46, '300D', [('new bodies which are from the father\'s seed, and which in turn have been formed in the womb, for', 'new bodies sown from the father\'s seed, and in turn formed in the womb, for')], '*de paterno semine sunt*: read *satis*, partner of *formatis*; no marker'),
('B', 47, '303D', [('God was not bound to change his purpose', 'God ought not to change his purpose')], '*non debuit* forbids'),
('B', 51, '312A-B (hard sentence 1)', [('with which, from the expectation of the sanctification to come, [0312B] he might seal him, so that', 'with which he might seal him from the expectation of the sanctification to come, [0312B] so that')], 'order only'),
('B', 56, '322C', [('For he himself works together with the one who ministers, by whose power, through the ministry of the one who ministers, that which is to be sanctified is sanctified, so that', 'For he by whose power, through the ministry of the one who ministers, that which is to be sanctified is sanctified, himself works together with the one who ministers, so that')], '*cujus* is God, not the minister'),
('B', 56, '322D', [('since in this man more truly does what God does through him.', 'since in this, that God does it through him, man does it the more truly.')], 'read at sight as "in this man"'),
('B', 61, '332B', [('it itself falls, and its faith ceases.', 'it itself falls, and its faith [cj: *fides ejus*; read *spes ejus*, "its hope"] ceases.')], '`[cj:]` *spem suam excitaret* in the sentence before'),
('B', 63, '336D', [('except that according to this knowledge it is', 'except that according to this knowledge [cj: *scientiam*; read *sententiam*, "opinion"] it is')], '`[cj:]` the Bernard text has *sententiam*'),
('B', 67, '346B', [('"defect"] and flaw, and signifies corruption, which', '"defect"], and signifies flaw and corruption, which')], 'the comma stood one place too late in the print; pair of *signum est bonitatis et virtutis*'),
('B', 68, '349B (hard sentence 2)', [('but by faith working through dilection, as also earlier under the natural law before circumcision had been instituted, those who were just were saved without circumcision.', 'but those who were just were saved without circumcision, by faith working through dilection, as also earlier under the natural law before circumcision had been instituted.')], 'order only'),
('B', 68, '349C-D (hard sentence 3)', [('to have been done, in the one case indeed because of haste rather and trembling; but in the other because of', 'to have been done rather because of haste and trembling in the one case, and in the other because of')], 'order only; *magis ... quam*'),
('B', 68, '350B', [(', of one it has been written:', ', of one [cj: *de uno*; read *de quo*, "of whom"] it has been written:')], '`[cj:]` the knife is Christ, of whom it is written'),
('B', 68, '351B', [('of the stock of Esau, who nevertheless is not read', 'of the stock of Esau, and yet he is not read')], '*qui* is Job'),
('B', 70, '352D', [('by which thou wilt have arrived;', 'by which thou wilt have arrived [cj: *perveneris*; read *praeveniris*, "thou art forestalled"];')], '`[cj:]` 11089 *gratia praevenientis*; its partners are present passives'),
('B', 73, '362C', [('for adorning the divine element.', 'for adorning the divine element [cj: *elementum divinum*; read *cultum divinum*, "divine worship"].')], '`[cj:]` *ad cultum divinum* at the head of the chapter; *divinum cultum adornat* 321D'),
('B', 78, '374C', [('was done in one thing. Three were', 'was done in one. Three were')], '*in uno* answers *uni*, the Son'),
('B', 79, '378D', [('the man whom it assumed,', 'the man whom he assumed,')], '*quem assumpsit*: the Son; "it" said what the sentence denies. No marker; 7424 has *quem non tota Trinitas assumpsit*'),
('B', 79, '379B (hard sentence 4)', [('The Son has by being born, not only to be', 'By being born the Son has it, not only to be')], 'order only'),
('B', 81, '383A', [('have that fault there, since that very nature', 'have that fault there, when that very nature')], '*tunc ... cum*: "when" carries the printed text and the gloss'),
('B', 82, '383B-C (hard sentence 5)', [('but could have turned aside [0383C] to the doing of evil by no necessity whatever or infirmity.', 'but by no necessity whatever or infirmity could have turned aside [0383C] to the doing of evil.')], 'order only'),
('B', 82, '386D (hard sentence 6)', [('For from the time when I, man, received to be the Son of God the Father, I received to be able to do the whole', 'For from the time when it was given to me, man, to be the Son of God the Father, it was given to me to be able to do the whole')], '*accepi*'),
('B', 84, '389C (hard sentence 7)', [('that flesh which in those who were to be saved had for its fault been beholden to punishment might be freed.', 'that flesh might be freed which, in those who were to be saved, had for its fault been beholden to punishment.')], 'order only'),
('B', 85, '393A', [('Therefore the seed of human offspring, which is to be formed by the woman alone, is conceived, being sown at once by man and woman.', 'Therefore the seed of human offspring is conceived by the woman alone, to be formed, though it is sown at once by man and woman.')], '*a sola muliere ... concipitur* against *simul a viro et muliere seminatur*'),
('B', 86, '394C', [('Yet they are not altogether two:', 'Yet they are not two at all:')], '*non omnino*: no part of him is two persons; *ipse unus et idem* follows (397A, where the denial is partial, stands)'),
('B', 86, '395D (hard sentence 9)', [('neither is it the case that God did not die, when Christ hung on the cross, for the reason that he did not die according to the divinity.', 'neither, when Christ hung on the cross, does it follow that God did not die, from this, that he did not die according to the divinity.')], 'the denial is of the inference; "from this, that" for the report\'s "because", which could be taken with "did not die"'),
('B', 86, '396A', [('He received from thee, that whence he might die through thee.', 'He received from thee that whence he might die through thee [cj: *per te*; read *pro te*, "for thee"].')], '`[cj:]` *ex te ... pro te*; the comma out, "that whence" is the object'),
('B', 86, '397A-B (hard sentence 8)', [('For something does not so cease to be, that it is nothing, but only that that which it ceases to be, [0397B] it now is not.', 'For a thing does not so cease to be something, that it is nothing, but only that it now is not [0397B] that which it ceases to be.')], 'order only'),
('B', 86, '398B', [('because God and man, from that which', 'because God and man [cj: *quia Deus et homo ex eo*; read *quia Deus ex eo*, "because God"], from that which')], '`[cj:]` first of two premisses, "God is man"; *quia* taken in so that the printed words stand once in the chunk'),
('B', 87, '400C', [('As regards them it forsook it, but the humanity itself it did not forsake. As regards them it forsook it, but as regards itself it did not forsake it.', 'It left it to them, but the humanity itself it did not forsake. It left it to them, but for itself it did not forsake it.')], '*illis*: the enemies to whose power it was exposed'),
('B', 88, '401C-D (hard sentence 10)', [('Because, then, the soul and the flesh received in him to be a person, in that they began to be united to the Word, a person; always', 'Because, then, it was by beginning to be united to the Word, a person, that the soul and the flesh received to be a person in him; always')], 'order only'),
('B', 88, '404B', [('but because that which ought to be so in man, is the whole of it this.', 'but because the whole of that which ought to be so in man is this.')], 'order only'),
# ---------------------------------------------------------------- heads (rulings, end)
('coordinator', 31, 'head I.5.XXVIII', [('*That in four ways God curbs', '*That in four manners God curbs')], '*modis* in a head: "manners"; table in 0002 with it'),
('coordinator', 2, 'table, I.5.XXVIII', [('That in four ways God curbs', 'That in four manners God curbs')], 'with the head in 0031'),
('coordinator', 94, 'head II.2.VIII', [('*In how many ways justice', '*In how many manners justice')], '*Quot modis*: "manners"; table in 0075 with it'),
('coordinator', 75, 'table, II.2.VIII', [('In how many ways justice', 'In how many manners justice')], 'with the head in 0094'),
('coordinator', 64, 'head I.10.VIII', [('*Recapitulation of what has been said above.*', '*Recapitulation of the things said above.*')], '*supradictorum*: "the things said above"; table in 0002 with it'),
('coordinator', 2, 'table, I.10.VIII', [('Recapitulation of what has been said above.', 'Recapitulation of the things said above.')], 'with the head in 0064'),
('coordinator', 103, 'head II.5.III', [('*What the mystery of the aforesaid things is.*', '*What the mystery of the things said above is.*')], '*supradictorum*: "the things said above"; table in 0075 with it'),
('coordinator', 75, 'table, II.5.III', [('What the mystery of the aforesaid things is.', 'What the mystery of the things said above is.')], 'with the head in 0103'),
]
NO = [
('A', 4, '186C', '*similiter* (guess *simul*): no marker; the sum is plain as printed'),
('A', 5, '187C', '*ante vos* (guess *ante nos*): no marker; construes as printed'),
('A', 12, '207C', '*nec in suo statu deseruit* (guess *nec suum statum deseruit*): possible only'),
('A', 17, '221C-D', '*quod locum mutat* (guess *non mutat*): the *nec* can cover the clause; the reader yields'),
('A', 29, '254B', '*ceperunt* (guess *coeperunt*): possible only'),
('C', 91, '415A', '*regnum claritatis* (guess *charitatis*): possible only'),
('C', 95, '424C', '*Considerant* (guess *Considerent*): Ivo has *Attendat*; no marker'),
('C', 96, '425A', '*aut sacris* (guess *haud*): withdrawn, the longer reading of the marker is Isidore word for word; marker stays'),
('C', 99, '431D', '*in sacrificio et sacrificiis* (guess *in sacrario*): Isidore reads otherwise; possible only'),
('C', 112, '464A-B', '*Quomodo? Mortalis non dabatur* (stop only): Werner has *immortalis*; marker stays'),
('C', 122, '489A', '*aliud magnum est* (guess *magnum malum*): possible only'),
('C', 123, '496B', '*Sive igitur hoc modo* (guess *hoc sive illo modo*): no marker; "even" is out of the English'),
('C', 130, '515A', '*sive frater et soror* (guess genitives): withdrawn, Bede and the *Decretum* have the nominatives; text stays'),
('C', 131, '517A', '*Non potest* as a question: withdrawn, Ivo reads *Nam potest*; marker stays'),
('D', 135, '527C', '*effectus mentis* (guess *affectus*): Werner has *effectus* too; no marker'),
('D', 147, '556A', '*cessare tamen potuisses* (guess *non potuisses*): no *non* in Werner; no marker'),
('D', 162, '589C, paragraph *Si viventis*', 'under the head "Augustine" but by its manner Gregory (*Dialogi* IV.29): no `[ed:]`; the About warns the reader'),
('D', 166, '602D', '*aut non potius* (*Enchiridion* *ac non potius*): small, no marker'),
('D', 169, '609B', '*ut dixit* (City and Julian *ut dixi*): small, no marker'),
('B', 53, '316B', '*totum quod regeretur* (guess *alterum*): possible only'),
('B', 80, '381B', '*nihil gratiae aequale* (guess *gratia*): Werner has *gratiae* too; no marker'),
]
def rd(p): return open(p, encoding='utf-8').read()
def main():
    stint = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'translate/victorine-c5/STINTS.tsv')), delimiter='\t'):
        for c in r['chunks'].split(','): stint[int(c)] = r['stint']
    T, log, bad = {}, {}, 0
    M = r'\[\d{4}[A-D]?\]|\[n:[^\]]*\]'
    for rdr, n, col, reps, note in F:
        s = T.get(n) or rd('%s/%04d.md' % (E, n)); la = rd('%s/%04d.md' % (L, n)); la = la[la.index('\n---\n', 4):]
        i = s.index('\n---\n', 4)
        for a, b in reps:
            c = s[i:].count(a)
            if c != 1: bad += 1; print('FOUND %d TIMES %04d %s: %s' % (c, n, col, a[:90])); continue
            if re.findall(M, a) != re.findall(M, b): bad += 1; print('MARKS', n, col)
            for p in re.findall(r'\[cj: \*([^*]+)\*', b):
                k = la.count(p)
                if k != 1: print('printed words %d times in Latin %04d: %s' % (k, n, p)); bad += not k
            s = s[:i] + s[i:].replace(a, b)
        T[n] = s
        short = lambda t: t if len(t) < 95 else t[:60].rsplit(' ', 1)[0] + ' ... ' + t[-28:].split(' ', 1)[1]
        log.setdefault(stint[n], []).append((n, '- **%04d, %s** (%s): %s. %s' % (n, col, rdr if rdr == 'coordinator' else 'reader ' + rdr, note, ' · '.join('"%s" > "%s"' % (short(a), short(b)) for a, b in reps))))
    for rdr, n, col, note in NO: log.setdefault(stint[n], []).append((n, '- **%04d, %s** (reader %s), NOT CHANGED, crux only: %s.' % (n, col, rdr, note)))
    tot = 0
    for n in range(173):
        s = T.get(n) or rd('%s/%04d.md' % (E, n)); i = s.index('\n---\n', 4)
        b, k = re.subn(r'\b([Aa])fterward\b', r'\1fterwards', s[i:])
        if k: tot += k; T[n] = s[:i] + b; log.setdefault(stint[n], []).append((n, '- **%04d** (coordinator): "afterward" > "afterwards", %d.' % (n, k)))
    print('%d findings, %d replacements, %d chunks, %d "afterwards", %d faults' % (len(F), sum(len(x[3]) for x in F), len(T), tot, bad))
    print({r: sum(x[0] == r for x in F) for r in ('A', 'B', 'C', 'D', 'coordinator')})
    if '--apply' not in sys.argv or bad: return bad
    paths = {st: '%s/cruces-%s.md' % (E, st) for st in log}
    for p in paths.values():
        if HEAD in rd(p): sys.exit('already logged: ' + p)
    for n, s in T.items():
        with open('%s/%04d.md' % (E, n), 'w', encoding='utf-8') as f: f.write(s)
    for st, ls in log.items():
        s = rd(paths[st]).rstrip('\n') + '\n\n' + HEAD + '\nThe coordinator\'s rulings (`translate/victorine-c5/BLIND-RULINGS.md`) on the independent readers A-D, over what stands above.\n' + '\n'.join(l for _, l in sorted(ls, key=lambda x: x[0])) + '\n'
        with open(paths[st], 'w', encoding='utf-8') as f: f.write(s)
if __name__ == '__main__': sys.exit(main())
