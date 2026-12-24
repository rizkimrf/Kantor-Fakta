#!/usr/bin/env python3
"""paket3.py <kode> <folder kerja> [--pra]: naskah.json, seo.md, unggah.json, paket_unggah.md versi 3 dari satu data.
--pra = sebelum suara ada (detik diperkirakan dari jumlah kata) supaya cek_standar & cek_monetisasi bisa jalan SEBELUM rekam."""
import json, re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
GAYA = "silhouette noir, teal night, one human-like pale face at the climax only, drifting haze, film grain, no blood, no cartoon faces, everyday home objects"
FI = "Cerita fiksi. Semua tokoh dan kejadian rekaan."
D = {
"K05": dict(no=5, folder="2026-12-22_k05-dipanggil-sekali", kota="Yogyakarta", prov="Yogyakarta", tayang="2026-12-24 19:00 WITA", judul="Ibu memanggilmu dari dapur, padahal Ibu tidur di sebelahmu", layar="IBU TIDUR DI SEBELAHMU", sampul="IBU TIDUR|*DI SEBELAHMU*",
  buka="Ibu memanggilmu dari dapur. Padahal Ibu sedang tidur di sebelahmu.", pesan="Kalau tengah malam kamu dipanggil cuma sekali... pastikan dulu Ibu ada di mana.",
  kunci="dipanggil tengah malam jangan dijawab, suara ibu memanggil, cerita horor Jogja, cerita seram rumah", tyt=["ceritahoror","hororindonesia","yogyakarta"], tag5=["ceritahoror","ceritaseram","hororindonesia","yogyakarta","radiokentongan"],
  tag=["cerita horor","dipanggil tengah malam","suara ibu memanggil","cerita horor jogja","cerita seram","horor indonesia","misteri rumah"],
  sematan="Dari tadi Kak Ratih cuma melihat kamu. Ternyata yang tidur di belakangmu sempat membuka mata. — Ratih, 101,3",
  balasan=[("menyuruh jangan dijawab","Kalau yang memanggil itu Ibumu sendiri? — Ratih"),("melihat mata Ibu terbuka","Dia sudah bangun dari tadi, ya... — Ratih"),("cerita pernah dipanggil","Sekali, atau lebih dari sekali? — Ratih")],
  threads="Suara Ibu memanggilmu dari dapur.\n\nIbu sedang tidur di sebelahmu.\n\nJangan dijawab dulu.", story="Tengah malam, Ibu memanggilmu sekali dari dapur.", opsi="Jawab · Diam",
  emosi="rindu dan takut pada suara Ibu sendiri", kirim="kakak, adik, atau teman sekamar", pemicu=["Jangan dijawab, atau jawab karena rindu","\"Mulut yang salah\": siapa yang seharusnya dibungkam","Mata Ibu yang sempat terbuka","Pesan nenek versi daerah penonton","Pernah dipanggil suara orang rumah"],
  makhluk="Tanpa nama; sosok terlalu tinggi berbaju rumah seperti Ibu, leher tertekuk, rambut panjang; meniru suara orang rumah. Ibu hilang tanpa diperlihatkan (tanpa kekerasan).",
  dj=(7, 1.0, "Saat \"Aku menutup mulut yang salah\": Ibu di belakang anak itu membuka mata sebentar; tidak disebut narasi."), dl=(1, 2.6, "Saat \"jangan dijawab. Nanti dia masuk\": tangan pucat merayap di dinding; tidak disebut narasi."), latar=None, twist=10, jeda=8,
  vis=["dark kitchen doorway, a figure like Mother whose neck bends too far; Mother asleep right beside the child","the child listens; a pale hand crawls on the wall (never mentioned)","the child covers their own mouth; one wide eye in the dark","a kitchen chair slides; the figure walks down the hallway; two bare feet stop in the gap under the bedroom door","the feet stop; the child lets the hand sink, thinking it left; the feet are still under the door, toes curling (never mentioned)","the door handle moves; the child hears their own voice; sleeping Mother's face","Mother's lips move, half asleep","the child still covers their own mouth; behind them Mother's eyes open for a moment (never mentioned)","silence, then the door opens on a body taller than the frame; the head comes down","the bed: Mother's pillow is dented and empty","the child listens; the figure stands in the kitchen doorway again","the hand leaves the mouth; the mouth begins to open"]),
"K04": dict(no=4, folder="2026-12-22_k04-jemuran-sampai-malam", kota="Banjarmasin", prov="Banjarmasin, Kalimantan Selatan", tayang="2026-12-24 20:00 WITA", judul="Kamu lupa angkat jemuran, tapi daster Ibu masih hangat", layar="DASTER IBU MASIH HANGAT", sampul="DASTER IBU|*MASIH HANGAT*",
  buka="Kamu lupa angkat jemuran. Hujan dari sore, tapi daster Ibu hangat, seperti baru dipakai orang.", pesan="Yang jemurannya masih di luar jam segini... masukkan dulu.",
  kunci="jemur baju malam, pamali jemuran malam, cerita kuyang, cerita horor Banjarmasin", tyt=["ceritahoror","pamali","kuyang"], tag5=["ceritahoror","pamali","kuyang","banjarmasin","radiokentongan"],
  tag=["cerita horor","jemur baju malam","pamali jemuran malam","kuyang","banjarmasin","horor kalimantan","cerita seram","horor indonesia"],
  sematan="Waktu disebut \"sendirian\", di dinding kamar itu ada yang lewat. — Ratih, 101,3",
  balasan=[("jemurannya masih di luar","Raba dulu kainnya. — Ratih"),("melihat bayangan di dinding","Kamu lihat juga? Kak Ratih kira cuma Kak Ratih. — Ratih"),("bertanya nasib adiknya","Adikmu tidur nyenyak. Justru itu yang bikin Kak Ratih tidak tidur. — Ratih")],
  threads="Hujan dari sore.\n\nDaster Ibu di jemuran kering. Hangat.\n\nDi lengannya ada bekas bedak bayi.", story="Jemuran di rumahmu sudah masuk semua?", opsi="Sudah · Belum",
  emosi="panik seorang kakak yang lupa tugas rumah, lalu adiknya terancam", kirim="kakak atau adik yang suka lupa angkat jemuran", pemicu=["\"Kecuali malam ini\": jemurannya masih di luar","Lupa angkat jemuran lalu dimarahi Ibu (semua pernah)","Menebak sendiri nama makhluknya (kuyang tidak disebut di suara)","Pantangan jemuran versi daerah penonton"],
  makhluk="Kuyang (folklor Kalimantan): hanya kepala berambut panjang; meminjam daster supaya punya badan; rambutnya menjadi lengan. Bayi hanya digendong dan tidur, tidak dilukai.",
  dj=(4, .9, "Saat \"Adikmu... sendirian di kamar\": bayangan daster lewat di dinding kamar bayi; tidak disebut narasi."), dl=(0, .6, "Di pembuka: uap hangat keluar dari kerah daster yang kosong; tidak disebut narasi."), latar=None, twist=9, jeda=8, anak_aman=True,
  vis=["night rain; a flowered house dress on the line, warm vapour from its empty collar; a hand touches it","close: the cloth swells and sinks under the palm like breathing","long black hair in the collar; fingers pull one strand, it does not end","the sleeve: a baby-powder handprint","dark baby room, a dress-shaped shadow crosses the wall (never mentioned)","the older sibling runs down the hallway; the bedroom door is ajar","the door opens; the baby sleeps in the crib","outside in the rain the line is empty, two pegs swing","silence, then a pale human face half covered by wet hair; the dress holds the swaddled, sleeping baby with arms made of hair","hair rises inside the collar of the dress; under the hem there are no feet; a head with long hair floats alone in the rain","orange dusk, the dress is taken from the line; then night rain, the dress is out there again"]),
"K06": dict(no=6, folder="2026-12-23_k06-potong-kuku-malam", kota="Bandung", prov="Bandung, Jawa Barat", tayang="2026-12-25 19:30 WITA", judul="Kuku yang tadi kamu buang, jatuh lagi di bantalmu", layar="KUKUNYA BALIK LAGI", sampul="KUKUNYA|*BALIK LAGI*",
  buka="Kuku yang tadi kamu buang jatuh di bantalmu. Dibuang lagi. Balik lagi, jadi dua.", pesan="Yang baru potong kuku malam ini... hitung dulu sebelum tidur.",
  kunci="potong kuku malam hari, pamali potong kuku, mitos potong kuku malam, cerita horor Bandung", tyt=["ceritahoror","pamali","potongkuku"], tag5=["ceritahoror","pamali","potongkuku","bandung","radiokentongan"],
  tag=["cerita horor","potong kuku malam","pamali potong kuku","mitos potong kuku malam","cerita horor bandung","cerita seram","horor indonesia"],
  sematan="Kak Ratih ikut menghitung sampai sepuluh, baru sadar ada rambut yang turun pelan di belakangmu. — Ratih, 101,3",
  balasan=[("baru saja potong kuku","Dibuang di mana? — Ratih"),("mau tidur mengepal","Bagus. Dua-duanya ya. — Ratih"),("cerita pamali di rumahnya","Ibumu benar. Daerah mana itu? — Ratih")],
  threads="Sepuluh jari.\n\nSepuluh potong kuku.\n\nYang kesebelas warnanya hitam.", story="Pernah potong kuku malam-malam?", opsi="Pernah · Tidak berani",
  emosi="geli lalu ngeri pada kebiasaan sendiri", kirim="orang rumah yang suka potong kuku malam", pemicu=["\"Sekarang... jarimu\"","Kebiasaan potong kuku malam","Kuku kesebelas punya siapa","Rambut yang turun di belakangnya"],
  makhluk="Tanpa nama; bergantung di langit-langit, rambut & kuku sangat panjang; mengembalikan kuku lalu meminta jari. Ancaman diucapkan, tidak diperlihatkan (tanpa luka, tanpa darah).",
  dj=(4, 2.2, "Saat menghitung jari: rambut hitam sangat panjang turun pelan dari langit-langit di belakangnya; tidak disebut narasi."), dl=(2, 4.4, "Saat \"seperti ada yang menyusun\": bayangan jari panjang di atas deretan kuku; tidak disebut narasi."), latar=None, twist=8, jeda=8,
  vis=["a nail clipping falls slowly from above onto the pillow beside a sleeping face; tips of long hair at the top edge (never mentioned)","she throws it under the bed; a second one lands","she throws them out of the window; five lie in a neat row; the shadow of long fingers moves the last one (never mentioned)","she pretends to sleep; three more land on the pillow","ten clippings in two rows; she counts on her fingers, long hair comes down behind her (never mentioned)","an eleventh one falls: long and black","her profile; she looks under the bed; nothing","her eyes go up; long hair hangs in front of her","silence, then an upside-down pale human face right above","the figure hangs from the ceiling over her; a long pale hand opens in front of her"]),
"K07": dict(no=7, folder="2026-12-23_k07-cermin-ditutup-kain", kota="Medan", prov="Medan, Sumatra Utara", tayang="2026-12-26 19:30 WITA", judul="Kamu melambai ke cermin, pantulanmu diam saja", layar="PANTULANMU DIAM SAJA", sampul="PANTULANMU|*DIAM SAJA*",
  buka="Kamu melambaikan tangan ke cermin. Pantulanmu diam saja. Kamu mundur, dia malah maju.", pesan="Kalau di rumah ada cermin yang ditutup kain... biarkan saja tertutup.",
  kunci="cermin ditutup kain saat ada yang meninggal, pantulan tidak bergerak, mitos cermin, cerita horor Medan", tyt=["ceritahoror","hororindonesia","cermin"], tag5=["ceritahoror","pamali","cermin","medan","radiokentongan"],
  tag=["cerita horor","cermin ditutup kain","pantulan cermin","mitos cermin","cerita horor medan","cerita seram","horor indonesia"],
  sematan="Kak Ratih memutar ulang dari awal. Sekarang Kak Ratih tidak yakin lagi, yang melambai pertama kali itu kamu... atau bukan. — Ratih, 101,3",
  balasan=[("menebak yang asli di dalam cermin","Lihat siapa yang menangis. — Ratih"),("menutup cermin kamarnya","Ikat kainnya. — Ratih"),("jadi takut lihat cermin","Coba melambai. Pelan-pelan. — Ratih")],
  threads="Nenek baru meninggal.\n\nSemua cermin di rumah harus ditutup kain.\n\nKamu lupa satu.", story="Yang melambai pertama kali itu siapa?", opsi="Kamu · Bukan kamu",
  emosi="penasaran yang ingin diperdebatkan (yang asli yang mana)", kirim="teman menonton, untuk menebak bareng", pemicu=["Yang melambai di awal: dia atau kamu","Kebiasaan menutup cermin saat ada yang meninggal","Salahnya di lupa atau di membuka","Ujung jari di bingkai bawah cermin"],
  makhluk="Pantulan diri sendiri yang keluar dari cermin dan bertukar tempat; wajah manusia, senyum terlalu lebar. Tanpa luka.",
  dj=(4, .9, "Saat cermin ditutup: ujung jari pucat mencengkeram bingkai bawah cermin; tidak disebut narasi."), dl=(3, 1.2, "Saat \"Semua cermin harus ditutup kain\": salah satu kain bergerak seperti didorong dari dalam; tidak disebut narasi."), latar=None, twist=8, jeda=6,
  vis=["a hand waves at an old mirror; the reflection stands still and looks out","she steps back; the reflection walks forward","a portrait with a black ribbon; she cries; the reflection smiles too wide","mirrors under white cloth, one cloth moves (never mentioned); the uncovered one: palms on the glass","she throws the cloth over it; pale fingertips hold the lower frame (never mentioned); the cloth breathes, then stops","her hand lifts the cloth; the mirror shows the room but not her","silence, then her own pale face, smiling, outside the mirror, behind her","fingers on her shoulder; the cloth on the floor","the one outside waves; the real girl bangs on the glass from inside"]),
}
def main(kode, folder, pra=False):
    d = D[kode]; f = pathlib.Path(folder)
    teks = [re.sub(r"\[[^\]]*\]\s*", "", b).strip() for b in (f/"naskah_suara.txt").read_text().splitlines() if b.strip()]
    if pra:
        B, t = [], .1
        for b in teks: B.append({"mulai": t}); t += len(re.findall(r"[\w'’-]+", b)) / 2.05 + b.count("...") * .3 + .35
        dur = t
    else:
        H = json.loads((f/"_kerja/linimasa_hasil.json").read_text()); B, dur = H["baris"], H["durasi"]
    assert len(teks) == len(B) == len(d["vis"]), (kode, len(teks), len(B), len(d["vis"]))
    lama = f/"naskah.json" if (f/"naskah.json").exists() else REPO/"antrean"/d["folder"]/"naskah.json"
    N = json.loads(lama.read_text()); K = N["kasus"]; det = lambda q: round(B[q[0]]["mulai"] + q[1], 1)
    K.update(detail_janggal={"detik": det(d["dj"]), "deskripsi": d["dj"][2]}, detail_lain=[{"detik": det(d["dl"]), "deskripsi": d["dl"][2]}], kejadian_pertama={"detik": 0.0, "apa": teks[0]}, latar_detik=None, tanpa_latar=True,
             emosi=d["emosi"], dikirim_ke=d["kirim"], pemicu_komentar=d["pemicu"], makhluk=d["makhluk"], sudut="kamu", nama_tokoh=[]); K.pop("dilema", None)
    if d.get("anak_aman"): K["anak_aman"] = True
    N.update(versi=3, judul=d["judul"], pembuka="kejadian", catatan="Versi 3, 24 Des 2026 (Bos 02.09-02.12: riset akar masalah dulu, naskah diperkuat, suara baru diizinkan): Ratih menceritakan malam penonton sendiri (\"kamu\"), kalimat 1 = hal sehari-hari + hal mustahil tanpa nama, 35-45 dtk, tanpa perkenalan, kalimat terakhir menyambung ke kalimat pertama. Bukti: laporan/2026-12-24/akar-masalah-youtube.md.")
    N["adegan"] = []
    for i, (t, b) in enumerate(zip(teks, B)):
        a = {"dtk": [round(b["mulai"], 1) if i else 0, round(B[i+1]["mulai"], 1) if i+1 < len(B) else round(dur, 1)], "narasi": t, "visual": GAYA + ", " + d["vis"][i], "pembicara": "ratih"}
        if i == 0: a["teks_layar"] = d["layar"]
        if i == d["twist"]: a["twist"] = True
        if i == d["jeda"]: a["jeda"] = True
        N["adegan"].append(a)
    (f/"naskah.json").write_text(json.dumps(N, ensure_ascii=False, indent=1))
    ht = lambda L: " ".join("#"+x for x in L); k4 = kode == "K04"
    dyt = f"{d['buka']}\n{d['pesan']}\nKasus {d['no']:02d} · {d['prov']}.\n{FI}\n\n{ht(d['tyt'])}"; cap = f"{d['pesan']}\n{FI}\n{ht(d['tag5'])}"
    U = {"label_ai": True, "label_konten_ai": True, "catatan": "unggah manual", "untuk_anak": False, "jadwal": d["tayang"],
         "youtube": {"judul": d["judul"], "deskripsi": dyt, "playlist": "Kasus", "tag": d["tag"], "komentar_tersemat": d["sematan"]},
         "tiktok": {"caption": cap}, "instagram": {"caption": cap}, "facebook": {"caption": cap},
         "pendukung": {"threads": d["threads"] + "\n\n(cerita fiksi) — Ratih, 101,3", "story": d["story"], "stiker_pilihan": d["opsi"], "balasan_siap": [{"bila": a, "balas": b} for a, b in d["balasan"]]}}
    (f/"unggah.json").write_text(json.dumps(U, ensure_ascii=False, indent=1)); bl = "\n".join(f"- Penonton {a}: \"{b}\"" for a, b in d["balasan"])
    (f/"seo.md").write_text(f"""# {kode} "{K['judul']}" — teks publik versi 3, 24 Des (Rudi; diperiksa Ken)
**Kata kunci:** {d['kunci']}. (Tanpa data volume pencarian.)
**Judul ({len(d['judul'])} huruf):** {d['judul']}
**Label layar:** KASUS {d['no']:02d} · {d['kota'].upper()} (muncul sesudah detik 12)
**Teks sampul / judul pembuka:** {d['sampul'].replace('|', ' | ')}
**Emosi utama:** {d['emosi']} · **Orang akan mengirimnya ke:** {d['kirim']}
**Deskripsi YouTube:**
```
{dyt}
```
**Caption TikTok/Instagram/Facebook (5 tagar = batas TikTok & Instagram):**
```
{cap}
```
**Komentar tersemat (Ratih; pernyataan, bukan pertanyaan):** "{d['sematan']}"
**Balasan siap pakai (30 menit pertama):**
{bl}
**Threads (teks saja, tanpa tautan):**
```
{U['pendukung']['threads']}
```
**Story Instagram/Facebook:** "{d['story']}" + stiker pilihan: {d['opsi']}
Tanpa ajakan suka/ikuti/bagikan/komentar. Tidak dibuat untuk anak-anak. Label konten AI: NYALA.
""")
    (f/"paket_unggah.md").write_text(f"""# Paket unggah MANUAL Bos — {d['judul']} ({kode}, versi 3)
Rudi, 24 Des 2026. Shorts 9:16, {dur:.0f} detik. Isi sama dengan `unggah.json`.
**Usulan tayang:** {d['tayang']} · **Label konten AI: NYALA** · **Tidak dibuat untuk anak-anak** · playlist "Kasus" · Sampul: thumbnail.png.

## YouTube Shorts
Judul: {d['judul']}
Deskripsi:
```
{dyt}
```
Komentar tersemat: {d['sematan']}

{('> **K04 di Instagram & Facebook: jangan diunggah lagi.** Bos sudah menandai versi lama terunggah di sana (23 Des 18.41). Bila ternyata masih terjadwal, ganti dengan versi ini; bila sudah tayang, biarkan. Versi 3 ini untuk YouTube dan TikTok.' + chr(10) + chr(10)) if k4 else ''}## TikTok / Instagram Reels / Facebook Reels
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
    print(kode, "ok", "PRA" if pra else "", f"{dur:.1f} dtk", "judul", len(d["judul"]), "detail", K["detail_janggal"]["detik"])
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], "--pra" in sys.argv)
