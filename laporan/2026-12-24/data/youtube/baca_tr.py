import json,re,glob
F=['/tmp/claude-tool-results/b2c367d1-883a-5ec0-baeb-fd53c4aa9a78/toolu_014w2dyrP6br3PEXGgbPAEs7-fb01e421.txt','/tmp/claude-tool-results/b2c367d1-883a-5ec0-baeb-fd53c4aa9a78/toolu_01BpU4Wnih9VCwTkisEaAcQe-b0b4c4ee.txt']+sorted(glob.glob('/tmp/ev/yt/tr_*.json'))
S={s['id']:s for s in json.load(open('/tmp/ev/yt/semua.json'))}; T={}
for f in F:
    d=json.load(open(f))
    for a in d['data']['alexandria']:
        x=a.get('data') or {}
        if not x.get('segments'): print('kosong',x.get('video_id') or (a.get('error') or {}), x.get('no_transcript_reason')); continue
        seg=[(q['start_ms']/1000,q['duration_ms']/1000,re.sub(r'\[[^\]]*\]','',q['text']).strip()) for q in x['segments']]; vid=x.get('video_id') or ''
        T[vid or x['title']]=dict(id=vid,judul=x['title'],dur=x.get('length_seconds'),seg=seg,kanal=x.get('channel_name'))
json.dump(T,open('/tmp/ev/yt/transkrip.json','w'),ensure_ascii=False)
if __name__=='__main__':
    for k,x in T.items():
        s=[v for v in S.values() if v['id']==x['id'] or v['j'][:40]==x['judul'][:40]]; v=s[0]['v'] if s else 0; kata=[(a,w) for a,_,t in x['seg'] for w in t.split()]; n=len(kata); akh=max(a+min(b,6) for a,b,_ in x['seg']); d=float(x['dur'] or akh)
        n10=sum(1 for a,_ in kata if a<10); x['kps']=n/d; print(f"\n## {v:>8} views | {d:.0f} dtk | {n} kata | {n/d:.2f} kata/dtk | {x['kanal']} | {x['judul'][:70]}"); print(' '.join(t for _,_,t in x['seg'])[:1250])
