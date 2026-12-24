import json,re,glob,statistics as st
D='/tmp/claude-tool-results/b2c367d1-883a-5ec0-baeb-fd53c4aa9a78/'; T=''
for f in ('toolu_01K9H3boReVuhUssJbDB8e6s-e1eaa671.txt','toolu_01Vo3YKH751BgJkb9aPLLeqK-f70b20b1.txt'): T+=json.load(open(D+f))['data']['alexandria'][0]['data']['stdout']+'\n'
def angka(s):
    s=s.lower().replace(',','').replace('views','').replace('view','').replace('no','0').strip(); m=re.match(r'([\d.]+)\s*([kmb]|rb|jt)?',s); return 0 if not m else int(float(m.group(1))*{'k':1e3,'rb':1e3,'m':1e6,'jt':1e6,'b':1e9,None:1}[m.group(2)])
A=[]; 
for l in T.split('\n'):
    if l.startswith('## '): h=l[3:].split('|'); A.append(dict(h=h[0],n=h[1],s=h[2],vc=h[3],v=[]))
    elif l.count('\t')>=2: a,b,c=l.split('\t',2); A[-1]['v'].append((a,angka(b),c))
k=json.load(open('/home/claude/repo-kantor/laporan/2026-12-24/data/youtube/koksepi_48_terbaru.json'))['data']['alexandria'][0]['data']['videos']; baru=[(v['video_id'],angka(v['view_count_text']),v['title']) for v in k]
ks=A[0]; tua=ks['v']; ada={v[0] for v in tua}; urut=tua+[v for v in reversed(baru) if v[0] not in ada]; ks['v']=list(reversed(urut))   # terbaru dulu, seperti yang lain
json.dump(A,open('akun.json','w'))
if __name__=='__main__':
    print(f"{'akun':22s} {'subs':>8s} {'video':>10s} | terbaca median  >=5rb >=100rb >=1jt | tertinggi | video ke- saat pertama >=100rb")
    for a in A:
        v=[x[1] for x in a['v']]; old=list(reversed(v)); n=len(v); f=next((i+1 for i,x in enumerate(old) if x>=1e5),None)
        print(f"{a['n'][:22]:22s} {a['s'].split()[0] if a['s'] else '?':>8s} {a['vc']:>10s} | {n:3d} {int(st.median(v)) if v else 0:8,d} {100*sum(x>=5e3 for x in v)/max(1,n):4.0f}% {100*sum(x>=1e5 for x in v)/max(1,n):4.0f}% {sum(x>=1e6 for x in v):3d} | {max(v) if v else 0:10,d} | {f} (dari {n} terbaca) total {sum(v):,}")
