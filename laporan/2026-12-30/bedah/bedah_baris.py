"""Kurva penonton dicocokkan dengan TUGAS tiap baris naskah (Cerita 8, 9, 11-14). Sumber: tangkapan layar YouTube Studio Bos 30 Des + kurva API."""
import pickle,json,numpy as np,glob,re
K=pickle.load(open('/tmp/K.pkl','rb')); C={}
for k,(xs,ys,L,d,_) in K.items():
    L=[l for l in L if l>1300][-4:]; ok=ys>1300; xs,ys=xs[ok],ys[ok]; a,b=np.polyfit(L,[100,66.7,33.3,0],1); x0,x1=xs.min(),xs.max()
    X=np.arange(x0,x1+1); Y=np.array([a*ys[xs==x].mean()+b if (xs==x).any() else np.nan for x in X]); C[k]=((X-x0)/(x1-x0)*d,Y,d)
api=json.load(open('laporan/2026-12-30/bedah/kurva_c11_c12.json')); C['c12']=(np.arange(1,101)/100*53,np.array(api['c12']['kurva'])*100,53)
at=lambda k,s:float(np.interp(s,C[k][0],C[k][1]))
print('uji C11 gambar vs API',[(s,round(at('c11',s)),round(100*api['c11']['kurva'][max(0,round(s/49*100)-1)])) for s in (3,5,10,20,30,40,48)])
P=dict(c08='laporan/2026-12-25/naskah/c08',c09='laporan/2026-12-25/naskah/c09',**{f'c{i}':f'laporan/2026-12-26/naskah/c{i}' for i in (11,12,13,14)}); T={}
for k,p in P.items():
    R=json.load(open(p+'/_kerja/rencana.json')); L=json.load(open(p+'/linimasa.json')); f=[b['adegan'] for b in L['baris']]; A=[];i=0
    for x in f:
        s=next(j for j in range(i,len(R['seg'])) if R['seg'][j]['n']==x); A.append(R['seg'][s]['a']); i=s+1
    A.append(R['nf']/R['fps']); t=[l.split(': ',1) for l in open(p+'/naskah_suara.txt').read().strip().split('\n')]; print('\n##',k)
    T[k]=[]
    for n,(a,b,(w,q)) in enumerate(zip(A,A[1:],t),1):
        va,vb=at(k,a),at(k,min(b,C[k][2])); T[k].append((n,a,b,va,vb)); print('%2d %5.1f-%5.1f %4.0f->%3.0f  -%4.1f (%.2f%%/dtk) %s: %s'%(n,a,b,va,vb,va-vb,100*(1-(vb/va)**(1/(b-a))),w,re.sub(r'\[.*?\] ','',q)[:80]))
print('\nringkas per tugas (C11-C14, kerangka sama 12-13 baris)')
N={k:len(T[k]) for k in T}; print(N)
json.dump({k:[[round(float(z),1) for z in r] for r in v] for k,v in T.items()},open('laporan/2026-12-30/bedah/kehilangan_per_baris.json','w'))
for k in ('c05','c07','panjang'): print(k,[(s,round(at(k,s))) for s in ((1,3,5,8,10,15,20,30,45,60,C[k][2]-1) if k!='panjang' else (2,5,10,20,30,45,60,90,120,180,300,420,500,528))])
