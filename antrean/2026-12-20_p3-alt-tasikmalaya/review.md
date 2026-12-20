# Review Ken — P3 "Menyapu Setelah Magrib" (20 Des 2026) · GERBANG PASAR
Gerbang Pasar = penentu lulus (Keputusan Bos 19 Des). Rubrik lama hanya daftar cek. Bos meminta produksi langsung (tanpa menunggu pratinjau Bos); Gerbang Pasar internal tetap dijalankan.

## (a) Sebelum render penuh — bingkai 0 + kalimat 1 + 3 dtk suara
Bahan: `pratinjau_bingkai0.jpg`, `pratinjau_3dtk.mp3` (Ratih sampel A — Bos belum memilih A/B/C).
| | Bingkai 0–3 dtk | Kalimat/teks pertama | Paham ancaman ≤ 2 dtk? |
|---|---|---|---|
| **P3** | ruang tamu malam, pintu depan terbuka ke teras dingin; sosok terlalu tinggi bergaun lusuh pucat, kepala miring tertutup rambut, berdiri di ambang; debu mengalir masuk membawa jejak kaki telanjang panjang menuju kamera; sapu ijuk tergeletak | judul "DEBUNYA KEMBALI" + Ratih: "Jangan menyapu setelah magrib... debu yang dibuang keluar bisa kembali." | Ya — pantangan + akibat + sosok & jejak terlihat |
| @klenik_malam (IG, 90 rb, 22,7×) | siluet di pintu, bayangan besar di belakang | "Bapakmu pulang tiga hari lebih cepat…" | Ya |
| @titikk_sunyii (IG, 2,6 jt) | antarmuka CCTV, sosok di samping ranjang | "Jangan pernah putar rekaman CCTV jam 02:13" | Ya |
| @keponalar (TT, 1,2 jt) | siluet rumah panggung, bulan penuh | "Kalau ada yang memanggil namamu dari kolong rumah… jangan menyahut" | Ya |
**Putaran 1 — KALAH:** jejak kaki terlalu kecil & gelap di lantai gelap (ancaman inti tak terbaca di HP); Dewi dari belakang = gumpalan berbentuk lonceng, terlalu besar; wajah Dewi dari depan terbaca topeng bergaris (pita hitam + mata celah); adegan tumit tak terbaca (dua bulatan oranye); dapur hampir hitam.
**Putaran 2 — LULUS:** debu lebih terang + jejak ±1,6× lebih besar bertepi terang (terbaca di petak HP); kerudung berbentuk kepala lalu jatuh ke bahu, Dewi diperkecil (sapu & rok terlihat); wajah Dewi = bayang kerudung lembut + kilau mata kecil (tanpa garis topeng); tumit digambar ulang (dua tumit bersandal di bawah ujung rok, jejak telanjang panjang menghadap tumitnya); dapur diberi jendela bulan. Setara pembanding dalam kejelasan hook (pantangan + sosok + jejak di detik 0); bahasa lebih mudah. Lebih lemah dari ilustrasi pembanding dalam detail gambar (gambar kode).
**Perbaikan dari catatan Dimas di P2:** (1) sosok hook di zona y 600–1100 layar, kaki di atas subtitle; (2) makhluk utuh hanya ±2,4 dtk di twist, dilema = Dewi + jari pucat di bahu saja; (3) wajah puncak: rongga 0,68, separuh kanan tenggelam gelap, 4 helai rambut tebal, mulut menganga; (4) ekor dilema + kentongan dipendekkan (penutup 2,2 dtk).

## Tiga cek wajib Bos 19 Des 18.41 (Ken)
- [x] Tidak ada kata asing/lama/daerah (lihat `cek_fakta.md`).
- [x] Twist paham sekali tonton: "Debunya memang kembali. Dan yang ikut tersapu keluar tadi... sekarang berdiri di belakang Dewi." + gambar sama (pintu terbuka, jejak sampai ke kaki Dewi, sosok membungkuk di belakangnya).
- [x] Hantu menegangkan: hening ±0,75 dtk → dentum → wajah pucat tanpa mata keluar dari balik bahu Dewi + tangan pucat beruas (±0,9 dtk; putaran render pertama ±1,8 dtk > batas 1,5 → potong dimajukan ke kata "kembali"), tanpa darah.

