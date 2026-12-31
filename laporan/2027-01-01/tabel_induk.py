"""Tabel induk semua konten horor Radio Kentongan yang sudah tayang (Ken, 1 Jan 2027). Keluaran: tabel_induk.csv + ringkasan. Jalankan dari akar repo."""
import csv,json,statistics as st,datetime as dt,re
from pathlib import Path
R=Path(__file__).resolve().parents[2]; D=R/'laporan/2027-01-01/data'
jam=lambda s: dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(dt.timezone(dt.timedelta(hours=8)))
yt=json.loads((D/'youtube_publik_1jan.json').read_text()); an=json.loads((D/'youtube_analitik_31des.json').read_text()); ak=json.loads((R/'data/akar_youtube.json').read_text())['video']
tt=json.loads((D/'tiktok_1jan.json').read_text()); ig=json.loads((D/'instagram.json').read_text())
K=json.loads((D/'kunci.json').read_text()); T=[]
for k in K:
    y=yt.get(k['yt'],{}); a=an.get(k['yt'],{}); t=tt.get(k['tt'] or '',{}); g=ig.get(k['id'],{}); j=jam(y['terbit']) if y else None
    T.append(dict(id=k['id'],judul=k['judul'],bentuk=k['bentuk'],pamali=k['pamali'],tayang=j.strftime('%Y-%m-%d %H.%M') if j else '',durasi=y.get('dtk'),yt=y.get('views'),yt_suka=y.get('suka'),tetap=ak.get(k['yt'],{}).get('tetap_menonton'),ditonton=a.get('averageViewPercentage'),yt_subs=a.get('subscribersGained'),yt_share=a.get('shares'),yt_analitik=a.get('views'),tt=t.get('views'),tt_rata=t.get('rata'),tt_tamat=t.get('tamat'),tt_share=t.get('share'),tt_simpan=t.get('simpan'),tt_komentar=t.get('komentar'),igfb=g.get('igfb'),ig=g.get('ig'),ig_lewati=g.get('lewati')))
for r in T: r['total']=sum(r[q] or 0 for q in ('yt','tt','igfb'))
if __name__=='__main__':
    with open(R/'laporan/2027-01-01/tabel_induk.csv','w',newline='') as f: w=csv.DictWriter(f,fieldnames=list(T[0])); w.writeheader(); w.writerows(T)
    for r in T: print('|'.join(str(r[q]) for q in ('id','bentuk','pamali','tayang','durasi','yt','tetap','ditonton','yt_subs','tt','tt_rata','tt_tamat','tt_share','tt_simpan','igfb','ig','ig_lewati','total')))
