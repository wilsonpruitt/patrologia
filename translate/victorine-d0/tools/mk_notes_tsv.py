import re,html,json
D='/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/'
P='/Users/wilsonpruitt/patrologia/'
t=open(P+'sources/pl/tei/11101.xml',encoding='utf-8').read(); b=t[t.index('<body'):]
s=re.sub(r'<pb n="([^"]+)"[^>]*/>',r' @@\1@@ ',b); s=html.unescape(re.sub(r'<[^>]+>',' ',s)); s=re.sub(r'\s+',' ',s)
notes=dict(l.rstrip('\n').split('\t',1) for l in open(D+'notes_final.txt',encoding='utf-8') if l.strip())
notes['26']=notes['26'].replace('Gruulandiam','Grutlandiam'); notes['22']=notes['22'].replace('Dipnosophist.','Dipnosophost.')
A={'5':(193,'naturam videlicet humanam'),'6':(195,'in obsequio Creatoris'),'7':(195,'bona sunt corrupta'),'8':(195,'ignorantiam, vitium, infirmitatem'),'9':(195,'logica, sermocinalis'),'10':(195,'rationes probabiliter investigans'),
'11':(197,'Magnitudo mobilis materia astronomiae'),'12':(197,'corporum certis temporibus'),'13':(197,'aliarum trium instrumentum esse probatur'),'14':(197,'ut in carminibus et cantilenis'),
'15':(199,'id est rotunda'),'16':(199,'qui interpretantur vani, tractant'),'17':(199,'temperantiae patientia medetur'),'18':(199,'comprehendi comprobantur'),'19':(199,'sagmatum, matularum, et sportarum'),'20':(199,'gipso et aere'),
'21':(201,'et privata bona communia facit'),'21*':(201,'ut sunt horti, rosaria, apiaria'),'22':(201,'coquorum, et cauponum'),'22*':(201,'ut amplastra, incisio, ustio'),'23':(201,'laudes deorum cantabant'),'23*':(201,'quaeque idonea'),'24':(201,'administratio ad rusticum'),
'24*':(203,'Demosthenes rhetoricam invenisse'),'25':(203,'nomine Tages'),'26':(209,'et mari magno ab invicem dividuntur'),'27':(211,'ac pelicanum aves'),'28':(211,'a mauro, quod est nigrum, nominatur'),
'29':(213,'montes Pyrenaeos est provincia'),'30':(213,'In Africa Atlas'),'31':(213,'Bagrada in Carthagine'),'32':(213,'est Pathmos'),'33':(215,'de situ terrarum breviter expeditis, ad sequentia transeamus'),
'34':(227,'sub Ragan putatur exortum'),'35':(227,'Sicque regnum Assyriorum ad Medos translatum est'),'36':(229,'ipse Alexander regnavit, paucis expedire curabo'),'37':(231,'Illyrios et Galatas liberos esse jusserunt'),'38':(231,'cursumque ejus usque ad haec tempora paucis expedire curabo'),
'39':(233,'cujus finem inferius explicabo'),'40':(235,'Post haec finitum est regnum Sicyoniorum'),'41':(235,'Pentilus, Comethes'),'42':(235,'novem ex nobilibus civitatis'),'43':(235,'Thelectus, Alcamenes'),'44':(235,'Alexander Thelestes, Pritanis'),'45':(235,'in Persarum ditionem transiit'),
'46':(237,'cujus gesta paucis expediam'),'47':(239,'usque ad tempus Hircani pontificis, declaravi'),'47*':(269,'Quo rogante statuit memoratus Augustus')}
def PDF(odd): return (odd+11)//2 if odd<195 else (odd+15)//2
bad=0;out=['page\tcol\tnote_no\tnote_text\tanchor_words\tanchor_in_our_latin\tlayer']
for n,(odd,ph) in A.items():
    # phrase may be interrupted by pb tags: allow optional @@..@@ between words
    pat=r'\s+(?:@@\w+@@\s+)?'.join(re.escape(w) for w in ph.split())
    ms=list(re.finditer(pat,s))
    if len(ms)!=1: print('COUNT',n,len(ms),ph); bad+=1; continue
    m=ms[0]
    col=re.findall(r'@@(\w+)@@',s[:m.end()])[-1]
    after=re.match(r'\s*([.,;:?!]+)',s[m.end():]); p=after.group(1) if after else ''
    clean=re.sub(r'\s*@@\w+@@\s*',' ',m.group(0))
    if n=='47*': anchor='Quo rogante statuit (47*) memoratus Augustus'
    else: anchor=f'{clean} ({n}){p}'
    c1=int(col[:4])
    why=(f"yes - key ({n}) printed in the text after '{clean}' (TEI {col}); note printed in small type across the foot of the {odd}/{odd+1} sheet "
         f"(a54 PDF p{PDF(odd)}, corners {odd}/{odd+1}; g79 collated; enlarged, read). Our TEI has neither key nor note. Garzoni's scholium.")
    out.append('\t'.join(['p%d'%PDF(odd),col,n,notes[n],anchor,why,'cn']))
open(P+'data/plate-notes/11101.tsv','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(out)-1,'rows',bad,'bad')
