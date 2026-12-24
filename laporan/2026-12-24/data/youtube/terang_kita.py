# terang gambar 43 video kita (bingkai publik i.ytimg.com 25/50/75%) lawan pintu & rata-rata ditonton
import json,subprocess,os,numpy as np,cv2,concurrent.futures as cf
from scipy.stats import spearmanr
A=json.load(open('data/akar_youtube.json'))['video']; D='/tmp/ev/yt/kita'
def u(a):
    i,n=a; f=f'{D}/{i}_{n}.jpg'
    if not os.path.exists(f) or os.path.getsize(f)<2000: subprocess.run(['curl','-s','-f','-m','20','-o',f,f'https://i.ytimg.com/vi/{i}/{n}.jpg'])
with cf.ThreadPoolExecutor(8) as p: list(p.map(u,[(i,n) for i in A for n in ('oar1','oar2','oar3')]))
def ukur(f):
    im=cv2.imread(f)
    if im is None: return None
    im=cv2.resize(im,(108,192),interpolation=cv2.INTER_AREA); L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB)[:,:,0].astype(float)/2.55; return L.mean(),(L<15).mean()*100
R=[]
for i,x in A.items():
    q=[m for m in (ukur(f'{D}/{i}_{n}.jpg') for n in ('oar1','oar2','oar3')) if m]
    if not q: print('tak ada',i,x['folder']); continue
    sh=[b for b in x['sumber'] if b['insightTrafficSourceType']=='SHORTS'][0]
    R.append(dict(f=x['folder'],terang=float(np.mean([a[0] for a in q])),f1=q[0][0],gelap=float(np.mean([a[1] for a in q])),pintu=100*sh['engagedViews']/sh['views'],rata=x['averageViewPercentage'],views=sh['views'],horor=x['folder']>='2026-12-08'))
json.dump(R,open('laporan/2026-12-24/data/youtube/terang_kita.json','w'),indent=0)
for nm,G in (('semua',R),('fakta',[r for r in R if not r['horor']]),('horor',[r for r in R if r['horor']])):
    print(nm,len(G),'median terang %.1f gelap %.0f%%'%(np.median([r['terang'] for r in G]),np.median([r['gelap'] for r in G])),' '.join(f"{y}: rho {spearmanr([r['terang'] for r in G],[r[y] for r in G])[0]:+.2f} p {spearmanr([r['terang'] for r in G],[r[y] for r in G])[1]:.3f}" for y in ('pintu','rata','views')))
for r in sorted(R,key=lambda r:r['f']): print(r['f'][:46].ljust(46),f"terang {r['terang']:.0f} gelap {r['gelap']:.0f}% pintu {r['pintu']:.0f} rata {r['rata']:.0f} views {r['views']}")
