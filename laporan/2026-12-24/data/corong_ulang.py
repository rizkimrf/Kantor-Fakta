"""Corong & uji ulang dengan data penuh (akar_youtube.json 24 Des 09.52 + data/retensi). Kurva = dari yang BERTAHAN lewat detik awal (penyebut engaged views)."""
import json,glob,statistics as st
from scipy.stats import fisher_exact, spearmanr
A=json.load(open('data/akar_youtube.json'))['video']; f2v={x['folder']:v for v,x in A.items()}
def feed(x): return [b for b in x['sumber'] if b['insightTrafficSourceType']=='SHORTS'][0]
K={}
for p in glob.glob('data/retensi/*.json'):
    d=json.load(open(p)); kur=d.get('kurva') or d.get('titik') or []
    if d.get('jenis')!='organik' or not kur: continue
    K[d['folder']]=(d['durasi'],kur)
for v,x in A.items():
    if x.get('kurva') and x['folder'] not in K:
        dur=x['averageViewDuration']/x['averageViewPercentage']*100; K[x['folder']]=(dur,[(b['elapsedVideoTimeRatio'],b['audienceWatchRatio']) for b in x['kurva']])
def di(dur,k,s):
    q=[(a if isinstance(a,(list,tuple)) else (a.get('t') or a.get('rasio') or a.get('elapsedVideoTimeRatio'),a.get('n') or a.get('audienceWatchRatio') or a.get('nonton'))) for a in k]; r=s/dur
    return min(q,key=lambda z:abs(z[0]-r))[1]
T=[1,3,5,8,10,12,15,20,30,40]
print('kurva',len(K)); 
for nm,cek in (('fakta',lambda f:f<'2026-12-08' and 'eskalator' not in f),('horor',lambda f:f>='2026-12-08'),('eskalator',lambda f:'eskalator' in f),('P1',lambda f:'p1-' in f),('P2',lambda f:'p2-' in f)):
    G=[(f,)+K[f] for f in K if cek(f)]
    if G: print(f'{nm:10}',len(G),' '.join(f"{s}s:{100*st.median(di(d,k,s) for _,d,k in G if s<d):.0f}" for s in T))
