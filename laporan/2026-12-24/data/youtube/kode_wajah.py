# penilaian buta (urutan acak, tanpa angka views): S siluet/tanpa wajah, K tokoh kecil/wajah tak terbaca, F wajah tokoh jelas, R orang nyata, N tanpa tokoh
import json,numpy as np
from collections import Counter
from scipy.stats import fisher_exact
S={3,13,19,37,45,47,63,67,70,84,85,90,94,103,112,121,123,160,163}
K={8,22,25,35,42,51,62,69,73,77,82,88,107,119,124,146,154,159,162,164,170,174,178}
N={15,49,92,118,127}; Rr={2,24,46,72,98,101,116,117,132,147,155,166}
I=json.load(open('buta_urut.json')); W={r['id']:r for r in json.load(open('warna.json'))}; D=[]
for n,i in enumerate(I):
    r=W[i]; D.append(dict(r,kode='S' if n in S else 'K' if n in K else 'N' if n in N else 'R' if n in Rr else 'F',ks='Kok Sepi' in r['c'],menang=r['v']>=5000))
json.dump([{k:d[k] for k in ('id','kode','v','c','terang')} for d in D],open('kode_wajah.json','w'))
for nm,G in (('semua',D),('tanpa Kok Sepi',[d for d in D if not d['ks']])):
    print(nm,len(G))
    for k in 'FRKSN':
        g=[d for d in G if d['kode']==k]
        if g: print(f"  {k}: n {len(g)} menang {sum(d['menang'] for d in g)} = {100*np.mean([d['menang'] for d in g]):.0f}% | median terang {np.median([d['terang'] for d in g]):.0f}")
    a=[d for d in G if d['kode'] in 'FR']; b=[d for d in G if d['kode'] in 'SK']; t=[[sum(d['menang'] for d in a),sum(not d['menang'] for d in a)],[sum(d['menang'] for d in b),sum(not d['menang'] for d in b)]]; print('  wajah jelas vs siluet/kecil',t,'p',round(fisher_exact(t)[1],4))
    s=[d for d in G if d['kode']=='S']; f=[d for d in G if d['kode']=='F']; t=[[sum(d['menang'] for d in f),sum(not d['menang'] for d in f)],[sum(d['menang'] for d in s),sum(not d['menang'] for d in s)]]; print('  wajah kartun vs siluet murni',t,'p',round(fisher_exact(t)[1],4))
    # di dalam kelompok wajah jelas, apakah terang masih berpengaruh?
    x=[d for d in G if d['kode']=='F']; hi=[d for d in x if d['terang']>=26]; lo=[d for d in x if d['terang']<20]; print('  F terang>=26:',len(hi),f"{100*np.mean([d['menang'] for d in hi]):.0f}%",'| F terang<20:',len(lo),f"{100*np.mean([d['menang'] for d in lo]):.0f}%")
print('siluet yang menang:',[(d['v'],d['c'],d['j'][:50]) for d in D if d['kode']=='S' and d['menang']])
