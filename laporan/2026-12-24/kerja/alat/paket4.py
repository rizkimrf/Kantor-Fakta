#!/usr/bin/env python3
"""paket4.py <kode> <folder kerja> [--pra]: naskah.json, seo.md, unggah.json, paket_unggah.md versi 4 (RUMAH NENEK, dialog) dari satu data.
--pra = sebelum suara ada (detik diperkirakan) supaya cek_standar & cek_monetisasi jalan SEBELUM kredit dipakai."""
import json, re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
GAYA = "warm hand-drawn 2D cartoon, clear expressive faces, big eyes, warm lamp light or readable blue moonlight, small Indonesian family home, no blood, no gore"
FI = "Cerita fiksi. Semua tokoh dan kejadian rekaan."
TAGYT = ["animasi", "horor", "misteri"]
SIAPA = {"TAMU ANAK": ("tamu_anak", "Rara"), "TAMU TUA": ("tamu_tua", "Nenek"), "RATIH": ("ratih", "Kak Ratih")}
D = {
"K06": dict(no=6, folder="2026-12-23_k06-potong-kuku-malam", kota="Bandung", prov="Bandung, Jawa Barat", tayang="2026-12-24 20:00 WITA", kasus="Potong Kuku Malam Hari", judul="Potong Kuku Malam Hari, Jarinya Baru Sembilan", sampul="JARINYA|*BARU SEMBILAN*",
  latar="Kamar Nenek di sebuah rumah di Bandung, malam: ranjang kayu, lampu meja, kolong kasur", buka="Rara melarang Nenek memotong kukunya malam-malam. Bukan karena pamali, tapi karena yang tidur di kolong kasur.", pesan="Kemarin jarinya baru sembilan.",
  kunci="potong kuku malam hari, pamali potong kuku, animasi horor Indonesia, cerita horor pendek", tag5=["ceritahoror","animasihoror","pamali","hororindonesia","radiokentongan"],
  tag=["animasi horor","animasi horor indonesia","potong kuku malam hari","pamali potong kuku","cerita horor pendek","kartun horor","cerita misteri"],
  sematan="Waktu pertama terlihat di kolong, kelingkingnya memang belum ada. Kak Ratih baru sadar belakangan. — Ratih, 101,3",
  balasan=[("bertanya itu siapa","Yang tidur di bawah. Sekarang sudah naik. — Ratih"),("bilang namanya Rara","Jangan ambil lilin dulu ya, Rara. — Ratih"),("baru saja potong kuku","Potongannya jatuh di mana? — Ratih")],
  threads="\"Nek, jangan potong kuku Rara malam-malam.\"\n\n\"Kenapa?\"\n\n\"Nanti jarinya lengkap.\"", story="Pernah potong kuku malam-malam?", opsi="Pernah · Tidak berani",
  emosi="sayang yang berubah jadi ngeri: Nenek menenangkan cucunya, tapi yang dipegangnya bukan cucunya", kirim="adik atau teman yang suka potong kuku malam, atau yang namanya Rara", pemicu=["Tangan siapa yang dipegang Nenek","Kelingking yang belum ada di adegan kolong","Pamali potong kuku versi rumah penonton","Nama Rara"],
  makhluk="Tanpa nama; tinggal di kolong kasur, jarinya tumbuh satu demi satu dari potongan kuku. Hanya tangan pucat dan puncak kepala yang terlihat. Tanpa luka, tanpa darah.",
  dj=(2, 1.2, "Di kolong kasur: kelingking tangan kanan makhluk belum ada; hanya disebut 'baru sembilan'."), dl=(4, .4, "Dari atas: bantal Rara sudah kosong, tinggal karet rambut merah; tidak disebut narasi."), gema=["lengkap", "Lengkap"], twist=8, jeda=8,
  vis=["night bedroom, Grandma trims Rara's pink nails under a warm lamp; four pale fingers with pink nails hold the bed edge; then Rara whispers, eyes sliding down","Grandma close-up, puzzled smile","Rara points down with her eyes; under the bed two pale hands rest on the floor, one little finger is missing","Grandma laughs; a pink nail clipping falls, bounces, a pale hand pulls it into the dark","seen from above: the lamp dies, Grandma wakes; Rara's pillow is empty except for a red hair tie; two pale hands climb onto the mattress","the old hand rests on a small cold hand","Grandma's tender face on the pillow; then she touches fingers one, two, three","fingers eight, nine, ten; Grandma smiles: complete","silence, the pale fingers close around her hand; the door opens, Rara stands there with a candle; candlelight shows a dark head on Rara's pillow"]),
"K05": dict(no=5, folder="2026-12-22_k05-dipanggil-sekali", kota="Yogyakarta", prov="Yogyakarta", tayang="2026-12-25 19:00 WITA", kasus="Dipanggil dari Dapur", judul="Suara Rara dari Dapur, Nenek Disuruh Diam", sampul="SUARA RARA|*DARI DAPUR*",
  latar="Rumah Nenek di Yogyakarta, malam sampai subuh: kamar, lorong, dapur", buka="Rara berpesan ke Nenek: kalau nanti malam ia memanggil dari dapur, jangan dijawab. Nenek menurut.", pesan="Nenek cuma menuruti pesan cucunya.",
  kunci="dipanggil tengah malam jangan dijawab, suara dari dapur, animasi horor Indonesia, cerita horor pendek", tag5=["ceritahoror","animasihoror","hororindonesia","ceritamisteri","radiokentongan"],
  tag=["animasi horor","animasi horor indonesia","dipanggil tengah malam","suara dari dapur","cerita horor pendek","kartun horor","cerita misteri"],
  sematan="Bayangannya di dinding sudah beda sejak detik pertama. Kak Ratih baru lihat waktu diputar ulang. — Ratih, 101,3",
  balasan=[("bertanya Rara yang asli di mana","Kak Ratih juga masih menunggu ada yang memanggil lagi. — Ratih"),("bilang kasihan","Suaranya sempat jelas sekali. — Ratih"),("melihat bayangan di dinding","Jarinya lebih panjang, ya. — Ratih")],
  threads="\"Nek, kalau nanti malam Rara manggil dari dapur, jangan dijawab, ya.\"\n\n\"Kenapa?\"\n\n\"Itu bukan Rara.\"", story="Kalau cucumu berpesan begini, kamu menurut?", opsi="Menurut · Tetap buka",
  emosi="percaya yang dikhianati: pesan yang dituruti Nenek justru jebakan", kirim="teman menonton, untuk menebak sejak menit pertama mana yang palsu", pemicu=["Rara yang asli ada di mana","Bayangan di dinding yang tidak cocok","Kasihan pada yang menangis di dapur","Penonton video kuku: plester Rara ada di pipi yang lain"],
  makhluk="Tanpa nama; memakai wajah Rara. Yang janggal: bayangan berambut panjang dengan jari panjang, plester di pipi sebaliknya (dibanding video kuku), mata tanpa kilau. Tidak ada kekerasan; nasib Rara tidak diperlihatkan.",
  dj=(0, .2, "Di dinding: bayangan Rara berambut panjang dan berjari panjang; tidak disebut narasi."), dl=(5, 3.2, "Saat 'seperti pesannya': mata Rara di pelukan Nenek terbuka; tidak disebut narasi."), gema=["jangan dijawab", "Nggak dijawab"], twist=9, jeda=9, anak_aman=True,
  vis=["Rara holds Grandma's arm on the bed and warns her; her shadow on the wall has long loose hair and a long clawed hand above Grandma","Grandma close-up, puzzled","Rara close-up, a small smile appears","seen from above: Grandma hugs sleeping Rara under a batik blanket; then the dark corridor and the kitchen door","the door handle turns twice; small fingers reach out under the dark kitchen door","Grandma stays still, scared; in her arms Rara's eyes open and she smiles","the fingers slip back under the door","the gap is empty, damp drops on the floor, dawn light; Grandma opens the kitchen door","empty kitchen; words written in flour, light uncovers the second line; a red hair tie lies beside them","silence; Grandma freezes, Rara stands right behind her, smiling"]),
"K07": dict(no=7, folder="2026-12-23_k07-cermin-ditutup-kain", kota="Medan", prov="Medan, Sumatra Utara", tayang="2026-12-25 20:00 WITA", kasus="Cermin Ditutup Kain", judul="Kakek Lagi Dandan di Balik Kain Cermin", sampul="KAKEK LAGI|*DANDAN*",
  latar="Rumah Nenek di Medan, malam sesudah pemakaman Kakek: kamar dengan cermin besar yang ditutup kain", buka="Semua cermin ditutup kain karena Kakek baru dimakamkan. Tapi kata Rara, Kakek belum pergi. Ia lagi dandan.", pesan="Katanya Kakek mau jemput orang.",
  kunci="cermin ditutup kain saat ada yang meninggal, animasi horor Indonesia, cerita horor sedih", tag5=["ceritahoror","animasihoror","hororindonesia","ceritamisteri","radiokentongan"],
  tag=["animasi horor","animasi horor indonesia","cermin ditutup kain","mitos cermin","cerita horor pendek","kartun horor","cerita misteri"],
  sematan="Kebaya itu disimpan Nenek sejak hari pernikahannya. Kakek rupanya masih ingat. — Ratih, 101,3",
  balasan=[("menebak siapa yang dijemput","Yang sudah rapi. — Ratih"),("bilang sedih","Kak Ratih juga berhenti sebentar di bagian itu. — Ratih"),("cerita cermin di rumahnya ditutup","Biarkan tertutup dulu, ya. — Ratih")],
  threads="\"Nek, kain cerminnya jangan dibuka. Kakek lagi dandan.\"\n\nKakek baru dimakamkan tadi pagi.", story="Di rumahmu, cermin ditutup kalau ada yang meninggal?", opsi="Iya · Baru dengar",
  emosi="rindu yang menakutkan: suami yang sudah tiada datang menjemput istrinya", kirim="orang yang punya Nenek atau Kakek", pemicu=["Siapa yang dijemput Kakek","Kebaya pengantin di pantulan","Kebiasaan menutup cermin saat ada yang meninggal","Sedih atau seram"],
  makhluk="Kakek yang sudah meninggal, berpeci, tersenyum; hanya bayangan di kain lalu pantulan di cermin. Tidak ada kekerasan.",
  dj=(0, .2, "Di balik kain: bayangan orang berpeci menyisir; narasi hanya menyebut 'lagi dandan'."), dl=(6, .6, "Di pantulan: melati di konde Nenek padahal Nenek tidak memakainya; hanya kebaya yang disebut."), gema=["Kakek lagi dandan", "Nenek juga sudah rapi"], twist=7, jeda=7,
  vis=["Rara points at a tall mirror covered with cloth; the lit shadow of a man in a peci combs behind the cloth","Grandma in mourning clothes, tears; Grandpa's framed photo with jasmine and candles","Grandma close-up, trembling","Rara shrugs with both palms open","night: the shadow combs behind the cloth, Grandma listens; close on the comb","Grandma's hand pulls the cloth aside; the mirror shows an empty room","the mirror shows Grandma in her wedding kebaya with jasmine in her hair","silence; Rara smiles in the doorway; in the mirror Grandpa stands behind Grandma with a hand on her shoulder"]),
}
def main(kode, folder, pra=False):
    d = D[kode]; f = pathlib.Path(folder); L = [b for b in (f/"naskah_suara.txt").read_text().splitlines() if b.strip()]
    siapa = [b.split(":", 1)[0].strip() for b in L]; teks = [re.sub(r"\[[^\]]*\]\s*", "", b.split(":", 1)[1]).strip() for b in L]
    if pra:
        B, t = [], .1
        for b in teks: B.append({"mulai": t}); t += len(re.findall(r"[\w'’-]+", b)) / 2.2 + b.count("...") * .35 + .4
        dur = t
    else:
        H = json.loads((f/"_kerja/linimasa_hasil.json").read_text()); B, dur = H["baris"], H["durasi"]
    assert len(teks) == len(B) == len(d["vis"]), (kode, len(teks), len(B), len(d["vis"]))
    lama = json.loads((REPO/"antrean"/d["folder"]/"naskah.json").read_text()); Kl = lama["kasus"]; det = lambda q: round(B[q[0]]["mulai"] + q[1], 1)
    K = {"nomor": d["no"], "bagian": 1, "total_bagian": 1, "judul": d["kasus"], "tempat": f"Rumah (fiktif) di {d['prov']}", "pantangan": Kl.get("pantangan", "") , "sumber_pantangan": Kl.get("sumber_pantangan", []), "sudut": "dialog", "tokoh": {"Rara": "cucu, 8 tahun", "Nenek": "pengasuh Rara", "Kak Ratih": "narator"},
         "gema": d["gema"], "makhluk": d["makhluk"], "pemicu_komentar": d["pemicu"], "detail_janggal": {"detik": det(d["dj"]), "deskripsi": d["dj"][2]}, "detail_lain": [{"detik": det(d["dl"]), "deskripsi": d["dl"][2]}], "kejadian_pertama": {"detik": 0.0, "apa": teks[0]}, "latar_detik": None, "tanpa_latar": True, "emosi": d["emosi"], "dikirim_ke": d["kirim"], "nama_tokoh": ["Rara", "Nenek"],
         "orisinal": "Cerita karangan tim. Pola yang dipelajari dari riset 24 Des (ucapan anak yang ganjil, bukti malam itu, ucapan terakhir membalik arti) hanya pola; tokoh, benda, kejadian, dan kalimat milik sendiri."}
    if d.get("anak_aman"): K["anak_aman"] = True
    N = {"format_resep": "satu-kasus", "versi": 4, "judul": d["judul"], "latar": d["latar"], "pembuka": "kejadian", "kasus": K, "catatan": "Versi 4, 24 Des 2026 siang: gaya RUMAH NENEK (wajah jelas, kamar terang) dan dialog Rara-Nenek, hasil riset 489 Shorts. Bukti: laporan/2026-12-24/riset-lengkap.md.", "adegan": []}
    for i, (t, b, s) in enumerate(zip(teks, B, siapa)):
        a = {"dtk": [round(b["mulai"], 1) if i else 0, round(B[i+1]["mulai"], 1) if i+1 < len(B) else round(dur, 1)], "narasi": t, "visual": GAYA + ", " + d["vis"][i], "pembicara": SIAPA[s][0]}
        if i == 0: a["teks_layar"] = d["sampul"].replace("|", " ").replace("*", "")
        if i == d["twist"]: a["twist"] = True
        if i == d["jeda"]: a["jeda"] = True
        N["adegan"].append(a)
    (f/"naskah.json").write_text(json.dumps(N, ensure_ascii=False, indent=1))
    ht = lambda L: " ".join("#"+x for x in L); jyt = f"{d['judul']} {ht(TAGYT)}"
    dyt = f"{d['buka']}\nKasus {d['no']:02d} · {d['prov']}.\n{FI}\n\n{ht(TAGYT)}"; cap = f"{d['pesan']}\n{FI}\n{ht(d['tag5'])}"
    U = {"label_ai": True, "label_konten_ai": True, "catatan": "unggah manual", "untuk_anak": False, "jadwal": d["tayang"],
         "youtube": {"judul": jyt, "deskripsi": dyt, "playlist": "Rara & Nenek", "tag": d["tag"], "komentar_tersemat": d["sematan"]},
         "tiktok": {"caption": cap}, "instagram": {"caption": cap}, "facebook": {"caption": cap},
         "pendukung": {"threads": d["threads"] + "\n\n(cerita fiksi) — Ratih, 101,3", "story": d["story"], "stiker_pilihan": d["opsi"], "balasan_siap": [{"bila": a, "balas": b} for a, b in d["balasan"]]}}
    (f/"unggah.json").write_text(json.dumps(U, ensure_ascii=False, indent=1)); bl = "\n".join(f"- Penonton {a}: \"{b}\"" for a, b in d["balasan"])
    (f/"seo.md").write_text(f"""# {kode} "{d['kasus']}" — teks publik versi 4, 24 Des (Rudi; diperiksa Ken)
**Kata kunci:** {d['kunci']}. (Tanpa data volume pencarian.)
**Judul YouTube ({len(jyt)} huruf):** {jyt}
**Teks sampul:** {d['sampul'].replace('|', ' | ')}
**Emosi utama:** {d['emosi']} · **Orang akan mengirimnya ke:** {d['kirim']}
**Deskripsi YouTube:**
```
{dyt}
```
**Caption TikTok/Instagram/Facebook (5 tagar):**
```
{cap}
```
**Komentar tersemat (Ratih; pernyataan):** "{d['sematan']}"
**Balasan siap pakai (30 menit pertama):**
{bl}
**Threads (teks saja):**
```
{U['pendukung']['threads']}
```
**Story Instagram/Facebook:** "{d['story']}" + stiker pilihan: {d['opsi']}
Tanpa ajakan suka/ikuti/bagikan. Tidak dibuat untuk anak-anak. Label konten AI: NYALA.
""")
    (f/"paket_unggah.md").write_text(f"""# Paket unggah MANUAL Bos — {d['judul']} ({kode}, versi 4)
Rudi, 24 Des 2026. Shorts 9:16, {dur:.0f} detik. Isi sama dengan `unggah.json`.
**Usulan tayang:** {d['tayang']} · **Label konten AI: NYALA** · **Tidak dibuat untuk anak-anak** · playlist "Rara & Nenek" · Sampul: thumbnail.png.

## YouTube Shorts
Judul: {jyt}
Deskripsi:
```
{dyt}
```
Komentar tersemat: {d['sematan']}

## TikTok / Instagram Reels / Facebook Reels
```
{cap}
```
Lokasi (TikTok & Instagram): {d['kota']}

## Sesudah tayang (±5 menit)
1. 30 menit pertama, balas komentar sebagai Ratih:
{bl}
2. Story Instagram & Facebook: bagikan Reels-nya, tulis "{d['story']}", stiker pilihan {d['opsi']}.
3. Threads (teks saja):
```
{U['pendukung']['threads']}
```
""")
    (f/"aset_manifest.md").write_text(f"""# Manifes aset — {kode} (versi 4, gaya RUMAH NENEK)
Semua gambar: kode sendiri (`studio-aset/cetakan-horor/rumah.js`, adegan `r{d['no']}_*`); tokoh Rara & Nenek rancangan sendiri. Semua efek bunyi, suasana{', dan nada kotak musik' if kode == 'K07' else ''}: disintesis `mesin.py`/`scripts/suasana.py`{' (melodi karangan sendiri)' if kode == 'K07' else ''}. Suara: ElevenLabs eleven_v4 (akun Bos) — Ratih "Antari", Rara "Kak Ceria", Nenek "Bunaya". Huruf: Poppins/Lora/DejaVu (lisensi terbuka). Tanpa rekaman, foto, musik, atau gambar pihak lain.
""")
    print(kode, "ok", "PRA" if pra else "", f"{dur:.1f} dtk", "judul", len(jyt), "detail", K["detail_janggal"]["detik"])
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], "--pra" in sys.argv)
