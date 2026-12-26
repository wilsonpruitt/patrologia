#!/bin/bash
# done.sh S90 .41 "0009-0013; 2 [cj:], 1 [sic:]" "what the coordinator read and ruled"   (rows for patches in tools/<stint>.in.json, optional; notes for WORK-NOTES on stdin, optional)
cd /Users/wilsonpruitt/patrologia; F=translate/victorine-c5; s=$1
if [ -f $F/tools/$s.in.json ]; then python3 $F/tools/mkrows.py $F/tools/$s.in.json $F/tools/$s.json && python3 $F/tools/apply_rows.py $F/tools/$s.json $s | tail -1; fi
N=$(cat); [ -n "$N" ] && printf '\n## After %s (coordinator, %s)\n%s\n' "$s" "$(date +%F)" "$N" >> $F/WORK-NOTES.md
python3 - "$1" "$2" "$3" "$4" <<'P'
import sys,re
s,c,a,b=sys.argv[1:5]; p='/Users/wilsonpruitt/patrologia/translate/victorine-c5/RUN.md'; t=open(p).read()
L=t.split('\n'); i=next(k for k,l in enumerate(L) if l.startswith('| A .13')); q=L[i].split('|'); q[2]=q[2].rstrip()+f' {s} {c} '; L[i]='|'.join(q); t='\n'.join(L)
t=t.rstrip('\n')+f'\n- **{s} DONE** ({c}M; {a}). {b}\n'; open(p,'w').write(t)
print('setup+stints', round(sum(float(x) for x in re.findall(r'(?<!\d)\.\d+',L[i])),2))
P
python3 $F/tools/syncfm.py; node scripts/verify-english.mjs 11082 2>&1 | grep -v -i "missing\|no english\|not found\|VERIFY FAILED" | head -5
git add -A . ':!htr/queue'; git commit -qm "Victorine C5: $s

Co-Authored-By: Claude Code <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PcEe13JhzHiMn4G5Piqn3s"; git log --oneline -1
