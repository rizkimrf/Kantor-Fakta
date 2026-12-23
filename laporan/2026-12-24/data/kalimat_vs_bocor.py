"""Tiap kalimat di 45 video: berapa % penonton hilang per detik selama kalimat itu diucapkan (kurva retensi YouTube)."""
import json,glob,re,os,statistics as st,csv,sys
def nilai(T,D,det):
    p=det/D
    if p<=T[0][0]: return T[0][1]
    for i in range(1,len(T)):
        if p<=T[i][0]:
            w=(p-T[i-1][0])/(T[i][0]-T[i-1][0]);return T[i-1][1]+(T[i][1]-T[i-1][1])*w
    return T[-1][1]
out=[]
for p in sorted(glob.glob('data/retensi/*.json')):
    d=json.load(open(p)); fs=glob.glob('antrean/'+d['folder'])+glob.glob('arsip/'+d['folder'])
    if not fs: continue
    a=fs[0]+'/audio/waktu_kata.json'
    if not os.path.exists(a): continue
    K=json.load(open(a)); K=K['kata'] if isinstance(K,dict) else K
    D=d['durasi']; T=d['titik']; st_=json.load(open(fs[0]+'/status.json')); fmt=st_.get('format_resep') or st_.get('seri') or ''
    horor=d['folder'][:10]>='2026-12-08'
    sk=(D-1.2)/K[-1]['selesai']; kal=[];cur=[]
    for k in K:
        cur.append(k)
        if re.search(r'[.?!…]["”]?$',k['kata']): kal.append(cur);cur=[]
    if cur: kal.append(cur)
    for i,c in enumerate(kal):
        x,y=c[0]['mulai']*sk,c[-1]['selesai']*sk; va,vb=nilai(T,D,x),nilai(T,D,y)
        if va<=0: continue
        out.append(dict(video=d['folder'][5:],horor=horor,no=i+1,mulai=round(x,1),selesai=round(y,1),va=round(va,3),vb=round(vb,3),bocor=round(100*(1-(vb/va)**(1/max(y-x,.5))),2),teks=' '.join(k['kata'] for k in c)))
with open('laporan/2026-12-24/data/kalimat_vs_bocor.csv','w',newline='') as f:
    w=csv.DictWriter(f,out[0].keys()); w.writeheader(); w.writerows(out)
print(len(out),'kalimat',len({o['video'] for o in out}),'video')
W=[o for o in out if o['horor'] and 4<=o['mulai']<=11]; W.sort(key=lambda o:o['bocor'])
print('\nHOROR, kalimat yang mulai di detik 4-11, dari paling menahan:')
for o in W: print('%5.1f%%/dtk | %4.1f-%4.1f | %-24s | %s'%(o['bocor'],o['mulai'],o['selesai'],o['video'][6:30],o['teks'][:120]))
F=[o for o in out if not o['horor'] and 4<=o['mulai']<=11]; print('\nFAKTA median di jendela sama',st.median([o['bocor'] for o in F]),'| HOROR',st.median([o['bocor'] for o in W]))
F.sort(key=lambda o:o['bocor'])
for o in F[:14]: print('%5.1f%%/dtk | %4.1f-%4.1f | %-24s | %s'%(o['bocor'],o['mulai'],o['selesai'],o['video'][6:30],o['teks'][:110]))
