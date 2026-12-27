import re
F='translate/palestine-p1/hesychius/'
R={1:[
("the evangelists, being opposed in nothing, recorded","the evangelists, in nothing contradicting one another, recorded"),
("having once given his decision, did","having once given sentence, did"),
("[^24]: T. Migne prints only these opening words; the \"etc.\" (κ. τ. λ.) is his. The rest of the sermon is not in this volume at this place.",
 "[^24]: T. Migne prints only these opening words, and explains his \"etc.\" (κ. τ. λ.) in a note at the top of the next page: \"This homily, which Combefis published from an old royal codex in volume I of the *Auctarium novum*, pp. 743-774, and the greatest part of which has come out under the name of Severus of Antioch in Gallandi's *Bibliotheca*, vol. XI, p. 221, may be read among the works of holy Gregory of Nyssa in this *Patrologia*, vol. XLVI, pp. 627-652.\" The note stands just above sermon IV, but it is about this one: the same opening words are printed in vol. XLVI at that place."),
],2:[
("in the bearing of ploughlands, of a ploughland till then untilled putting forth an ear of corn in flower, or of a land unplanted sprouting a cluster of grapes, wine without a vine, or a river going forth without a spring?",
 "among all that ploughlands bear, of a field never yet tilled that flowered into an ear of corn, or of land unplanted that sprouted a cluster of grapes, of wine without a vine, or of a river going forth without a spring?"),
("that they cry out shamelessly to his face:","that in the passage now before us they cry out to him shamelessly:"),
("O the unveiled talk of the robbers!","O the unveiled babbling of the robbers!"),
("a mind that so ignores its own good?","a mind so thankless?"),
("unroll the pages that lie with thee; and do not turn away from mere Peter, nor from Paul, the evangelists.[^26]","unroll the pages that lie with thee; not so much as bare Peter, nor Paul; be quit of the evangelists.[^26]"),
("«Mother Sion, a man shall say; and a man was born in her, and the Most High himself founded her.»","«Mother Sion shall say: A man; and a man was born in her, and the Most High himself founded her.»"),
("Were not all who proclaimed the things about him beforehand, were they not children","All who proclaimed the things about him beforehand, were they not children"),
("ἀφοσίωσαι is to put a thing away as if with religious dread; the Latin has \"do not lightly abhor the holy men Peter or Paul, the evangelists\".",
 "The preacher grants that the Christian writers need not be read, and turns to Moses. ἀφοσίωσαι is to discharge oneself of a thing, or to put it away as if with religious dread; the Latin takes it the other way, \"do not lightly abhor the holy men Peter or Paul, the evangelists\"."),
("Translated as Migne points it.","Migne has a stop after \"shall say\", so that Mother Sion herself is the speaker; the usual division is \"‹Mother Sion›, a man shall say\"."),
],3:[
("but the flower that is from the rod of Jesse it presents purely to the race of men, and purely, tilled in thee","but the garden presents to the race of men, purely and purely again, the flower that is from the rod of Jesse, tilled in thee"),
("conceive beside the law of nature","conceive beyond the law of nature"),
("seeing these things, rightly cried out beforehand","seeing these things, just now cried out beforehand"),
],4:[
("a pair of rational turtledoves, Simeon and Anna.","a pair of rational turtledoves in Simeon and Anna."),
("he offered the pair in, or by, Simeon and Anna.","as printed, he offered the pair \"to\", or \"in\", Simeon and Anna."),
("not subscribing to him now as a prophet, now as the redeemer of Israel,[^39] and undergoing","marking him down now as a prophet, now not as the redeemer of Israel,[^39] and undergoing"),
("who was a prophet»,","who was a man, a prophet»,"),
("besides this he was just, but devout too; but he was seeking consolation for Israel too; but the Holy Spirit was upon him too; but it had been revealed to him too that","besides this he was just, and devout as well; and more, he was seeking consolation for Israel; and more, the Holy Spirit was upon him; and more, it had been revealed to him that"),
],5:[("thou hast had the sacrifice accepted;","thou hast received the sacrifice;")],
6:[
("now the multitude of the signs, now the wealth in the words of grace, as it was confessed.[^2]","acknowledged now in the multitude of the signs, now in the wealth of the words of grace.[^2]"),
("the participle has no noun to agree with in the Greek.","\"acknowledged\", of the help from Christ; the rest of the clause hangs loosely on it."),
("the Jewish gang","the Jewish faction"),
("wrought by him and in him.","wrought by him and upon him."),
("And how should our whole life waste away by conscience, and we see supping with us the demons that are called blood-loving?","And how are we to bear that our whole life should waste away in the pangs of conscience, and that we should see at supper with us the demons that are called blood-loving?"),
("\"how [should we bear]\" is to be understood","\"are we to bear\" is supplied"),
],7:[
("it was letting go by the charge against the Jewish war on God.","it was begging off from the charge of the Jewish war on God."),
("perhaps the \"not\" before \"stand under\" is meant to carry on: \"nor did it let go by\".","the English takes the verb with \"begged off\" just above: night wants no share in the charge."),
("when she brought thee myrrh?","when she brought thee ointment?"),
("anointed it with costly myrrh,","anointed it with costly ointments,"),
]}
B=r'(?: ?\[b: .\] ?| )'
for n,L in R.items():
    p=F+f'hs-00{n}.en.md'; s=open(p).read()
    for a,b in L:
        if s.count(a)==1: s=s.replace(a,b); continue
        rx=re.compile(B.join(re.escape(w) for w in a.split(' '))); m=rx.findall(s)
        print('CHECK',n,s.count(a),len(m),a[:60],m[:1])
        if len(m)==1:
            band=re.search(r'\[b: .\]',m[0]).group(0); s=s.replace(m[0],band+' '+b)
    open(p,'w').write(s)
p=F+'hs-002.en.md'; s=open(p).read()
i=s.index('[^1]: T. '); j=s.index('\n',i)
s=s[:i]+'[^1]: T. Migne\'s note above the title: "Picus translated it; Ducaeus published it, supplement of the *Bibliotheca Patrum*, vol. II, p. 417." The longer note printed above that one, on Severus of Antioch and Gregory of Nyssa, belongs to sermon III.'+s[j:]
open(p,'w').write(s)
