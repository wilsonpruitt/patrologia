import sys,csv
p=int(sys.argv[1])
for r in csv.DictReader(open('/Users/wilsonpruitt/patrologia/raw/scans/victorine-b7/sweep-data/flags-raw.tsv'),delimiter='\t'):
    c=int(r['col'][:4]); pg=c if c%2 else c-1
    if pg==p: print(r['id'],r['col'],r['type'],'TEI=',r['tei'],'| alt=',r['alt'],'| u',r['u0176'],'| g',r['u176'],'| c',r['g05'],'| s',r['b54'])
