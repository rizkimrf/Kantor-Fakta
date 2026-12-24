# gaya gambar 96 video horor (33 yang lewat 20.000 views, maks 3 per kanal; 63 yang mentok 900-1.700, acak, maks 2 per kanal), urutan diacak.
# Catatan jujur: 31 video teratas sempat saya lihat bersama jumlah views-nya sebelum penilaian ini, jadi penilaiannya tidak sepenuhnya buta.
# B boneka ganjil (2D bertekstur / boneka 3D, wajah jelas, mata atau raut "salah", warna redup) · K kartun polos/tongkat 2D · D kartun 3D sederhana · L ilustrasi/anime/lukisan dewasa · A orang nyata/AI foto/film · S siluet · N tanpa tokoh
import json
from collections import defaultdict
from scipy.stats import fisher_exact
KODE="A K D B K K K K K A K D L K L D S D D D B K B K L K K D D L S K K B D B S A K K S K L L K D D K B K S D A B A N N K K K A K A K A K D K D D B L K D K L A L D K L S L K K S K K S K D K B S K B".split()
I=json.load(open('gaya_urut.json')); S={s['id']:s for s in json.load(open('semua.json'))}; assert len(KODE)==len(I)==96,(len(KODE),len(I))
G=defaultdict(list)
for k,i in zip(KODE,I): G[k].append(S[i])
nama=dict(B='boneka ganjil',K='kartun polos 2D',D='kartun 3D sederhana',L='ilustrasi/lukisan/anime dewasa',A='orang nyata / AI foto / film',S='siluet',N='tanpa tokoh')
tot=sum(s['v']>=20000 for g in G.values() for s in g)
for k,g in sorted(G.items(),key=lambda q:-sum(s['v']>=20000 for s in q[1])/len(q[1])):
    m=[s for s in g if s['v']>=20000]; print(f"{nama[k]:32s} n {len(g):2d} | lewat 20 rb {len(m):2d} = {100*len(m)/len(g):.0f}% | >=100 rb {sum(s['v']>=1e5 for s in g)} | kanal yang tembus {len({s['c'] for s in m})} | tertinggi {max(s['v'] for s in g):,}")
def uji(a,b):
    x=[s for k in a for s in G[k]]; y=[s for k in b for s in G[k]]; t=[[sum(s['v']>=20000 for s in x),sum(s['v']<20000 for s in x)],[sum(s['v']>=20000 for s in y),sum(s['v']<20000 for s in y)]]; print(a,'vs',b,t,'p',round(fisher_exact(t)[1],4))
uji('B','K'); uji('B','L'); uji('B','KDLASN'); uji('D','K'); uji('L','K')
for k in 'BL': print(nama[k],sorted([(s['v'],s['c']) for s in G[k]],reverse=True))
json.dump([{'id':i,'gaya':k,'v':S[i]['v'],'c':S[i]['c']} for k,i in zip(KODE,I)],open('gaya_kode.json','w'),ensure_ascii=False)
