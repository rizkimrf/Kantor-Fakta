"""Apakah susunan bingkai pertama menjelaskan ramai tidaknya cerita gaya kertas? Ukuran objektif: (1) pasfoto = wajah hantu tegak menghadap depan di tengah; (2) kemiripan piksel dengan semua bingkai pertama sebelumnya."""
import sys,cv2,numpy as np,itertools
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/'laporan/2027-01-01')); from tabel_induk import T
P={'C5':'laporan/2026-12-24/kerja/v5/k05/final.mp4','C6':'laporan/2026-12-24/kerja/v5/k06/final.mp4','C7':'laporan/2026-12-24/kerja/v5/k07/final.mp4',**{f'C{i}':f'laporan/2026-12-25/naskah/c{i:02d}/acuan/f00000.jpg' for i in (8,9,10)},**{f'C{i}':f'laporan/2026-12-26/naskah/c{i}/acuan/f00000.jpg' for i in range(11,17)},'C17':'laporan/2026-12-27/naskah/c17/acuan/f00000.jpg'}
S={'C5':'orang+hantu','C6':'orang+hantu','C7':'orang+hantu','C12':'rebah','C13':'rebah'}
def baca(i):
    f=R/P[i]
    if f.suffix=='.mp4': c=cv2.VideoCapture(str(f)); ok,im=c.read()
    else: im=cv2.imread(str(f))
    return im
L=sorted([r for r in T if r['id'] in P],key=lambda r:r['tayang']); G=[]
for r in L:
    im=baca(r['id']); r['im']=im; g=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(36,64),interpolation=cv2.INTER_AREA).astype(float)[4:46]; g=(g-g.mean())/g.std(); G.append(g)
    r['susunan']=S.get(r['id'],'pasfoto'); r['mirip']=max([float((g*h).mean()) for h in G[:-1]],default=None); r['luar']=(r['tt'] or 0)+(r['igfb'] or 0)
if __name__=='__main__':
    for r in L: print(r['id'],r['tayang'],r['susunan'],'mirip terdekat',None if r['mirip'] is None else round(r['mirip'],2),'| luar YouTube',r['luar'],'| YT',r['yt'],'| total',r['total'],'| lewati',r['ig_lewati'])
    M=[r for r in L if r['id']!='C17']
    def uji(q,A):
        s=sorted(M,key=lambda r:-r[q]); rk={r['id']:i+1 for i,r in enumerate(s)}; a=sum(rk[i] for i in A); n=len(A); c=sum(1 for z in itertools.combinations(range(1,len(M)+1),n) if sum(z)<=a); t=sum(1 for _ in itertools.combinations(range(1,len(M)+1),n)); return a,round(c/t,4)
    A=[r['id'] for r in M if r['susunan']!='pasfoto']; B=[r['id'] for r in M if r['susunan']=='pasfoto']; m=lambda q,I: float(np.median([r[q] for r in M if r['id'] in I]))
    print('bukan pasfoto',A,'median luar YT',m('luar',A),'total',m('total',A),'YT',m('yt',A)); print('pasfoto',B,'median luar YT',m('luar',B),'total',m('total',B),'YT',m('yt',B)); print('peluang kebetulan: luar YT',uji('luar',A),'total',uji('total',A))
    z=[(r['mirip'],r['luar']) for r in M if r['mirip'] is not None]; rx=np.argsort(np.argsort([a for a,_ in z])); ry=np.argsort(np.argsort([b for _,b in z])); c=np.corrcoef(rx,ry)[0,1]; rng=np.random.default_rng(0); print('kemiripan ~ tayangan luar YT: rho',round(c,2),'n',len(z),'p',np.mean([np.corrcoef(rng.permutation(rx),ry)[0,1]<=c for _ in range(20000)]))
