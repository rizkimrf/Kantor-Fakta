import sys,json,statistics as st,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); from tabel_induk import T,K,R
import numpy as np
def rk(v): a=np.array(v,float); o=a.argsort(); r=np.empty(len(a)); r[o]=np.arange(len(a)); 
def peringkat(v):
    a=np.array(v,float); s=sorted(a); return np.array([ (s.index(x)+len(s)-1-s[::-1].index(x))/2 for x in a])
def rho(p,q,d=T,b=4000):
    z=[(r[p],r[q]) for r in d if r[p] is not None and r[q] is not None]; x,y=peringkat([a for a,_ in z]),peringkat([b for _,b in z]); c=np.corrcoef(x,y)[0,1]; rng=np.random.default_rng(1); pv=np.mean([abs(np.corrcoef(rng.permutation(x),y)[0,1])>=abs(c) for _ in range(b)]); return f'{p} ~ {q}: rho {c:+.2f} (n={len(z)}, p={pv:.3f})'
med=lambda v: round(st.median(v),1) if v else None
print('JUMLAH',len(T),'total',sum(r['total'] for r in T),'yt',sum(r['yt'] for r in T),'tt',sum(r['tt'] or 0 for r in T),'igfb',sum(r['igfb'] or 0 for r in T))
for b in ('Siaran','Noir','Kertas panjang','Kertas pendek'):
    g=[r for r in T if r['bentuk']==b and r['id']!='C17']; f=lambda q:[r[q] for r in g if r[q] is not None]
    an=[r for r in g if r['yt_analitik']]; print(b,len(g),'| yt',med(f('yt')),'tetap',med(f('tetap')),'ditonton',med(f('ditonton')),'subs/1000',round(sum(r['yt_subs'] for r in an)/sum(r['yt_analitik'] for r in an)*1000,2),'suka/1000',round(sum(r['yt_suka'] for r in g)/sum(r['yt'] for r in g)*1000,1),'| tt',med(f('tt')),'rata%',med([r['tt_rata']/r['durasi']*100 for r in g if r['tt_rata']]),'tamat%',med([x*100 for x in f('tt_tamat')]),'| igfb',med(f('igfb')),'n',len(f('igfb')),'| total',med(f('total')))
H=[r for r in T]
for p,q in (('yt','tetap'),('yt','ditonton'),('yt','yt_suka'),('tt','tt_tamat'),('tt','tt_rata'),('igfb','ig_lewati'),('ig','ig_lewati'),('yt','tt'),('yt','igfb'),('tt','igfb'),('tetap','igfb'),('ditonton','igfb'),('tetap','ig_lewati')): print(rho(p,q))
Ker=[r for r in T if r['bentuk'].startswith('Kertas') and r['id']!='C17']; print('--- gaya kertas saja')
for p,q in (('yt','tetap'),('yt','ditonton'),('tt','tt_tamat'),('igfb','tetap'),('yt','tt'),('yt','igfb'),('tt','igfb')): print(rho(p,q,Ker))
# unggahan pertama vs kedua di hari yang sama
from collections import defaultdict
G=defaultdict(list); [G[r['tayang'][:10]].append(r) for r in T]; a=[];b=[]
for h,l in sorted(G.items()):
    l.sort(key=lambda r:r['tayang'])
    if len(l)==2: a.append(l[0]); b.append(l[1]); print(h,[(r['id'],r['tayang'][11:],r['yt'],r['tt'],r['igfb']) for r in l])
print('pertama median',med([r['yt'] for r in a]),'kedua',med([r['yt'] for r in b]),'jumlah',sum(r['yt'] for r in a),sum(r['yt'] for r in b),'pertama menang',sum(x['yt']>y['yt'] for x,y in zip(a,b)),'dari',len(a)); s=[l[0]['yt'] for l in G.values() if len(l)==1]; print('hari satu unggahan',med(s),len(s))
