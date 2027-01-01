"""galeri adegan: python galeri.py <folder cerita> <keluaran.jpg> [nama adegan ...]  (dua waktu per adegan)"""
import sys,importlib.util,cv2,numpy as np,time,json
from pathlib import Path
A=Path(sys.argv[1]); sp=importlib.util.spec_from_file_location('adegan',A/'adegan.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
class M_:
    def __init__(s,f): s.f=f
    def m(s,n): return .45 if int(s.f/6)%2 else .1
names=sys.argv[3:] or list(m.ADEGAN); L=[]
P={'dua':.7,'nak':1.1,'daeng':.9,'rara':1.1,'hilang':1.1,'duduk':1.2}
PX=json.loads((A/'p_uji.json').read_text()) if (A/'p_uji.json').exists() else {}
for n in names:
    T=2.0; t0=time.time()
    try: R=[m.sampul()] if n=='sampul' else [m.ADEGAN[n](u,T,{**P,**PX.get(n,{})},M_(int(u*60))) for u in (.05,1.3,1.95)]
    except Exception as e:
        import traceback; traceback.print_exc(); print('GAGAL',n,e); continue
    for im in R: q=cv2.resize(im,(270,480),interpolation=3); cv2.putText(q,n,(6,20),0,.55,(0,0,0),3); cv2.putText(q,n,(6,20),0,.55,(255,255,255),1); L.append(q)
    print(n,round((time.time()-t0)/3,2),end=' | ',flush=True)
K=9; L+=[np.zeros_like(L[0])]*((-len(L))%K); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+K]) for i in range(0,len(L),K)]),[1,86])
