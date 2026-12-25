import sys,csv
p=int(sys.argv[1])
for r in csv.DictReader(open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-b5/sweep-data/flags-raw.tsv'),delimiter='\t'):
    c=int(r['col'][:4]); pg=c if c%2 else c-1
    if pg==p: print(r['id'],r['col'],r['type'],'TEI=',r['tei'],'| alt=',r['alt'],'| g135',r['g135'],'| g37',r['g37'],'| u175',r['u175'],'| uv',r['uv175'])
