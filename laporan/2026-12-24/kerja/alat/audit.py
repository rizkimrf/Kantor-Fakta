"""audit gerak per bidikan: python audit.py folder keluar_awalan  -> tabel + lembar bingkai"""
import sys,json,cv2,numpy as np,math
F,out=sys.argv[1],sys.argv[2]
J=json.load(open(F+'/_kerja/linimasa_hasil.json')); A=J['adegan']; D=J['durasi']
for i_,s_ in enumerate(A): s_['b']=A[i_+1]['a'] if i_+1<len(A) else D
for s_ in A: s_['gerak']=s_.get('gerak','')
naskah=[]
K=json.load(open(F+'/audio/waktu_kata.json'))['kata']; LIN=json.load(open(F+'/linimasa.json'))
baris=J['baris']; kt=[]; i=0
import re
nl=[re.sub(r'\[[^\]]*\]\s*','',b) for b in open(F+'/naskah_suara.txt').read().split('\n') if b.strip()]
for b,t in zip(baris,nl):
    for w,x in zip(t.split(),b['kw']): kt.append((b['mulai']+(x[0] if isinstance(x,list) else x),w))
cap=cv2.VideoCapture(F+'/final.mp4'); fps=cap.get(5); fr=[]
kecil=[]
while True:
    ok,im=cap.read()
    if not ok: break
    kecil.append(cv2.GaussianBlur(cv2.cvtColor(cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY),(5,5),0))
    fr.append(cv2.resize(im,(198,352),interpolation=cv2.INTER_AREA))
cap.release(); N=len(fr)
d=[0]+[float(np.abs(kecil[k].astype(np.int16)-kecil[k-1]).mean()) for k in range(1,N)]
baris_g=[]; print('no  dtk        lama  gerak  | rata  p95  %beku  lonjak | adegan | narasi')
for n,s in enumerate(A):
    a=max(0,int(round(s['a']*fps))); b=min(N,int(round(min(s['b'],D)*fps)))
    if b-a<2: continue
    x=np.array(d[a+1:b]) if b>a+1 else np.array([0])
    med=np.median(x); lon=[round((a+1+k)/fps,2) for k in range(1,len(x)-1) if x[k]>max(1.2,4*med) and x[k]>2.5*max(x[k-1],x[k+1],.05)]
    teks=' '.join(w for t,w in kt if s['a']-.05<=t<s['b']-.05)
    print('%2d %5.1f-%5.1f %4.1f  %-7s| %4.2f %4.2f  %3d%%  %s | %s | %s'%(n,s['a'],min(s['b'],D),min(s['b'],D)-s['a'],s['gerak'],x.mean(),np.percentile(x,95),int((x<.12).mean()*100),lon[:4] or '-',s['n'],teks))
    P=[a+int((b-1-a)*q) for q in (.02,.25,.5,.75,.98)]
    strip=np.hstack([fr[min(N-1,p)] for p in P]); 
    bar=np.zeros((30,strip.shape[1],3),np.uint8); cv2.putText(bar,f'{n} {s["n"]} {s["a"]:.1f}-{min(s["b"],D):.1f} {s["gerak"]} | {teks[:88]}'.encode('ascii','ignore').decode(),(4,20),0,.43,(0,255,255),1)
    baris_g.append(np.vstack([bar,strip]))
k=2; per=8
for g in range(0,len(baris_g),per):
    B=baris_g[g:g+per]
    while len(B)%k: B.append(np.zeros_like(B[0]))
    im=np.vstack([np.hstack(B[i:i+k]) for i in range(0,len(B),k)])
    cv2.imwrite(f'{out}_{g//per}.jpg',im,[1,80]); print(f'{out}_{g//per}.jpg',im.shape)
