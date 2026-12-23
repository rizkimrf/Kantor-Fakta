import json,glob,os,sys,datetime
sys.path.insert(0,'/tmp/ev'); import paket
R='/home/claude/repo-kantor/'
def muat(pola):
    f=max(glob.glob(f'/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*{pola}*.txt'),key=os.path.getmtime)
    return next(json.loads(l) for l in open(f) if l.strip().startswith('{'))
now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
S=muat('e3d7b332'); D=S['data']; F={"K04":"2026-12-22_k04-jemuran-sampai-malam","K05":"2026-12-22_k05-dipanggil-sekali","K06":"2026-12-23_k06-potong-kuku-malam","K07":"2026-12-23_k07-cermin-ditutup-kain"}
JT={"K04":"MALAM INI Kam 24 Des 19.30 WITA","K05":"Jum 25 Des 19.30 WITA","K06":"Sab 26 Des 19.30 WITA","K07":"Min 27 Des 19.30 WITA"}
RV={"K04":"Dasternya makin dekat tiap kali Lina berkedip; di puncak ada wajah di atas kerahnya.","K05":"Suara Ibu dari dapur, padahal Ibu tidur di sebelahnya; sosok tinggi menunduk masuk.","K06":"Kuku yang dibuang kembali satu per satu; pemiliknya menggantung di atas kasur.","K07":"Pantulan Tia tidak ikut melambai, lalu keluar. Gambar akhirnya menyambung ke awal."}
baru=[]
for k,f in F.items():
    st=json.load(open(R+'antrean/'+f+'/status.json')); U=json.load(open(R+'antrean/'+f+'/unggah.json'))
    man=[p for p in ("youtube","tiktok","instagram","facebook") if not (st['terbit'].get(p) or {}).get('versi_lama')]
    baru.append({"folder":f,"judul":st['judul'],"format":"satu-kasus (1 cerita tamat) · versi 2","jadwal_teks":JT[k],"tahap":st['tahap'],"skor":"QC Dimas PASS · lulus monetisasi","review":"Versi baru, 0 kredit. "+RV[k],
      "masalah":("Versi lama K04 sudah Bos tandai terunggah di Instagram & Facebook 23 Des. Kalau di sana masih terjadwal, ganti dengan yang ini. Kalau sudah tayang, biarkan; versi baru untuk YouTube & TikTok saja." if k=="K04" else None),
      "manual":man,"paket":{p:(U[p] if p!='youtube' else {"judul":U[p]['judul'],"deskripsi":U[p]['deskripsi']}) for p in ("youtube","tiktok","instagram","facebook")},
      "video_url":"/_blob/"+st['video_asset_id'],"thumb_url":"/_blob/"+st['thumb_asset_id']})
D['video']=baru+[v for v in D['video'] if v['folder'] not in F.values()]
for v in D['video']:
    if v['folder'].endswith('m2-06-penyiar-cilik'): v['jadwal_teks']="serial lama, slot kedua (belum sempat 23 Des)"
    if v['folder'].endswith('m2-07-yang-menggantikan'): v['jadwal_teks']="serial lama, sesudah II 6/9"
D['ringkasan']="Benar dulu, baru menarik. K04–K07 diperbaiki tanpa kredit suara: kejadian aneh di detik 0, gambar yang patah dan salah digambar ulang. Keempatnya menunggu persetujuan Bos."
D['log']=[{"siapa":"ken","waktu":now,"teks":"24 Des dini hari: K04–K07 versi 2 selesai (0 kredit ElevenLabs), lulus cek standar, kemulusan, monetisasi, dan QC Dimas. Strategi percepatan & kebijakan monetisasi diterapkan ke aturan kantor. Tiga kartu usulan baru: Asin, Kak Silau, Hitungan Kedua (Tahun Baru)."}]+D['log'][:29]
D['diperbarui']=now; D['stokHari']=4; D['rapat']=False
for a in D['agen']: D['agen'][a]={"status":"santai","tugas":"Menunggu Bos: K04–K07"}
json.dump(D,open(R+'_kv/status.json','w'),ensure_ascii=False)
L=muat('c3ab693a'); E=L['data']
E['ringkasan']="16 dari 16 video horor kita ditinggalkan paling banyak di detik 5–8, saat cerita berhenti untuk memperkenalkan orang dan tempat. Mulai K04 kejadian aneh ada di detik 0."
E['fokus']=[{"teks":"Detik 0 = kejadian aneh; perkenalan paling cepat detik 12","ukur":"bertahan detik 5→10 ≥ 80%"},{"teks":"Gambar akhir menyambung ke awal, tanpa pertanyaan dan kartu penutup","ukur":"rata-rata ditonton ≥ 70% durasi"},{"teks":"Satu emosi dan satu calon penerima kiriman per cerita","ukur":"dibagikan ≥ 5 per 1.000 views"},{"teks":"Bentuk puncak beda dari 3 cerita terakhir","ukur":"lulus cek_monetisasi tanpa peringatan"},{"teks":"30 menit pertama Ratih membalas komentar; Story dan Threads tiap video","ukur":"ada pengikut baru tiap video"}]
E['harus']=[{"alasan":"Facebook jalan monetisasi terdekat untuk video pendek di Indonesia; masih lewat undangan","pemilik":"Bos","prioritas":1,"selesai":False,"teks":"Isi formulir minat Facebook Content Monetization: Professional Dashboard → Monetization → Content Monetization"}]+[h for h in E['harus'] if 'Content Monetization' not in h['teks']]
E['sudah']=[{"tanggal":"24 Des","teks":"K04–K07 disusun ulang tanpa kredit suara; bidikan membeku, wajah topeng, tangan salah, dan benda yang meloncat digambar ulang","hasil":""},{"tanggal":"24 Des","teks":"Caption maks 5 tagar (batas TikTok & Instagram); sebelumnya 7–8","hasil":""}]+E['sudah'][:28]
E['diperbarui']=now; json.dump(E,open(R+'_kv/laporan.json','w'),ensure_ascii=False)
print(S['version'],L['version'],len(open(R+'_kv/status.json').read()),len(open(R+'_kv/laporan.json').read()))
