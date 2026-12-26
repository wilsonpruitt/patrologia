import json,re,collections
D='/private/tmp/claude-501/s/826141793762/scratchpad/d0-setup/'
st=dict(json.load(open(D+'notes_stream2.json')))
EXP={193:['5'],195:['6','7','8','9','10'],197:['11','12','13','14'],199:['15','16','17','18','19','20'],201:['21','21*','22','22*','23','23*','24'],203:['24*','25'],209:['26'],211:['27','28'],213:['29','30','31','32'],215:['33'],227:['34','35'],229:['36'],231:['37','38'],233:['39'],235:['40','41','42','43','44','45'],237:['46'],239:['47'],269:['47*']}
pat=re.compile(r'^\(\s*\w{1,4}\*?[\).]?')
res={}
for odd,exp in EXP.items():
    toks=st.get(f'{odd}:0',[])+st.get(f'{odd}:1',[])
    cand=[i for i,t in enumerate(toks) if pat.match(t) and (i==0 or toks[i-1].endswith(('.',':',';','|',',')) or toks[i-1].startswith('an-'))]
    print(odd,len(exp),len(cand),[toks[i][:6] for i in cand])
    res[odd]=(toks,cand)