## Sesudah render penuh (Ken)
- Render 1 (79,4 dtk): `cek_mulus` TIDAK LULUS (audio tajam 59,1 dtk; transisi kilat wajah 3 frame; frame dobel 30,8 dtk karena dorongan sapu berulang patah; layar monoton 35 & 72,5 dtk) + `cek_standar` S8 (detail janggal tercatat 51,6 dtk, sebenarnya 48,6) + sampul C3 L 24,4. Juga wajah puncak terlihat ±1,8 dtk (> 1,5) → potong dimajukan.
- Perbaikan: sapuan kosinus halus; kilat wajah dihapus, muncul 0,3 dtk; adegan tutup pintu tanpa lompatan daun pintu; `kasus03_lantai2` (dekat, debu tebal) di "berdebu lagi"; pintu terbuka + jejak muncul bergiliran; potong ke sapu mendorong debu di "tersapu keluar"; tangan pucat merayap di dilema + sentak ke dalam; SFX detak dihapus (serangan tajam); sampul `terang` 3,0.
- Render 3: `cek_mulus` LULUS (24 transisi) · `cek_standar` LULUS semua (27 bidikan: zoom pelan 30%, diam 4, sentak 8, potong keras 96%; Ratih 100%; 1,81 kata/dtk) · `sampul.py` LULUS C1–C6 (L 27,4 · kontras 29,0 · p95 93,3; blok judul y 900–1375) · `cek_video` LULUS (79,4 dtk, 14,9 MB). SHA256 `dbf34e92e7dbf6a5…`.
- Dilihat sendiri dari final.mp4 (22 bingkai + sampul): ancaman di bingkai 0 (sosok di ambang pintu, jejak di lantai; kepala di bawah judul), tanpa wajah kartun, tanpa darah, tanpa tulisan aneh (teks hanya label, subtitle, "101,3"). Detail janggal (sosok pucat di jendela samping pintu, 47,8–51,3 dtk ≈ 61%) terlihat, tidak disebut. Yang disebut narasi = yang terlihat (pintu, rumah, sapu, buang debu, pengki di pojok, tutup pintu, lampu teras, lantai berdebu, jejak, ruang tamu, dapur, tumit, pintu, twist).
- SFX baru `sapu` (desir sapu ijuk di keramik, di bawah suara). Ekor dilema + kentongan ±7,4 dtk → masih > 6 dtk (dilema 5,2 dtk diucapkan pelan + kentongan 2,2) — catatan untuk berikutnya: dilema ≤ 8 kata.
- **Kelemahan jujur:** gambar tetap gaya kode (detail kalah dari ilustrasi pembanding); jejak di bidikan lebar masih kecil di HP; wajah Dewi dari depan sederhana (bayang kerudung); makhluk di twist terlihat ±2,4 dtk (rambut menutup wajah).

## (b) 48 jam setelah tayang — diisi evaluasi 18.17
Target: tetap menonton ≥ 65% · IG rata-rata ditonton ≥ 50% durasi · komentar ≥ 5/1.000 views.
- Cek kebijakan (syarat QC Dimas `NEEDS_CURRENT_POLICY_CHECK`, 20 Des): pencarian berita kebijakan YouTube — tidak ada perubahan monetisasi bertanggal Desember 2026; terakhir klarifikasi "inauthentic content" Juli 2026 (AI dengan arahan manusia tetap boleh; konten generik/berulang tidak) dan ambang YPP baru 1 Feb 2027 (Tubefilter 13 Jul 2026; eMarketer). Halaman resmi YouTube belum dibuka langsung — Bos/sesi berikut tetap disarankan melihat halaman YPP resmi sebelum unggah.
KEPUTUSAN KEN: LULUS Gerbang Pasar (a) → menunggu_persetujuan. SHA256 dbf34e92e7dbf6a5278262898641cf1b26d06935a889044250ffc2de36ce21ba.
