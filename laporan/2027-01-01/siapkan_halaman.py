"""Menulis berkas data untuk halaman Evaluasi (1 Jan 2027): cerita.json, kurva.json, platform.json, ringkas.json + gambar bingkai pertama."""
import json,sys,statistics as st,cv2,numpy as np
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/'laporan/2027-01-01')); import bingkai as B, kurva as Q
from tabel_induk import T,K,D
H=R/'laporan/2027-01-01/halaman'; H.mkdir(exist_ok=True); yt={k['id']:k['yt'] for k in K}; pub=json.loads((D/'youtube_publik_1jan.json').read_text()); G={r['id']:r for r in B.L}
nama={'Siaran':'Serial siaran','Noir':'Siluet pamali','Kertas panjang':'Kertas, 68-81 detik','Kertas pendek':'Kertas, 49-54 detik'}; sus={'orang+hantu':'Rara dan hantu dalam satu gambar','rebah':'Hantu dengan posisi yang tidak biasa','pasfoto':'Hantu menghadap depan sendirian'}
no=lambda i: f"Cerita {i[1:]}" if i[0]=='C' else {'P1':'Pilot 1','P2':'Pilot 2','P3':'Pilot 3','K04':'Pilot 4','RK-00':'Siaran pertama'}.get(i,i)
rows=[]
for r in T:
    g=G.get(r['id']); rows.append(dict(kode=r['id'],nama=no(r['id']),judul=r['judul'],tayang=r['tayang'][:10],jam=r['tayang'][11:],bentuk=nama[r['bentuk']],gambar_pertama=sus[g['susunan']] if g else None,mirip=round(g['mirip'],2) if g and g['mirip'] is not None else None,detik=r['durasi'],total=r['total'],youtube=r['yt'],tiktok=r['tt'],instagram_facebook=r['igfb'],luar_youtube=(r['tt'] or 0)+(r['igfb'] or 0),tetap_menonton=round(r['tetap'],1) if r['tetap'] else None,rata_ditonton=round(r['ditonton'],1) if r['ditonton'] else None,ig_dilewati=r['ig_lewati'],tiktok_rata=round(r['tt_rata']/r['durasi']*100) if r['tt_rata'] else None,tiktok_dibagikan=r['tt_share'],tiktok_disimpan=r['tt_simpan'],subscriber=int(r['yt_subs']) if r['yt_subs'] is not None else None))
rows.sort(key=lambda r:-r['total']); M=[{'label':'Sumber','value':'YouTube: halaman publik 1 Jan 2027 00.30 WITA dan YouTube Analytics s.d. 31 Des. TikTok: akun bisnis, 1 Jan 00.26. Instagram + Facebook: data publik 24-31 Des dan tangkapan layar Bos 30 Des.'},{'label':'Kosong','value':'Belum ada datanya, atau videonya tidak diunggah di platform itu.'}]
(H/'cerita.json').write_text(json.dumps(dict(rows=rows,meta=M),ensure_ascii=False))
k=[]
for b in nama:
    g=[c for c in Q.C.values() if c[0]==b]
    for s in range(1,61):
        z=[q for q in (Q.di(c,s) for c in g) if q is not None]
        if len(z)>=max(2,len(g)-1): k.append(dict(bentuk=nama[b],detik=s,persen=round(100*st.median(z)/st.median([Q.di(c,1) for c in g]),1),video=len(g)))
(H/'kurva.json').write_text(json.dumps(dict(rows=k,meta=[{'label':'Cara hitung','value':'Nilai tengah kurva retensi YouTube per bentuk, disamakan ke 100% di detik 1.'}]),ensure_ascii=False))
s=lambda q,L=T: sum(r[q] or 0 for r in L); kr=[r for r in T if r['bentuk'].startswith('Kertas')]; la=[r for r in T if not r['bentuk'].startswith('Kertas')]
(H/'platform.json').write_text(json.dumps(dict(rows=[dict(platform='Instagram + Facebook',views=s('igfb')),dict(platform='YouTube',views=s('yt')),dict(platform='TikTok',views=s('tt'))],meta=M),ensure_ascii=False))
med=lambda q,L: st.median([r[q] for r in L if r[q] is not None]); W=[G[i] for i in G if i!='C17']; a=[r for r in W if r['susunan']!='pasfoto']; p=[r for r in W if r['susunan']=='pasfoto']
R1=[dict(kunci='total',nilai=s('total')),dict(kunci='video',nilai=len(T)),dict(kunci='total_kertas',nilai=s('total',kr)),dict(kunci='persen_kertas',nilai=round(100*s('total',kr)/s('total'))),dict(kunci='tembus_kertas',nilai=sum(r['yt']>=2000 for r in kr)),dict(kunci='video_kertas',nilai=len(kr)),dict(kunci='tembus_lama',nilai=sum(r['yt']>=2000 for r in la)),dict(kunci='video_lama',nilai=len(la)),dict(kunci='luar_bukan_pasfoto',nilai=med('luar',a)),dict(kunci='luar_pasfoto',nilai=med('luar',p)),dict(kunci='yt_bukan_pasfoto',nilai=med('yt',a)),dict(kunci='yt_pasfoto',nilai=med('yt',p)),dict(kunci='n_bukan',nilai=len(a)),dict(kunci='n_pasfoto',nilai=len(p)),dict(kunci='yt_subs_awal',nilai=110),dict(kunci='yt_subs',nilai=161),dict(kunci='tt_ikut_awal',nilai=791),dict(kunci='tt_ikut',nilai=1326)]
(H/'ringkas.json').write_text(json.dumps(dict(rows=R1,meta=M),ensure_ascii=False))
for i,g in G.items(): cv2.imwrite(str(H/f'{i}.jpg'),cv2.resize(g['im'],(270,480),interpolation=cv2.INTER_AREA),[1,80])
if __name__=='__main__':
    for x in R1: print(x)
    print('suka YT/1000',round(sum(v['suka'] for i,v in pub.items() if v['dtk']<100)/s('yt')*1000,1)); print([ (r['nama'],r['total']) for r in rows[:6]],sum(r['total'] for r in rows[:4])/s('total'))
