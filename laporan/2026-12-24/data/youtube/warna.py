# ukuran gambar otomatis: terang, warna, kontras, luas gelap, dari 3 bingkai (25/50/75%) tiap video
import json,os,numpy as np,cv2
from scipy.stats import spearmanr,mannwhitneyu
S=[s for s in json.load(open('semua.json')) if s['umur'] and 20<=s['umur']<=24*35]; R=[]
for s in S:
    F=[]
    for n in ('oar1','oar2','oar3'):
        f=f"oar/{s['id']}_{n}.jpg"
        if not os.path.exists(f): continue
        im=cv2.imread(f)
        if im is None: continue
        im=cv2.resize(im,(108,192),interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB)[:,:,0].astype(float)/2.55
        b,g,r=[im[:,:,i].astype(float) for i in range(3)]; rg=r-g; yb=.5*(r+g)-b
        F.append(dict(terang=L.mean(),gelap=(L<15).mean()*100,sangat_terang=(L>60).mean()*100,kontras=L.std(),warna=np.hypot(rg.std(),yb.std())+.3*np.hypot(rg.mean(),yb.mean()),jenuh=hsv[:,:,1].mean()/2.55,hangat=((hsv[:,:,0]<25)&(hsv[:,:,1]>70)&(hsv[:,:,2]>70)).mean()*100))
    if F: R.append({**{k:float(np.mean([x[k] for x in F])) for k in F[0]},'f1_terang':F[0]['terang'],'id':s['id'],'v':s['v'],'c':s['c'],'d':s['d'],'umur':s['umur'],'j':s['j']})
json.dump(R,open('warna.json','w')); print(len(R))
v=np.array([r['v'] for r in R]); M=v>=5000; P=(v>=900)&(v<=1700); T=~np.array(['Kok Sepi' in r['c'] for r in R])
for k in ('terang','f1_terang','gelap','sangat_terang','kontras','warna','jenuh','hangat'):
    x=np.array([r[k] for r in R]); a=spearmanr(x,v); b=spearmanr(x[T],v[T]); u=mannwhitneyu(x[M&T],x[P&T])
    print(f"{k:14s} rho {a[0]:+.2f} p {a[1]:.3f} | tanpa Kok Sepi {b[0]:+.2f} p {b[1]:.3f} | median >=5rb {np.median(x[M&T]):.1f} vs mentok {np.median(x[P&T]):.1f} p {u[1]:.3f} (n {(M&T).sum()},{(P&T).sum()})")
