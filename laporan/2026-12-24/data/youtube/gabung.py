import json,datetime,glob
D='/tmp/claude-tool-results/b2c367d1-883a-5ec0-baeb-fd53c4aa9a78/'
S={}
f=lambda z:int(float(z)) if z not in('null','') else 0
for n in ('toolu_01QVhphGbYRw7fRB2qjNFG1B-d0a0eeee.txt','toolu_019cSsLhmvNtRFq7mf8dSE43-6df6995b.txt')+tuple(open('/tmp/ev/yt/tambahan_teks.txt').read().split() if glob.glob('/tmp/ev/yt/tambahan_teks.txt') else ()):
    d=json.load(open(D+n))
    for l in d['data']['alexandria'][0]['data']['stdout'].splitlines():
        p=l.split(' | ',7)
        if len(p)==8: S[p[0]]=dict(id=p[0],v=f(p[1]),l=f(p[2]),k=f(p[3]),t=p[4],d=f(p[5])/1000,c=p[6],j=p[7])
for n in ('/tmp/ev/yt/cari1.json',D+'toolu_01ChjfDY4wGGiU7UjMyU6i1P-87bd7f60.txt'):
    for q in json.load(open(n))['data']['alexandria']:
        for s in (q.get('data') or {}).get('shorts',[]): S.setdefault(s['id'],dict(id=s['id'],v=s.get('viewCountInt') or 0,l=s.get('likeCountInt') or 0,k=s.get('commentCountInt') or 0,t=(s.get('publishDate') or '')[:16],d=(s.get('durationMs') or 0)/1000,c=(s.get('channel') or {}).get('title') or '',j=s['title'][:100]))
now=datetime.datetime(2026,12,24,4,55)
for s in S.values():
    try: s['umur']=(now-datetime.datetime.fromisoformat(s['t'])).total_seconds()/3600-8
    except Exception: s['umur']=None
json.dump(list(S.values()),open('/tmp/ev/yt/semua.json','w'),ensure_ascii=False); print(len(S),'video',len({s['c'] for s in S.values()}),'kanal')
