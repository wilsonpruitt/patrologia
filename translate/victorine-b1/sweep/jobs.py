copies={
 'pl196-g104':('raw/scans/pl196/patrologiaecurs104unkngoog.pdf',41,196),
 'pl196-cur':('raw/scans/pl196/w-cur196mign/patrologiaecur196mign.pdf',41,196),
 'pl196-u0196':('raw/scans/pl196/w-u0196/patrologiaecursu0196mign.pdf',45,196),
 'pl196-s262':('raw/scans/pl196/w-s262/patrologiaecurs262unkngoog.pdf',127,196),
 'pl175-g135':('raw/scans/pl175/patrologiaecurs135migngoog.pdf',167,175),
 'pl175-g37':('raw/scans/pl175/patrologiaecurs37unkngoog.pdf',171,175),
 'pl176-g05':('raw/scans/pl176/patrologiaecurs05migngoog.pdf',23,176),
 'pl176-u0176':('raw/scans/pl176/patrologiaecursu0176mign.pdf',13,176),
 'pl176-u176':('raw/scans/pl176/patrologiaecursu176mign.pdf',17,176),
}
cols={196:list(range(1159,1178,2))+list(range(1191,1224,2)),
      175:list(range(405,414,2)),
      176:list(range(951,976,2))+list(range(987,998,2))}
for name,(pdf,K,t) in copies.items():
    for c in cols[t]:
        print(name,pdf,(c+K)//2,c)
