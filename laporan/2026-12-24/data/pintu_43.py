"""Uji ulang pintu (tetap menonton = engagedViews/views, feed Shorts, data API penuh 24 Des 09.52) lawan 12 kata pertama, 43 video. Aturan kata, bukan penilaian."""
import json,re,pathlib,random,statistics as st
from datetime import date
d=json.load(open('data/akar_youtube.json'))['video']; R=[]
for v,x in d.items():
    p=pathlib.Path('antrean')/x['folder']/'naskah_suara.txt'
    L=[re.sub(r'\[[^\]]*\]\s*','',re.sub(r'^[A-Z ]+:\s*','',b)).strip() for b in p.read_text().splitlines() if b.strip()]
    w=re.findall(r"[\w'’-]+",' '.join(L[:3]))[:12]; t=' '.join(w).lower()
    sh=[b for b in x['sumber'] if b['insightTrafficSourceType']=='SHORTS'][0]
    kamu=bool(re.search(r"\b(kamu|dompetmu|jarimu|matamu|kepalamu|mulutmu|otakmu|sambalmu|kakimu|\w+-mu)\b",t)); tanya=False
    R.append(dict(f=x['folder'],tet=100*sh['engagedViews']/sh['views'],rata=x['averageViewPercentage'],v=sh['views'],kamu=kamu,horor=x['folder']>='2026-12-08',t=' '.join(w),tgl=date.fromisoformat(x['folder'][:10]).toordinal()))
def beda(a,b,n=20000):
    o=st.mean(a)-st.mean(b); s=a+b; c=0; random.seed(1)
    for _ in range(n): random.shuffle(s); c+=abs(st.mean(s[:len(a)])-st.mean(s[len(a):]))>=abs(o)-1e-9
    return o,c/n
F=[r for r in R if not r['horor']]; H=[r for r in R if r['horor']]
a=[r['tet'] for r in F if r['kamu']]; b=[r['tet'] for r in F if not r['kamu']]
print('FAKTA: "kamu/-mu" di 12 kata pertama',len(a),'video',round(st.mean(a),1),'| tanpa',len(b),'video',round(st.mean(b),1),'| selisih %.1f p=%.3f'%beda(a[:],b[:]))
a2=[r['rata'] for r in F if r['kamu']]; b2=[r['rata'] for r in F if not r['kamu']]
print('  rata-rata ditonton: kamu',round(st.mean(a2),1),'| tanpa',round(st.mean(b2),1),'| selisih %.1f p=%.3f'%beda(a2[:],b2[:]))
KAT={"A benda+mustahil tanpa nama":["pt-04","pt-03","m2-03","pt-09","pt-08","pt-07"],"D larangan":["p1-","p2-"],"B suasana/waktu dulu":["rk-00","pt-01","pt-02"],"C memakai nama tokoh":["pt-06","m2-02","m2-01","m2-04","pt-05","m2-05"]}
G={k:[r['tet'] for r in H if any(q in r['f'] for q in v)] for k,v in KAT.items()}
for k,v in G.items(): print('HOROR',k,'|',len(v),'video | rata-rata',round(st.mean(v),1),'| rentang',round(min(v),1),'-',round(max(v),1))
print('A lawan C: selisih %.1f p=%.3f'%beda(G["A benda+mustahil tanpa nama"][:],G["C memakai nama tokoh"][:])); print('A lawan B: selisih %.1f p=%.3f'%beda(G["A benda+mustahil tanpa nama"][:],G["B suasana/waktu dulu"][:]))
print('tanpa nama (A+B+D) lawan nama (C): selisih %.1f p=%.3f'%beda(G["A benda+mustahil tanpa nama"]+G["B suasana/waktu dulu"]+G["D larangan"],G["C memakai nama tokoh"][:]))
print('fakta',round(st.mean(r['tet'] for r in F),1),'horor',round(st.mean(r['tet'] for r in H),1))
import numpy as np
X=np.array([[1,r['horor'],r['kamu'],(r['tgl']-date(2026,11,15).toordinal())/10] for r in R],float); y=np.array([r['tet'] for r in R]); B,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); e=y-X@B; s2=e@e/(len(y)-4); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
print('regresi tetap ~ horor + kamu + tren/10 hari:',[(n,round(b,1),'±',round(1.96*q,1)) for n,b,q in zip(('dasar','horor','kamu','tren'),B,se)])
