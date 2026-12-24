# bagaimana hantu ditampilkan di 85 video animasi (3 bingkai per video, urutan diacak; dinilai Ken dari gambar)
# G ganjil: orang rumah/boneka yang hampir normal tapi mata/senyum/wajahnya salah · H hantu penuh yang seram (wajah rusak, taring, mata merah, jeritan)
# L hantu tradisional lucu/karikatur · S sebagian/siluet/tangan saja · T tidak terlihat di 3 bingkai
import json
from scipy.stats import fisher_exact
K="T L G H T T S G G L G T T H H L L T H S G H S G H T T T S T L G H G S T T T L T H T T S G G T S T T H T H L L T T L T T G S H G T T T T T T T H T S S H T S G H T G T T G".split()
I=json.load(open('hantu_urut.json')); S={s['id']:s for s in json.load(open('semua.json'))}; Gy={g['id']:g['gaya'] for g in json.load(open('gaya_kode.json'))}; assert len(K)==len(I)==85,(len(K),len(I))
nm=dict(G='ganjil (hampir normal, tapi salah)',H='hantu penuh yang seram',L='hantu lucu',S='sebagian/siluet/tangan',T='tidak terlihat')
D=[dict(k=k,g=Gy[i],**{q:S[i][q] for q in('id','v','c','j')}) for k,i in zip(K,I)]
for k in 'GHLST':
    g=[d for d in D if d['k']==k]; m=[d for d in g if d['v']>=20000]; print(f"{nm[k]:36s} n {len(g):2d} | lewat 20rb {len(m):2d} = {100*len(m)/len(g):3.0f}% | >=100rb {sum(d['v']>=1e5 for d in g)} | kanal {len({d['c'] for d in m})} | tertinggi {max(d['v'] for d in g):,}")
def uji(a,b,F=lambda d:True):
    x=[d for d in D if d['k'] in a and F(d)]; y=[d for d in D if d['k'] in b and F(d)]; t=[[sum(d['v']>=20000 for d in x),sum(d['v']<20000 for d in x)],[sum(d['v']>=20000 for d in y),sum(d['v']<20000 for d in y)]]; print(a,'vs',b,t,'p',round(fisher_exact(t)[1],3))
uji('G','H'); uji('G','HLST'); uji('H','T'); uji('S','T')
print('tanpa gaya boneka ganjil:'); uji('G','H',lambda d:d['g']!='B')
for k in 'HS': print(nm[k],sorted([(d['v'],d['c'],d['j'][:40]) for d in D if d['k']==k],reverse=True)[:6])
json.dump(D,open('hantu_kode.json','w'),ensure_ascii=False)
