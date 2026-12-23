#!/usr/bin/env python3
"""Tulis naskah.json, seo.md, unggah.json, paket_unggah.md versi 24 Des dari satu data. Pakai: paket.py <kode> <folder kerja>"""
import json, re, sys, pathlib
GAYA = "silhouette noir, teal night, one human-like pale face at the climax only, drifting haze, film grain, no blood, no cartoon faces, everyday home objects"
D = {
"K04": dict(no=4, kota="Banjarmasin", prov="Banjarmasin, Kalimantan Selatan", tayang="2026-12-24 19:30 WITA", judul="Daster di jemuran itu pindah sendiri", layar="DASTERNYA PINDAH SENDIRI", sampul="DASTERNYA|*PINDAH SENDIRI*",
  buka="Tidak ada angin, tapi daster di jemuran itu bergoyang. Waktu Lina berkedip, daster itu sudah lebih dekat ke pintu.",
  pesan="Yang jemurannya masih di luar jam segini... masukkan dulu.",
  kunci="jemur baju malam, pamali jemuran malam, cerita kuyang, cerita horor Banjarmasin", tyt=["ceritahoror","pamali","kuyang"], tag5=["ceritahoror","pamali","kuyang","banjarmasin","radiokentongan"],
  tag=["cerita horor","jemur baju malam","pamali jemuran malam","kuyang","banjarmasin","horor kalimantan","cerita seram","horor indonesia"],
  sematan="Kak Ratih baru sadar waktu diputar ulang. Pas lampu dapurnya mati, yang di luar jendela itu bukan cuma daster. — Ratih, 101,3",
  balasan=[("jemurannya masih di luar","Jangan diintip dari jendela dapur ya. — Ratih"),("melihat kepala di jendela","Kamu lihat juga? Kak Ratih kira cuma Kak Ratih. — Ratih"),("cerita pamali di rumahnya","Nenekmu tahu sesuatu. Daerah mana itu? — Ratih")],
  threads="Aturan di rumah Lina cuma satu: jam enam sore, jemuran harus sudah masuk.\n\nMalam ini ia lupa satu daster.\n\nSekarang talinya kosong. Jepitannya masih bergoyang.", story="Jemuran di rumahmu sudah masuk semua?", opsi="Sudah · Belum",
  emosi="cemas di rumah sendiri (ibu sendirian dengan bayi)", kirim="ibu, istri, atau teman kos yang jemurannya masih di luar",
  latar_detik=17.6, detail=(19.2,"Saat \"Di rumah cuma ada Lina dan bayinya\": bayangan daster lewat di dinding kamar bayi; tidak disebut narasi."), detail2=(10.8,"Saat lampu dapur dimatikan: kepala berambut panjang di luar jendela, sekejap; tidak disebut narasi."),
  twist=9, jeda=8, vis=["flowered house dress on a clothesline sways with no wind; seen from inside the kitchen window","an eye blinks; same window, the dress is now much closer to the door","a hand turns the door key; kitchen lamp goes out; a long-haired head outside the window for a moment (never mentioned)","same window, the line is empty, two pegs still swing","dark baby room, the shadow of a dress crosses the wall (never mentioned); a phone screen: husband, no answer","dark hallway, bedroom door ajar, the dress stands behind the gap","mother runs down the hallway; the dress stands upright beside the crib","empty sleeve; hem above the floor, no feet; dark hair rises from the collar","silence, then a pale human face half covered by wet hair; it turns in the room","a head with very long hair floats, no body; mother frozen; the dress bends over the crib","the dress on the line again, the same picture as the first frame"]),
"K05": dict(no=5, kota="Yogyakarta", prov="Yogyakarta", tayang="2026-12-25 19:30 WITA", judul="Dipanggil dari dapur, padahal Ibu tidur di sebelahnya", layar="ITU BUKAN SUARA IBU", sampul="ITU BUKAN|*SUARA IBU*",
  buka="Dari dapur yang gelap, suara Ibu memanggil Bayu. Padahal Ibu sedang tidur di sebelahnya.",
  pesan="Kalau tengah malam namamu dipanggil sekali... pastikan dulu Ibu ada di mana.",
  kunci="dipanggil tengah malam jangan dijawab, suara ibu memanggil, cerita horor Jogja, cerita seram rumah", tyt=["ceritahoror","hororindonesia","yogyakarta"], tag5=["ceritahoror","ceritaseram","hororindonesia","yogyakarta","radiokentongan"],
  tag=["cerita horor","dipanggil tengah malam","suara ibu memanggil","cerita horor jogja","cerita seram","horor indonesia","misteri rumah"],
  sematan="Kak Ratih dari tadi cuma melihat Bayu. Ternyata yang tidur di belakangnya sempat membuka mata. — Ratih, 101,3",
  balasan=[("pernah dipanggil suara orang rumah","Sekali, atau lebih dari sekali? — Ratih"),("melihat mata Ibu terbuka","Dia sudah bangun dari tadi, ya... — Ratih"),("cerita pengalaman sendiri","Waktu itu kamu jawab? — Ratih")],
  threads="Suara Ibu memanggilku dari dapur.\n\nIbu sedang tidur di sebelahku.\n\nAku belum menjawab.", story="Tengah malam, namamu dipanggil sekali dari dapur.", opsi="Jawab · Diam",
  emosi="rasa aman yang dicuri (suara Ibu sendiri)", kirim="kakak, adik, atau teman sekamar",
  latar_detik=None, detail=(None,"Saat \"Lama... tidak ada suara\": Ibu yang tidur di belakang Bayu membuka mata sebentar; tidak disebut narasi."), detail2=(None,"Saat \"Yang menjawab... akan didatangi\": tangan pucat merayap di dinding dapur; tidak disebut narasi."),
  twist=10, jeda=9, vis=["dark kitchen doorway, a figure like Mother whose neck bends too far; the boy sits up","Mother asleep right beside him","the boy covers his mouth; behind him Mother's eyes open for a moment (never mentioned)","grandmother's warning; a pale hand crawls on the kitchen wall (never mentioned)","a kitchen chair slides by itself; bare feet walk down the hallway","two thin bare feet step into the gap under the bedroom door, one step, then another, and stop","the door from inside; the boy's wide eye","the boy alone in the dark; he hears his own voice","Mother, half asleep, answers","silence, then the door opens on a body taller than the frame; the head comes down","the copied voice; long shadow over sleeping Mother","the same figure in the kitchen doorway as the first frame"]),
"K06": dict(no=6, kota="Bandung", prov="Bandung, Jawa Barat", tayang="2026-12-26 19:30 WITA", judul="Kuku yang ia buang, kembali lagi ke bantalnya", layar="KUKUNYA KEMBALI LAGI", sampul="KUKUNYA|*KEMBALI LAGI*",
  buka="Baru mau tidur, ada yang jatuh di bantal Sari: satu potong kuku. Kukunya sendiri, yang tadi ia buang.",
  pesan="Yang baru potong kuku malam ini... hitung dulu sebelum tidur.",
  kunci="potong kuku malam hari, pamali potong kuku, mitos potong kuku malam, cerita horor Bandung", tyt=["ceritahoror","pamali","potongkuku"], tag5=["ceritahoror","pamali","potongkuku","bandung","radiokentongan"],
  tag=["cerita horor","potong kuku malam","pamali potong kuku","mitos potong kuku malam","cerita horor bandung","cerita seram","horor indonesia"],
  sematan="Kak Ratih ikut menghitung sampai sepuluh, baru sadar ada rambut yang turun pelan di belakangnya. — Ratih, 101,3",
  balasan=[("baru saja potong kuku","Dibuang di mana? — Ratih"),("bertanya kuku kesebelas","Yang jelas bukan punya Sari. — Ratih"),("cerita pamali di rumahnya","Ibumu benar. Daerah mana itu? — Ratih")],
  threads="Sepuluh jari.\n\nSepuluh potong kuku.\n\nYang kesebelas warnanya hitam.", story="Pernah potong kuku malam-malam?", opsi="Pernah · Tidak berani",
  emosi="geli dan ngeri pada kebiasaan sendiri", kirim="orang rumah yang suka potong kuku malam",
  latar_detik=None, detail=(None,"Saat Sari menghitung: rambut hitam sangat panjang turun pelan dari langit-langit di belakangnya; tidak disebut narasi."), detail2=(None,"Saat \"Seperti ada yang menyusun\": bayangan jari panjang di atas deretan kuku; tidak disebut narasi."),
  twist=9, jeda=8, vis=["a pale hand with long nails puts a nail clipping on the pillow beside a sleeping woman","the clipping on the sheet; her frozen profile; she throws it away","she throws it under the bed again; two, then three come back","clippings in a neat row beside her hand; the shadow of long fingers moves the last one (never mentioned)","she counts on her fingers; behind her very long black hair slowly comes down from the ceiling (never mentioned); ten clippings in two rows","an eleventh one falls: long and black","her profile; the view goes down to the gap under the bed","the gap is empty, a phone light sweeps","silence, then an upside-down pale human face drops from above and smiles; the figure hangs from the ceiling right over her, long nails on both sides of her head","a long pale hand opens in front of her, then pushes the nail clipper forward","a nail being cut; the same pillow and hand as the first frame"]),
"K07": dict(no=7, kota="Medan", prov="Medan, Sumatra Utara", tayang="2026-12-27 19:30 WITA", judul="Ia melambai ke cermin, pantulannya diam saja", layar="PANTULANNYA DIAM SAJA", sampul="PANTULANNYA|*DIAM SAJA*",
  buka="Tia melambaikan tangan ke cermin Nenek. Pantulannya diam saja, lalu maju sampai wajahnya menempel di kaca.",
  pesan="Kalau di rumah ada cermin yang ditutup kain... biarkan saja tertutup.",
  kunci="cermin ditutup kain saat ada yang meninggal, pantulan tidak bergerak, mitos cermin, cerita horor Medan", tyt=["ceritahoror","hororindonesia","cermin"], tag5=["ceritahoror","pamali","cermin","medan","radiokentongan"],
  tag=["cerita horor","cermin ditutup kain","pantulan cermin","mitos cermin","cerita horor medan","cerita seram","horor indonesia"],
  sematan="Kak Ratih memutar ulang dari awal. Sekarang Kak Ratih tidak yakin lagi, yang melambai pertama kali itu siapa. — Ratih, 101,3",
  balasan=[("menebak yang asli di dalam cermin","Lihat siapa yang menangis. — Ratih"),("di rumahnya cermin juga ditutup","Sampai hari ke berapa? — Ratih"),("jadi takut lihat cermin","Coba melambai. Pelan-pelan. — Ratih")],
  threads="Nenek baru dimakamkan.\n\nSemua cermin di rumah ditutup kain.\n\nKain di kamar Nenek bergerak sendiri.", story="Yang melambai pertama kali itu siapa?", opsi="Tia · Bukan Tia",
  emosi="penasaran yang ingin diperdebatkan (yang asli yang mana)", kirim="teman menonton, untuk menebak bareng",
  latar_detik=18.0, detail=(None,"Saat cermin ditutup lagi: ujung jari pucat mencengkeram bingkai bawah cermin di bawah tepi kain; tidak disebut narasi."), detail2=(None,"Gambar terakhir: yang melambai di luar cermin bukan Tia lagi; Tia terkurung di dalam kaca dan menangis. Tidak disebut narasi."),
  twist=10, jeda=9, vis=["a girl waves at an old mirror; her reflection stands still and looks out of the glass","she steps back toward us; the reflection does not move, its head tilts","the reflection walks forward until face and palms press on the glass","it slowly smiles too wide; the real girl is crying","she throws the white cloth over the mirror with both arms; pale fingertips hold the lower frame (never mentioned)","grandmother's empty room, a portrait with a black ribbon; three mirrors under white cloth, one of them moves as if a face presses from inside","her profile; a face and hands breathe behind the cloth","her hand lifts the edge of the cloth","the cloth falls by itself; the mirror shows the room but not her","silence, then her own face, pale, smiling, outside the mirror; it stands behind her, fingers on her shoulder","open mirror, cloth on the floor; same picture as the first frame, but the crying girl is now inside the glass"]),
}
def main(kode, folder):
    d = D[kode]; f = pathlib.Path(folder); fi = "Cerita fiksi. Semua tokoh dan kejadian rekaan."
    H = json.loads((f/"_kerja/linimasa_hasil.json").read_text()); B = H["baris"]; dur = H["durasi"]
    teks = [re.sub(r"\[[^\]]*\]\s*", "", b).strip() for b in (f/"naskah_suara.txt").read_text().splitlines() if b.strip()]
    assert len(teks) == len(B) == len(d["vis"]), (len(teks), len(B), len(d["vis"]))
    N = json.loads((f/"naskah.json").read_text()); K = N["kasus"]
    def cari(kalimat):  # detik mulai baris yang memuat kata
        return next(round(B[i]["mulai"], 1) for i, t in enumerate(teks) if kalimat.lower() in t.lower())
    dt, dx = d["detail"]; dt2, dx2 = d["detail2"]
    otomatis = {"K05": ("Lama...", "Yang menjawab"), "K06": ("Sari menghitung", "Seperti ada yang menyusun"), "K07": ("menutup cermin itu lagi", "supaya mereka tidak keluar")}.get(kode)
    if otomatis: dt, dt2 = cari(otomatis[0]) + 1.0, cari(otomatis[1]) + 1.5
    ld = d["latar_detik"]
    if kode == "K05": ld = cari("Kata Nenek")
    if kode == "K07": ld = cari("Nenek baru dimakamkan")
    if kode == "K06": K["tanpa_latar"] = True   # tidak ada kalimat perkenalan sama sekali
    if kode == "K04": ld = cari("Di rumah cuma ada")
    K.update(detail_janggal={"detik": dt, "deskripsi": dx}, detail_lain=[{"detik": dt2, "deskripsi": dx2}], kejadian_pertama={"detik": 0.0, "apa": teks[0]}, latar_detik=ld, emosi=d["emosi"], dikirim_ke=d["kirim"]); K.pop("dilema", None)
    if kode == "K04": K["anak_aman"] = True   # bayi hanya terlihat tidur; tidak disentuh, tidak dilukai
    N.update(versi=2, judul=d["judul"], pembuka="kejadian", catatan="Versi 2, 24 Des 2026 (perintah Bos 00.08: perbaiki tanpa kredit ElevenLabs): suara asli dipotong & disusun ulang, kejadian aneh di detik 0, gambar baru, tanpa pertanyaan di akhir, gambar akhir menyambung ke gambar pertama.")
    N["adegan"] = []
    for i, (t, b) in enumerate(zip(teks, B)):
        a = {"dtk": [round(b["mulai"], 1) if i else 0, round(B[i+1]["mulai"], 1) if i+1 < len(B) else round(dur, 1)], "narasi": t, "visual": GAYA + ", " + d["vis"][i], "pembicara": "ratih"}
        if i == 0: a["teks_layar"] = d["layar"]
        if i == d["twist"]: a["twist"] = True
        if i == d["jeda"]: a["jeda"] = True
        N["adegan"].append(a)
    (f/"naskah.json").write_text(json.dumps(N, ensure_ascii=False, indent=1))
    ht = lambda L: " ".join("#"+x for x in L)
    dyt = f"{d['buka']}\n{d['pesan']}\nKasus {d['no']:02d} · {d['prov']}.\n{fi}\n\n{ht(d['tyt'])}"
    cap = f"{d['pesan']}\n{fi}\n{ht(d['tag5'])}"
    U = {"label_ai": True, "label_konten_ai": True, "catatan": "unggah manual", "untuk_anak": False, "jadwal": d["tayang"],
         "youtube": {"judul": d["judul"], "deskripsi": dyt, "playlist": "Kasus", "tag": d["tag"], "komentar_tersemat": d["sematan"]},
         "tiktok": {"caption": cap}, "instagram": {"caption": cap}, "facebook": {"caption": cap},
         "pendukung": {"threads": d["threads"] + "\n\n(cerita fiksi) — Ratih, 101,3", "story": d["story"], "stiker_pilihan": d["opsi"], "balasan_siap": [{"bila": a, "balas": b} for a, b in d["balasan"]]}}
    (f/"unggah.json").write_text(json.dumps(U, ensure_ascii=False, indent=1))
    bl = "\n".join(f"- Penonton {a}: \"{b}\"" for a, b in d["balasan"])
    (f/"seo.md").write_text(f"""# {kode} "{K['judul']}" — teks publik versi 24 Des (Rudi; diperiksa Ken)
**Kata kunci:** {d['kunci']}. (Tanpa data volume pencarian.)
**Judul ({len(d['judul'])} huruf):** {d['judul']}
**Label layar:** KASUS {d['no']:02d} · {d['kota'].upper()} (muncul sesudah detik 3,5)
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
    (f/"paket_unggah.md").write_text(f"""# Paket unggah MANUAL Bos — {d['judul']} ({kode}, versi 24 Des)
Rudi, 24 Des 2026. Shorts 9:16, {dur:.0f} detik. Isi sama dengan `unggah.json`.
**Usulan tayang:** {d['tayang']} · **Label konten AI: NYALA** · **Tidak dibuat untuk anak-anak** · playlist "Kasus" · Sampul: thumbnail.png.

## YouTube Shorts
Judul: {d['judul']}
Deskripsi:
```
{dyt}
```
Komentar tersemat: {d['sematan']}

{('> **K04 di Instagram & Facebook: JANGAN diunggah lagi.** Bos sudah menandai versi lama terunggah di sana (23 Des 18.41). Bila di sana ternyata masih terjadwal, ganti dengan versi ini; bila sudah tayang, biarkan. Versi baru ini hanya untuk YouTube dan TikTok.' + chr(10) + chr(10)) if kode == 'K04' else ''}## TikTok / Instagram Reels / Facebook Reels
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
    print(kode, "ok", f"{dur:.1f} dtk", "detail", dt, dt2, "latar", ld)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
