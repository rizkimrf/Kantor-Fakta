# apa yang dikatakan penonton di 10 video horor teratas (komentar teratas YouTube, maks 20 per video). Kode kata kunci + koreksi tangan.
import json,re,glob,os,sys
F=sorted(glob.glob('/tmp/claude-tool-results/*/toolu_01KTXft1AcGepQRqutYFEiyj*'))[-1]; T=json.load(open(F))['data']['alexandria'][0]['data']['stdout']
J={'0':'Kok Sepi bantal 3 (2,30 jt)','1':'Kok Sepi bantal 2 (1,57 jt)','2':'Animasi POV gamelan (1,30 jt)','3':'Takut_Malam kuyang (1,21 jt)','4':'Kok Sepi pintu kertas (533 rb)','5':'Nirmala sehelai rambut (423 rb)','6':'Kok Sepi kerudung (395 rb)','7':'Imah & Ijul bully (282 rb)','8':'POV Bowo tolong/bertahan (277 rb)','9':'Kok Sepi bel kedua (276 rb)'}
P=[('pilih',r'\blari\b|larike|bertahan|jika a |b bang|panji harus|bagus suruh nabuh|mending si|hutan'),
('hakim',r'ngeyel|nyebelin|kesel|tega|jahat|bahaya|oon|bol+on|kocak si|bukan bercanda|bully|kasihan|kasian|astagh|jaga anak|sayang dari pada|yang baik|palsunya baik|korbannya|trauma sama mamak|membunuh'),
('tafsir',r'plot twist|maksud|berarti|mungkin|kalau ibunya|terbuat dari kapas|kurang nya|kuyangnya karna|ngerti|mumet|itu bukan kertas|ganti ganti|mimic|kayak nya|harusnya|malah nisa|kok bisa|konsep nya|doll|melihatnya santet'),
('nama',r'nama ?(ku|aku|asli|gw|gua|panjang|mamak)|namaku|aku yang nama|ira nama|mamah gua|guru gua|kakak aku namanya|namanya ira|nama rara'),
('lanjut',r'lanjut|part|kelanjut|ada horror eps|tamat|bikin yang banyak|upload yang|request|yg panjang|yang panjang|baru upload|series'),
('nagih',r'nagih|seram tapi|serem tapi|serem sih|jumpscare|merinding|takut|serem|seram|ngeri|horor banget|ngagetin|kaget|jumscare'),
('puji',r'bagus|seru|keren|suka|mantap|animasi|semangat|subrek|subscribe|wow|feel nya')]
B=[l.split('\t',2) for l in T.split('\n') if l.count('\t')>=2]; H={}; N=0; C=[]
for v,l,t in B:
    t=t.strip(); 
    if len(re.sub(r'[\W_]','',t))<3: continue
    N+=1; k=next((a for a,p in P if re.search(p,t.lower())),'lain'); C.append((int(l),k,v,t)); H.setdefault(k,[0,0]); H[k][0]+=1; H[k][1]+=int(l)
print('komentar berisi',N,'suka total',sum(c[0] for c in C))
for k,(a,b) in sorted(H.items(),key=lambda q:-q[1][1]): print(f"{k:8s} {a:3d} komentar ({100*a/N:.0f}%) · {b:4d} suka ({100*b/sum(c[0] for c in C):.0f}%)")
print(); [print(c[0],c[1],J[c[2]][:26],'|',c[3][:150]) for c in sorted(C,reverse=True)[:24]]
if '-l' in sys.argv: [print(c[1],'|',c[3][:80]) for c in C if c[1] in ('lain','tafsir','hakim')]
