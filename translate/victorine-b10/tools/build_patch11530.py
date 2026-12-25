"""Build data/tei-patches/11530.json (Richard, De Trinitate, PL 196). Sequential; each find matches exactly once."""
import json,xml.dom.minidom
ROOT='/Users/wilsonpruitt/patrologia/'
cur=open(ROOT+'sources/pl/tei/11530.xml',encoding='utf-8').read()
out=[];WORK="11530 Richard, De Trinitate (PL 196)"
def apply(find,repl,col,why):
    global cur
    n=cur.count(find); assert n==1,(col,find[:70],n)
    cur=cur.replace(find,repl); out.append(dict(work=WORK,col=col,find=find,replace=repl,why=why))
apply('<div1>\n        <head>PROLOGUS.</head>',
 '<div1>\n        <head>DE TRINITATE LIBRI SEX.</head>\n<p><pb n="0887C"/></p>\n</div1>\n\n<div1>\n        <head>PROLOGUS.</head>',
 '0887C','PLATE s262 p887 (u0196, g104, cur agree): full-width title block (volume-part lines RICHARDI SANCTI VICTORIS / OPERUM PARS SECUNDA. / THEOLOGICA. left out), then DE TRINITATE / LIBRI SEX., a rule, then PROLOGUS. The TEI has only the head PROLOGUS. Main title a plain head in a section of its own. NOTE: this inserts the anchor 0887C before the Prologue; the Prologue then starts with the anchor already given at its first word (see next patch).')
apply('<p>\n          <pb n="0887C"/> <hi>Justus meus','<p>\n          <hi>Justus meus','0887C','The anchor 0887C is now carried by the title section (previous patch) so that the page-top anchor is not repeated; no word touched.')
apply('<head>LIBER PRIMUS.</head>\n<div2>\n          <head>CAPUT PRIMUM. <hi>Quod rerum notitiam triplici apprehendimus modo, experiendo, ratiocinando, credendo.</hi> </head>\n<pb n="0891A"/>\n<p>',
 '<pb n="0891A"/>\n        <head>LIBER PRIMUS.</head>\n<div2>\n          <head>CAPUT PRIMUM. <hi>Quod rerum notitiam triplici apprehendimus modo, experiendo, ratiocinando, credendo.</hi> </head>\n<p>',
 '0891A','PLATE s262 p891: LIBER PRIMUS is printed at the top of the sheet, above the first line of col 891A; the TEI puts both heads before the 0891A anchor, so they fell under 0890D. Anchor moved above the heads; none lost or duplicated.')
apply('<pb n="0915B"/>\n<p>\n            <pb n="0915C"/>','<p>\n            <pb n="0915C"/>','0915B','PLATE s262 p915 (viewed): the left column prints its band letter B once (beside CAPUT XXV, upper half). Under LIBER TERTIUS the lower half opens in band C. The second 0915B anchor sits directly before 0915C with no text between: an empty repeat, removed. (The repeats 0916B, 0929D/0930D, 0947D/0948D carry text under them and stay; see SETUP RULING.)')
apply('<LACUNA>','','0919D','The TEI wraps "secundum summam illam cretionis regulam" in <LACUNA> tags. PLATE s262 p919 prints these words plainly with no gap and no brackets; "cretionis" is Migne\'s own sort (crux, not patched). Tags removed, words untouched.')
apply('</LACUNA>','','0920B','Closing tag of the same LACUNA wrapper (after "si curras per singula."); the plate prints nothing special there. Tag removed, words untouched.')
apply('audio vel\nlogo, sed','audio vel\nlego, sed','0893C','PLATE s262 893C reads "frequenter audio vel lego" (flag F044, viewed); TEI "logo" is a misread. Reprints agree.')
apply('non tamem secundum','non tamen secundum','0914B','PLATE s262 914B prints "tamen" (flag F130, viewed); TEI "tamem" is a misread.')
apply('alterum nolte, quemcunque','alterum nolle, quemcunque','0923C','PLATE s262 923C prints "alterum velle, et alterum nolle" (flag F176 at high resolution); TEI "nolte" is a misread of ll. Reprints agree.')
apply('Quid non sit necesse ubicunque','Quod non sit necesse ubicunque','0935B','PLATE s262 935B rubric VIII prints "Quod non sit necesse ubicunque sunt plures personae" (flag F243 at high resolution; reprints agree); TEI head has "Quid".')
apply('Ubi vero est processionis, ibi et principalitas','Ubi vero est principalitas processionis, ibi et principalitas','0973A','PLATE s262 973A first line: "Ubi vero est principalitas processionis, ibi et principalitas germanitatis." The TEI drops the word principalitas (1 word lost in our file, not Migne\'s). Reprints agree with the plate.')
apply('sine quod nullus','sine quo nullus','0975A','PLATE s262 975A: "sine quo nul-|lus Spiritus sanctus efficitur" (viewed at native resolution); TEI "quod" is a misread.')
apply('Verbi prosimilitudinis','Verbi pro similitudinis','0976C','PLATE s262 976C: "pro" ends one line and "similitudinis" begins the next (flag F460, viewed; reprints print two words). TEI fused them across the line break (our artefact).')
apply('Figura\npaternae substantiae. <note>(Hebr. I)</note>','Figura\npaternae substantiae <note>(Hebr. I)</note>','0986D','PLATE s262 986D (flag F510, viewed): "Figura paternae substantiae (Hebr. i), idem valet" with no full stop before the locator; the TEI had a stop. Stop removed.')
apply('primus\nhahet a semetipso','primus\nhabet a semetipso','0990C','TEI "hahet" is a non-word. Reprints u0196, g104, cur all print "habet"; s262 at 300 dpi enlarged does not plainly print h (b/h ambiguous). Patched on the reprint vote with s262 ambiguous: flagged in SETUP RULING. This is NOT a [sic:] case.')
apply('sic charitats summa exigit','sic charitas summa exigit','0919D','PLATE s262 919D (flag F157, enlarged): "sic charitas summa exigit"; TEI "charitats" is a misread. Reprints agree.')
xml.dom.minidom.parseString(cur.encode('utf-8'))
json.dump({"note":"Setup patches for 11530 De Trinitate (PL 196). Controls: s262 (1855). Sequential, each find matches once. No [sic:]/[var:] written. Anchors moved/removed as described.","patches":out},open(ROOT+'data/tei-patches/11530.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out),'patches ok; words before/after',len(open(ROOT+'sources/pl/tei/11530.xml').read().split()),len(cur.split()))
