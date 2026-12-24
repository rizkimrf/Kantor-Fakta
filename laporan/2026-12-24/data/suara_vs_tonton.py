"""Suara (narasi.mp3 + waktu_kata.json) lawan perilaku penonton YouTube, 43 video tayang. Nada = F0 Praat; tempo & jeda dari cap waktu kata.
Skala waktu: video akhir bisa mempercepat narasi; dibetulkan dgn durasi video (kurva/analytics) dibagi durasi narasi."""
import json,pathlib,statistics as st,numpy as np,parselmouth,glob
from scipy.stats import spearmanr
A=json.load(open('data/akar_youtube.json'))['video']; R=[]
K={}
for p in glob.glob('data/retensi/*.json'):
    d=json.load(open(p)); K[d.get('folder')]=(d.get('durasi'),d.get('kurva') or d.get('titik') or [])
def di(dur,k,s):
    q=[(a if isinstance(a,(list,tuple)) else (a.get('t') or a.get('rasio') or a.get('elapsedVideoTimeRatio'),a.get('n') or a.get('audienceWatchRatio') or a.get('nonton'))) for a in k]; return min(q,key=lambda z:abs(z[0]-s/dur))[1]
for v,x in A.items():
    p=pathlib.Path('antrean')/x['folder']; W=json.loads((p/'audio/waktu_kata.json').read_text())['kata']
    snd=parselmouth.Sound(str(p/'audio/narasi.mp3')); dn=snd.duration; dv=x['averageViewDuration']/x['averageViewPercentage']*100
    f=snd.to_pitch(0.01,75,500).selected_array['frequency']; f=f[f>0]; semi=12*np.log2(f/np.median(f))
    it=snd.to_intensity(75,0.02).values[0]; it=it[it>it.max()-35]
    ujar=sum(w['selesai']-w['mulai'] for w in W); jd=[W[i+1]['mulai']-W[i]['selesai'] for i in range(len(W)-1)]
    sk=min(1.0,dv/dn) if dn>dv else 1.0
    def kps(a,b): n=[w for w in W if a<=w['mulai']*sk<b]; return len(n)/(b-a)
    sh=[b for b in x['sumber'] if b['insightTrafficSourceType']=='SHORTS'][0]; r=dict(f=x['folder'],horor=x['folder']>='2026-12-08',pintu=100*sh['engagedViews']/sh['views'],rata=x['averageViewPercentage'],views=sh['views'],f0=float(np.median(f)),lebar=float(np.percentile(semi,95)-np.percentile(semi,5)),dinamika=float(np.percentile(it,95)-np.percentile(it,10)),
      kps=len(W)/(dn*sk),artik=len(W)/(ujar*sk),kps5=kps(0,5),kps512=kps(5,12),jeda=100*(1-ujar/dn),jedamax=max(jd)*sk,tokoh=len({w.get('pembicara') for w in W}),dur=dv,percepat=round(dn/dv,2))
    if x['folder'] in K and K[x['folder']][1]:
        d,k=K[x['folder']]; r['tahan512']=100*di(d,k,12)/di(d,k,5); r['tahan1530']=100*di(d,k,30)/di(d,k,15) if d>31 else None
    R.append(r)
json.dump(R,open('/tmp/ev/suara/ciri.json','w'))
for nm,G in (('fakta',[r for r in R if not r['horor']]),('horor',[r for r in R if r['horor']])):
    print('==',nm,len(G),' '.join(f"{k}:{st.median(r[k] for r in G):.2f}" for k in ('f0','lebar','dinamika','kps','artik','kps5','kps512','jeda','jedamax','tokoh','dur','percepat')))
print('korelasi Spearman (p)'); 
for k in ('f0','lebar','dinamika','kps','artik','kps5','kps512','jeda','jedamax','tokoh','dur'):
    o=[]
    for nm,G in (('semua',R),('fakta',[r for r in R if not r['horor']]),('horor',[r for r in R if r['horor']])):
        for y in ('pintu','tahan512','rata'):
            q=[r for r in G if r.get(y) is not None]; a=spearmanr([r[k] for r in q],[r[y] for r in q]); o.append(f"{nm[:3]}-{y}:{a[0]:+.2f}{'*' if a[1]<.05 else ''}")
    print(f'{k:9}',' '.join(o))
for r in sorted([r for r in R if r['horor']],key=lambda r:-r['rata']): print(r['f'][11:32],f"rata {r['rata']:.0f} tahan5-12 {r.get('tahan512') or 0:.0f} pintu {r['pintu']:.0f} | F0 {r['f0']:.0f} lebar {r['lebar']:.1f} kps {r['kps']:.2f} kps5-12 {r['kps512']:.2f} jeda {r['jeda']:.0f}% maks {r['jedamax']:.1f} tokoh {r['tokoh']}")
