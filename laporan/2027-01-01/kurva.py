import json,sys,statistics as st,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/'laporan/2027-01-01')); from tabel_induk import T,K
y={k['id']:k['yt'] for k in K}; C={}
for r in T:
    f=R/f"data/retensi/{y[r['id']]}.json"
    if f.exists():
        q=json.load(open(f)); x=np.array([a for a,_,_ in q['titik']])*q['durasi']; v=np.array([b for _,b,_ in q['titik']]); C[r['id']]=(r['bentuk'],q['durasi'],x,v,q)
S=[1,3,5,7,10,15,20,25,30,35,40,45,50,60]
def di(c,s): b,d,x,v,q=c; return float(np.interp(s,x,v)) if s<=d*.985 else None
if __name__=='__main__':
    print('detik',S)
    for b in ('Siaran','Noir','Kertas panjang','Kertas pendek'):
        g=[c for c in C.values() if c[0]==b]; print(b,len(g),[round(100*st.median([z for z in (di(c,s) for c in g) if z is not None])) if any(di(c,s) is not None for c in g) else None for s in S],'akhir',round(100*st.median([c[3][-3] for c in g])))
    print('rasio 5->10 dan 10->30')
    for i,c in C.items(): print(i,c[0],'5s',round(100*di(c,5)),'10s',round(100*di(c,10)),'5→10',round(100*di(c,10)/di(c,5)),'10→30',round(100*di(c,30)/di(c,10)),'30→akhir',round(100*c[3][-3]/di(c,30)),'| bocor:',[(round(q['detik'],1),q['turun_poin'],q['kalimat'][:58]) for q in sorted(c[4]['bocor'],key=lambda q:-q['turun_poin'])[:3]])
