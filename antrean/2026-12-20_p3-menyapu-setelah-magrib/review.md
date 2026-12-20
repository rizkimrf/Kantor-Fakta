# Review Ken — P3 "Menyapu Setelah Magrib" (20 Des 2026) · GERBANG PASAR
Gerbang Pasar = penentu lulus (Keputusan Bos 19 Des). Rubrik lama hanya daftar cek. Pilot terakhir; mengikuti cara P2 (produksi langsung, Gerbang Pasar internal; Bos menilai pratinjau & video final sebelum tayang).

## (a) Sebelum render penuh — bingkai 0 + kalimat 1 + 3 dtk suara
Bahan: `pratinjau_bingkai0.jpg`, `pratinjau_3dtk.mp3` (Ratih sampel A — Bos belum memilih A/B/C).
| | Bingkai 0–3 dtk | Kalimat/teks pertama | Paham ancaman ≤ 2 dtk? |
|---|---|---|---|
| **P3** | dari dalam ruang tamu: pintu depan terbuka ke teras berkabut; sosok terlalu tinggi berwajah pucat, rambut hitam sangat panjang, kepala miring, mata pucat, berdiri di teras; jejak kaki debu panjang tanpa alas masuk melewati ambang | judul "JANGAN MENYAPU" + Ratih: "Jangan buang debu keluar pintu setelah magrib... nanti ada yang ikut masuk." | Ya — pantangan + akibat + sosok + jejak terlihat |
| @id_niskala (IG, 1,9 jt) | dua tokoh di ruang redup, satu lampu | "Setiap habis magrib di rumah nenek, aku disuruh…" | Ya |
| @keponalar (TT, 1,2 jt) | siluet rumah panggung, bulan penuh | "Kalau ada yang memanggil namamu dari kolong rumah… jangan menyahut" | Ya |
| @selepas.terang (TT, 1,4 jt) | pohon tua berakar seperti tangan | "Kata Bapak, jangan menebang pohon tua tanpa permisi" | Ya |
**Putaran 1 — KALAH:** kepala makhluk terpotong kusen pintu (mata tak terlihat), rambut miring lurus terbaca seperti lidi/sapu, jam dinding bertumpuk judul; debu di teras terbaca dua gumpalan putih; tangan menggenggam sapu berupa dua gagang & jari seperti sosis; sosok merangkak terbaca bantal pucat berkaki laba-laba.
**Putaran 2 — LULUS:** makhluk diturunkan (kepala & wajah pucat bermata pucat di bawah judul, di dalam kusen), rambut jatuh ke bawah (gravitasi) sampai lutut, cahaya kabut di belakang sosok; jam pindah ke dinding kiri bawah; debu teras jadi butir halus; satu gagang + kepalan tangan; makhluk merangkak digambar ulang: punggung gelap bertepi cahaya, siku menjulang, kepala rendah berwajah pucat, rambut terurai di lantai. Hook setara pembanding dalam kejelasan (pantangan magrib + rumah nenek + sosok di detik 0), dan lebih menakutkan dari pembanding "dua tokoh di ruang redup". Lebih lemah dari ilustrasi pembanding dalam detail gambar (gambar kode).

## Tiga cek wajib Bos 19 Des 18.41 (Ken)
- [x] Tidak ada kata asing/lama/daerah (lihat `cek_fakta.md`).
- [x] Twist paham sekali tonton: "Tiap kali Rina membuang debu keluar... ia membukakan jalan untuknya masuk." + gambar: jejak dari pintu depan sampai kamar, makhluk di dalam kamar.
- [x] Hantu menegangkan: hening ±0,7 dtk → dentum → wajah pucat tanpa mata naik dari lantai, dorong cepat, ±1,3 dtk lalu gelap; tangan pucat di lantai; disusul makhluk merangkak dengan rambut terseret. Tanpa darah.
- Yang disebut narasi = yang terlihat: pintu & teras · rumah di gang + Rina di jendela · Rina di ruang tamu · Nenek bermukena keluar pintu · sapu bersandar · menyapu · debu didorong lewat ambang · teras gelap · debu masuk lagi · jejak muncul satu per satu · jejak dari pintu · menyapu cepat · debu dilempar ke teras (janggal: mata & jari rendah di teras, tidak disebut) · jejak di lorong · pintu kamar · celah pintu + bayangan menyapu · tangan memegang sapu · wajah · rambut menyapu lantai · Rina membeku · twist · lorong ke pintu depan (dilema).

## Sesudah render penuh (Ken)
- `cek_standar.py` LULUS semua (25 bidikan: zoom pelan 48%, diam 5, sentak 6, potong keras 96%). `scripts/sampul.py` LULUS C1–C6 (L 27,5 · kontras 34,6 · p95 94,5; blok judul y 900–1359 di bawah sosok; putaran 1 C3 L 19,2 gagal → terang 6, vinyet 0, zoom 1,3). `cek_video.py` LULUS (71,1 dtk, 14,4 MB). `cek_mulus.py` LULUS di putaran 3 — putaran 1: sapu berayun bolak-balik (37,9–38,6) + layar monoton (47,0 celah pintu; 64,5 dilema) → sapu bergerak melingkar, celah pintu didorong pelan + cahaya berdenyut, dilema dipotong ke teras gelap ("lari ke teras") lalu kembali ke lorong ("atau tetap di dalam") dengan jejak muncul; putaran 2–3: frame sesudah potong keras ke adegan Nenek terlalu tenang (10,6) → langkah Nenek mulai cepat (ease-out).
- −14,0 LUFS, LRA 5,1 LU. SHA256 `56c330201733a58f…` → **QC Dimas REVISI** (wajah makhluk ±5 dtk, kaki lidi, layar hitam, kepalan kartun, hening < 0,6) → revisi 1 tanpa kredit → SHA `db27b2df316d0e85…`, hening 0,62 dtk, QC ulang PASS.
- Dilihat sendiri (bingkai cek): ancaman di bingkai 0 (sosok berwajah pucat & rambut panjang di pintu + jejak debu, kepala di bawah judul), tanpa wajah kartun, tanpa darah, tanpa tulisan aneh (teks hanya judul, label, subtitle, "101,3").
- **Kelemahan jujur:** wajah puncak masih gaya gambar kode (rongga gelap — bisa terbaca topeng, separuh kiri kini digelapkan); tangan menggenggam sapu bergaya kotak; makhluk merangkak terlihat ±8 dtk di bidikan rambut + twist (wajah kecil, sebagian tertutup rambut); ekor dilema + kentongan ±6,9 dtk (> 6). Detail janggal (mata & jari di teras, ±39 dtk = 55%) kecil — mungkin tidak tertangkap di HP.

## (b) 48 jam setelah tayang — diisi evaluasi 18.17
Target: tetap menonton ≥ 65% · IG rata-rata ditonton ≥ 50% durasi · komentar ≥ 5/1.000 views.
