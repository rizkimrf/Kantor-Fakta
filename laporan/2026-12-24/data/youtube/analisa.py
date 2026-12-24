import json,re,datetime,statistics as st,collections,sys
from scipy.stats import spearmanr,fisher_exact,mannwhitneyu
S=json.load(open('/tmp/ev/yt/semua.json')); L=[s for s in S if s.get('umur') is not None and s['v']>0]
def tanda(j):
    k=j.lower(); return dict(larangan=bool(re.search(r'\bjangan\b|dilarang|larang|pantang|pamali|jgn',k)),kamu=bool(re.search(r'\bpov\b|\bkamu\b|\bkalian\b|\blo\b|\blu\b|\w+mu\b',k)),pilih=bool(re.search(r'pilih|choice|1 atau 2',k)),ibu=bool(re.search(r'\bibu|mama|bapak|ayah|nenek|adik|kakak',k)),tanya='?' in k,bagian=bool(re.search(r'\bpart\b|\beps?\b|episode|bagian|tamat|#\d',k)),hantu=bool(re.search(r'kuyang|pocong|kuntilanak|genderuwo|tuyul|leak|santet|lampor|wewe|sundel|suster',k)),kuku='kuku' in k,cermin='cermin' in k,panggil=bool(re.search(r'panggil|jawab|menyahut',k)),kapital=sum(c.isupper() for c in j)>.45*max(1,sum(c.isalpha() for c in j)),tagar=j.count('#'))
for s in L: s.update(tanda(s['j'])); t=datetime.datetime.fromisoformat(s['t'])+datetime.timedelta(hours=16); s['jam']=t.hour; s['hari']=t.weekday()
def lapor(G,amb,nama):
    n=len(G); base=sum(s['v']>=amb for s in G); print(f'== {nama}: {n} video, tembus >= {amb}: {base} ({100*base/n:.0f}%), median {st.median(s["v"] for s in G):.0f}')
    for k in ('larangan','kamu','pilih','ibu','tanya','bagian','hantu','kuku','cermin','panggil','kapital'):
        A=[s for s in G if s[k]]; B=[s for s in G if not s[k]]
        if len(A)<5: continue
        a=sum(s['v']>=amb for s in A); b=sum(s['v']>=amb for s in B); print(f"  {k:9} ada {len(A):3} -> tembus {100*a/len(A):3.0f}% median {st.median(s['v'] for s in A):6.0f} | tidak {len(B):3} -> {100*b/len(B):3.0f}% median {st.median(s['v'] for s in B):6.0f} | p {fisher_exact([[a,len(A)-a],[b,len(B)-b]])[1]:.3f}")
    for lo,hi in ((0,35),(35,50),(50,62),(62,90),(90,181)):
        A=[s for s in G if lo<=s['d']<hi]
        if A: print(f"  durasi {lo}-{hi}s: {len(A):3} video tembus {100*sum(s['v']>=amb for s in A)/len(A):3.0f}% median {st.median(s['v'] for s in A):.0f}")
    print('  spearman views~durasi',[round(z,3) for z in spearmanr([s['v'] for s in G],[s['d'] for s in G])],'views~tagar',[round(z,3) for z in spearmanr([s['v'] for s in G],[s['tagar'] for s in G])],'views~suka/rb',[round(z,3) for z in spearmanr([s['v'] for s in G],[s['l']/s['v'] for s in G])])
    for lo,hi in ((0,6),(6,12),(12,17),(17,21),(21,24)):
        A=[s for s in G if lo<=s['jam']<hi]
        if A: print(f"  unggah {lo:02}-{hi:02} WITA: {len(A):3} video tembus {100*sum(s['v']>=amb for s in A)/len(A):3.0f}% median {st.median(s['v'] for s in A):.0f}")
G=[s for s in L if 20<=s['umur']<=24*35]; lapor(G,5000,'umur 1-35 hari')
if __name__=='__main__' and len(sys.argv)>1: pass
