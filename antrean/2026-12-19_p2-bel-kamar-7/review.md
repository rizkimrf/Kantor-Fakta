# Review Ken — P2 "Bel Kamar 7" (19 Des 2026) · GERBANG PASAR
Gerbang Pasar = penentu lulus (Keputusan Bos 19 Des). Rubrik lama hanya daftar cek. Bos meminta produksi langsung (tanpa menunggu pratinjau Bos); Gerbang Pasar internal tetap dijalankan.

## (a) Sebelum render penuh — bingkai 0 + kalimat 1 + 3 dtk suara
Bahan: `pratinjau_bingkai0.jpg`, `pratinjau_3dtk.mp3` (Ratih sampel A — Bos belum memilih A/B/C).
| | Bingkai 0–3 dtk | Kalimat/teks pertama | Paham ancaman ≤ 2 dtk? |
|---|---|---|---|
| **P2** | lorong rumah sakit, neon berkedip; di ujung pintu kamar 7 terbuka, lampu merah di atasnya berkedip, sosok bergaun pasien terlalu tinggi berkepala miring berambut basah berdiri di ambang pintu, cahaya dingin dari dalam kamar | judul "BEL KAMAR 7" + Ratih: "Kalau bel kamar tujuh berbunyi lewat tengah malam... jangan didatangi." | Ya — aturan + tempat + sosok terlihat |
| @klenik_malam (IG, 90 rb, 22,7×) | siluet di pintu, bayangan besar di belakang | "Bapakmu pulang tiga hari lebih cepat…" | Ya |
| @titikk_sunyii (IG, 2,6 jt) | antarmuka CCTV, sosok di samping ranjang | "Jangan pernah putar rekaman CCTV jam 02:13" | Ya |
| @keponalar (TT, 1,2 jt) | siluet rumah panggung, bulan penuh | "Kalau ada yang memanggil namamu dari kolong rumah… jangan menyahut" | Ya |
**Putaran 1 — KALAH:** sosok di hook kecil & keruh (hilang di lorong hijau gelap), wajah puncak terbaca seperti topeng + "jari" seperti simbol, twist berantakan (gaun miring seperti sapu), pintu 11 tak terbaca, baris angka 9–12 panel tertutup teks bawah.
**Putaran 2 — LULUS:** hook di-zoom 1,55× + cahaya dingin dari dalam kamar 7 di belakang sosok (siluet terbaca di HP, kepala di bawah judul); pintu 11 diganti tampak depan bernomor dengan celah gelap; panel naik (12 tombol terbaca); wajah puncak: rongga mata lebih kecil & tak simetris, separuh wajah tenggelam gelap, rambut basah melintang, keluar cepat dari balik bahu Sinta + tangan pucat beruas di bahunya; twist: makhluk menunduk di atas Sinta, kaki tertutup meja; detail janggal = tangan pucat di tepi pintu 7. Setara pembanding dalam kejelasan hook (aturan + angka + sosok di detik 0), bahasa lebih mudah. Lebih lemah dari ilustrasi pembanding dalam detail gambar (gambar kode).
**Perbaikan dari kelemahan P1 ("tokoh siluet terlalu sederhana"):** Sinta kini punya profil wajah (dahi–hidung–bibir–dagu), jilbab berlipat, kerah & papan nama, lengan & tangan di meja, tepi cahaya hangat → dingin; tampak belakang terpisah. Makhluk bergaun pasien (kulit pucat, gaun berlipat, jari beruas), bukan bentuk hitam polos.

## Tiga cek wajib Bos 19 Des 18.41 (Ken)
- [x] Tidak ada kata asing/lama/daerah ("bangsal" diganti; lihat `cek_fakta.md`).
- [x] Twist paham sekali tonton: "Sinta tidak datang ke kamar tujuh. Jadi yang ada di kamar tujuh... datang kepadanya." + gambar pintu 7 terbuka kosong → makhluk membungkuk di belakang Sinta.
- [x] Hantu menegangkan: hening 0,7 dtk → dentum → wajah pucat tanpa mata keluar dari balik bahu Sinta (±1,5 dtk), tangan pucat di bahu, uap napas dingin; tanpa darah.
- Yang disebut narasi = yang terlihat: lorong & pintu 7 · meja perawat · pintu 7 dirantai + jendela ranjang kosong · gembok · jam 01.07 · lampu merah di atas pintu 7 · panel nomor 7 · Sinta menatap lorong · profil Sinta · jari menekan tombol 7 · (janggal) pintu 7 terbuka + tangan · panel 8 · panel 9 → 10 · neon padam satu per satu mendekat · panel 11 · pintu 11 · lampu meja dingin · wajah · pintu 7 kosong · twist.

## Daftar cek (rubrik lama, bukan penentu)
Ratih satu-satunya suara · tanpa perkenalan diri/lore radio · label "KASUS 02 · PURWOREJO" sesudah dtk 3,5 · pertanyaan baru tiap ±10 dtk (bel → pesan → bel pindah 8 → 9, 10 → 11 → berhenti) · bel pasien dua nada (SFX baru `bel`, di bawah suara) · dilema + 3 ketukan + "101,3" · tanpa like/subscribe/share/tag/bersambung · RS fiktif tanpa nama di layar.

## Sesudah render penuh (Ken)
- `cek_standar.py` LULUS semua (25 bidikan: zoom pelan 40%, diam 4, sentak 7, potong keras 92%). `scripts/sampul.py` LULUS C1–C6 (L 26,3 · kontras 30,2 · p95 91,4; blok judul y 880–1386 di bawah sosok). `cek_video.py` LULUS (69,5 dtk, 12,3 MB). `cek_mulus.py` LULUS di putaran 2 — putaran 1: kedip lampu meja gelombang kotak (adegan beku 49,6–50,3) + neon padam mendadak (42,2) + kilatan dentum sebelum potong keras (51,8) terbaca "frame dobel" → kosinus halus, pudar 0,3 dtk, `lihat: 0`. Sesudah itu Ken melihat final: jari "mematikan bel" terbaca seperti tongkat & judul panel bertumpuk label saat zoom → tangan siluet dengan telunjuk + panel diturunkan, render ulang; cek_mulus tetap LULUS.
- −14,0 LUFS, LRA 5,0 LU. SHA256 `e4dab1a614c060bf…`.
- Dilihat sendiri dari final.mp4 (14 bingkai): ancaman di bingkai 0 (sosok di pintu 7 + lampu merah, kepala di bawah judul), tanpa wajah kartun, tanpa darah, tanpa tulisan aneh (teks hanya angka kamar, "PANGGILAN PASIEN", label & subtitle). Detail janggal (tangan pucat di tepi pintu 7, ±32 dtk = 46%) terlihat tapi tidak disebut.
- **Kelemahan jujur:** wajah puncak masih bergaya gambar kode (dua rongga gelap — bisa terbaca seperti topeng bagi sebagian penonton, walau separuhnya kini tenggelam bayangan); rambut makhluk di twist berupa garis-garis hitam; lorong masih agak gelap di layar HP terang rendah. Hook, bel berpindah kamar, dan twist kuat & sekali paham.

## (b) 48 jam setelah tayang — diisi evaluasi 18.17
Target: tetap menonton ≥ 65% · IG rata-rata ditonton ≥ 50% durasi · komentar ≥ 5/1.000 views.
