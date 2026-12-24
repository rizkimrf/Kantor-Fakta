import json,concurrent.futures as cf,subprocess,os,sys
S=[s for s in json.load(open('/tmp/ev/yt/semua.json')) if s['umur'] and s['umur']>=20]; os.makedirs('/tmp/ev/yt/oar',exist_ok=True)
def a(i):
    for n in ('oar1','oar2','oar3'):
        f=f'/tmp/ev/yt/oar/{i}_{n}.jpg'
        if not os.path.exists(f) or os.path.getsize(f)<2000: subprocess.run(['curl','-s','-f','-m','20','-o',f,f'https://i.ytimg.com/vi/{i}/{n}.jpg'])
with cf.ThreadPoolExecutor(8) as p: list(p.map(a,[s['id'] for s in S]))
print(len(S),len(os.listdir('/tmp/ev/yt/oar')))
