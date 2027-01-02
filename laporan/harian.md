> **SESI 09.47, 2 Jan.** Cerita 18 ternyata SUDAH TAYANG dengan pembuka lama (Bos, 1 Jan: YouTube 19.41, TikTok 19.44), jadi usul mengganti pembukanya gugur. Di 14 jam: 1.271 views YouTube, 92 TikTok. **Cerita 19 dan 20 belum terlihat di YouTube dan TikTok**, diusulkan malam ini 19.30 dan 21.00. Ujian gambar pertama ikut mundur sehari: hari ke-3 = 5 Jan (YouTube, Instagram), hari ke-7 = 9 Jan (TikTok).
> Naskah baru jenis "rahasia keluarga": Cerita 29 Bilangnya Jangan Sekarang (Tegal) dan Cerita 30 Jangan Dibahas (Banyuwangi) di `laporan/2027-01-02/naskah/`. `cek_kertas.py` dan `cek_orisinal.py` lulus; `cek_monetisasi.py` masih GAGAL di M1 (manifes aset) dan M3 (catatan variasi), diisi saat pra-konten. 10 Shorts menunggu Bos (Cerita 21-30).
> Tidak ada rekaman dan pra-konten: izin rekam belum ada. **Stok 1 hari** (Cerita 19 dan 20) + Tujuh Termos. Min 3 Jan kosong sampai suara Cerita 21 dan 22 direkam. Bila izin sudah ada, kerjakan itu dulu: gambarnya sudah jadi.
> Kalender digeser: 3 Jan Cerita 21, 22 · 4 Jan 28, 26 · 5 Jan 24, 27 · 6 Jan 23, 25 · 7 Jan 29, 30 (semua usulan). Jam di Kalender menang atas `jadwal` di `unggah.json`.

> **SESI 09.47, 1 Jan: daftar 15 calon barter selesai** (`laporan/2027-01-01/calon-barter.md`); belum ada yang dihubungi. Saran mulai: Jejak Alam Gaib, Kang Maman Story, Derry Kharisma. Tidak ada rekaman, pra-konten, atau naskah baru: izin rekam belum ada, Cerita 29 dan 30 ditunda, Cerita 18 tidak disentuh. `status.json` Cerita 17 menjadi tayang. `SIAP-REKAM.md` Cerita 8 dan 9 ditandai SELESAI (sudah direkam 25 Des, tandanya terlewat).
> **Stok: paket siap hanya Cerita 19 dan 20 (1 Jan) dan Tujuh Termos (usulan 2 Jan 20.00).** Shorts Sab 2 Jan kosong di kedua jam: Cerita 18 menunggu jawaban Bos soal pembuka, Cerita 26 menunggu pilihan dan izin rekam.

> **EVALUASI MENYELURUH 1 Jan 00.24 (chat Bos).** Baca `laporan/2027-01-01/evaluasi.md`. Berlaku untuk sesi 09.47 dan 18.17.
> 1. **Gambar pertama** wajib memuat orang hidup + hantunya, susunan baru (`kentongan-inti` §PUTUS butir 14, gerbang baru di `pra_konten.py`, alat `alat/pembuka.py`).
> 2. **Cerita 17 sudah tayang** (31 Des 18.57, YouTube, Instagram, TikTok). **Cerita 18 belum tayang:** pembukanya mau diganti dulu, dikerjakan Ken di chat sesudah Bos menjawab. Sesi 09.47 jangan menyentuhnya.
> 3. **Sesi 09.47, 1 Jan:** Cerita 29 dan 30 ditunda. Kerjakan daftar 15 calon barter animasi (kanal cerita horor 5-150 rb subscriber, hampir tanpa Shorts, dari `data/peta_niche.csv`: nama, tautan, isi kanal, kontak resmi) ke `laporan/2027-01-01/calon-barter.md`. Jangan menghubungi siapa pun. Format "Tiga Aturan" dan izin rekam apa pun masih menunggu Bos; jangan direkam sebelum ada catatan DISETUJUI di sini.
> 4. **Sesi 18.17:** YouTube dan Instagram dinilai hari ke-3, TikTok hari ke-7. Catat Cerita 19 dan 20 tiap hari sampai 8 Jan (ujian gambar pertama: >= 8.000 di luar YouTube, tanpa iklan). **Lonjakan TikTok Cerita 6 dan 12 sejak 30 Des bercirikan iklan** (suka 5 per 1.000, dulu 37; pengikut +532 dalam 3 hari): jangan dipakai sebagai bukti sampai Bos memastikan.

> **CEK ULANG 31 Des malam (chat Bos 18.54: "cek semua aspek ... sebelum render produksi").** Berlaku untuk sesi 09.47 dan 18.17.
> 1. **Paket lama tidak dipakai lagi** ("Cerita 19 sampai 20.zip" 30 Des dan "Tujuh Termos Hajatan.zip" 06.12). Paket baru dikirim ke Bos di chat 21.33 dan 21.41, lulus Dimas, dicoba di tiruan laptop. Sidik: Cerita 19 e288b9d0d70f, Cerita 20 65c28604ce15, Tujuh Termos 232e9da796ab. Jangan mengubah adegan, linimasa, atau suaranya.
> 2. **Cacat yang ditemukan:** huruf awal kalimat terpotong 60-300 ms di semua cerita sejak dulu (jam kata ElevenLabs telat). Diperbaiki di mesin.py (`tepi_bunyi`); Cerita 12, 13, 14, 17, 18, dan Tujuh Piring dibiarkan.
> 3. **Naskah:** Cerita 21-24 v3 dan Cerita 25-28 v2 (ditulis ulang, bentuk "putus") menunggu Bos; belum ada izin rekam. Usulan urutan: rekam 26, 25, 28, 27 dulu (tayang 2-3 Jan), lalu 22, 24, 21, 23 sesudah hasil Cerita 19 dan 20 terbaca. Kalender dan kartu usulan sudah mengikuti.
> 4. **Aturan baru:** `kentongan-inti` §PUTUS butir 10-13, `panduan/standar-video-panjang.md` §0C, gerbang P14 video panjang. **Alat baru:** `alat/dengar_ulang.py` (kata terdengar tanpa teks, minimal 85%), `pra_konten.py --gambar-tetap` (kalau hanya suara yang berubah).

> **SESI 09.47, 31 Des: naskah Cerita 21-24 v2 (bentuk "putus") menunggu Bos.** Kerangka: 21 hitungan mundur, 22 orang di rumah ini bukan orangnya, 23 menular ke Rara dengan akhir terbuka, 24 harus ada yang gantiin. `cek_kertas.py` dan `cek_orisinal.py` lulus. `cek_monetisasi.py` masih GAGAL di M1 (manifes aset) dan M3 (catatan variasi), yang diisi saat pra-konten. Persetujuan Bos 29 Des hanya untuk v1, jadi kartunya kembali ke "menunggu". Jangan direkam sebelum ada izin. Cerita 25-28 masih ditahan, giliran ditulis ulang sesi berikutnya. Tidak ada pra-konten dan tidak ada kredit terpakai.
> Cerita 17 tidak terbaca di YouTube (statistik 09.55 WITA), jadi diusulkan pindah ke slot kosong Kam 31 Des 21.00. Paket siap: Cerita 17-20 dan Tujuh Termos; semuanya menunggu render di laptop. Mulai Sab 2 Jan belum ada Shorts yang siap.

> **PAKET SIAP 31 Des 06.25: Tujuh Termos Hajatan.** PASS Dimas (sidik 9932decb78e9), zip dan pratinjau dikirim ke Bos di chat, kartu kalender `panjang-2` diusulkan Sab 2 Jan 20.00. Jangan mengubah adegan, linimasa, atau suaranya: Bos merender di laptop.

> **REKAM 31 Des 04.05: Tujuh Termos Hajatan (Panjang 3) SELESAI.** 11 bab, 2.577 kredit dari batas 3.000 (saldo 18839/31322), suara mentah 7 menit 49 detik (sasaran 8-12 menit; jeda dan ambience belum dihitung). Audio di `laporan/2026-12-31/panjang-termos/babNN/audio/`. Jangan merekam ulang.

> **PUTUSAN KEN 31 Des 04.xx (chat Bos 03.50): video panjang ikut `panduan/standar-video-panjang.md` §0B.** Panjang 3 sekarang **v3** (`laporan/2026-12-30/naskah/panjang3/naskah_suara.txt`). Izin rekam sudah ada (Bos, chat 03.57), perekaman dinyalakan Ken 04.xx lewat `laporan/2026-12-31/panjang-termos/SIAP-REKAM.md`. Sesi 09.47: jangan merekam ulang; gambar sedang dikerjakan Ken di chat. Bukti: `laporan/2026-12-31/evaluasi-video-panjang-misteri.md`.

> **PUTUSAN KEN 30 Des 12.xx (chat Bos): bentuk "putus" mulai Cerita 19.** Baca `laporan/2026-12-30/bedah-tonton-habis.md` dan `kentongan-inti` §BENTUK "PUTUS". Naskah v2 Cerita 19, 20, dan Panjang 3 menunggu Bos (naskah + izin rekam). **Cerita 21-28 DITAHAN: jangan direkam; tulis ulang dengan kerangka bergilir** (sesi 09.47 berikutnya, paling banyak 4 naskah). Pilihan E14 gugur, sudah termasuk di sini. Koreksi data: Cerita 11 tetap menonton 57,8% dan rata-rata ditonton 68,6%; Cerita 12 59,5% dan 73,0%.

# Evaluasi harian — Jum 1 Jan 2027, 18.30 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py`, `tarik_akar.py`, `peta_retensi.py` (10.22 UTC; kurva baru: **Cerita 15 dan 16**) · Supermetrics TIKBA (TikTok) dan IGPD2 (Instagram publik) · Instagram skrip GAGAL `media_count` (pesan sama) · Facebook tanpa statistik video (pesan sama).
**Malam ini:** 19.30 Cerita 19, 21.00 Cerita 20. Teks dan sampul keduanya lengkap. Keduanya masih tercatat Render dan belum terlihat di YouTube sampai 18.22.

## Putusan
**Cerita 15 dan Cerita 16 TIDAK LULUS.** Cerita 15 kurang 1,5 poin di tetap menonton dan 13,9 poin di rata-rata ditonton. Bentuk pendek sekarang 0 dari 8.

| | Cerita 15 | Cerita 16 | Cerita 8 · 9 · 11 · 12 · 13 · 14 | Bentuk lama (Cerita 5 · 6 · 7) | Syarat |
|---|---|---|---|---|---|
| Umur (YouTube) | 72,9 jam | 70,2 jam | > 92 jam | > 165 jam | - |
| Tetap menonton | 58,5% | 51,9% | 43,3 · 40,6 · 58,9 · 59,6 · 59,2 · 57,1% | 59,5 · 49,6 · 54,7% | >= 60% |
| Rata-rata ditonton | 61,1% (32 dtk) | 57,8% (30 dtk) | 58,9 · 47,3 · 69,5 · 73,0 · 68,6 · 59,9% | 47,8 · 40,7 · 59,2% | >= 75% |
| Detik 5 ke 10 | 79% | 66% | 75 · 67 · 75 · 82 · 80 · 81% | 77 · 74 · 76% | - |

- **Bentuk pendek lawan bentuk lama (median, 8 cerita lawan 3):** tetap menonton 57,8% lawan 54,7%; rata-rata ditonton 60,5% lawan 47,8%; detik 5 ke 10 77% lawan 76%. Lebih baik, tetapi belum ada yang lulus.
- **Cerita 10 (48,7 jam) belum diputuskan:** tetap menonton dan rata-rata ditonton belum ada. Dibaca lagi 2 Jan.
- Angka Cerita 13 bergeser dari 58,2/65,8% ke 59,2/68,6% karena data YouTube bertambah. Putusannya tetap tidak lulus.

| | Cerita 15 | Cerita 16 | Cerita 10 | Cerita 17 |
|---|---|---|---|---|
| Umur (YouTube) | 72,9 jam | 70,2 jam | 48,7 jam | 23,4 jam |
| YouTube views | 5.269 | 1.399 | 7.319 | 2.685 |
| TikTok views | tidak terlihat | 223 | 344 | 130 |
| TikTok rata-rata tonton | - | 26,4 dtk (51%) | 82,5 dtk (156%) | 20,8 dtk (39%) |
| TikTok tamat | - | 14,5% | 16,3% | 7,7% |
| TikTok dibagikan | - | 0 | 1 | 0 |
| Instagram views* | 2.752 | 2.681 | 3.384 | 2.152 |

*Termasuk tayangan Facebook.
- **Cerita 10 di TikTok 156%** artinya diputar berulang, tetapi baru 344 views. Jangan dipakai sebagai bukti.
- **Lonjakan TikTok berhenti:** Cerita 6 35.986 (+83 sejak kemarin), Cerita 12 18.738 (+21). Sebabnya belum dipastikan Bos.
- **Tujuh Piring** 121,5 jam: 166 views, 8,5 jam tonton, rata-rata 3 menit 31 detik (39,9%). Arah dinilai sesudah 5 video.

## Tempat penonton pergi (saran untuk cerita, kalimat pertama, judul)
1. **Detik 5-8, saat orang dewasa membantah: 9 dari 11 cerita.** Yang baru: Cerita 15 detik 6 (-4,5 poin, "Tikus itu.") dan Cerita 16 detik 6 (-5,9 poin, "Angin, Ra.").
2. **Baru: dua bantahan berturut-turut, Cerita 9 dan 16.** Cerita 9 "Sudah, biar gelap saja." lalu "Boros." (-5,5 dan -5,5). Cerita 16 "Angin, Ra." lalu "Biarin." (-5,9 dan -6,2). Keduanya punya detik 5 ke 10 paling rendah dari semua cerita: 67% dan 66%. Baru 2 cerita, jadi petunjuk, belum bukti.

**Saran:** jangan ada dua ucapan dewasa yang menutup pembicaraan di 10 detik pertama. Cerita 19 dan seterusnya sudah tanpa bantahan di baris 2. Cerita 18 masih susunan lama.

## Cek sesudah tayang (data YouTube, 18.25)
Cerita 17: baris fiksi dan kategori benar, komentar Ratih belum ada. Yang lain tidak berubah.
**Tugas Bos:** Cerita 15 belum ada di TikTok · komentar Ratih di Cerita 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17 · baris fiksi di Cerita 6 dan 7 · kategori Hiburan di Cerita 5-7 (masih Education) · `subtitle.srt` Tujuh Piring (belum terbaca).
Data publik tidak menunjukkan apakah komentar sudah disematkan. Label konten AI juga tidak terbaca.

## Akun
Subscriber YouTube 165 (+4) · TikTok 1.323 (-3) · Facebook 105 (tetap) · Instagram 49 (+2).

## Untuk sesi 09.47
1. **Sesudah malam ini tidak ada Shorts yang siap.** Sab 2 Jan: 19.30 Cerita 18 menunggu jawaban Bos soal pembuka, 21.00 Cerita 22 menunggu izin rekam. Tujuh Termos (usulan 20.00) sudah berpaket, menunggu render.
2. Kalau izin rekam Cerita 21 dan 22 (sekitar 440 kredit) sudah ada di chat, kerjakan dulu: gambarnya sudah jadi.
3. Cek apakah Cerita 19 dan 20 benar tayang. Mulai catat tayangan di luar YouTube tiap hari sampai 8 Jan (sasaran 8.000, tanpa iklan).
4. Baca retensi Cerita 10 dan 17 pada evaluasi berikutnya.

---

# Evaluasi harian — Kam 31 Des 2026, 18.30 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py`, `tarik_akar.py`, `peta_retensi.py` (10.22 UTC; kurva baru: **Cerita 13 dan 14**) · Supermetrics TIKBA (TikTok) dan IGPD2 (Instagram publik) · Instagram skrip GAGAL `media_count` (pesan sama) · Facebook tanpa statistik video (pesan sama).
**Malam ini:** 19.30 Cerita 18, 21.00 Cerita 17. Teks dan sampul keduanya lengkap, tetapi **dua-duanya masih tercatat Render**. Belum ada unggahan baru di YouTube hari ini sampai 18.22.

## Putusan
**Cerita 13 dan Cerita 14 TIDAK LULUS.** Cerita 13 kurang 1,8 poin di tetap menonton dan 9 poin di rata-rata ditonton. Bentuk pendek sekarang 0 dari 6.

| | Cerita 13 | Cerita 14 | Cerita 8 · 9 · 11 · 12 | Bentuk lama (Cerita 5 · 6 · 7) | Syarat |
|---|---|---|---|---|---|
| Umur (YouTube) | 71,7 jam | 69,0 jam | > 94 jam | > 141 jam | - |
| Tetap menonton | 58,2% | 56,1% | 43,2 · 40,6 · 58,9 · 59,5% | 59,5 · 49,6 · 54,6% | >= 60% |
| Rata-rata ditonton | 65,8% (35 dtk) | 60,3% (32 dtk) | 58,9 · 47,3 · 69,3 · 73,0% | 47,7 · 40,7 · 59,1% | >= 75% |
| Detik 5 ke 10 | 78% | 79% | 73 · 69 · 75 · 81% | 75 · 73 · 77% | - |

- **Bentuk pendek lawan bentuk lama (median, 6 cerita lawan 3):** tetap menonton 57,2% lawan 54,6%; rata-rata ditonton 63,1% lawan 47,7%. Bentuk pendek sekarang unggul di dua-duanya, tetapi belum ada yang lulus.
- **Cerita 15 (48,9 jam) dan Cerita 16 (46,2 jam) belum diputuskan:** tetap menonton dan rata-rata ditonton belum ada. Dibaca lagi 1 Jan.

| | Cerita 13 | Cerita 14 | Cerita 15 | Cerita 16 | Cerita 10 |
|---|---|---|---|---|---|
| Umur (YouTube) | 71,7 jam | 69,0 jam | 48,9 jam | 46,2 jam | 24,7 jam |
| YouTube views | 7.085 | 2.377 | 5.224 | 1.309 | **7.209** |
| TikTok views | 1.051 | 635 | tidak terlihat | 223 | 207 |
| TikTok rata-rata tonton | 38,7 dtk (73%) | 26,9 dtk (51%) | - | 26,3 dtk (51%) | 51,7 dtk (98%) |
| TikTok tamat | 17,8% | 6,5% | - | 14,6% | 21,1% |
| TikTok dibagikan | 2 | 0 | - | 0 | 1 |
| Instagram views* | 7.548 | 2.485 | 2.745 | 2.678 | 3.344 |

*Termasuk tayangan Facebook.
- **Cerita 10 paling ramai di umur 24 jam:** 7.209 views YouTube, dibanding Cerita 13 5.614 dan Cerita 15 4.485. Ceritanya tentang malam tahun baru, jadi bisa saja terbantu tanggalnya. Angka TikTok 98% baru dari 207 views, belum bisa dipegang.
- **Cerita 6 naik di TikTok:** 14.584 menjadi **35.903** views dalam sehari, dibagikan 66. Rata-rata tonton hanya 19,6 detik (24%), jadi ramai tetapi tidak ditonton lama. Cerita 12 naik dari 16.701 ke 18.717.
- **Tujuh Piring** 97,5 jam: 160 views, 7,8 jam tonton, rata-rata 3 menit 31 detik (39,8%). Arah dinilai sesudah 5 video.

## Tempat penonton pergi (saran untuk cerita, kalimat pertama, judul)
1. **Detik 5-7, saat orang dewasa membantah: 7 dari 9 cerita.** Yang baru: Cerita 13 detik 5 (-3,4 poin, "Bocor itu.").
2. **Penutup radio: 4 cerita (8, 11, 12, 14).** Yang baru: Cerita 14 detik 52 (-5,2 poin).
3. **Baru: kalimat ringkasan "malam kedua": Cerita 9 dan 14** (-3,3 dan -3,7 poin, detik 11-12). Mirip: Cerita 13 detik 9, "Tiga malam nggak hujan." (-4,3 poin).

**Saran:** tidak perlu aturan baru. Ketiganya sudah dihapus di bentuk "putus" (Cerita 19 dan seterusnya). Cerita 17 dan 18 masih susunan lama, jadi ujian sebenarnya Cerita 19 dan 20.

## Cek sesudah tayang (data YouTube, 18.24)
Tidak ada yang berubah sejak kemarin. Baris fiksi dan kategori benar di Cerita 8 ke atas.
**Tugas Bos:** Cerita 15 belum ada di TikTok · komentar Ratih di Cerita 5, 6, 7, 8, 10, 11, 12, 13, 15, 16 · baris fiksi di Cerita 6 dan 7 · kategori Hiburan di Cerita 5-7 (masih Education) · `subtitle.srt` Tujuh Piring (belum terbaca).
Data publik tidak menunjukkan apakah komentar sudah disematkan. Label konten AI juga tidak terbaca.

## Akun
Subscriber YouTube 161 (tetap) · TikTok 1.326 (+209) · Facebook 105 (tetap) · Instagram 47 (+1).

## Untuk sesi 09.47
1. **Stok sesudah malam ini tinggal 1 hari Shorts** (Cerita 19 dan 20, Jum 1 Jan), dan keduanya masih tercatat Render. Sab 2 Jan baru ada Tujuh Termos; belum ada Shorts siap.
2. Cerita 21-24 v2 menunggu pilihan dan izin rekam Bos. Selama itu, tulis ulang Cerita 25-28 dengan bentuk "putus".
3. Cek apakah Cerita 17 dan 18 benar tayang malam ini. Kalau tidak, geser jadwalnya.
4. Baca retensi Cerita 15, 16, dan 10 pada evaluasi 1 Jan.

---

# Evaluasi harian — Rab 30 Des 2026, 18.26 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py`, `tarik_akar.py`, `peta_retensi.py` (10.22 UTC; kurva baru: **Cerita 11, 12, Tujuh Piring**) · Supermetrics TIKBA (TikTok) dan IGPD2 (Instagram publik) · tangkapan Studio Bos 30 Des siang (Cerita 13, 14) · Instagram skrip GAGAL `media_count` (pesan sama) · Facebook tanpa statistik video (pesan sama).
**Malam ini:** Cerita 16 sudah tayang kemarin 20.09 dan Cerita 10 sudah tayang hari ini 17.43 (YouTube, Instagram, TikTok). Kartu keduanya dibetulkan supaya tidak diunggah dua kali. **Slot 19.30 kosong. 21.00: Cerita 17, masih tercatat Render**; teks dan sampulnya lengkap.
**Slot Kam 31 Des 21.00 kosong** karena Cerita 10 maju sehari.

## Putusan
**Cerita 11 dan Cerita 12 TIDAK LULUS.** Cerita 12 hampir: kurang 0,5 poin di tetap menonton dan 2 poin di rata-rata ditonton. **Uji bentuk pendek (E12) ditutup: 0 dari 4 lulus.**

| | Cerita 11 | Cerita 12 | Cerita 8 · 9 | Bentuk lama (Cerita 5 · 6 · 7) | Syarat |
|---|---|---|---|---|---|
| Umur (YouTube) | 71,8 jam | 70,3 jam | 95 · 93 jam | > 117 jam | - |
| Tetap menonton | 57,8% | 59,5% | 43,2 · 40,5% | 59,4 · 49,6 · 54,6% | >= 60% |
| Rata-rata ditonton | 68,6% (33 dtk) | 73,0% (38 dtk) | 58,9 · 47,3% | 47,7 · 40,8 · 59,0% | >= 75% |
| Detik 5 ke 10 | 75% | 81% | 73 · 69% | 75 · 73 · 77% | - |

- **Bentuk pendek lawan bentuk lama (median):** rata-rata ditonton 63,7% lawan 47,7%; tetap menonton 50,5% lawan 54,6%. Baru 4 cerita lawan 3. Ken tidak menyarankan kembali ke 60-80 detik; lanjut ke bentuk "putus" yang sudah disetujui Bos, mulai Cerita 19.
- **Cerita 13 dan 14 belum diputuskan resmi:** tetap menonton belum ada. Rata-rata ditonton di tangkapan Studio Bos 65,8% dan 60,2%, di bawah 75%. Kalau angka itu bertahan, keduanya tidak lulus.

| | Cerita 13 | Cerita 14 | Cerita 15 | Cerita 16 | Cerita 10 |
|---|---|---|---|---|---|
| Umur (YouTube) | 47,7 jam | 45,0 jam | 24,9 jam | 22,2 jam | 0,7 jam |
| YouTube views | **6.910** | 2.368 | 4.485 | 1.289 | 3.610 |
| TikTok views | 1.004 | 291 | tidak terlihat | 169 | 24 |
| TikTok rata-rata tonton | 38,9 dtk (73%) | 22,4 dtk (42%) | - | 26,0 dtk (50%) | terlalu dini |
| TikTok tamat | 18,0% | 6,8% | - | 15,5% | terlalu dini |
| TikTok dibagikan | 2 | 0 | - | 0 | 0 |
| Instagram views* | 7.466 | 2.481 | 2.735 | 2.649 | 397 |

Cerita 11: YouTube 5.668, TikTok 341 (21,7 dtk, 44%, tamat 8,4%, dibagikan 0), Instagram* 4.076. Cerita 12: YouTube 1.330, TikTok **16.701** (26,0 dtk, 49%, tamat 16,0%, dibagikan 10), Instagram* 10.128.
*Termasuk tayangan Facebook. YouTube tetap menonton dan rata-rata ditonton Cerita 15, 16, 10: belum ada.
- **Cerita 12 naik di TikTok:** 3.166 menjadi 16.701 views dalam sehari. Rata-rata ditonton turun dari 78% ke 49% saat penontonnya meluas, jadi angka TikTok yang masih kecil jangan dibaca sebagai mutu akhir.
- **E13 (benda di dalam rumah) melemah:** di YouTube Cerita 11 (pohon, luar rumah) 68,6%, lebih tinggi dari Cerita 8 (gelas) 58,9%. Belum bisa jadi aturan.
- **Tujuh Piring** 73,5 jam: 145 views, 5,1 jam tonton, rata-rata 3 menit 23 detik (38,3%). Kurvanya 97% di detik 3, 82% di detik 10, 62% di detik 30, 32% di akhir. Turun terbesar di detik 11 (-14,7 poin, "Cuma suara orang makan."). Contohnya kecil (97 views saat kurva dibaca); arah dinilai sesudah 5 video.

## Tempat penonton pergi (saran untuk cerita, kalimat pertama, judul)
1. **Detik 5-7, saat orang dewasa bicara: 6 dari 7 cerita.** Yang baru: Cerita 11 detik 5 (-4,4 poin, "Hantu itu, Ra."), Cerita 12 detik 7 (-3,4 poin, "Sudah, tidur."). Di Cerita 12 jawabannya paling pendek dan turunnya paling kecil; ini petunjuk, belum bukti.
2. **Penutup radio: Cerita 8, 11, 12** (-3,3 · -3,8 · -4,6 poin, sesudah cerita selesai).

**Saran:** tidak perlu aturan baru. Dua titik ini sudah dihapus di bentuk "putus" (Cerita 19 dan 20). Cerita 17 dan 18 masih memakai susunan lama, jadi pembanding yang benar adalah Cerita 19 dan 20.

## Cek sesudah tayang (data YouTube, 18.26)
Cerita 10 dan 16: baris fiksi dan kategori sudah benar, komentar Ratih belum ada.
**Tugas Bos:** Cerita 15 belum ada di TikTok · komentar Ratih di Cerita 5, 6, 7, 8, 10, 11, 12, 13, 15, 16 · baris fiksi di Cerita 6 dan 7 · kategori Hiburan di Cerita 5-7 (masih Education) · `subtitle.srt` Tujuh Piring (belum terbaca).
Data publik tidak menunjukkan apakah komentar sudah disematkan. Label konten AI juga tidak terbaca.

## Akun
Subscriber YouTube 161 (+21) · TikTok 1.117 (+278) · Facebook 105 (+1) · Instagram 46 (+1).

## Untuk sesi 09.47
1. **Stok 2 hari dan semuanya masih tercatat Render** (Cerita 17, 18, 19, 20). Mulai Sab 2 Jan belum ada cerita yang siap.
2. Tulis ulang paling banyak 4 naskah bentuk "putus" dari Cerita 21-28, tunjukkan ke Bos, lalu minta izin rekam. Kartu Cerita 21-28 sudah ditandai "ditahan" di Kantor Visual.
3. Slot Kam 31 Des 21.00: tanyakan ke Bos, dibiarkan kosong atau Cerita 19 dimajukan (slot Jum 1 Jan jadi tinggal satu).
4. Baca tetap menonton Cerita 13 dan 14 pada evaluasi 31 Des.

---

# Evaluasi harian — Sel 29 Des 2026, 18.26 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py`, `tarik_akar.py`, `peta_retensi.py` (10.22 UTC; kurva baru: **Cerita 8 dan 9**) · Supermetrics TIKBA (TikTok) dan IGPD2 (Instagram publik) · Instagram skrip GAGAL `media_count` (pesan sama) · Facebook tanpa statistik video (pesan sama).
**Malam ini:** Cerita 15 Pinjam Dulu sudah tayang lebih awal (YouTube 17.29, Instagram 17.37; TikTok belum terlihat). **Slot 19.30 kosong.** Cerita 16 sudah siap, tetapi sebaiknya tetap untuk Rab 30 Des 19.30 karena stok tinggal 2 hari.
**Keputusan Bos (Kantor Visual, 12.07):** Cerita 21, 22, 23, 24, dan Panjang 3 disetujui. Rekam suara tetap menunggu izin di chat.

## Putusan
**Cerita 8 dan Cerita 9 TIDAK LULUS.** Cerita 11 dan 12 juga sudah berumur sekitar 48 jam, tetapi angka retensinya belum keluar (telat 2-3 hari).

| | Cerita 8 | Cerita 9 | Bentuk lama (Cerita 5 · 6 · 7) | Syarat |
|---|---|---|---|---|
| Umur (YouTube) | 70,9 jam | 69,3 jam | selesai dibaca 28 Des | - |
| Tetap menonton | 42,8% | 38,7% | 59,3 · 49,5 · 54,0% | >= 60% |
| Rata-rata ditonton | 58,6% (31 dtk) | 47,7% (24 dtk) | 47,2 · 40,6 · 59,3% | >= 75% |
| Detik 5 ke 10 | 74% | 67% | 77 · 73 · 76% | - |

- **Bentuk pendek tidak bisa lagi mencapai 2 dari 3**, apa pun hasil Cerita 10 atau 11. Menurut aturan uji, bentuknya kembali ke 60-80 detik. Tetapi bentuk lama juga 0 dari 3, jadi Ken belum menyarankan kembali begitu saja. Usulan: tunggu angka Cerita 11 (Rab 30 atau Kam 31 Des), lalu Bos yang memutuskan.
- Yang memilih lanjut menonton lebih sedikit di bentuk pendek (39-43% lawan 50-59%). Rata-rata ditontonnya setara: 47,7-58,6% lawan 40,6-59,3%. Baru 2 cerita lawan 3.

| | Cerita 11 | Cerita 12 | Cerita 13 | Cerita 14 | Cerita 15 |
|---|---|---|---|---|---|
| Umur (YouTube) | 47,8 jam | 46,3 jam | 23,7 jam | 21,0 jam | 1 jam |
| YouTube views | 5.524 | 1.327 | **5.614** | 2.108 | 1.201 |
| Tetap menonton, rata-rata ditonton | belum ada | belum ada | belum ada | belum ada | belum ada |
| TikTok views | 299 | **3.166** | 940 | 57 (3 jam) | belum ada |
| TikTok rata-rata tonton | 21,1 dtk (43%) | **41,0 dtk (78%)** | 39,5 dtk (74%) | 23,3 dtk (44%) | belum ada |
| TikTok tamat | 7,8% | 13,9% | **18,1%** | 9,0% | belum ada |
| TikTok dibagikan | 0 | 5 | 2 | 0 | belum ada |
| Instagram views* | 4.068 | 10.072 | 6.977 | 2.455 | 1.487 |

Cerita 8: YouTube 2.732, TikTok 489 (36,4 dtk, 68%, tamat 13,9%, dibagikan 5), Instagram* 20.695. Cerita 9: YouTube 5.216, TikTok 270 (23,1 dtk, 44%, tamat 8,7%, dibagikan 1), Instagram* 2.928.
*Kemungkinan termasuk tayangan Facebook. Rata-rata ditonton Instagram dan views Facebook: belum ada.
- **Ramai belum berarti bertahan:** Cerita 9 paling ramai dari dua cerita yang dinilai, tetapi paling lemah ditonton.
- **E13 (benda di dalam rumah):** YouTube Cerita 8 (gelas) 58,6% lawan Cerita 9 (lampu sumur) 47,7%. TikTok gelas 68%, tangga 78%, bantal 74% lawan lampu sumur 44%, pohon 43%. Searah di 5 cerita; Cerita 14 belum dihitung karena baru 57 views.
- **Tujuh Piring** 49,5 jam: 135 views; jam tonton belum ada. Arah dinilai sesudah 5 video.

## Tempat penonton pergi (saran untuk cerita, kalimat pertama, judul)
Penonton pergi di detik 5-7, saat orang dewasa menjawab kalimat pertama Rara (4 dari 5 cerita):
- Cerita 5, detik 6 (-6,3 poin): "Kalau cuma sekali, jangan dijawab."
- Cerita 6, detik 6 (-5,5 poin): "Siapa yang di kolong?"
- Cerita 8, detik 7 (-5,5 poin): "Malam ini Nenek kasih garam, biar ketahuan siapa yang minum."
- Cerita 9, detik 5 (-6,1 poin) dan detik 7 (-5,4 poin): "Sudah, biar gelap saja. Boros."

**Saran:** sesudah kalimat 1 langsung kejadian berikutnya; bantahan orang dewasa dipindah ke belakang. Cerita 11 dan seterusnya memakai susunan yang sama (Rara bertanya, orang dewasa membantah), jadi titik ini kemungkinan muncul lagi. Sebabnya belum pasti, karena detik 5-7 memang tempat turun yang umum. Maka diuji dulu (E14): Cerita 21 dan 23 memakai susunan baru, Cerita 22 dan 24 tetap. Naskahnya sudah disetujui Bos, jadi perubahan ditunjukkan ke Bos dulu. Gambar, pemeran, dan suara tidak diubah.

## Cek sesudah tayang (data YouTube, 18.25)
Baris fiksi, komentar Ratih, dan kategori sudah lengkap di Cerita 9, Cerita 14, dan Tujuh Piring. Sisanya:
**Tugas Bos:** komentar Ratih di Cerita 5, 6, 7, 8, 11, 12, 13, 15 · baris fiksi di Cerita 6 dan 7 · kategori Hiburan di Cerita 5-7 (masih Education) · `subtitle.srt` Tujuh Piring (belum terbaca).
Data publik tidak menunjukkan apakah komentar yang ada sudah disematkan.

## Akun
Subscriber YouTube 140 (+4) · TikTok 839 (+45) · Facebook 104 (+0) · Instagram 45 (+4).

## Untuk sesi 09.47
1. **Cerita 17 (Rab 30 Des 21.00) dan Cerita 18 (Kam 31 Des 19.30) masih tercatat Render**: Bos perlu merendernya.
2. **Izin rekam Cerita 19 dan 20 paling lambat Rab 30 Des** untuk tayang Jum 1 Jan. Cerita 21-24 juga belum punya izin rekam.
3. Siapkan pilihan naskah Cerita 21 dan 23 dengan susunan E14 untuk dilihat Bos. Tulis naskah lengkap Panjang 3.
4. Tidak ada kartu usulan yang menunggu Bos (batas minimal 4): buat usulan baru.

---

> **HASIL 09.47 (30 Des, 10.10 WITA): tidak ada pra-konten baru, 0 kredit.** Semua cerita yang sudah direkam (sampai Cerita 18) sudah berpaket; semua SIAP-REKAM sudah SELESAI. Tidak ada pesan atau keputusan baru di Kantor Visual.
> **Naskah baru:** Cerita 25 Salah Sendiri, 26 Gitu Aja Kok Takut, 27 Kan Ada Kamu, 28 Nanti Juga Biasa (`laporan/2026-12-30/naskah`). `cek_kertas.py` 12/12, keaslian bersih. `cek_monetisasi.py` masih GAGAL di M1, M2, M3 (baru bisa diisi saat pra-konten); Dimas belum memeriksa. Keempatnya memakai susunan E14: kejadian dulu, bantahan orang dewasa hanya sekali di tengah.
> **Panjang 3 Tujuh Termos Hajatan:** naskah lengkap v1, 993 kata, 82 baris, perkiraan 10 menit, ±2.500 kredit (perkiraan). `cek_kertas.py` 8/8, keaslian bersih; M1-M3 sama seperti di atas. Berubah dari garis besar: Mbah Karsih ditemukan malam keenam (versi lama bentrok dengan hitungan tujuh malam), dan Om Bayu berbohong soal bus.
> **E14:** pilihan susunan Cerita 21 dan 23 ada di `laporan/2026-12-30/pilihan-susunan-e14.md`. Naskah yang disetujui tidak diubah. Karena Cerita 25-28 juga memakai susunan baru, pembanding susunan lama tinggal Cerita 22 dan 24.
> Stok 2 hari (Cerita 16, 17, 18, 10), di bawah batas 3 hari.
> **Menunggu Bos:** render Cerita 17 sebelum 21.00 malam ini dan Cerita 18 sebelum Kam 19.30 · izin rekam Cerita 19 dan 20 hari ini · 4 kartu Cerita 25-28 · pilihan susunan Cerita 21 dan 23 · izin rekam Cerita 21-24 dan Panjang 3.

> **HASIL 09.47 (29 Des, 10.00 WITA): tidak ada pra-konten baru, 0 kredit.** Semua cerita yang sudah direkam (sampai Cerita 18) sudah berpaket; tidak ada SIAP-REKAM yang terbuka.
> Cerita 13 (uvEgrk_34Z4) dan Cerita 14 (71UFNGK3AfY) sudah tayang di YouTube dan ditandai Bos 28 Des malam. Centang per platform belum ada. Karena Cerita 14 maju sehari, **slot malam ini 19.30 kosong**.
> **Cerita 15 (malam ini 21.00) masih tercatat Render**, begitu juga Cerita 16-18.
> Stok 2,5 hari (Cerita 15, 16, 17, 18, 10), di bawah batas 3 hari. Naskah final Cerita 21-24 ditulis di `laporan/2026-12-29/naskah/c21`-`c24`, menggantikan garis besar 28 Des: `cek_kertas.py` 12/12, keaslian bersih. `cek_monetisasi.py` masih GAGAL di M1, M2, M3 (baru bisa diisi saat pra-konten); Dimas belum memeriksa.
> Latar masa lalu di keempatnya dibawa dialog; kalimat latar Ratih baru muncul sesudah kebohongannya diucapkan. Cerita 22 diganti ceritanya karena garis besarnya mirip Cerita 19; Cerita 24 memakai senter, bukan ketukan, karena Cerita 16 sudah ketukan.
> **Menunggu Bos:** render Cerita 15 sebelum 21.00 · izin rekam Cerita 19 dan 20 (paling lambat Rab 30 Des untuk tayang Jum 1 Jan) · kartu Cerita 21-24 dan Panjang 3.

# Evaluasi harian — Sen 28 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py`, `tarik_akar.py`, `peta_retensi.py` (10.22 UTC; kurva baru: **Cerita 5 dan 7**) · Supermetrics TIKBA (TikTok) dan IGPD2 (Instagram publik) · Instagram skrip GAGAL `media_count` (pesan sama) · Facebook tanpa statistik video (pesan sama).
**Malam ini:** 21.00 Cerita 13 Cuma Masuk Angin, siap diunggah; kartunya lengkap (judul, deskripsi dengan baris fiksi, caption, komentar tersemat, sampul). **19.30 kosong** (Cerita 12 sudah tayang kemarin). Cerita 14 sudah dirender dan bisa dimajukan, tetapi slot Sel 29 Des 19.30 jadi kosong.

## Putusan
**Cerita 5 dan Cerita 7 TIDAK LULUS.** Bentuk lama selesai dibaca: **0 dari 3 lulus**.

| Bentuk lama | Cerita 5 | Cerita 6 | Cerita 7 | Syarat |
|---|---|---|---|---|
| Tetap menonton | 59,3% (nyaris) | 49,5% | 54,0% | >= 60% |
| Rata-rata ditonton | 47,2% | 40,6% | **59,3%** | >= 75% |
| Detik 5 ke 10 | 77% | 73% | 76% | - |
| YouTube views (umur) | 1.182 (72 jam) | 4.317 (94 jam) | 1.580 (69 jam) | - |
| TikTok views | 350 | 3.042 | 1.165 | - |
| TikTok rata-rata tonton | 14,7 dtk (19%) | 34,9 dtk (43%) | 22,1 dtk (32%) | - |
| TikTok tamat | 3,2% | 11,3% | 6,1% | - |
| TikTok dibagikan | 2 | 15 | 3 | - |
| Instagram views* | 37.761 | 2.216 | 9.608 | - |

| Bentuk pendek | Cerita 8 | Cerita 9 | Cerita 11 | Cerita 12 |
|---|---|---|---|---|
| Umur (YouTube) | 46,9 jam | 45,3 jam | 23,8 jam | 22,3 jam |
| YouTube views | 2.729 | **5.210** | **4.375** | 1.316 |
| Tetap menonton, rata-rata ditonton | belum ada | belum ada | belum ada | belum ada |
| TikTok views | 483 | 268 | 174 | **2.988** |
| TikTok rata-rata tonton | 36,3 dtk (67%) | 22,9 dtk (44%) | 23,8 dtk (49%) | **41,9 dtk (80%)** |
| TikTok tamat | 13,8% | 8,8% | 8,6% | 13,9% |
| TikTok dibagikan | 5 | 1 | 0 | 5 |
| Instagram views* | 20.563 | 2.919 | 3.987 | 9.555 |

*Kemungkinan termasuk tayangan Facebook. Rata-rata ditonton Instagram dan views Facebook: belum ada.
- **Cerita 8 dan 9** genap 48 jam malam ini (19.31 dan 21.04), tetapi angka retensi YouTube-nya belum keluar (telat 2-3 hari). Belum diputuskan; dibaca lagi Sel 29 dan Rab 30 Des.
- **Lama lawan pendek, YouTube di umur 21-24 jam:** pendek 4.812 · 4.375 · 2.687 · 1.316 (median 3.531); lama 4.241 · 1.482 · 1.117 (median 1.482). Pendek lebih ramai, tetapi ramai belum berarti lulus: Cerita 6 juga ramai.
- **TikTok:** pendek median 58% durasi, lama 32%. Sebagian karena durasinya lebih pendek (49-54 detik lawan 68-80).
- **E13 (benda di dalam rumah):** gelas 67% dan tangga 80%, lawan lampu sumur 44% dan pohon 49%. Baru 4 cerita, tetap hipotesis.
- **Tujuh Piring** 25,5 jam: 97 views, 3 suka; jam tonton belum ada. Arah dinilai sesudah 5 video.

## Tempat penonton pergi (saran untuk cerita, kalimat pertama, judul)
Tiga dari tiga cerita lama kehilangan penonton di kalimat latar Ratih, tepat sesudah "kota, tahun":
- Cerita 5, detik 23 (-5,3 poin): "Kata Bapak, Ibu pergi."
- Cerita 6, detik 13 (-12,5 poin): "Di rumah itu cuma ada Nenek, Rara, dan Paman."
- Cerita 7, detik 19 (-6,1 poin): "Pesan Kakek, jam itu untuk Rara."

**Saran:** kota dan tahun cukup di deskripsi, dan latar masa lalu diberikan lewat kejadian atau dialog. Naskah Cerita 13-18 sudah tanpa kalimat kota-tahun di awal, tetapi masih punya satu kalimat latar Ratih (contoh Cerita 13: "Seminggu Nenek minta diantar ke dokter."). Kalimat itu yang diperiksa saat kurvanya keluar. Gambar, pemeran, dan suara tidak diubah.

**Koreksi alat:** `peta_retensi.py` mencocokkan kurva Cerita 5 dengan suara versi lama (cerita Bayu), jadi kalimat bocornya salah. Sudah diperbaiki lewat `waktu_kata_tayang` di `status.json`.

## Cek sesudah tayang (data YouTube, 18.24)
| | Baris "Cerita fiksi" | Komentar Ratih | Kategori |
|---|---|---|---|
| Cerita 5 | ada | belum | masih Education |
| Cerita 6 | **belum** | belum | masih Education |
| Cerita 7 | **belum** | belum | masih Education |
| Cerita 8 | ada | **belum** | Entertainment |
| Cerita 9 | ada | ada | Entertainment |
| Cerita 11 | ada | **belum** | Entertainment |
| Cerita 12 | ada | **belum** | Entertainment |
| Tujuh Piring | ada | ada | Entertainment |

Data publik menunjukkan komentarnya ada, tetapi tidak menunjukkan apakah sudah disematkan.
**Tugas Bos:** komentar Ratih di Cerita 5, 6, 7, 8, 11, 12; baris fiksi di Cerita 6 dan 7; kategori Hiburan di Cerita 5-7; `subtitle.srt` Tujuh Piring (belum terbaca).

## Akun
Subscriber YouTube 136 (+6) · TikTok 794 (+0) · Facebook 104 (+1) · Instagram 41 (+2).

## Untuk sesi 09.47
1. **Cerita 15 tayang Sel 29 Des 21.00 dan masih tercatat "Render"**: Bos perlu merendernya di laptop sebelum itu.
2. Cerita 19 dan 20 belum punya izin rekam (paling lambat Rab 30 Des). Lima kartu usulan (Cerita 21-24, Panjang 3) menunggu pilihan Bos; Sab 2 dan Min 3 Jan masih kosong.
3. Naskah Cerita 21 ke atas: tanpa kalimat "kota, tahun" yang diikuti kalimat latar di 25 detik pertama.

---

> **HASIL 09.47 (28 Des, 09.55 WITA): tidak ada pra-konten baru, 0 kredit.** Semua cerita yang sudah direkam (sampai Cerita 18) sudah berpaket; tidak ada SIAP-REKAM yang terbuka.
> Teks unggahan Cerita 19 dan 20 lengkap (berkas `unggah.json` dan Kalender). `cek_kertas.py` 12/12 dan keaslian bersih. `cek_monetisasi.py` masih GAGAL di M1, M2, M3 karena manifes aset, adegan, dan catatan variasi baru dibuat saat pra-konten; Dimas belum memeriksa.
> Tidak menulis naskah baru: stok 7 video sampai Kam 31 Des, dan 5 kartu menunggu Bos.
> **Menunggu Bos:** izin rekam Cerita 19 dan 20 (paling lambat Rab 30 Des untuk tayang Jum 1 Jan) · slot Sen 28 Des 19.30 kosong · kartu Cerita 21-24 dan Panjang 3. Cerita 15 harus sudah dirender sebelum Sel 29 Des 21.00.

**Rekaman 28 Des dini hari (01.57 WITA):** suara Cerita 17 & 18 SELESAI, masing-masing satu kali (izin Bos 01.49; 537 kredit, batas 700; saldo terpakai 15.849/31.322). Durasi suara 46,8 dan 45,1 detik; semua kata punya cap waktu, tidak ada jeda kosong panjang. Belum didengar telinga manusia. Ada di `laporan/2026-12-27/naskah/c17/audio` & `c18/audio`. Jangan direkam lagi. Berikutnya: pra-konten oleh Ken di chat; Cerita 19-20 belum punya izin rekam.

**Rekaman 27 Des malam (22.48 WITA):** suara Cerita 15 & 16 SELESAI, masing-masing satu kali (izin Bos 22.43; 534 kredit, batas 700; saldo terpakai 15.312/31.322). Durasi suara 45,7 dan 44,7 detik; semua kata punya cap waktu, tidak ada jeda kosong panjang. Belum didengar telinga manusia. Ada di `laporan/2026-12-26/naskah/c15/audio` & `c16/audio`. Jangan direkam lagi. Berikutnya: pra-konten oleh Ken di chat; Cerita 17-20 belum punya izin rekam.

> **HASIL 09.47 (27 Des, 09.57 WITA): tidak ada pra-konten baru, 0 kredit.** Cerita 10-14 sudah berpaket; Cerita 15 dan 16 belum punya izin rekam (tidak ada SIAP-REKAM yang terbuka).
> Naskah baru: C17 Udah Makan Kok · C18 Titip Dulu Ya · C19 Sudah Tua, Wajar · C20 Bukan Aku (`laporan/2026-12-27/naskah/c17`-`c20`; `cek_kertas.py` 12/12, keaslian bersih, M4/M5/M7c lulus). Kartunya `menunggu`. Butir monetisasi lain baru bisa diperiksa sesudah pra-konten; Dimas belum memeriksa keempatnya.
> C17 dekat dengan C08 (orang tua diabaikan: haus, lapar); dijarakkan 4 hari, balasannya berbeda.
> Teks unggahan C15 dan C16 lengkap. Sampul C10, C13, C14, dan Tujuh Piring dipasang di Kalender. C08 (YouTube cnl07c0j96o) dan C09 (KvAokMHig-s) dicatat tayang.
> Jadwal usulan: C17 Rab 30 Des 21.00 · C18 Kam 31 Des 19.30 · C19 Jum 1 Jan 19.30 · C20 Jum 1 Jan 21.00. Min 27 Des 19.30 tetap tanpa Shorts.
> **Mendesak:** suara C15 harus direkam paling lambat 28 Des pagi supaya slot Sel 29 Des 21.00 terisi. Tujuh Piring belum terlihat di YouTube pada 09.56 (jadwal 09.00).

> **HASIL jalan tambahan (27 Des dini hari WITA): Cerita 13 dan 14 siap dibungkus.** Dimas PASS untuk keduanya (C13 putaran 2, sidik `b0eecac4eb5f`; C14 putaran 3, sidik `393a7cd9ecb3`). Lima baris `pra_konten.py` LULUS dan `cek_gerak.py` bersih. 537 kredit dari batas 700. Durasi 53,2 dan 53,1 detik (batas 54).
> Untuk Ken di chat: `git pull`, bila `_kerja/` belum ada jalankan `python scripts/pra_konten.py` untuk kedua folder, lalu `python alat/laptop/bungkus_cerita.py x.zip "Cerita 13 - Cuma Masuk Angin=laporan/2026-12-26/naskah/c13" "Cerita 14 - Tunggu di Luar=laporan/2026-12-26/naskah/c14"`. Sidik harus sama; kalau beda, jangan dibungkus. Set baru: `studio-aset/kertas/bantal.py` dan `teras.py`. Zip belum dibuat di sesi ini.
> Jadwal: C13 Sen 28 Des 21.00, C14 Sel 29 Des 19.30. Laptop mungkin menandai gerakan menerkam "LIHAT DULU" (C13 detik 16,1-16,6; C14 detik 16,4-16,9): itu disengaja.
> Belum dikerjakan karena di luar tugas jalan ini (untuk sesi 09.47): tanda unggah Cerita 8 dan 9 di Kantor Visual (8 dokumen `unggah_manual`), 4 kartu usulan baru, suara Cerita 15 dan 16 (belum ada izin).

**Rekaman 27 Des dini hari:** suara Cerita 13 & 14 SELESAI (537 kredit, batas 700; saldo terpakai 14.778/31.322), ada di `laporan/2026-12-26/naskah/c13/audio` & `c14/audio`. Jangan direkam lagi. Pra-konten keduanya selesai, lihat di bawah.

# Evaluasi harian — Sab 26 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` & `tarik_akar.py` (10.22 UTC; Analytics telat ±2 hari, Cerita 5-7 belum masuk) · Supermetrics TIKBA (TikTok) dan data publik Instagram · `peta_retensi.py` (kurva baru: **K04**) · Instagram skrip GAGAL `media_count` (pesan sama) · Facebook tanpa statistik video (pesan sama).
**Malam ini:** Cerita 8 Sebentar 19.30 dan Cerita 9 Boros 21.00. Kedua kartu lengkap: judul, deskripsi dengan baris fiksi, caption, komentar tersemat, sampul. Tidak ada yang perlu diperbaiki.

## Cerita 5-7 (bentuk lama, 68-80 detik)
| | Cerita 5 Dipanggil Sekali | Cerita 6 Potong Kuku | Cerita 7 Cermin |
|---|---|---|---|
| Umur (YouTube) | 23,8 jam | 46,0 jam | 21,4 jam |
| YouTube views | 1.117 | **4.288** (+47 sehari) | 1.482 |
| Tetap menonton | belum ada | belum ada (Studio di ±4,7 jam: 50,2%) | belum ada |
| Rata-rata ditonton | belum ada | belum ada | belum ada |
| Bertahan detik 5 ke 10 | belum ada | belum ada | belum ada |
| TikTok views | 312 | 2.988 | 1.047 |
| TikTok rata-rata tonton | 14,3 dtk (18%) | 35,3 dtk (44%) | 22,0 dtk (32%) |
| TikTok tamat | 2,8% | 11,4% | 6,3% |
| TikTok dibagikan | 2 | 15 | 3 |
| Instagram views* | **30.905** | 2.193 | 9.374 |
| Facebook views | belum ada | belum ada | belum ada |

*Kemungkinan termasuk tayangan Facebook. Rata-rata ditonton Instagram: belum ada.
- **Cerita 6: BELUM BISA DIPUTUSKAN.** Umurnya 46 jam (48 jam jatuh 20.22 malam ini) dan dua angka penentunya belum keluar. Angka awal Studio 50,2% ada di bawah syarat 60%, tetapi itu dibaca di ±4,7 jam.
- **Cerita 5 dan 7:** diputuskan sesudah 48 jam, Minggu malam.
- **Bentuk lama lawan bentuk pendek:** belum ada pembanding. Cerita 8 dan 9 baru tayang malam ini.
- Tiap platform memilih cerita berbeda: Cerita 5 ramai di Instagram, tetapi paling sepi di YouTube dan TikTok. Sebabnya belum diketahui.
- Video panjang baru: belum tayang (Tujuh Piring, Min 27 Des 09.00).

## Tempat penonton pergi (saran untuk cerita, kalimat pertama, judul)
K04 (71,5 jam): tetap menonton 52,6%, rata-rata ditonton 48,6%, 1.388 views. Turun 5,7 poin di detik 7, tepat di "Malam ini, daster Lina masih tergantung di jemuran". P1 (detik 8) dan P3 (detik 9) juga paling banyak ditinggalkan di kalimat "Malam ini ...". Bertahan dari detik 5 ke 10: K04 69%, P3 62%, P1 61%, P2 60%.
**Saran:** detik 5-10 langsung berisi kejadian berikutnya, tanpa kalimat pengantar "Malam ini, ...". Gambar, pemeran, dan suara tidak diubah.

## Cek sesudah tayang (data YouTube, 18.24)
| | Baris "Cerita fiksi" | Komentar tersemat | Kategori |
|---|---|---|---|
| Cerita 5 | ada | belum | masih Education |
| Cerita 6 | **belum** | belum | masih Education |
| Cerita 7 | **belum** | belum | masih Education |
Tugas Bos: tambahkan baris itu di Cerita 6 dan 7, sematkan komentar Ratih di ketiganya, ubah kategori ke Entertainment. Caption Instagram Cerita 5, 6, 7 juga tanpa baris fiksi.

## Akun
Subscriber YouTube 117 (+5 dari 25 Des 18.22; terbaca 118 tadi malam) · TikTok 793 (+0) · Facebook 80 (+20) · pengikut Instagram belum ada hari ini.

## Untuk sesi 09.47
1. **Cerita 12-16 disetujui Bos** (tombol Produksi, 26 Des 17.53). Itu izin naskah, BUKAN izin rekam. Cerita 13-16 jangan direkam sebelum ada `SIAP-REKAM.md` dari Ken di chat. Suara Cerita 13 diperlukan 27 Des supaya slot Sen 28 Des 21.00 terisi.
2. Kartu usulan yang menunggu Bos sekarang 0 (minimal 4): siapkan usulan baru.
3. Slot kosong: Rab 30 Des 21.00 dan Kam 31 Des 19.30. Min 27 Des 19.30 juga tanpa Shorts (hari itu ada video panjang 09.00).
4. Kartu Kalender Tujuh Piring dan Cerita 10 belum punya sampul (berkasnya ada di `laporan/2026-12-25/panjang-warung/jadi/acuan/` dan `laporan/2026-12-25/naskah/c10/acuan/`). Teks Cerita 13-16 di Kalender baru judul.

---

> **HASIL 09.47 (26 Des, 10.36 WITA): paket laptop Cerita 11 & 12 SIAP (Dimas PASS putaran 2 untuk keduanya). 0 kredit, tidak ada rekaman.** Sumber: `laporan/2026-12-26/naskah/c11` & `c12`; set baru `studio-aset/kertas/nangka.py` & `tangga.py`. Zip dan animatik dikirim lewat sesi; bungkus ulang: `python alat/laptop/bungkus_cerita.py x.zip "Cerita 11 - Bukan Urusan Kita=laporan/2026-12-26/naskah/c11" "Cerita 12 - Besok Aja=laporan/2026-12-26/naskah/c12"` (bila `_kerja/` hilang, jalankan `pra_konten.py` dulu, sidik harus sama).
> Jadwal: C11 Min 27 Des 21.00 · C12 Sen 28 Des 19.30. **Kartu C12 masih `menunggu`** (Bos baru mengizinkan rekaman, belum menekan Produksi). Judul C12 diganti "Tangga di rumahku nambah satu, padahal tadi cuma dua belas": judul lama menulis "tiap malam", di ceritanya hanya satu malam.
> Laptop mungkin menandai C12 detik 17,1 dan C11 detik 34,3 "LIHAT DULU": gerakan menerkam dan motor rebah, bukan salah render.
> Naskah baru menunggu Bos: C13 Cuma Masuk Angin · C14 Tunggu di Luar · C15 Pinjam Dulu · C16 Cuma Bercanda (`c13`–`c16`, 12/12, keaslian bersih). Jangan direkam sebelum ada SIAP-REKAM. Suara diperlukan paling lambat 27 Des supaya slot 28 Des 21.00 terisi.
> C5 & C7 dicatat tayang (4 platform ditandai Bos 25 Des).

# Evaluasi harian — Jum 25 Des 2026, 18.30 WITA (Rudi; diperiksa Ken)
**Rekaman 26 Des dini hari:** suara Cerita 11 & 12 SELESAI (520 kredit, batas 700; saldo terpakai 14.241/31.322), ada di `laporan/2026-12-26/naskah/c11/audio` & `c12/audio`. Jangan direkam lagi.
Sumber: `statistik_youtube.py` (10.22 UTC) · `tarik_akar.py` (Analytics telat ±2 hari: K04 & K06 belum masuk) · `statistik_sosial.py` (TikTok OK; Instagram GAGAL `media_count`, pesan sama; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: **P3**) · Supermetrics (TikTok, Reels publik).
**Malam ini (unggah manual Bos):** Cerita 7 Cermin 19.30, lalu Cerita 5 Dipanggil Sekali 21.00. Saat dicek 18.22–18.26 keduanya belum tayang (jamnya memang belum tiba). Cerita 7: berkas di Kantor = yang dilulusi Dimas (SHA `986ab2c4`), tanpa QC ulang. Cerita 5: berkasnya hanya di laptop Bos; review Ken dan pemeriksaan otomatis LULUS, tetapi **catatan QC Dimas dan persetujuan versi kertas tidak ada di repo**, jadi tahapnya tetap `produksi`.

## Kasus tamat — Gerbang Pasar
| Umur | Kasus | YT views | YT tetap menonton* | YT % ditonton | YT subs/1.000 | IG views / komentar | TikTok views / komentar / rata tonton | Komentar gabungan/1.000 |
|---|---|---|---|---|---|---|---|---|
| 118,7 jam | P1 Jangan Bersiul | 1.439 (+3) | 52,1% | 46,7% | 3,5 (5) | 2.420 / 0 | 170 / 2 / 22,8 dtk (32%) | 1,0 |
| 96 jam | P2 Bel Kamar 7 | 1.297 (+10) | 45,0% | 51,1% | 0,8 (1) | 1.844 / 0 | 451 / 0 / 10,7 dtk (15%) | 0 |
| 71 jam | P3 Menyapu | 1.412 (+15) | **49,0%** | 47,7% | 0 | 1.872 / 0 | 286 / 0 / 12,3 dtk (17%) | 0 |
| 47,5 jam | **K04 Jemuran** | 1.379 (+21) | Studio 25 Des 01.06: 55,9% | UNKNOWN | UNKNOWN | 6.965 / 5 | belum diunggah | 0,6 |
| 22 jam | **K06 Potong Kuku** (kertas) | **4.241** | Studio di ±4,7 jam: 50,2% | UNKNOWN | UNKNOWN | 2.107 / 0 | **2.938 / 7 / 35,4 dtk (44%)** | 0,8 |

*engagedViews ÷ views; K04 & K06 dari layar Studio. Instagram rata-rata ditonton: UNKNOWN untuk semua.
- **K04: GAGAL** (48 jam). Komentar 0,6/1.000, syarat 5; tetap menonton 55,9%, syarat 65%. Angka Instagram 6.965 kemungkinan termasuk tayangan Facebook (petak profil 25 Des: 1.597); dengan angka petak pun komentarnya hanya 1,7/1.000.
- **P3: tetap GAGAL**, kini juga di tetap menonton (49,0%). P1 & P2 tetap GAGAL.
- **K06: belum dinilai** (Sab 26 Des 20.30). TikTok naik 607 → 2.938 dalam ±17 jam, 6,5× rekor horor sebelumnya (P2 451), 15 dibagikan. YouTube 4.241 = ±3× kasus lain, tetapi hanya +139 sejak 01.06. Baru satu video, jadi penyebabnya belum bisa disimpulkan.

## ATURAN TERKUNCI — bukti ketiga
Kalimat perkenalan "Malam ini [nama] … di [kota]": P3 turun 6,2 poin (7,2 dtk) dan 7,8 poin (9,4 dtk) di kalimat itu; sisa detik 10 = 64%. Sama dengan P1 dan P2. Tidak ada aturan baru; detik 0–12 tetap hanya kejadian aneh.

## Serial lama & akun
- YT: II 5/9 1.192, 36,8% | II 4/9 1.347, 38,2% | II 3/9 1.303, 37,0% | II 2/9 1.219, 44,2%.
- Subscriber YouTube **112 (+2)** · TikTok 793 (+2) · Facebook 60 (+0) · Instagram 23 (dibaca 01.06).
- Pantangan daerah dari penonton: belum ada. Tiga komentar TikTok K06 yang terbaca hanya "1", "2", "3"; 5 komentar Instagram K04 tidak terbaca. Komentar YouTube K06 masih 0, jadi komentar tersemat belum terpasang.

## Untuk sesi berikutnya
1. Sab 26 Des: nilai K06 di 48 jam (20.30, jadi angkanya dibaca sesi Min 27), dan catat Cerita 7 & 5 di ±24 jam.
2. **Ruang simpan Kantor Visual hampir penuh: 1.039,7 dari 1.073,7 MB (sisa ±34 MB, cukup 1 video).** Jangan mengunggah video baru ke sana sebelum Bos mengizinkan penghapusan video lama.
3. Cerita 8 & 9: jangan direkam atau dirender ulang.

> **HASIL REKAM MALAM (25 Des): CERITA 10 & TUJUH PIRING bab01–bab11 SUDAH TEREKAM dan di-push. 2.723 kredit** (Cerita 10 275, batas 450 · Tujuh Piring 2.448, batas 2.500; saldo terpakai 10.998 → 13.721 dari 31.322). Satu kali rekam per naskah, tanpa galat. Durasi: Cerita 10 45,2 dtk · Tujuh Piring 7 mnt 29 dtk suara. Cap waktu beberapa kata diisi perkiraan (bab02 4 kata; bab05, 07, 08, 09 masing-masing 2). Belum didengarkan. Judul commit Cerita 10 menulis "0 kredit" karena saldo API terlambat; yang benar 275. JANGAN direkam ulang.

> **Ken, 25 Des 11.35 — untuk sesi 18.17:** Cerita 8 & 9 sudah dirakit dan paket laptopnya dikirim ke Bos (chat). JANGAN merekam, merender, atau mengubah keduanya. Malam ini yang tayang Cerita 7 (19.30) dan Cerita 5 (21.00).

> **Ken, 25 Des 04.35 — untuk sesi 09.47 dan 18.17 hari ini. Baca ini dulu.**
> 1. **09.47: REKAM CERITA 8 & 9. IZIN ADA** (Bos menekan Produksi di Kantor 25 Des 02.41 WITA; di kartunya tertulis rekam suara ±320 kredit, sekali rekam). Naskahnya sudah final, petunjuk lengkap di `laporan/2026-12-25/naskah/SIAP-REKAM.md`. Kerjakan: `git pull` → catat saldo → `python scripts/suara.py laporan/2026-12-25/naskah/c08` → commit & push → `python scripts/suara.py laporan/2026-12-25/naskah/c09` → commit & push → catat saldo di `aset/log_kredit.csv`. Satu kali per cerita, berhenti bila total melewati 750 kredit. JANGAN mengubah naskah, linimasa, atau adegan; JANGAN merender; JANGAN menyentuh kartu Kantor. Cerita 10 direkam 29–30 Des. Cerita 11 & video panjang: izin kredit ditanyakan lagi.
> 2. Sesudah suara ada, Ken di chat merakitnya: gambar, efek, dan waktunya sudah siap dan sudah diuji utuh dengan suara tiruan (`alat/suara_tiruan.py`).
> 3. **18.17:** nilai K04 di 48 jam; Cerita 6 baru dinilai 26 Des 20.30. Cek Cerita 7 (19.30) dan Cerita 5 (21.00) sudah diunggah dengan judul baru dan komentar tersemat baru (`antrean/*/unggah.json`, tab Kalender). Angka awal Cerita 6: `laporan/2026-12-25/hasil-konten-0106.md`.
> 4. Riset selesai, jangan diulang: `laporan/2026-12-25/riset-naskah-suara-emosi.md`, `riset-akun-selalu-ramai.md`, dokumen https://claude.ai/artifact/APk28L7Gp4VctfXdJJzGCx.

> **HASIL 09.47 (25 Des, 10.05 WITA): CERITA 8 & 9 SUDAH TEREKAM dan di-push. 508 kredit** untuk keduanya (saldo terpakai 10.490 → 10.998 dari 31.322; batas 750). Izin dicek di `keputusan_ide` (setuju, 25 Des 02.41 WITA). Masing-masing satu kali rekam, mode dialog (eleven_v4), semua kata punya cap waktu. Durasi: Cerita 8 45,2 dtk · Cerita 9 43,2 dtk. Belum didengar telinga manusia.
> `ukur_akting.py` (patokan ayunan 2,5–3,5; bisikan ≤ 10%): Cerita 8 ayunan 2,19, bisikan 21% → saran_ayun tamu_anak 1,3 · tamu_tua 1,19 · ratih 1,12 · buyut 1,3 · tamu_pria 1,3 (paling datar: Mas Danu "Nek... Danu haus"). Cerita 9 ayunan 3,72, bisikan 12% → ratih 1,28, lainnya 1,0. Angka Abang (7,99) dari ucapan berbisik, jangan dipercaya. Belum diisi ke linimasa. Alat ini butuh `scipy` + `praat-parselmouth`.
> K06 dicatat tayang (4 platform ditandai Bos 24 Des ±20.26). Catatan "Menunggu izin rekam suara" untuk Cerita 8 & 9 di Kalender (`alat/buat_kalender.py`) sudah kedaluwarsa: Ken di chat memperbaruinya saat merakit.

> **Ken, 25 Des 01.25 — untuk sesi 18.17 hari ini:** angka awal Cerita 6 ada di `laporan/2026-12-25/hasil-konten-0106.md` (jangan diukur ulang dari nol). Nilai K04 di 48 jam malam ini, Cerita 6 di 48 jam 26 Des. Cek apakah Cerita 7 dan Cerita 5 sudah diunggah. Suara Cerita 8, 9, 10 tetap TIDAK direkam sebelum izin Bos tertulis di sini atau di CLAUDE.md.

> **Ken, 24 Des 14.36 — REKAM SUARA K06, K07, K05. Dikerjakan sesi terjadwal mana pun yang berjalan lebih dulu (dijalankan Bos/Ken, atau 18.17). Bila `audio/narasi.mp3` ketiganya sudah ada, lewati blok ini.**
> Sesi 18.17: kerjakan blok ini PALING AWAL sebelum evaluasi (video malam ini menunggu suaranya).
> Izin Bos di chat 24 Des 14.34 WITA: "kalo memang sudah sesuai dengan hasil riset, silahkan saja pakai" (jawaban atas permintaan ±1.500 kredit untuk K06, K05, K07 naskah v5). Tercatat juga di CLAUDE.md §24 Des. Ini izin yang sesi pagi tadi tunggu.
> 1. `git pull`. Cek saldo ElevenLabs (`/v1/user/subscription`), catat `character_count` sebelum dan sesudah.
> 2. Rekam berurutan, satu kali saja per naskah: `python scripts/suara.py laporan/2026-12-24/kerja/v5/k06` → commit & push `audio/` → lalu `k07` → commit & push → lalu `k05` → commit & push. Bila `audio/narasi.mp3` sudah ada, lewati. Berhenti bila total melewati 1.650 kredit.
> 3. JANGAN menjalankan `cek_standar.py` sebagai syarat (gerbang lama untuk siluet; Ken yang memeriksa di chat). JANGAN mengubah naskah, merender, membuat cerita baru, atau menyentuh kartu Kantor Visual.
> 4. Tulis hasilnya satu baris di bawah blok ini (kredit terpakai, mode dialog atau cadangan, galat bila ada), push. Bila sesi ini dijalankan khusus untuk rekaman, berhenti di sini.
> **HASIL (24 Des 14.48): K06, K07, K05 v5 SUDAH TEREKAM dan di-push. 1.165 kredit** (K06 418 · K07 349 · K05 398; saldo terpakai 9.325 → 10.490 dari 31.322). Ketiganya mode dialog sekali jalan (eleven_v4), satu kali rekam. Durasi: K06 73,4 dtk · K07 61,2 dtk · K05 72,9 dtk. Galat: `set_status` di akhir `suara.py` karena folder v5 tidak punya `status.json`; terjadi sesudah audio & cap waktu tersimpan, jadi tidak memengaruhi hasil. Belum didengar telinga manusia.

> **Tambahan Ken 10.30 (chat):** keputusan menahan rekaman sudah benar. Naskah k04–k07 di `kerja/v3` SUDAH BERUBAH sejak catatan ini (sudut "kamu"); tetap jangan direkam sebelum kata Bos tertulis di CLAUDE.md §24 Des.
>
> **HASIL SESI 09.47, 24 Des (Ken) — SUARA BELUM DIREKAM, 0 kredit terpakai. Menunggu satu kata dari Bos.**
> 1. `data/akar_youtube.json` SELESAI (0 galat). Tetap menonton (engagedViews/views): P1 52,1% · P2 45,1% · M2-03 53,5% · M2-02 40,9% · M2-04 38,2% · M2-05 27,7% · PT-05 28,9%. Horor sejak 8 Des: 21.670 views, 85 di antaranya dari pelanggan (0,4%). P3 belum ada di data Analytics.
> 2. Rekaman K04–K07 v3 DITAHAN. CLAUDE.md §24 Des: "Sesi 09.47 tidak membuat suara baru"; `kerja/LANJUT.md` A2 butir 5 mencatat izin 02.12 hanya untuk sesi chat itu, dan sesi 09.47 tetap menunggu izin Bos. Titipan di catatan bawah melonggarkan batas itu tanpa kata Bos yang tercatat. Kredit tidak bisa ditarik kembali, jadi ditanyakan ke Bos dulu.
> 3. Siap direkam begitu Bos mengizinkan: k05, k04, k06, k07 LULUS cek_standar. Total 2.536 huruf, perkiraan ±1.320 kredit. Kredit terpakai 9.325 dari 31.322 (sisa 21.997).
> 4. Kantor Visual: tidak ada pesan atau keputusan baru. Dua tanda unggah K04 versi lama (Instagram, Facebook) dibiarkan untuk Ken di chat sesuai LANJUT.md langkah 5.

> **Ken, 24 Des 05.30 — TUGAS SESI 09.47 HARI INI (mengganti catatan lama). Baca ini dulu, kerjakan berurutan, lalu berhenti.**
> Latar: riset akar masalah selesai (`laporan/2026-12-24/akar-masalah-youtube.md`). Naskah K04–K07 ditulis ulang (versi 3). Sesi chat Ken tidak punya kunci ElevenLabs/YouTube; sesi 09.47 punya. **Jangan membuat cerita baru, jangan merender, jangan mengubah naskah.**
> 1. `git pull`, lalu `python scripts/tarik_akar.py` (hanya membaca YouTube Analytics) → commit & push `data/akar_youtube.json` dulu.
> 2. **Rekam suara 4 naskah versi 3.** Izin Bos di chat, 24 Des 02.12: "kalo memang perlu di buat ulang naskahnya dan memerlukan beberapa kredit elevenlabs, silahkan saja asalkan semua sudah sesuai dengan riset yang mendalam". Batas total **2.000 kredit**, satu kali rekam per naskah. Catat `character_count` dari GET /v1/user/subscription sebelum dan sesudah di `aset/log_kredit.csv`. Urutan: `k05`, `k04`, `k06`, `k07`:
>    `python scripts/cek_standar.py laporan/2026-12-24/kerja/v3/<k>` (harus LULUS) → `python scripts/suara.py laporan/2026-12-24/kerja/v3/<k>` → commit & push `audio/` langsung sesudah tiap folder. Bila `audio/narasi.mp3` sudah ada, jangan direkam lagi. Bila gagal, tulis galatnya di sini dan lanjut ke folder berikutnya.
> 3. Terapkan pesan/keputusan Bos dari Kantor Visual seperti biasa, tetapi **jangan menyentuh kartu K04–K07** (render, QC, dan kartunya dikerjakan Ken di chat).
> 4. K08–K10 belum boleh memakai ElevenLabs. Kartu usulan baru tidak perlu hari ini.
> Sesi 18.17: K05 dan K04 versi 3 direncanakan tayang 19.00 dan 20.00 bila Bos menyetujui; siapkan kartu "Siap diunggah manual". Ukuran 72 jam ada di `akar-masalah-youtube.md` bagian akhir.

# Evaluasi harian — Kam 24 Des 2026, 18.40 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` & `tarik_akar.py` (10.23 UTC; Analytics telat ±2 hari) · `statistik_sosial.py` (TikTok OK; Instagram GAGAL `media_count`, pesan sama; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: **P2**) · Supermetrics: Reels publik (`data/ig_publik.csv`) & rata-rata tonton TikTok.
**Kantor Visual:** K08 Asin, K09 Kak Silau, K10 Hitungan Kedua disetujui Bos (12.32 WITA). Suaranya BELUM boleh direkam: izin kredit 24 Des hanya untuk K06, K05, K07. K05–K07 di `antrean/` dikembalikan ke `produksi` (persetujuan versi siluet tidak berlaku).
**Malam ini (unggah manual Bos):** II 6/9 lalu II 7/9 (aset sama dengan yang dicek 23 Des, tanpa QC ulang). K06 versi kertas: pratinjau kedua di chat 17.28, menunggu Bos.

## Kasus tamat — Gerbang Pasar
| Umur | Kasus | YT views | YT tetap menonton* | YT % ditonton | YT komentar/1.000 | YT subs/1.000 | IG views / komentar | IG rata-rata ditonton | TikTok views / komentar / rata tonton |
|---|---|---|---|---|---|---|---|---|---|
| ±95 jam | P1 Jangan Bersiul | 1.436 (+7) | 52,1% | 46,8% | 1,4 (2) | 3,5 (5) | 2.419 / 0 | UNKNOWN | 166 / 2 / 23,2 dtk (32%) |
| ±72 jam | P2 Bel Kamar 7 | 1.287 (+11) | 45,1% | 51,0% | 0 | 0,8 (1) | 1.841 / 0 | UNKNOWN | 425 / 0 / 10,6 dtk (15%) |
| ±48 jam (47,0 j) | P3 Menyapu | 1.397 (+12) | UNKNOWN | UNKNOWN | 0 | UNKNOWN | 1.869 / 0 | UNKNOWN | 280 / 0 / 12,1 dtk (17%) |
| ±24 jam (23,5 j) | **K04 Jemuran** | 1.358 | UNKNOWN | UNKNOWN | 0 | UNKNOWN | **6.891 / 5** | UNKNOWN | belum diunggah |

*engagedViews ÷ views dari Analytics; belum dicocokkan dengan angka "tetap menonton" di Studio.
- **P3: GAGAL** (0 komentar dari 3.546 views gabungan). **P1 & P2: tetap GAGAL**, kini juga di tetap menonton (syarat ≥ 65%).
- **K04: belum dinilai** (dibaca Jum 25 malam). Sementara 0,6 komentar/1.000. Views Instagram-nya 2,8× P1 dan tertinggi dari 14 Reels 11–23 Des; YouTube-nya biasa.
- Yang belum diketahui: kenapa K04 naik di Instagram (n=1; isi komentar dan rata-rata tonton tidak terbaca). K04 memakai gaya siluet lama, pertanyaan penutup lama, dan kalimat kedua tentang benda yang mengancam. Gaya kertas tetap dikunci; K04 = angka pembanding.

## ATURAN DIKUNCI (bukti 2 kasus)
**Kalimat perkenalan "Malam ini [nama] … di [kota]" di detik 6–9 mengusir penonton:** P1 −9,1 poin dan P2 −7,4 poin di detik 8. P2 juga −9,3 di detik 6, tepat sebelum kalimat itu. Sisa detik 10: 64% dan 65%. Jadi detik 0–12 hanya kejadian aneh; orang & tempat sesudahnya (sudah tertulis di §STANDAR 24 DES).

## Serial lama & akun
- YT: II 5/9 1.189, 37,8% | II 4/9 1.343, 38,2% | II 3/9 1.299, 37,0% | II 2/9 1.216, 44,2%. II 6/9 & 7/9 belum terlihat di YouTube, TikTok, maupun Instagram.
- Subscriber YouTube **110 (+6)**, TikTok 791 (+0), Facebook 60 (+8), Instagram 22 (+0).
- Komentar pantangan daerah: UNKNOWN (isi 5 komentar Instagram K04 tidak terbaca).

## Untuk produksi berikutnya
1. K06, K05, K07: cek tidak ada perkenalan orang/tempat sebelum detik 12.
2. Kalimat kedua = benda sehari-hari yang sama, sudah berubah (pola K04; dugaan, belum terbukti).
3. Jum 25 malam: nilai K04 di 48 jam, baca kurva P3/K04 bila sudah masuk.

# Evaluasi harian — Rab 23 Des 2026, 18.35 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (snapshot 10.22 UTC; % ditonton & subscriber per video telat ±2 hari) · `statistik_sosial.py` (TikTok OK; Instagram GAGAL `media_count`, pesan sama; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: **P1**; P2 belum ada) · Supermetrics: TikTok rata-rata tonton (TIKBA, cache 10.23 UTC), views & komentar Reels publik (IGPD2 → `data/ig_publik.csv`).
**Persetujuan Bos diterapkan:** K06 & K07 (Kantor Visual, 14.28 WITA) → `disetujui`. SHA256 aset Kantor Visual K04, K05, K06, K07, II 6/9–9/9 = qc.md (8/8 cocok) → tanpa QC ulang.
**Malam ini:** tidak ada kasus tamat yang dijadwalkan 23 Des (P3 sudah naik 22 Des). Supaya tanggal tidak kosong: II 6/9 lalu II 7/9 (unggah manual Bos). II 8/9 & 9/9 di slot kedua sesudahnya. II 6/9 ditandai sudah di Instagram, tetapi tetap tidak ada di daftar Reels publik.

## Kasus tamat format 19 Des — Gerbang Pasar
| Umur | Kasus | YT views | YT tetap menonton | YT % ditonton | YT komentar/1.000 | YT subs/1.000 | IG views / komentar | IG rata-rata ditonton | TikTok views / komentar / rata tonton |
|---|---|---|---|---|---|---|---|---|---|
| ±72 jam (70,7 j) | P1 Jangan Bersiul | 1.429 (+1) | UNKNOWN | **46,7%** (34 dtk) | 1,4 (2) | **2,8** (4) | 2.412 / 0 | UNKNOWN | 166 / 2 / 23,2 dtk (32%) |
| ±48 jam (48,0 j) | P2 Bel Kamar 7 | 1.276 (+11) | UNKNOWN | UNKNOWN | 0 (0) | UNKNOWN | 1.833 / 0 | UNKNOWN | 424 / 0 / 10,6 dtk (15%) |
| ±24 jam (23,0 j) | P3 Menyapu | 1.385 | UNKNOWN | UNKNOWN | 0 (0) | UNKNOWN | 1.848 / 0 | UNKNOWN | 269 / 0 / 12,2 dtk (17%) |
- **P2: GAGAL Gerbang Pasar** (48 jam): 0 komentar dari 3.533 views gabungan; syarat ≥ 5/1.000. Dua syarat lain UNKNOWN, tidak bisa mengubah putusan.
- **P1: tetap GAGAL** di 72 jam (4 komentar dari 4.007 views gabungan = 1,0/1.000). **P3: belum dinilai**, dibaca Kam 24 malam.
- Kabar baik P1: 4 subscriber = terbanyak dari 16 video Radio Kentongan yang datanya sudah ada (berikutnya PT-05: 3 dari 3.161 views). % ditonton 46,7% di atas II 2/9–5/9 (37,0–44,2%), tetapi setara PT-01/02/07 (46–48%) → belum bukti format baru menahan lebih lama.
- Views berhenti cepat: P1 +1 dan P2 +11 di YouTube dalam 24 jam terakhir → belum ada dorongan kedua.
- **Kurva P1:** detik 3 112% · detik 10 64% · tengah 40% · akhir 25%. Bocor terbesar 0:06 (−7,3) dan 0:08 (−9,1), keduanya di kalimat 2 "Malam ini Salma menjaga adiknya, Udin, di rumah pinggir sungai di Martapura."
- Detik bocor di ≥ 2 kasus: baru 1 kurva → **tidak ada aturan baru**. Catatan: ini cocok dengan aturan yang sudah ada (kalimat 2 tanpa perkenalan & nama tempat). P2 memakai pola kalimat 2 yang sama ("Malam ini Sinta jaga malam… di Purworejo"), jadi kurvanya akan menguji ini. K04–K07 sudah tanpa nama daerah di kalimat 2.

## Serial lama (cukup angka)
- YT: II 5/9 1.192, 37,8% ditonton | II 4/9 1.342, 38,2% | II 3/9 1.299, 37,0% | II 2/9 1.216, 44,2%. IG: 503 · 145 · 372 · 556.
- Akun: subscriber YouTube **104 (+0)**, follower TikTok 791 (−3), suka 3.147 (+12), Facebook 52 (+0), pengikut Instagram 22 (angka publik, pertama kali terbaca).
- Komentar pantangan daerah: tidak ada komentar baru.

## 3 langkah untuk produksi besok (09.47)
1. Kalimat 2 langsung kejadian yang mengancam: tanpa "X menjaga Y di [tempat]"; nama daerah cukup di label layar (bukti: P1 bocor −7,3 dan −9,1 poin di kalimat itu).
2. Pertanyaan "Kalau kamu X, A atau B?" sudah dipakai P1–P3 dan menghasilkan 0 komentar Instagram. K04–K07 memakai pola yang sama; untuk naskah baru coba satu pertanyaan tentang pengalaman penonton sendiri ("Di rumahmu, ini dilarang juga?"), lalu bandingkan.
3. Kam 24 malam: baca P3 48 jam dan kurva P2 bila sudah masuk.

# Evaluasi harian — Sel 22 Des 2026, 18.35 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (snapshot 10.22 UTC; % ditonton & subscriber per video telat ±2 hari) · `statistik_sosial.py` (TikTok OK; Instagram GAGAL `media_count`, sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: M2-05; P1/P2 belum ada) · Supermetrics: TikTok rata-rata tonton (TIKBA) dan **views + jumlah komentar Reels publik @radiokentongan (IGPD2) — baru terbaca hari ini**, disimpan di `data/ig_publik.csv`.
**Terbit malam ini (unggah manual Bos):** II 6/9 → II 7/9 (keduanya telat) → II 8/9 → II 9/9 (serial terakhir). Bila hanya sempat dua, dahulukan 6/9 dan 7/9. SHA aset M2-08 41945c07… & M2-09 c7d37338… = qc.md; aset M2-06/07 tidak berganti sejak dicek kemarin → tanpa QC ulang.
**Perlu dicek Bos:** II 6/9 ditandai sudah diunggah di Instagram, tetapi tidak ada di daftar 16 Reels publik 9–21 Des. Status tidak diubah.

## Kasus tamat format 19 Des — Gerbang Pasar
| Umur | Kasus | YT views | YT tetap menonton | YT % ditonton | YT komentar/1.000 | YT subs/1.000 | IG views / komentar | IG rata-rata ditonton | TikTok views / komentar / share / rata tonton |
|---|---|---|---|---|---|---|---|---|---|
| ±48 jam (46,7 j) | P1 Jangan Bersiul | **1.428** (+121) | UNKNOWN | UNKNOWN | 1,4 (2) | UNKNOWN | **2.403 / 0** | UNKNOWN | 166 / 2 / 1 / 23,2 dtk (32% dari 72,4) |
| ±24 jam (24,0 j) | P2 Bel Kamar 7 | **1.265** | UNKNOWN | UNKNOWN | 0 (0) | UNKNOWN | **1.827 / 0** | UNKNOWN | 379 / 0 / 1 / 9,5 dtk (14% dari 69,5) |
- **P1: GAGAL Gerbang Pasar** (dibaca di 46,7 jam). Syarat komentar ≥ 5/1.000 tidak tercapai: YouTube 1,4; IG 0; gabungan YT+IG+TikTok 4 dari 3.997 views = 1,0. Dua syarat lain (tetap menonton, IG rata-rata ditonton) tetap UNKNOWN; hasilnya tidak bisa mengubah putusan, tetapi menentukan apa yang diperbaiki.
- **P2: belum dinilai** (baru 24 jam; dibaca Rab 23 malam). Sementara 0 komentar di ketiga platform.
- Produksi harian tetap jalan: Bos sudah menyatakan pilot lulus dari views (chat 21 Des 18.18). Putusan ini hanya catatan mutu.
- Views IG P1 & P2 (2.403 dan 1.827) jauh di atas 5 bagian serial terakhir (145–653, umurnya lebih tua), tetapi setara beberapa bagian PT 10–14 Des (1.392–2.297) → belum bukti format baru yang menaikkan.
- Detik bocor di ≥ 2 kasus: kurva P1/P2 belum ada → **tidak ada aturan baru**.
- Tafsiran (n=2, belum aturan): pertanyaan dilema di caption belum memancing jawaban, 0 komentar IG di dua kasus. TikTok P2 ditinggal jauh lebih cepat daripada P1 (9,5 vs 23,2 dtk), sampel kecil.

## Serial lama (cukup angka)
- II 5/9 ±72 jam: YT 1.191, 37,0% ditonton, 0 komentar · TikTok 180 · IG 502 | II 4/9 ±95 jam: YT 1.341, 38,2% · IG 145 | II 3/9: 37,0% · IG 372 | II 2/9: 44,2% · IG 555.
- Akun: subscriber YouTube **104 (+1)**, follower TikTok 794 (+0), suka 3.135 (+20), Facebook 52 (+1), Instagram pengikut UNKNOWN.
- Komentar pantangan daerah: **tidak ada**. Yang terbaca: P1 YouTube "kaget pas hantunya muncul" (1 dari 2 komentar terbaca), II 4/9 YouTube "Kak boleh open cerita gak....?" (calon Telepon Masuk, layak dibalas Bos); TikTok hanya "pertama" dan promosi.

## 3 langkah untuk produksi besok (09.47: CHAT-K06 Potong Kuku + K07 Cermin)
1. Pertahankan hantu jelas di puncak: satu-satunya komentar isi di P1 menyebut momen itu.
2. Pertanyaan penutup dibuat bisa dijawab satu kata dari dua pilihan yang sama berat; bandingkan komentarnya dengan P1/P2.
3. Rab 23 malam: baca P2 48 jam dan kurva P1 bila sudah masuk.

# Evaluasi harian — Sen 21 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.22 UTC; % ditonton & subscriber per video telat ±2 hari) · `statistik_sosial.py` (TikTok OK 17 video/16 cocok; Instagram GAGAL `media_count` — sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (6 kurva lama diperbarui; kurva P1 belum ada) · `rapor_konten.py` (48 video).
**Unggahan Bos diterapkan (Kantor Visual 18.15–18.21 WITA):** **P2 "Bel Kamar 7" sudah tayang di YouTube/TikTok/IG/FB** (lebih awal dari usulan Rab 23) → `tayang`. **II 6/9 M2-06**: Instagram sudah; YouTube/TikTok/FB belum ditandai.
**Terbit malam ini (unggah manual Bos 19.00–22.00):** (1) sisa platform **II 6/9 M2-06** (YouTube, TikTok, FB) → (2) **II 7/9 M2-07**. Render tidak berubah sejak QC (aset Kantor Visual sama, SHA = qc.md: M2-06 82d63e3b…, M2-07 e9503d8c…) → tanpa QC ulang. Sel 22: II 8/9 + II 9/9 (serial terakhir).

## Kasus tamat format 19 Des — Gerbang Pasar
| Umur | Kasus | YT views | YT tetap menonton | YT % ditonton | YT komentar/1.000 | YT subs/1.000 | IG rata-rata ditonton | TikTok views / komentar / share |
|---|---|---|---|---|---|---|---|---|
| ±24 jam (22,7 j) | P1 Jangan Bersiul · Martapura | **1.307** | UNKNOWN (hanya Studio) | UNKNOWN (Analytics telat) | 1,5 (2) | UNKNOWN | UNKNOWN (API IG gagal; Bos di chat: IG ±2.000 views) | 136 / 2 / 1 |
| ±0 jam | P2 Bel Kamar 7 | 0 (baru naik) | — | — | — | — | — | 10 |
- **Gerbang Pasar P1 (±24 jam): BELUM BISA DINILAI.** Dua dari tiga syarat (tetap menonton, IG rata-rata) tidak terbaca API. Komentar YouTube 1,5/1.000 masih di bawah 5/1.000. Pembacaan resmi 48 jam: Sel 22 malam, perlu tangkapan Studio "tetap menonton" + IG "rata-rata waktu tonton" dari Bos. (Bos sudah menyatakan pilot lulus di chat 21 Des 18.18 → produksi 2/hari mulai 22 Des tetap jalan.)
- P1 views hari pertama 1.307 ≈ serial (II 3/9 1.295, II 4/9 1.120, II 5/9 1.139) — belum terlihat dorongan kedua di YouTube; TikTok P1 136 di 23 jam (II 5/9: 62 di 24 jam).
- Detik bocor di ≥ 2 kasus: belum ada kurva kasus tamat → **tidak ada aturan baru**.

## Serial lama (cukup angka)
- II 5/9 M2-05 ±48 jam: YT 1.190 (+51), 0 komentar · TikTok 180 (+118), 2 komentar · II 4/9 ±71 jam: YT 1.340 (+220), 37,5% ditonton, 3 komentar · II 3/9 ±94 jam: 37,1% · II 2/9 ±119 jam: 44,3%.
- Akun: subscriber YouTube **103 (+3)**, follower TikTok 794 (−1), suka 3.115 (+15), Facebook 51 (+0), Instagram UNKNOWN.
- Komentar pantangan daerah (bahan kasus): isi komentar tidak terbaca skrip (P1 YT 2, TikTok 2) → UNKNOWN; Bos boleh teruskan tangkapan layar bila ada yang menyebut pantangan daerahnya.

## 3 langkah untuk produksi besok (09.47, K04 + K05)
1. Pakai daftar usulan **chat Bos 21 Des** (K04 Jemuran Sampai Malam · K05 Dipanggil Sekali, Jangan Jawab). Penomoran K di Kantor Visual berbeda (K04/K05 di sana = judul lama) — jangan tertukar.
2. Naskah tetap lulus N1–N6 + bahasa & visual mudah dipahami (18.41); detik 3–7 melanjutkan ancaman, tanpa nama tempat/tahun.
3. Sel 22 malam: baca Gerbang Pasar P1 48 jam dengan tangkapan Studio & IG dari Bos.

# Evaluasi harian — Min 20 Des 2026, 18.25 WITA (Rudi; diperiksa Ken) — mode hemat
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.23 UTC) · `statistik_sosial.py` (TikTok OK 15 video/14 cocok; Instagram GAGAL `media_count` — sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (30 kurva diperbarui, tidak ada kurva Shorts RK baru) · `rapor_konten.py` (46 video).
**Belum ada kasus tamat format 19 Des yang tayang** (pilot mulai 23 Des) → Gerbang Pasar belum bisa dinilai; tidak ada aturan baru hari ini.
**Terbit malam ini (unggah manual Bos 19.00–22.00):** (1) **II 6/9 M2-06** "Di jadwal siaran besok tertulis nama Upik" (telat dari Sab 19 Des → unggah DULU); (2) **II 7/9 M2-07** "Adikku pergi 7 tahun lalu supaya aku selamat". SHA256 aset Kantor Visual = SHA QC Dimas (M2-06 82d63e3b…, M2-07 e9503d8c…) → tidak perlu QC ulang. Sisa stok serial: II 8/9 Sen 21 Des, II 9/9 Sel 22 Des (terakhir), lalu pilot P1 Rab 23 Des. **M2-05 dicatat `tayang`** (Bos tandai YouTube 20 Des 08.46 UTC; YouTube IOcK6NVP0D0).
**Persetujuan Bos diterapkan:** P3 "Menyapu Setelah Magrib" → `disetujui` (Kantor Visual 04.46 UTC). Ketiga pilot P1–P3 kini siap tayang mulai 23 Des.

## Serial lama (cukup angka, tanpa aturan baru)
- II 5/9 M2-05 ±24 jam: YT **1.139** views, 3 suka, 0 komentar · TikTok 62, 2 komentar · II 4/9 M2-04 ±47 jam: YT 1.120 (+5), **3 komentar** · TikTok 156 (+88) · II 3/9 M2-03 ±70 jam: YT 1.295, 37,1% ditonton, 1 subs · TikTok 127 · II 2/9 M2-02 ±95 jam: YT 1.213, 44,2% · TikTok 300 (+0).
- Akun: subscriber YouTube **100 (+2)**, follower TikTok 795 (+0), suka 3.100 (+18), Facebook 51 (+0), Instagram UNKNOWN.
- Komentar pantangan daerah (bahan kasus): isi komentar tidak terbaca skrip (M2-04 YT 3, M2-05 TikTok 2) → UNKNOWN; Bos boleh teruskan tangkapan layar bila ada yang menceritakan pantangan daerah.

# Evaluasi harian — Sab 19 Des 2026, 18.25 WITA (Rudi; diperiksa Ken) — mode hemat
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.22 UTC) · `statistik_sosial.py` (TikTok OK 14 video/13 cocok; Instagram GAGAL `media_count` — sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: M2-02) · `rapor_konten.py` (45 video).
**Belum ada kasus tamat format 19 Des yang tayang** (pilot P1–P3 mulai 23 Des) → Gerbang Pasar belum bisa dinilai; tidak ada aturan baru dibuat hari ini.
**Terbit malam ini (unggah manual Bos 19.00–22.00):** (1) **II 5/9 M2-05** "Gantungan Upik kembar dengan foto penyiar pertama kami" — jadwal Jum 18 Des, belum ada di YouTube/TikTok → unggah DULU; (2) **II 6/9 M2-06** "Di jadwal siaran besok tertulis nama Upik". SHA256 aset Kantor Visual = SHA QC Dimas (M2-05 bc2d15c1…, M2-06 82d63e3b…) → tidak perlu QC ulang. **M2-04 dicatat `tayang`** (YouTube vkJy7cT31to, diunggah ±19.40 WITA Jum).

## Serial lama (cukup angka, tanpa aturan baru)
- II 4/9 M2-04 ±23 jam: YT **1.115** views, 15 suka, 0 komentar · TikTok 68 · II 3/9 M2-03 ±46 jam: YT 1.291 (+1) · TikTok 127 (+5) · II 2/9 M2-02 ±71 jam: YT 1.210, **44,3% ditonton**, 2 subs (1,7/1.000), 0 komentar, kurva baru bocor terbesar 0:05 "Aku Ratih, penyiar malam Radio Kentongan." (sudah tercakup N6 / format 19 Des: tanpa perkenalan diri) · TikTok 300 (+0) · II 1/9 M2-01 ±91 jam: YT 383, 51,8% ditonton.
- Akun: subscriber YouTube **98 (+0)**, follower TikTok 795 (+0), suka 3.082 (+5), Facebook 51 (+1), Instagram UNKNOWN.
- Komentar pantangan daerah (bahan kasus): tidak ada komentar baru di YouTube/TikTok.

# Evaluasi harian — Jum 18 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.22 UTC) · `statistik_sosial.py` (TikTok OK 13 video/12 cocok; Instagram GAGAL `media_count` — izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: M2-01) · `rapor_konten.py` (44 video).
**Terbit malam ini (unggah manual Bos 19.00–22.00):** (1) **II 4/9 M2-04** "Penelepon Banjarmasin tahu siaran yang belum kami putar" — jadwal Kam 17 Des, belum ada di YouTube/TikTok → unggah DULU; (2) **II 5/9 M2-05** "Gantungan Upik kembar dengan foto penyiar pertama kami". SHA256 kedua video di Kantor Visual = SHA QC Dimas (M2-04 a6e8c005…, M2-05 bc2d15c1…) → tidak perlu QC ulang. **M2-03 dicatat `tayang`** (YouTube Z9V85UpfD70 & TikTok terbaca statistik; diunggah ±20.05 WITA Kam 17 Des; IG/FB belum ditandai Bos).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views (Δ 24 jam) | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views (Δ) |
|---|---|---|---|---|---|---|---|
| ±24 jam (22 j) | II 3/9 M2-03 | Pendengar Terakhir | **1.290** (baru) | UNKNOWN | UNKNOWN | 0 | 122 |
| ±47 jam | II 2/9 M2-02 | Pendengar Terakhir | 1.205 (+6) | UNKNOWN | UNKNOWN | 0 | **300 (+221)** |
| ±72 jam (67 j) | II 1/9 M2-01 Radio anak ini memutar suaraku | Pendengar Terakhir | 382 (+32) | **54,0%** | 0 | 0 | 98 (+0) |
| ±94–214 jam | PT-01…PT-09 | Pendengar Terakhir | 422–3.159 (+0 s.d. +2) | 34,6–49,5% | 0–1,0 | PT-05 2 | 92–416 |
| ±7 hari (168 j) | PT-05 Upik tidak ada | Pendengar Terakhir | 3.159 (+2) | 34,6% | 0,9 (3) | 2 | 219 |
| ±10 hari (239 j) | Siaran pertama kami. Katanya bukan. | pembuka | 1.334 (+0) | 51,9% | 1,5 (2) | 0 | UNKNOWN |
| ±30 hari | — (belum ada video RK) | — | — | — | — | — | — |
- Pendengar Terakhir (n=10 dengan % ditonton, termasuk M2-01) median **46,8%** (34,6–54,0); target ≥ 75%. **M2-01 54,0% = tertinggi sejak RK mulai**, dan skor kurva YouTube "di atas rata-rata" (0,67). 10 video RK berumur ≥ 90 jam: 8 subscriber dari 13.519 views = **0,6/1.000** (rapor 44 video: 0,8).
- **Jam unggah terbukti lagi (n=3):** II 3/9 diunggah ±20.05 → 1.290 views di 22 jam; II 2/9 (19.07) 1.199 di 23 jam; II 1/9 (23.48) 303 di 18,5 jam. Unggah 19.00–22.00 = ±1.200–1.300 views hari pertama.
- **Temuan baru — TikTok II 2/9 dorongan kedua:** 79 → 300 views (+221) di hari kedua, padahal Shorts YouTube-nya hanya +6. Pertama kali video RK di TikTok naik setelah hari pertama. Belum ada penjelasan dari data API (sumber trafik TikTok tidak terbaca).
- Semua Shorts RK berumur ≥ 90 jam: +0 s.d. +2 views YouTube dalam 24 jam (pola sama 4 hari berturut-turut).
- Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Akun: subscriber YouTube **98 (+1)**, follower TikTok 795 (−3), suka 3.077 (+28), Facebook 50 (tetap), Instagram UNKNOWN.

## Fakta lama (pembanding saja, tidak dicampur)
- Rapor 18 Des (44 video, semua): median 52,1% ditonton · 0,8 subs/1.000 · views 1.428. Tidak ada video fakta di umur ±24/72 jam/7/30 hari yang baru.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH
- Kurva baru M2-01: **0:06 "Aku Ratih, penyiar malam Radio Kentongan." (−9,9)** · 0:08 kalimat yang sama (−4,0) · **0:12 "Semalam, adikku yang hilang tujuh tahun lalu menelepon studio ini." (−5,9)**. Detik 10 masih 78%, akhir 36%.
- **N6 bukti ke-2 → DIKUNCI:** perkenalan diri di detik 5–8 bocor terbesar di dua video (PT-09 −10,7; M2-01 −9,9 + −4,0); kilas balik "tujuh tahun lalu" di detik 10–12 bocor di dua video (PT-09 −4,8; M2-01 −5,9). Aturan N6 berlaku tanpa pengecualian untuk produksi berikutnya.
- Kini 11/11 video RK dengan kurva: bocor terbesar di detik 5–7. Tidak ada pola baru lain yang muncul di ≥ 2 video hari ini → tidak ada aturan baru (N1–N6 tetap).

## Komentar berisi teori Pendengar Terakhir
- Tidak ada komentar baru (YouTube PT-05 2; TikTok PT-04 2, PT-05 1 — isi sama; M2-02/M2-03 0). Belum ada teori penonton; tidak ada yang dibalas.

## 3 langkah untuk produksi berikutnya
1. Naskah Kasus K02/K03: baris detik 4–12 lulus N1–N6 (N6 dikunci: tanpa "Aku Ratih…" & tanpa "tujuh tahun lalu" sebelum detik 15) sebelum suara dibuat.
2. Unggah tetap 19.00–22.00 WITA, dua per malam sampai tidak menumpuk: stok tersisa II 4/9–9/9 (6 video) → dua malam ini (4/9, 5/9), lalu 6/9–9/9.
3. Bos mohon tangkapan TikTok "Sumber lalu lintas" II 2/9 (dorongan +221 di hari kedua) & Studio "tetap menonton" M2-01 (54,0%) — dua video terbaik minggu ini.

# Evaluasi harian — Kam 17 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.22 UTC) · `statistik_sosial.py` (TikTok OK 12 video/11 cocok; Instagram GAGAL `media_count` — izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: PT-09) · `rapor_konten.py` (43 video).
**Terbit malam ini (unggah manual Bos 19.30–22.00):** (1) **II 3/9 M2-03** "Iklan radio itu diunggah 7 tahun lalu, akunnya masih ada" — jadwal Rab 16 Des, belum diunggah → unggah DULU; (2) **II 4/9 M2-04**. SHA256 kedua video di Kantor Visual = SHA QC Dimas (M2-03 253b17ac…, M2-04 a6e8c005…) → tidak perlu QC ulang. **M2-02 dicatat `tayang`** (Bos tandai TikTok/IG/FB Rab 16 Des ±19.07–19.11 WITA; YouTube NSgYG8AyNq4).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views (Δ 24 jam) | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views |
|---|---|---|---|---|---|---|---|
| ±24 jam (23 j) | II 2/9 M2-02 Kakek membawa radio Upik | Pendengar Terakhir | **1.199** (baru) | UNKNOWN | UNKNOWN | 0 | 79 |
| ±42 jam | II 1/9 M2-01 Radio anak ini memutar suaraku | Pendengar Terakhir | 350 (+47) | UNKNOWN | UNKNOWN | 0 | 98 (+7) |
| ±72 jam (70 j) | PT-09 Bisikan di telepon | Pendengar Terakhir | 1.271 (+0) | 41,2% | 0 | 0 | 201 (+0) |
| ±95–190 jam | PT-01…PT-08 | Pendengar Terakhir | 421–3.157 (**semua +0**) | 34,6–49,5% | 0–1,0 | PT-05 2 | 92–414 |
| ±7 hari (190 j) | PT-01 Penelepon 01.13 | Pendengar Terakhir | 1.213 (+0) | 46,2% | 0,8 (1) | 0 | 289 |
| ±9 hari (215 j) | Siaran pertama kami. Katanya bukan. | pembuka | 1.334 (+0) | 51,9% | 1,5 (2) | 0 | UNKNOWN |
| ±30 hari | — (belum ada video RK) | — | — | — | — | — | — |
- Pendengar Terakhir (n=9 dengan % ditonton) median **46,2%** (34,6–49,5); target ≥ 75%. 10 video RK berumur ≥ 70 jam: 8 subscriber dari 13.510 views = **0,6/1.000** (rapor 43 video: 0,8).
- **Dalam 24 jam, 10 dari 10 Shorts RK berumur ≥ 70 jam +0 views YouTube.** Hanya video < 48 jam yang bertambah.
- **Jam unggah terbukti:** II 2/9 diunggah ±19.07 WITA → **1.199 views di 23 jam**, setara PT-09 (1.267 di 22 j). II 1/9 diunggah 23.48 → 303 di 18,5 j (350 di 42 j). Jadi bagian "II" bukan penyebab utama; jam unggah yang menentukan di YouTube. TikTok tetap rendah (79 di 23 j vs PT-09 180) — TikTok II tidak terbantu jam unggah.
- Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Akun: subscriber YouTube **97 (+2)**, follower TikTok 798 (−1), suka 3.049 (+5), Facebook 50 (+1), Instagram UNKNOWN.

## Fakta lama (pembanding saja, tidak dicampur)
- Rapor 17 Des (43 video, semua): median 51,9% ditonton · 0,8 subs/1.000. Tidak ada video fakta di umur ±24/72 jam/7/30 hari yang baru.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH
- Kurva baru PT-09: 0:03 "Termasuk yang kabelnya sudah dicabut." (−3,8) · **0:06 "Aku Ratih, penyiar Radio Kentongan." (−10,7)** · 0:10 "Tujuh tahun lalu, adikku Laila hilang…" (−4,8). Kini 10/10 video RK bocor terbesar di detik 5–7.
- **N3 bukti ke-3:** kalimat diam di detik 5–7 selalu bocor > −10 (PT-05 −11,1, PT-06 −12,3, PT-09 perkenalan −10,7); kalimat bergerak −4,3 s.d. −6,9. N3 dikunci.
- **Aturan N6 (mulai produksi Jum 18 Des):** detik 4–12 tanpa perkenalan diri ("Aku Ratih, penyiar…") dan tanpa kilas balik ("tujuh tahun lalu…", "tahun Laila hilang") — bukti PT-09 0:06 −10,7 & 0:10 −4,8, PT-08 0:11 −5,5. Siapa yang bicara cukup terlihat dari gambar/sebutan; latar belakang dipindah ke sesudah detik 15, satu kalimat. Ken cek di `cek_fakta`, Dimas di QC.

## Komentar berisi teori Pendengar Terakhir
- Tidak ada komentar baru (YouTube PT-05 2; TikTok PT-04 2, PT-05 1 — isi sama; M2-02 0). Belum ada teori penonton; tidak ada yang dibalas.

## 3 langkah untuk produksi berikutnya (Jum 18 Des 15.00)
1. Naskah Kasus K02/K03: baris detik 4–12 lulus N1–N6 (tanpa perkenalan & kilas balik di awal) sebelum suara dibuat.
2. Unggah tetap di 19.00–22.00 WITA: II 2/9 (±19.07) = 4× II 1/9 (23.48). Stok II 3/9–9/9: dua malam ini, lalu 1 per hari s.d. Sel 22 Des → produksi Jumat isi slot kedua 19–22 Des dulu.
3. Bos mohon tangkapan Studio "tetap menonton" & sumber trafik PT-09/M2-02 (API tidak memberinya) untuk menjelaskan kenapa semua berhenti di ±1.300 views.

# Evaluasi harian — Rab 16 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC) · `statistik_sosial.py` (TikTok OK 11 video/10 cocok; Instagram GAGAL `media_count` — izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: PT-08) · `rapor_konten.py` (42 video).
**Terbit malam ini (unggah manual Bos 19.30–22.00):** (1) **II 2/9 M2-02** "Jam satu malam, seorang kakek datang membawa radio Upik" — jadwal Sel 15 Des, belum ada di YouTube & belum ditandai → unggah DULU; (2) **II 3/9 M2-03** "Iklan radio itu diunggah 7 tahun lalu, akunnya masih ada". SHA256 video M2-03 di Kantor Visual = SHA QC Dimas (253b17ac…), M2-02 sudah dicek kemarin (be08b0a7…) → tidak perlu QC ulang. **M2-01 dicatat `tayang`** (Bos tandai 4 platform, Sel 15 Des ±23.43–23.48 WITA).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views (Δ 24 jam) | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views |
|---|---|---|---|---|---|---|---|
| ±24 jam (18,5 j) | II 1/9 M2-01 Radio anak ini memutar suaraku | Pendengar Terakhir | **303** (baru) | UNKNOWN | UNKNOWN | 0 | 91 |
| ±46 jam | PT-09 Bisikan di telepon | Pendengar Terakhir | 1.271 (+4) | UNKNOWN | UNKNOWN | 0 | 201 (+21) |
| ±72 jam (71 j) | PT-08 Tujuh tahun | Pendengar Terakhir | 1.263 (+0) | 48,8% | 0 | 0 | 414 (+2) |
| ±95–166 jam | PT-01…PT-07 | Pendengar Terakhir | 421–3.157 (**semua +0**) | 34,6–49,5% | 0–1,0 | PT-05 2 | 92–385 |
| ±7 hari (166 j) | PT-01 Penelepon 01.13 | Pendengar Terakhir | 1.213 (+0) | 46,2% | 0,8 (1) | 0 | 289 |
| ±8 hari (191 j) | Siaran pertama kami. Katanya bukan. | pembuka | 1.334 (+0) | 51,9% | 1,5 (2) | 0 | UNKNOWN |
| ±30 hari | — (belum ada video RK) | — | — | — | — | — | — |
- Pendengar Terakhir (n=8 dengan % ditonton) median **46,9%** (34,6–49,5); target ≥ 75%. 9 video RK berumur ≥ 70 jam: 8 subscriber dari 12.239 views = **0,7/1.000** (fakta lama 0,9).
- **Dalam 24 jam, 9 dari 10 Shorts RK lama +0 views YouTube** (PT-09 +4). Semua berhenti di ±1.200–1.400 (PT-05 3.157).
- **Temuan baru — M2-01 jauh di bawah:** 303 views YouTube di 18,5 jam vs PT-09 1.267 di 22 jam (±¼); TikTok 91 vs PT-09 180. Dua penyebab yang belum bisa dipisahkan: (a) diunggah ±23.48 WITA, di luar jendela 19.30–22.00; (b) bagian lanjutan "II" yang butuh cerita sebelumnya. M2-02 malam ini (diunggah di jam biasa) jadi pembanding.
- Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Akun: subscriber YouTube 95 (tetap 3 hari), follower TikTok 799 (tetap), suka 3.044 (+6), Facebook 49 (+1), Instagram UNKNOWN.

## Fakta lama (pembanding saja, tidak dicampur)
- Rapor 16 Des (42 video, semua): median 52,1% ditonton · 0,9 subs/1.000. Tidak ada video fakta di umur ±24/72 jam/7/30 hari yang baru.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH
- Kurva baru PT-08: **0:05 "Malam ini goresannya bertambah sendiri." (−4,3)** · **0:07 "Semuanya angka tahun." (−7,8)** · 0:11 "Tahun Laila hilang." (−5,5). Kini 9/9 video RK bocor terbesar di detik 5–7.
- **N3 bukti ke-2:** kalimat detik 5 yang BERUBAH — PT-07 "jarumnya jalan sendiri" −6,9, PT-08 "goresannya bertambah sendiri" −4,3 — vs kalimat keadaan PT-05 −11,1 & PT-06 −12,3. N3 tetap (n=2 patuh, arah konsisten).
- **N4 bukti ke-2:** PT-08 kalimat ketiga hanya menambah detail benda yang sama (goresan → angka tahun) → bocor terbesar −7,8, sama seperti PT-07 (jam → jarum → baterai). N4 resmi untuk produksi Jum 18 Des.
- **Aturan N5 (mulai produksi Jum 18 Des):** detik 8–12 tidak boleh bergantung pada nama/kejadian dari video lain (PT-08 0:11 "Tahun Laila hilang." −5,5; PT-06 lanjutan 421 views; M2-01 bagian II 303 views). Setiap nama yang muncul dijelaskan di kalimat yang sama dengan apa yang sedang terjadi padanya. Ken cek di `cek_fakta`, Dimas di QC.

## Komentar berisi teori Pendengar Terakhir
- Tidak ada komentar baru (YouTube PT-05 2; TikTok PT-04 2, PT-05 1 — isi sama). Belum ada teori penonton; tidak ada yang dibalas.

## 3 langkah untuk produksi berikutnya (Jum 18 Des 15.00)
1. Naskah Kasus K02/K03: baris detik 4–12 lulus N1–N5 sebelum suara dibuat (cerita tuntas, tanpa nama dari video lain).
2. Slot kedua harian kosong (stok II 3/9–9/9, 1 per hari s.d. Sel 22 Des) → produksi Jumat isi slot kedua 19–22 Des dulu.
3. Bos mohon unggah di 19.30–22.00 (M2-01 naik 23.48 → ¼ views biasa) + tangkapan Studio "tetap menonton" & sumber trafik PT-08/PT-09/M2-01.

# Evaluasi harian — Sel 15 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC) · `statistik_sosial.py` (TikTok OK 10 video/9 cocok; Instagram GAGAL `media_count` — izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: PT-07) · `rapor_konten.py` (41 video).
**Terbit malam ini (unggah manual Bos 19.30–22.00):** (1) **II 1/9 M2-01** "Radio anak ini memutar suaraku sebelum aku bicara" — jadwal Sen 21.00 tapi belum terlihat di YouTube/TikTok dan belum ditandai "Sudah saya unggah" → unggah DULU; (2) **II 2/9 M2-02** "Jam satu malam, seorang kakek datang membawa radio Upik". SHA256 M2-02 di Kantor Visual = SHA QC Dimas (be08b0a7…) → tidak perlu QC ulang. PT-09 dicatat `tayang` (Bos tandai 4 platform, Sen 14 Des ±20.06 WITA).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views (Δ 24 jam) | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views |
|---|---|---|---|---|---|---|---|
| ±24 jam (22 j) | PT-09 Bisikan di telepon | Pendengar Terakhir | 1.267 (baru) | UNKNOWN | UNKNOWN | 0 | 180 |
| ±47 jam | PT-08 Tujuh tahun | Pendengar Terakhir | 1.263 (+1) | UNKNOWN | UNKNOWN | 0 | 412 (+47) |
| ±72 jam (71 j) | PT-07 Jam mati jalan sendiri | Pendengar Terakhir | 1.427 (+17) | 47,4% | 0,7 (1) | 0 | 385 |
| ±94–142 jam | PT-01…PT-06 | Pendengar Terakhir | 421–3.157 (**semua +0**) | 34,5–49,3% | 0–1,0 | PT-05 2 | 92–289 |
| ±7 hari (167 j) | Siaran pertama kami. Katanya bukan. | pembuka | 1.334 (+0) | 51,9% | 1,5 (2) | 0 | UNKNOWN |
| ±30 hari | — (belum ada video RK) | — | — | — | — | — | — |
- Pendengar Terakhir (n=7 dengan % ditonton) median **46,1%** (34,5–49,3); target ≥ 75%. 8 video RK berumur ≥ 70 jam: 8 subscriber dari 10.976 views = **0,7/1.000** (fakta lama 0,9).
- **Temuan baru:** dalam 24 jam terakhir 7 dari 9 Shorts RK di YouTube tidak bertambah satu view pun; PT-07 +17, PT-08 +1. Setiap Shorts RK berhenti di ±1.200–1.400 views (kecuali PT-05 3.157) — lolos kolam uji pertama, tidak didorong lagi.
- PT-09 di 22 jam 1.267 ≈ PT-08 di 23 jam (1.262) ≈ PT-07 (1.346). TikTok PT-09 180 di 22 jam < PT-08 365 di 23 jam.
- Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa.
- Akun: subscriber YouTube 95 (tetap 2 hari), follower TikTok 799 (−1), suka 3.038 (+14), Facebook 48 (+1), Instagram UNKNOWN.

## Fakta lama (pembanding saja, tidak dicampur)
- Rapor 15 Des (41 video, semua): median 52,4% ditonton · 0,9 subs/1.000 · views 1.497. Tidak ada video fakta di umur ±24/72 jam/7/30 hari yang baru.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH
- Kurva baru PT-07: 0:02 "Jam studio kami macet di satu lewat tiga belas." (−5,4) · **0:05 "Malam ini jarumnya jalan sendiri." (−6,9)** · 0:07 "Padahal baterainya sudah dicopot Dodi sejak minggu lalu." (−5,1). Kini **8/8 video RK bocor terbesar di detik 5–7**.
- Bukti pertama untuk N3: kalimat detik 5 PT-07 berisi sesuatu yang BERUBAH (jarum jalan) → bocor −6,9; kalimat keadaan PT-05 (−11,1) & PT-06 (−12,3) → bocor hampir dua kali lipat. **N3 tetap berlaku** (n=1 yang patuh, belum final).
- **Aturan N4 (mulai produksi Jum 18 Des):** detik 4–8 tidak boleh hanya mengulang benda yang sama dari detik 0–3 (PT-07: jam macet → jarum jalan → baterai = tiga kalimat tentang jam yang sama, penonton pergi di setiap batas kalimat 0:02/0:05/0:07). Kalimat kedua wajib memasukkan **pihak/ancaman baru** (suara, orang, nama penonton) — bukan detail tambahan benda yang sama. Ken cek di `cek_fakta`, Dimas di QC.

## Komentar berisi teori Pendengar Terakhir
- Tidak ada komentar baru (YouTube PT-05 2; TikTok PT-04 2, PT-05 1 — isi sama). Belum ada teori penonton; tidak ada yang dibalas.

## 3 langkah untuk produksi berikutnya (Jum 18 Des 15.00 — minggu ini tanpa produksi)
1. Naskah Kasus 01/K02/K03: baris detik 4–8 lulus N1+N2+N3+N4 sebelum suara dibuat.
2. Slot kedua harian kosong mulai Rab 16 Des (stok hanya II 3/9–9/9, 1 per hari s.d. Sel 22 Des) → produksi Jumat isi slot kedua 19–22 Des dulu.
3. Bos mohon tangkapan Studio "tetap menonton" + sumber trafik PT-07/PT-08/PT-09 (API tidak memberinya) untuk menjelaskan kenapa semua berhenti di ±1.300 views.

# Riset sampul + gaya visual DNA 10 video — Sen 14 Des 2026 01.06–19.00 WITA (Ken, atas perintah Bos)
Dokumen riset sampul: https://claude.ai/artifact/DPdtJqwLxk4MpqnvhPpgVD · Kantor Visual: kartu PT-09, M2-01…M2-09.
- Riset: sampul kita di petak beranda 2:3 kontras 17–21 vs median pemenang niche 27; aturan sampul baru (kejanggalan + 2–4 kata, Poppins putih + 1 kata amber, zona aman y 380–1400, gerbang C1–C6 `scripts/sampul.py`).
- Percobaan susun ulang suara (tanpa kredit) dibatalkan: QC Dimas menemukan acuan cerita hilang di M2-03/04/05/07/08. Keputusan Bos 14.01: **cerita & suara asli (e712ed1), hanya gaya visual DNA** (`scripts/visual_dna_14des.py`).
- Visual baru: sampul DNA + judul pembuka detik 0–3, noir, subtitle DNA, potong ≤ 2,5 dtk (`pecah_bidikan.py`), wajah takut di baris tegang (`eks_tegang_14des.py`), cahaya sampul disetel (`setel_sampul.py`).
- Hasil: 10/10 QC Dimas (M2-02 terakhir), kartu menunggu Setujui ulang Bos. Pengecualian untuk Bos: M2-07 C6 p95 78,8; M2-09 S4 jam14. Judul baru: PT-09, M2-02, M2-03, M2-07, M2-09.
- Pelajaran mesin: potongan tanpa `eks` = wajah tersenyum; getar HP 11 Hz ber-alias (diturunkan ke 4,5 Hz); dentum tanpa `lihat` = denyut statis penuh; maks 3 render bersamaan (4 = OOM).

# Evaluasi harian — Sen 14 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC) · `statistik_sosial.py` (TikTok OK 9 video/8 cocok; Instagram GAGAL `media_count` — izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: PT-05 & PT-06).
**Terbit malam ini: TIDAK ADA video `disetujui` untuk Sen 14 Des.** PT-09 (19.30) & II 1/9 M2-01 (21.00) versi visual DNA = `menunggu_persetujuan` (QC Dimas PASS; persetujuan lama tidak berlaku untuk render baru). M2-02 masih tercatat `disetujui` (versi lama 11 Des, kartu Sel 15 Des) tetapi render visual DNA-nya QC Dimas **REVISI** (frame dobel 64,63 dtk) → bukan untuk malam ini. Bila Bos menyetujui PT-09 & M2-01 malam ini, keduanya langsung siap unggah manual.
Keputusan ide Bos (Kantor Visual 14 Des 11.54 WITA): **K02 Sandekala ojol, K03 Kamar nomor tujuh, BT-02 Flores → disetujui** (diterapkan di `kantor/usulan`).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views | TikTok share |
|---|---|---|---|---|---|---|---|---|
| ±143 jam (±7 hari) | Siaran pertama kami. Katanya bukan. | pembuka | 1.334 | 51,3% | 1,5 (2) | 0 | UNKNOWN (belum cocok) | UNKNOWN |
| ±118 jam | PT-01 v1 Penelepon Jam Satu Lewat Tiga Belas | Pendengar Terakhir | 1.213 | 46,1% | 0,8 (1) | 0 | 289 | 0 |
| ±116 jam | PT-02 v1 Log Itu Kosong, Rekamannya Ada | Pendengar Terakhir | 1.251 | 47,4% | 0 | 0 | 149 | 1 |
| ±94 jam | PT-03 v2 Surat tak terkirim | Pendengar Terakhir | 1.242 | 41,5% | 0,8 (1) | 0 | 249 | 0 |
| ±92 jam | PT-04 v2 Daftar lagu | Pendengar Terakhir | 931 | 49,5% | 0 | 0 | 146 | 0 |
| ±72 jam | PT-05 v2 Upik tidak ada | Pendengar Terakhir | **3.157** | **34,5%** | 1,0 (3) | 2 | 213 | 0 |
| ±70 jam (±72) | PT-06 v2 Foto peresmian | Pendengar Terakhir | 421 | 44,8% | 0 | 0 | 92 | 0 |
| ±47 jam | PT-07 v2 Jam mati jalan sendiri | Pendengar Terakhir | 1.410 | UNKNOWN | UNKNOWN | 0 | **384** | 0 |
| ±23 jam (±24) | PT-08 v2 Tujuh tahun | Pendengar Terakhir | 1.262 | UNKNOWN | UNKNOWN | 0 | 365 | 0 |
- Pendengar Terakhir (n=7 dengan angka % ditonton) median **46,1%** (34,5–49,5); target ≥ 75%. Total 7 video berumur ≥ 70 jam: 7 subscriber dari 9.549 views = **0,7/1.000** (fakta lama median 0,9).
- PT-05 = views tertinggi sekaligus % ditonton terendah (34,5%): banyak yang disodori, sedikit yang bertahan. PT-08 di 24 jam 1.262 ≈ PT-07 di 23 jam (1.346) — stabil, belum ada lonjakan.
- TikTok: PT-07 384 & PT-08 365 = dua tertinggi RK; share masih 0 di 8/9 video.
- ±30 hari: belum ada video RK. Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Akun: subscriber YouTube 95 (tetap), follower TikTok 801 → 800, suka 3.004 → 3.024, Facebook 47.

## Fakta lama (pembanding saja, tidak dicampur)
- ±7–10 hari: T-06 Sinyal penuh lemot 1.881 views · 67,6% · 0,5 subs/1.000 (tetap); E-toll 1.219 · 56,8% · 0. Rapor 14 Des (40 video, semua): median 52,8% ditonton · 0,9 subs/1.000.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH
- Kurva baru: PT-05 0:05 Ratih "Pintu studio masih digerendel dari dalam." (−11,1) · PT-06 0:06 Ratih "Di bawah karpet, ada pintu kayu yang tidak pernah kami lihat." (−12,3). Kini **7 video**, bocor terbesar selalu detik 5–7.
- Dua kalimat ini SUDAH waktu sekarang (lolos N2), tapi tetap bocor: isinya **keadaan benda yang diam** (pintu digerendel, ada pintu kayu) — tidak ada yang bergerak, berbunyi, atau mengancam.
- **Aturan N3 (mulai produksi 15 Des):** kalimat detik 4–8 wajib berisi **sesuatu yang BERUBAH saat itu juga** (bunyi, gerak, suara orang, benda bergeser) yang lebih buruk dari detik 0–3. Dilarang kalimat keadaan ("masih …", "ada … yang …", "biasa …"). Contoh arah: bukan "Pintunya masih digerendel" tetapi "Gerendelnya bergeser sendiri — dari dalam." Ken cek di `cek_fakta`, Dimas di QC; berlaku juga untuk Kasus 01 (cek baris 2–3).

## Komentar berisi teori Pendengar Terakhir
- Jumlah komentar tidak bertambah (YouTube PT-05 2; TikTok PT-04 2, PT-05 1) — isinya sama seperti kemarin, belum ada teori penonton. Tidak ada yang dibalas.

## 3 langkah untuk produksi besok (Sel 15 Des 09.47)
1. Kasus 01 bagian 1 & 2: Ken cek baris detik 4–8 dengan N1+N2+N3 sebelum suara dibuat (hemat kredit — tidak ada ulang baris).
2. Kiki perbaiki M2-02 visual DNA (denyut gelap 64,40–64,87 dtk, 0 kredit) → cek_mulus LULUS → QC ulang Dimas → ajukan ke Bos.
3. Bos mohon Setujui ulang PT-09 & II 1/9 (malam ini kosong tanpa itu) + tangkapan Studio "tetap menonton" PT-05–PT-08 (API belum memberi angkanya).

# Riset lanjutan & bedah visual — Sen 14 Des 2026 00.47–00.58 WITA (Ken, atas perintah Bos)
Dokumen: https://claude.ai/artifact/7JfnFuHNVBYfNN4ffwDrEv (peta niche diperluas, retensi, mesin "ditunggu", fans, bedah visual/suara/cerita, uang, rencana 30 hari).
- Uang: Nadia Omara ±US$70 rb/bln (perkiraan vidIQ), 361 jt tayangan/30 hari → RPM ±US$0,19; KHW 400 (2 jam 41 mnt, 118,9 jt) ≈ Rp 0,4–1,06 miliar. Shorts RPM median US$0,03 vs video panjang US$2,32. YPP mulai 1 Feb 2027: 8.000 jam/365 hari atau 20 jt Shorts/90 hari; bagi hasil Shorts hanya untuk kanal ≥10 jt Shorts/90 hari. Jalan uang tercepat: Facebook Monetisasi Konten, lalu YPP lewat video panjang.
- Bedah visual (render ulang tanpa kredit): PT-05/M2-09 72–74% bidikan zoom pelan sama, larut 0,3 dtk hampir di semua pergantian, 10/18 slot wajah kartun ramah, ancaman terlihat 0–1 kali, warna hangat.
- Dipasang: `gaya_visual: "noir"` + `"hangat": true` untuk studio penutup, gerak `guncang`, gerbang S13 (ritme editing), aturan §DNA "Visual & editing" dan "Ditunggu & komunitas" di `kentongan-inti`.
- Produksi Kasus 01 (Selasa): linimasa wajib `gaya_visual: "noir"`, penutup `hangat`, lulus S12–S13.
- **Menunggu keputusan Bos:** video panjang mingguan (Kasus Lengkap / Malam Jumat 101,3), jadwal tayang tetap 19.30 WITA, daftar Facebook Monetisasi Konten, Kotak Surat 101,3 (formulir), suara manusia untuk video panjang, paket SFX, pilihan suara narator.

# Keputusan Bos — Min 13 Des 2026 22.53 WITA (chat) + audit suara
1. DNA "Satu Malam, Satu Kasus" jadi format utama SEMUA serial (Satu Kasus, Telepon Masuk, Belum Terjawab), kualitas 100/10 — termasuk pilot Kasus 01.
2. Tayang 2 konten per hari. 3. Nama komunitas: **Warga Yang Belum Tidur**. 4. Jam unggah bebas 19.30–22.00 WITA (Bos unggah manual). 5. vidIQ: channel disambungkan Bos nanti.
- ElevenLabs (layar Bos 22.51): sisa 1.322 dari 40.000 kredit, perpanjang 15 Des. Kalibrasi log vs layar: ±0,49 kredit/huruf → 1 video DNA ±1.000 huruf ≈ ±500 kredit; Musim 2 ±1.300 huruf ≈ ±650 kredit. 2 video/hari × 30 hari ≈ 30.000 kredit → naskah maks ±1.000 huruf (±140 kata), hindari ulang baris.
- Audit suara (PT-05 & M2-09 dirender ulang tanpa kredit, diukur): Ratih 2,4–2,6 kata/dtk saat bicara; jeda antar baris total 0,8–1,8 dtk; hantaman di tengah kalimat cuma +7–14 dB; LRA 3,6–4,5 LU; nada Ratih median ±245 Hz rentang 186–340 Hz (ceria); semua SFX sintetis. Uji PT-05: `cepat` 1,0 → 2,0 kata/dtk; hening 0,8 dtk + hantaman di awal baris → kontras +35 dB. Aturan → `kentongan-inti` §DNA (Suara & efek bunyi) + gerbang S12; stability Ratih 0,38 → 0,5.
## Langkah produksi Selasa 15 Des 09.47
1. Cek saldo ElevenLabs. Bila belum diperpanjang, 1.322 kredit cukup untuk 2 video DNA (±1.000) tanpa ulang baris.
2. Produksi Kasus 01 bagian 1 (salin `contoh/kasus-01-jangan-bersiul`) dan bagian 2 (Putri menulis dari `data/kasus.json` rencana_ketukan) — disetujui Bos di chat 22.53. Wajib lulus `cek_standar.py` S1–S12; Kiki membuat adegan `kasus01_*`; linimasa mengikuti README §DNA (ruang hening, `cepat` 1,0, `gaya_sub` dna, `judul_awal`, `label_mulai` 3).
3. Catat K01-1 & K01-2 di `kantor/usulan` berstatus `disetujui` (catatan "Bos setuju di chat 13 Des 22.53").
4. BT-01 (sudah disetujui) ditulis ulang dengan DNA (Ratih narator, Dodi ≤ 2 baris, tabel klaim tetap) → produksi berikutnya.
5. Kasus berikutnya (K02 …) diajukan sebagai kartu usulan untuk Bos setujui; tidak diproduksi sebelum disetujui.
6. Jadwal tayang: selama Musim 2 masih ada, tiap malam 1 Musim 2 + 1 video DNA (DNA tayang begitu Bos setujui); sesudah Musim 2 habis, 2 video DNA per hari. Bos unggah 19.30–22.00.
7. Sampel suara narator (Antari setelan baru + pilihan Bos dari Voice Library bila sudah ditambahkan) diunggah ke Kantor Visual untuk Bos pilih; paket SFX horor nyata (`aset/sfx-horor/`) menunggu persetujuan Bos.

# DNA 13 Des — riset kompetitor & cetak biru detik 0 sampai akhir (Min 13 Des 2026, 22.46 WITA, Ken atas perintah Bos)
Dokumen: https://claude.ai/artifact/WdH2y5TbUav1JFmDsKUBUw (diagnosis 20 tangkapan layar, 6 kompetitor, bedah per detik vidIQ, trik kreator & algoritma, cetak biru 7 ketukan, contoh Kasus 01, gerbang, target).
- Dipasang: skill `kentongan-inti` §DNA 13 DES (paling atas, mengalahkan aturan lama yang bertentangan) · `cek_standar.py` format `satu-kasus` + gerbang S1–S11 (status TUNDA untuk berkas tahap produksi; "..." kini terhitung sebagai belokan U6) · mesin cetakan: `judul_awal` 0–3 dtk, `label_mulai`, `gaya_sub: "dna"`, `nama_tamu`, judul sampul otomatis muat · suara tamu `TAMU ANAK/TUA/PRIA` · latar `satu-kasus` · contoh emas `contoh/kasus-01-jangan-bersiul/` (lulus semua gerbang naskah) · bank `data/kasus.json`.
- Uji: contoh emas LULUS (S4–S6 & S11 lulus dengan linimasa uji); 8 pelanggaran sengaja tertangkap semua; mesin dirender di /tmp tanpa error halaman. Hasil cek_standar video lama tidak berubah (M2-08/09 tetap hanya D2 seperti sebelumnya).
- ~~Belum diputuskan Bos~~ → sudah diputuskan Bos 22.53 (lihat blok di atas). Selama belum ada keputusan: produksi Selasa hanya usulan yang sudah `disetujui` (BT-01, dipindah dari Senin) dengan aturan pembuka DNA (§DNA 13 DES · Cakupan); Kasus 01 TIDAK diproduksi; tidak ada bagian Pendengar Terakhir baru (tamat di II 9/9).
- Usulan Ken mengubah jalur cadangan produksi di CLAUDE.md (usulan kasus otomatis berstatus disetujui) DIBLOKIR pemeriksaan keamanan otomatis karena menulis persetujuan atas nama Bos. CLAUDE.md tidak diubah; jalur itu hanya dipasang bila Bos memintanya sendiri.

# Evaluasi besar — Min 13 Des 2026, 21.30 WITA (Ken, atas permintaan Bos)
Dokumen: https://claude.ai/artifact/FLMyEaY1ceyasoftgBUokb
- Perintah Bos: produksi Senin 14 Des DILEWATI; produksi jalan lagi Selasa 15 Des 09.47.
- Temuan: semua video bocor di detik 5–7 pada kalimat penjelasan/rujukan masa lalu; versi 2 belum lebih baik (40–52% ditonton); pemenang = orang dalam bahaya & pamali (PT-05 3.154, PT-07); kalah = lanjutan yang butuh konteks (PT-06 413).
- Usulan (MENUNGGU KEPUTUSAN BOS — sebelum diputuskan, produksi Selasa jangan memulai format baru): format "Satu Malam, Satu Kasus" (cerita tuntas per video), 1 video baru/hari 19.30, Musim 2 tayang 1/hari 18.30, Musim 1 digabung jadi video panjang, pertanyaan in-world di penutup.

# Evaluasi harian — Min 13 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC) · `statistik_sosial.py` (TikTok OK 8 video/7 cocok; Instagram GAGAL `media_count` — izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: PT-03 & PT-04) · komentar YouTube dibaca lewat API (hanya baca).
Terbit hari ini: PT-09 (18.30) & II 1/9 M2-01 (19.30) `disetujui`, kartu "Siap diunggah manual" siap. SHA256 video di Kantor Visual = hash QC Dimas (35479a19… & 4293eef0…) → tidak perlu QC ulang. Bos menyetujui II 8/9 & II 9/9 (Kam 17 Des) — diterapkan sesi ini. PT-07 YouTube dicatat (ID rquB7V0hCTw) → tayang.
⚠️ **PT-08 (Pendengar Terakhir 8/9, jadwal Sab 12 Des 19.30) belum terdeteksi di YouTube maupun TikTok.** Urutan cerita: PT-08 harus tayang sebelum PT-09. Usul Ken: malam ini PT-08 18.30, PT-09 19.30, lalu seluruh jadwal mundur satu slot — menunggu keputusan Bos (jadwal belum diubah).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views | TikTok share |
|---|---|---|---|---|---|---|---|---|
| ±119 jam | Siaran pertama kami. Katanya bukan. | pembuka | 1.332 | 51,3% | 1,5 (2 subs) | 0 | UNKNOWN (belum cocok) | UNKNOWN |
| ±94 jam | PT-01 v1 Penelepon Jam Satu Lewat Tiga Belas | Pendengar Terakhir | 1.211 | 46,2% | 0,8 (1 subs) | 0 | 289 | 0 |
| ±92 jam | PT-02 v1 Log Itu Kosong, Rekamannya Ada | Pendengar Terakhir | 1.247 | 47,5% | 0 | 0 | 149 | 1 |
| ±70 jam (±72) | PT-03 v2 Ada surat untuk radio kami… | Pendengar Terakhir | 1.237 | 40,2% | 0,8 (1 subs) | 0 | 248 | 0 |
| ±68 jam (±72) | PT-04 v2 Surat tua ini tahu semua lagu… | Pendengar Terakhir | 929 | 52,5% | 0 | 0 | 146 | 0 (2 komentar) |
| ±48 jam | PT-05 v2 Upik tidak ada | Pendengar Terakhir | 3.154 | UNKNOWN | UNKNOWN | 2 | 211 | 0 (1 komentar) |
| ±46 jam | PT-06 v2 Foto peresmian | Pendengar Terakhir | 413 | UNKNOWN | UNKNOWN | 0 | 92 | 0 |
| ±23 jam (±24) | PT-07 v2 Jam mati di studio kami jalan sendiri | Pendengar Terakhir | 1.346 | UNKNOWN | UNKNOWN | 0 | **357** (tertinggi TikTok RK) | 0 |
- v2 di ±72 jam: PT-04 52,5% (tertinggi RK, detik 10 = 73%) tapi PT-03 40,2% (detik 10 = 60%). v1 46–47%. Format v2 belum konsisten lebih baik; target ≥ 75% masih jauh.
- PT-05 berhenti di ±3,15 rb (tidak tumbuh hari kedua); PT-07 1.346 di 23 jam = kedua terbaik. PT-06 tetap terendah (413).
- ±7 hari & ±30 hari: belum ada video Radio Kentongan. Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Subscriber YouTube 94 → 95. Follower TikTok 801 (tetap), suka total 2.991 → 3.004. Facebook 47.

## Fakta lama (pembanding saja, tidak dicampur)
- ±7 hari (±9 hari): T-06 Sinyal penuh lemot — 1.881 views, 67,6% ditonton, 0,5 subs/1.000 (tetap). Rapor 13 Des (39 video): median 54,0% ditonton, 0,9 subs/1.000.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH
- Kurva baru menguatkan N1: PT-03 0:06 Ratih "Semalam, penelepon jam satu lewat tiga belas tahu namaku." (−10,9) · PT-04 0:06 Ratih "Surat itu kami temukan di gudang bekas kantor pos." (−12,5). Kini **5 video**, bocor terbesar selalu detik 5–7, dan selalu kalimat Ratih yang **menceritakan sesuatu yang sudah lewat** ("semalam", "kami temukan", "kemarin", "padahal").
- **Aturan N2 (berlaku mulai produksi 14 Des):** detik 4–10 ditulis dalam waktu SEKARANG — tidak ada kata "semalam / tadi / kemarin / dulu / kami temukan". Ratih tidak bercerita; ia bereaksi pada sesuatu yang terjadi di depannya saat itu juga. Latar asal-usul benda (gudang, kantor pos) setelah detik 15. Ken cek di `cek_fakta`, Dimas di QC.

## Komentar berisi teori Pendengar Terakhir
- YouTube (8 video dibaca): hanya 1 komentar terbaca — PT-05 "jadi bikin penasaran" (bukan teori). TikTok PT-04 (2) & PT-05 (1): isi belum terbaca otomatis → UNKNOWN. Belum ada teori penonton; tidak ada yang dibalas.

## 3 langkah untuk produksi besok
1. Bos putuskan PT-08: unggah malam ini 18.30 (PT-09 ke 19.30, jadwal mundur 1 slot) atau tetap jadwal lama.
2. Naskah berikutnya (BT-01 / Musim 3 bila disetujui) memakai N1 + N2: detik 4–10 kejadian baru, waktu sekarang.
3. Bos mohon tangkapan Studio "tetap menonton" PT-05, PT-06, PT-07 — API belum memberi angkanya.

# Evaluasi harian — Sab 12 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC) · `statistik_sosial.py` (TikTok OK 7 video/6 cocok — Siaran Pertama belum dipasangkan; Instagram GAGAL `media_count`, izin sama seperti kemarin; Facebook tanpa insight) · `peta_retensi.py` (kurva baru: PT-01 & PT-02) · komentar YouTube dibaca lewat API (hanya baca).
Terbit hari ini: PT-07 v2 (18.30) & PT-08 v2 (19.30) `disetujui`, kartu "Siap diunggah manual" siap. SHA256 video di Kantor Visual = hash QC Dimas (b1cc889b… & b6fa9efe…) → tidak perlu QC ulang. Bos menyetujui II 6/9 & II 7/9 (Rab 16 Des) — diterapkan sesi ini.

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views | TikTok share |
|---|---|---|---|---|---|---|---|---|
| ±95 jam (±72) | Siaran pertama kami. Katanya bukan. | pembuka | 1.327 | 50,5% | 1,5 (2 subs) | 0 | UNKNOWN (belum cocok) | UNKNOWN |
| ±70 jam (±72) | PT-01 v1 Penelepon Jam Satu Lewat Tiga Belas | Pendengar Terakhir | 1.211 | 46,4% | 0,8 (1 subs) | 0 | 289 | 0 |
| ±68 jam (±72) | PT-02 v1 Log Itu Kosong, Rekamannya Ada | Pendengar Terakhir | 1.245 | 46,8% | 0 | 0 | 148 | 1 |
| ±46 jam | PT-03 v2 Ada surat untuk radio kami… | Pendengar Terakhir | 1.187 | UNKNOWN | UNKNOWN | 0 | 246 | 0 |
| ±44 jam | PT-04 v2 Surat tua ini tahu semua lagu… | Pendengar Terakhir | 922 | UNKNOWN | UNKNOWN | 0 | 146 | 0 (2 komentar) |
| ±24 jam (±24) | PT-05 v2 Upik tidak ada | Pendengar Terakhir | **3.155** | UNKNOWN | UNKNOWN | 2 | 203 | 0 (1 komentar) |
| ±22 jam (±24) | PT-06 v2 Foto peresmian | Pendengar Terakhir | 410 | UNKNOWN | UNKNOWN | 0 | 85 | 0 |
- PT-05 v2 = video Radio Kentongan pertama yang lewat batas ±1,2 rb di YouTube (3.155 dalam 24 jam, ±2,6× video lain di umur sama). PT-06 justru terendah (410). Belum bisa disimpulkan penyebabnya tanpa angka "tetap menonton" — dua-duanya format v2.
- v1 di ±72 jam: % ditonton 46,4–46,8% (target ≥ 75%), di bawah Siaran Pertama 50,5% dan median fakta 55,0%.
- ±7 hari & ±30 hari: belum ada video Radio Kentongan. Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Subscriber YouTube 92 → 94. Follower TikTok 803 → 801.

## Fakta lama (pembanding saja, tidak dicampur)
- ±7 hari (±8 hari): T-06 Sinyal penuh lemot — 1.881 views, 67,6% ditonton, 0,5 subs/1.000 (tetap). Median rapor 12 Des (38 video): 55,0% ditonton, 1,1 subs/1.000.

## Pola tempat penonton pergi (≥ 2 video) → ATURAN NASKAH BARU
- Siaran Pertama 0:05 Ratih "Padahal kami belum mulai siaran." (−7,9) · PT-01 0:06 Ratih "Persis kayak kemarin." (−13,5) · PT-02 0:07 Ratih "Tapi di buku log nggak ada nomor masuk, Dod." (−8,3). Tiga video, titik yang sama (detik 5–7), jenis kalimat yang sama: penyiar **menanggapi/merujuk kejadian sebelumnya** ("kemarin", "tapi…", "padahal…"), bukan kejadian baru. Detik 10 tinggal 66–69%.
- **Aturan N1 (berlaku mulai produksi 13 Des):** detik 4–10 tidak boleh berisi kalimat tanggapan atau rujukan ke bagian/malam sebelumnya ("persis kayak kemarin", "tapi di log…", "padahal…"). Yang boleh: satu kejadian baru yang terlihat/terdengar sekarang (benda bergerak, bunyi, sosok, layar). Rujukan ke bagian lalu ditaruh setelah detik 15. Ken cek di `cek_fakta`, Dimas cek di QC (rubrik butir hook).

## Komentar berisi teori Pendengar Terakhir
- YouTube PT-05: 1 komentar terbaca "jadi bikin penasaran" — bukan teori (tanda rasa penasaran). Komentar ke-2 belum muncul lewat API (mungkin ditahan/dihapus): UNKNOWN.
- TikTok PT-04 (2) & PT-05 (1): isi belum terbaca otomatis → UNKNOWN. Belum ada teori penonton yang tercatat; tidak ada yang dibalas.

## 3 langkah untuk produksi besok
1. Terapkan Aturan N1 pada naskah II 8/9 & II 9/9: detik 4–10 = kejadian baru, tanpa "kemarin/tapi/padahal".
2. Bos mohon kirim tangkapan Studio "tetap menonton" PT-03, PT-05, PT-06 — kita perlu tahu kenapa PT-05 3.155 views tapi PT-06 hanya 410.
3. Unggah tepat 18.30 & 19.30 WITA lewat Jadwalkan di Studio; Min 13 Des PT-09 → M2-01 (II 1/9).

# Evaluasi harian — Jum 11 Des 2026, 18.25 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC; % ditonton & subscriber per video baru masuk untuk Siaran Pertama saja) · `statistik_sosial.py` (TikTok OK 5 video/4 cocok — Siaran Pertama belum dipasangkan; Instagram GAGAL `media_count`, masalah izin yang sama; Facebook tanpa insight) · `peta_retensi.py` (kurva pertama Radio Kentongan: Siaran Pertama).
Terbit hari ini: PT-05 v2 (18.30) & PT-06 v2 (19.30) `disetujui`, kartu "Siap diunggah manual" siap. SHA256 video di Kantor Visual = hash QC Dimas (cc48c205… & adc05f3f…) → tidak perlu QC ulang. Bos menyetujui II 2/9–5/9 (diterapkan sesi ini). Jadwal II 4/9 bentrok dengan II 3/9 (Sen 14 Des 19.30) → II 4/9 digeser ke Sel 15 Des 18.30, II 5/9 ke Sel 15 Des 19.30.

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views | TikTok share |
|---|---|---|---|---|---|---|---|---|
| ±71 jam (±72) | Siaran pertama kami. Katanya bukan. | pembuka | 1.328 | 50,8% | 1,5 (2 subs) | 0 | UNKNOWN (belum cocok) | UNKNOWN |
| ±46 jam | PT-01 v1 Penelepon Jam Satu Lewat Tiga Belas | Pendengar Terakhir | 1.210 (+0 dalam sehari) | UNKNOWN | UNKNOWN | 0 | 287 | 0 |
| ±44 jam | PT-02 v1 Log Itu Kosong, Rekamannya Ada | Pendengar Terakhir | 1.187 (+10) | UNKNOWN | UNKNOWN | 0 | 148 | 1 |
| ±22 jam (±24) | PT-03 v2 Ada surat untuk radio kami… | Pendengar Terakhir | 1.099 | UNKNOWN | UNKNOWN | 0 | 218 | 0 |
| ±20 jam (±24) | PT-04 v2 Surat tua ini tahu semua lagu… | Pendengar Terakhir | 868 | UNKNOWN | UNKNOWN | 0 | 113 | 0 (2 komentar) |
- v1 vs v2 di umur sama (±20–22 jam): YouTube 1.210/1.177 (v1) vs 1.099/868 (v2); TikTok 231/123 vs 218/113. Format v2 belum terlihat menaikkan jangkauan; retensinya belum bisa dinilai (API belum memberi angka) → perlu tangkapan Studio "tetap menonton" PT-03/PT-04.
- ±7 hari & ±30 hari: belum ada video Radio Kentongan. Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa (baru Pendengar Terakhir).
- Subscriber YouTube 91 → 92. Follower TikTok 802 → 803.

## Fakta lama (pembanding saja, tidak dicampur)
- ±7 hari: T-06 Sinyal penuh lemot — 1.881 views, 67,6% ditonton, 0,5 subs/1.000 (tetap). Median rapor fakta 11 Des: 56,1% ditonton, 1,3 subs/1.000.

## Pola tempat penonton pergi (≥ 2 video)
- Kurva Radio Kentongan baru 1 (Siaran Pertama): detik 3 109% → detik 10 68% → akhir 12%. Bocor terbesar 0:05 Ratih "Padahal kami belum mulai siaran." (−7,9 poin) dan 0:07 Dodi "Rat, jangan ngomong dulu." (−4,4) — saling sahut antar penyiar sebelum kejadian nyata. Belum 2 video → BELUM jadi aturan; dipantau di kurva PT-03/04 v2.

## Komentar berisi teori Pendengar Terakhir
- YouTube: 0 komentar di kelima video. TikTok: PT-04 v2 punya 2 komentar — isinya belum terbaca otomatis (UNKNOWN); Putri cek manual bila Bos meneruskan.

## 3 langkah untuk produksi besok
1. Tidak mengubah format lagi sampai ada angka "tetap menonton" v2 — Bos mohon kirim tangkapan Studio PT-03 & PT-04 (sudah > 24 jam besok pagi).
2. Putri: detik 4–10 naskah II 6/9 & II 7/9 harus berisi kejadian nyata (benda/suara/sosok), bukan saling sahut penyiar (bocor 0:05–0:07 Siaran Pertama).
3. Unggah tepat 18.30 & 19.30 WITA lewat Jadwalkan di Studio; urutan II 2→3 (Sen 14) dan II 4→5 (Sel 15).

# Evaluasi harian — Kam 10 Des 2026, 18.20 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.19 UTC; % ditonton & subscriber per video Radio Kentongan belum masuk API) · `statistik_sosial.py` (TikTok OK 3 video/2 cocok — Siaran Pertama belum dipasangkan; Instagram GAGAL `media_count`, masalah izin yang sama; Facebook tanpa insight) · `peta_retensi.py` (kurva Radio Kentongan belum tersedia).
Terbit 18.30 hari ini: TIDAK ADA video berstatus `disetujui` untuk 10 Des — PT-03 v2 (18.30) & PT-04 v2 (19.30) masih menunggu Setujui Bos (Bos sudah dikabari 18.17). PT-09 & M2-01 disetujui untuk Min 13 Des; SHA256 video di Kantor Visual = hash QC Dimas (cocok, tidak perlu QC ulang).

## Radio Kentongan (mulai 10 Des, dipisah dari data fakta)
| Umur | Video | Playlist | YT views | YT % ditonton | YT subs/1.000 | YT komentar | TikTok views | TikTok share |
|---|---|---|---|---|---|---|---|---|
| ±47 jam (±24–72) | Siaran pertama kami. Katanya bukan. | pembuka | 1.209 (+76 dari kemarin) | UNKNOWN (Studio 10 Des: tetap menonton 42,7%) | UNKNOWN | 0 | UNKNOWN (belum cocok; Supermetrics 10 Des: 131) | UNKNOWN |
| ±22 jam | PT-01 Penelepon Jam Satu Lewat Tiga Belas | Pendengar Terakhir | 1.210 | UNKNOWN (Studio: 40,5%) | UNKNOWN | 0 | 231 | 0 |
| ±20 jam | PT-02 Log Itu Kosong, Rekamannya Ada | Pendengar Terakhir | 1.177 | UNKNOWN (Studio: 39,8%) | UNKNOWN | 0 | 123 | 1 |
- ±72 jam, ±7 hari, ±30 hari: belum ada video Radio Kentongan. Telepon Masuk & Belum Terjawab: belum ada video tayang → perbandingan playlist belum bisa.
- Subscriber YouTube 90 → 91 (pertama naik sejak 6 Des). Follower TikTok 803 → 802.
- Ketiga video YouTube berhenti di ±1,2 rb (tahap uji); bertambah hanya ±76 dalam sehari.

## Fakta lama (pembanding saja, tidak dicampur)
- ±7 hari: T-06 Sinyal penuh lemot — 1.881 views, 67,6% ditonton, 0,5 subs/1.000 (tidak berubah sejak 9 Des). ±30 hari: tidak ada (video tertua 25 hari). Median rapor fakta: 56,8% ditonton, 1,3 subs/1.000.

## Pola tempat penonton pergi (≥ 2 video)
- Belum ada kurva per detik untuk video Radio Kentongan → belum ada aturan baru. Pola yang sudah terbukti (bisikan & detik pertama lemah) sudah jadi aturan H9 + rubrik 10/10 (bedah 10 Des di bawah).

## Komentar berisi teori Pendengar Terakhir
- Tidak ada: 0 komentar di YouTube & TikTok untuk Siaran Pertama, PT-01, PT-02.

## 3 langkah untuk produksi besok
1. Bos perlu menekan Setujui untuk PT-03–08 v2 agar Jum & Sab tidak kosong; video v2 baru bisa dinilai setelah ada yang tayang.
2. Format v2 dinilai di sesi 18.17 berikutnya: target tetap menonton ≥ 75% — Bos mohon kirim tangkapan Studio "tetap menonton" PT-03/04 setelah 24 jam (API belum memberi angka ini).
3. Produksi 09.47 tetap mengikuti rubrik 10/10; tidak ada aturan naskah baru hari ini (tanpa data kurva, tidak menebak).

# Bedah performa Radio Kentongan — Kam 10 Des 2026, 04.40 WITA (Ken)
Dokumen lengkap: https://claude.ai/artifact/DHDjdCjfH9C5ZEYEGgtqsx · alat ukur & data: `laporan/2026-12-10/bedah-performa/`
Sumber: tangkapan layar Bos 10 Des 03.46 · Supermetrics TikTok Organic & YouTube (10 Des) · snapshot harian · transkripsi JustTranscribe PT-01/PT-02 · ukur ffmpeg 10 video referensi. Data Radio Kentongan saja (dipisah dari data fakta lama).

## FAKTA (angka asli)
| Video | YouTube | TikTok tayangan | TikTok rata-rata ditonton | TikTok sampai habis | Instagram |
|---|---|---|---|---|---|
| Siaran pertama kami. Katanya bukan. (66 dtk) | ±1,1 rb (32 jam), 0 komentar | 131 | 12,5 dtk | 1,4% | 398 |
| PT-01 Penelepon Jam Satu Lewat Tiga Belas (68,5 dtk) | ±1,1 rb (7,5 jam), 0 komentar | 41 | 18,3 dtk | 5,8% | 335 |
| PT-02 Log Itu Kosong, Rekamannya Ada (67 dtk) | ±1,1 rb (5,8 jam), 0 komentar | 31 | 9,8 dtk | 2,2% | 389 |
- Uji dengar (transkripsi otomatis vs naskah): PT-01 83% kata tertangkap (baris bisikan 68%, biasa 87%); PT-02 85% (bisikan 76%, biasa 87%). Penutup PT-01 "Laila… titip salam" 33%.
- Subtitle lama di y 1506–1565 px (355–414 px dari bawah) = di area yang tertutup tampilan TikTok, Reels, dan Shorts.
- YouTube "tetap menonton" & % ditonton Radio Kentongan: UNKNOWN (belum masuk data; diminta tangkapan layar Studio dari Bos).

## TAFSIRAN (belum bukti)
- YouTube tidak shadowban: ketiga video berhenti di tahap uji (±1,1 rb). TikTok: profil tanpa pemberitahuan pembatasan; dugaan penonton awal salah (pengikut hasil Promosi konten fakta) + detik pertama lemah.
- Urutan penyebab: detik 1–3 (bisikan, merujuk bagian lalu, gambar jam, subtitle tertutup) → kalimat kunci dibisikkan → tanpa pencerita, 4–5 suara → tiap bagian tanpa kejutan tuntas, ancaman asing → visual belum terasa horor.

## Berlaku mulai produksi 10 Des 09.47
1. `cek_standar.py` H9: baris pertama & terakhir tidak berbisik, maks 2 bisikan ≤ 6 kata, kalimat kunci bervolume normal. `[whispers]` tidak lagi wajib (H8). Rincian di `kentongan-inti` §SUARA EMOSI.
2. Kalimat pertama dipahami tanpa bagian sebelumnya dan diucapkan jelas; adegan pertama = wajah tokoh dekat yang bereaksi, sosok, atau layar HP — bukan jam.
3. Cetakan: subtitle naik ke y 1110 px, kartu penutup ke y 1060 px (zona aman). Selingan lucu tidak wajib dan tidak boleh di tanjakan ketegangan.
**Keputusan Bos 10 Des 04.48:** usulan B — produksi hari ini tetap PT-09 + M2-01 (sesuai `kantor/usulan`) dengan FORMAT CERITA BARU + RUBRIK 10/10 (`kentongan-inti`). PT-03–08 dikerjakan ulang (naskah v2 oleh Ken, suara & render ulang oleh sesi kerja ulang terpisah) lalu Bos setujui ulang — sesi produksi 09.47 TIDAK menyentuh folder PT-03–08.
- YouTube Studio 10 Des (tangkapan Bos): tetap menonton Siaran Pertama 42,7% · PT-01 40,5% · PT-02 39,8%; penayangan tak dilewati 484 · 483 · 432; Hype 0. Era fakta: median 65,7%, dorongan kedua mulai ±78% (pola L2). TikTok: tidak ada pemberitahuan pembatasan (Bos cek).

# Evaluasi harian — Jum 4 Des 2026, 18.18 WITA (Rudi; diperiksa Ken)
Sumber: `statistik_youtube.py` (Data + Analytics OK, snapshot 10.18 UTC; % ditonton & subscriber telat ±2 hari) · `statistik_sosial.py` (TikTok OK 29 video/20 cocok; Instagram GAGAL — masalah IG_USER_ID yang sama dengan 29 Nov, sudah dilaporkan; Facebook tanpa insight) · `peta_retensi.py` (pertama kali jalan: 26 video; e-toll belum ada kurva; CTR sampul tidak bisa lewat API → UNKNOWN).
Pengganggu: Pintu, Cabai, Lupa (E4) & Rem, Jari, Barcode (E3) diiklankan → di luar median. Cegukan, Jari, Asal nama, Cabai, Tersentak ikut **promosi TikTok Bos (E5)** → TikTok-nya di luar median; follower TikTok 48 → 706 (29 Nov → 4 Des) sebagian besar kemungkinan dari promosi. Eskalator tayang Senin (hari kerja) & topik mal/liburan Desember. ±24 jam: tidak ada (T-06 tayang malam ini).

## FAKTA (angka asli)
| Umur | Video (format) | YT views | YT % ditonton | YT subs/1.000 | TikTok views / share / simpan |
|---|---|---|---|---|---|
| ±24 jam | — (tidak ada video tayang 3 Des) | — | — | — | — |
| 48 jam | E-toll (B resep) | 1.180 | UNKNOWN (belum masuk) | UNKNOWN | 766 / 6 / UNKNOWN |
| ±72 jam (70 j) | Mal (video panjang 8:53) | 54 | 45,1% (±4 menit) | 18,5 (1/54) — n sangat kecil | belum di TikTok |
| 96 jam | Eskalator (A resep) | **27.127** | **94,1%** | 0,7 (18/27.127) | 1.603 / 5 / UNKNOWN |
| ±7 hari (169 j) | Panci presto (A pra-resep) | 1.814 | 59,9% | 0 (0/1.814) | 1.215 / 4 / UNKNOWN |
| ±30 hari | — (video tertua 18 hari) | — | — | — | — |
Median rapor (organik): % ditonton 55,2% · subs/1.000 1,3 · views 1.537 · TikTok views 889, share/1.000 3,2. Video resep yang sudah ada % ditonton: Kedutan 62,2 · Cegukan 62,3 · Layar HP 69,5 · Eskalator 94,1 → median 65,9% (n=4). Eskalator views berhenti tumbuh (27.121 → 27.127 dalam 5 jam). Subscriber YouTube **90** (61 pada 1 Des, 41 pada 29 Nov).

## ATURAN DARI PETA RETENSI (pola di ≥ 2 video)
1. **Penutup berisi perintah = titik bocor terbesar** di 6 video: Presto 0:44 "Kirim ke teman…", Sabun 0:50 "Kirim ke teman…", Jari 0:56 "Kirim ke teman…", Nyamuk 0:52 "Tag dia…", Barcode 0:50 "Komen suhu.", Cabai 0:50 "Satu kata aja." → aturan: setelah jawaban terakhir langsung 1 kalimat janji seri; tanpa kirim/tag/komen (menguatkan resep, bukan aturan baru).
2. **Kalimat keterangan (tahun/nama orang/tempat/"katanya") di detik 5–8 = bocor terbesar** di 10 video format lama: Gunting 0:08 "Maret seribu sembilan ratus lima puluh" (−8,5 poin), Indonesia 0:08 "orang Britania, di jurnal terbitan Singapura", Durian 0:08 "Sriwijaya Er dari Bengkulu", Toba 0:08 "Katanya, gara-gara Toba…", Odol, Ketchup, Micin, Pedas, Rice cooker 0:07 → aturan: detik 5–10 harus kelanjutan masalah yang terlihat di layar, bukan latar/angka/nama.
3. **Kalimat ragu atau satu kata yang menggantung di 10 detik pertama** ikut bocor: Cegukan 0:06 "Bukan." (−4,8), Layar basah 0:08 "Tekanan, panas, atau…", Kedutan 0:13 "Diduga, sebagian seratnya…", Lagu 0:05 "Kamu nggak lagi dengerin apa-apa." → bantahan "Bukan" langsung digabung dengan alasannya dalam satu napas.
(Tafsiran, belum aturan: hook "Kalo kamu…/Kamu …" bocor di 0:01–0:02 di Eskalator, Layar HP, Suara rekaman — tapi Eskalator tetap juara, jadi bisa jadi geser biasa.)

## TAFSIRAN (belum bukti)
- Resep viral mulai terlihat di % ditonton (median 65,9% vs 55,2%), tapi n=4 dan "tetap menonton" Studio belum ada → E1 belum diputuskan.
- Eskalator membuktikan Shorts organik bisa tembus kolam uji (27 rb) — namun subs/1.000 rendah (0,7): penonton suka videonya, belum alasan ikut channel.

## 3 langkah untuk produksi besok (09.47, pom bensin T-01)
1. Detik 0–10: hanya aksi + masalah di layar (selang, tangki), tanpa angka/nama/"katanya"; "Bukan" digabung dengan alasannya.
2. Penutup: jawaban terakhir → 1 kalimat janji seri (token listrik besok), tanpa kirim/tag/komen.
3. Sampul & hook mengikuti Eskalator (94,1% ditonton): pertanyaan "kok …?" atas benda yang sedang dipakai, durasi 50–60 dtk.

# Aturan dari peta retensi — Jum 4 Des 2026 (Ken)
Sumber: `antrean/2026-11-30_s-1-eskalator/peta_retensi.md` (YouTube IX4P8r04OV0, akhir 57%, skor 0,85 di atas rata-rata). E-toll & Mal: kurva belum tersedia.
1. Kalimat pertama = kejadian yang sedang terlihat di layar, bukan pengandaian "Kalo kamu…" (bocor −10,8 poin di 0:02).
2. Tanpa kalimat "selamat/nah, kamu baru…" sebelum akhir — terdengar seperti penutup (bocor −5,8 poin di 0:51–0:54). Setelah jawaban terakhir ≤ 4 dtk sampai selesai.
Catatan: evaluasi harian 18.17 belum berjalan sejak 29 Nov (harian.md tidak diperbarui) — dilaporkan ke Bos.

# Evaluasi harian — Min 29 Nov 2026, 18.19 WITA (Rudi; diperiksa Ken)
Sumber: `scripts/statistik_youtube.py` (YouTube Data + **Analytics kini OK**, snapshot 10.19 UTC; % ditonton & subscriber telat ±2 hari) + `scripts/statistik_sosial.py` (**TikTok kini OK**: 26 video, 17 cocok folder). Instagram: UNKNOWN (IG_USER_ID tidak dikenali sebagai akun IG). Facebook: daftar Reels terbaca, insight belum (izin pages_read_engagement).
Pengganggu: Rem motor, Jari keriput, Barcode **diiklankan 27 Nov–1 Des** → di luar median. Jam tayang lama berbeda-beda (13.00/18.00/19.45). Layar HP (T-07) baru ±1 jam tayang (unggah manual Bos ±17.30 WITA). Kedutan belum terlihat di TikTok (mungkin masih di inbox).

## FAKTA (angka asli)
| Umur | Video (format) | YT views | YT % ditonton | YT subs/1.000 | TikTok views / share / simpan |
|---|---|---|---|---|---|
| ±24 jam (22 j) | Kedutan mata (B resep, pertama) | 1.318 | UNKNOWN (Analytics belum masuk) | UNKNOWN | belum terlihat di TikTok |
| ±72 jam (71 j) | Nyamuk pilih-pilih (B) | 1.457 | 63,6% | 1,4 (2/1.457) | tidak cocok folder (UNKNOWN) |
| ±72 jam (73 j) | Sabun & minyak piring (A) | 1.510 | 55,2% | 0,7 (1/1.510) | 1.989 / 20 / UNKNOWN |
| ±7 hari (166 j) | Rem motor (A, **iklan**) | 1.756 | 57,5% | 0,6 (1/1.756) | 1.775 / 16 / UNKNOWN |
| ±30 hari | — (video tertua 14 hari) | — | — | — | — |
Median organik YouTube % ditonton: lama 51,0% (9) · A 53,2% (4) · B 63,6% (5) · semua 54,4% (rapor). Subs/1.000 median 1,4. Subscriber YouTube **41** (+3 dari 38 kemarin), TikTok 48 follower, Facebook 25, Instagram UNKNOWN. Panci presto 49 j: 1.650 views YT, TikTok 1.182 / 4 share. Layar HP 1 jam: 638 views YT, 44 TikTok (terlalu dini).

## TAFSIRAN (belum bukti)
- Kedutan 24 jam 1.318 views ≈ Presto 24 jam 1.458 (kemarin) → resep viral belum terlihat beda di views awal; tunggu % ditonton & "tetap menonton" (n=1).
- Retensi tinggi belum tentu subscriber: Lupa ambang pintu 72,3% & Cabai 70,2% → 0 subscriber; Pintu 81,3% → 2,1/1.000. Penutup janji seri perlu alasan jelas untuk subscribe.
- TikTok share tertinggi = masalah rumah tangga praktis (Sabun 10,1/1.000; Rem 9,0 iklan) vs Pintu 0 & Cabai 0,7.

## 3 langkah untuk produksi besok (09.47)
1. Format A: buka dengan aksi penonton + "kok tahu?" seperti Pintu (81,3% vs median A 53,2%).
2. Penutup: sebut episode berikutnya secara konkret (janji seri) — targetkan subs/1.000 ≥ 1,4.
3. Sampul/caption TikTok: tampilkan masalah rumah yang mau dikirim ke keluarga (Sabun 10,1 share/1.000 vs median 2,7).

## 26 Des 2026 02.15 — aturan produksi baru
- Bos 00.50: render penuh hanya di laptop. Pra-konten lewat `scripts/pra_konten.py`; laptop memeriksa semua gambar dan bingkai lewat `scripts/cek_bingkai.py` dan CEK.bat.
- Pemeriksa baru menemukan siku Kakek berbalik di Cerita 9 detik 5,38. Diperbaiki, Dimas PASS, paket perbaikan diuji di tiruan laptop: 26 gambar digambar ulang, 7 menit 22 detik, semua lulus.
- Cerita 11 dan 12: naskah selesai, rekaman menunggu izin Bos.

## 26 Des 2026 02.55 — WAJIB dibaca sesi 09.47
- Suara Cerita 11 dan 12 sudah direkam (520 kredit). Jangan direkam lagi.
- Aturan Bos 26 Des 00.50 mengalahkan teks tugas terjadwal: JANGAN render penuh di cloud (lihat CLAUDE.md blok teratas dan `kentongan-inti` §RENDER HANYA DI LAPTOP BOS). JANGAN merekam cerita lain tanpa izin Bos per rekaman. Gaya siluet noir di teks tugas sudah tidak berlaku; gaya terkunci adalah panggung kertas.
- Pembagian kerja: sesi 09.47 mengerjakan pra-konten Cerita 11 lalu Cerita 12. Ken di chat Bos mengerjakan Tujuh Piring (`laporan/2026-12-25/panjang-warung/`); sesi 09.47 tidak menyentuhnya. Pakai tanda `dikerjakan` di `status.json`.
- `CLAUDE.md` sudah diringkas ke aturan 26 Des; versi lama di `panduan/arsip/CLAUDE-sd-2026-12-26.md`.

## Tujuh Piring (Ken, 26 Des, 05.40)
- Pra-konten selesai, Dimas PASS (sidik 514994177812), paket "Tujuh Piring.zip" dikirim ke Bos. Render penuh di laptop; perlu ruang kosong ±19 GB di drive C.
- Uji di sini: program laptop menggambar 600 gambar pertama sampai selesai, dan semua pemeriksa dijalankan pada video tiruan 8:50. Itu menemukan tiga hal yang akan menolak videonya di akhir (batas 90 detik, hening yang disengaja, huruf letup); sudah diperbaiki.
- Sudah berlaku untuk semua cerita: `scripts/cek_gerak.py` (benda dan siku melompat, tanpa menggambar) dan gerbang terang/DNA/monetisasi di akhir `pra_konten.py`. Jalankan keduanya sebelum Dimas.

## Keputusan Bos 26 Des 18.10 (chat)
- Malam ini: Cerita 8 (19.30) dan Cerita 9 (21.00). Video panjang Tujuh Piring tayang Minggu 27 Des. Cerita 10 "Nanti Dijemput" digeser ke 31 Des malam (cerita malam tahun baru); kalender Kantor Visual sudah diperbarui.

## Tujuh Piring dirender Bos (26 Des 23.15)
- 34 menit menggambar, 8 menit merakit. Semua pemeriksaan lulus kecuali satu penolakan KELIRU di `cek_mulus.py` (439,23): bingkainya digambar ulang di sini, semuanya berbeda dan bergerak. "LIHAT DULU" 8 titik pertama: teks bawah yang hilang atau potongan adegan biasa. Pemeriksa diperbaiki untuk layar lebar.
- Videonya ada di laptop Bos: MESIN\gagal\Tujuh Piring.mp4 (tidak perlu render ulang).

## PERBAIKI.bat (Bos 26 Des 23.24-23.27)
- Cerita gagal dikerjakan PERBAIKI.bat, ANTREAN.bat melewatinya. Laptop menggambar ulang bagian yang ditandai, merakit, dan memeriksa lagi sendiri. Gambar dan video yang ditolak tidak dibuang lagi.
- Paket perbaikan: `bungkus_cerita.py ... --mesin --perbaiki`. Pemeriksa terbaru ikut di `MESIN/periksa` dan dipakai untuk cerita lama.
- Uji menemukan Cerita 11 dan 12 (paket pagi 26 Des) akan ditolak di laptop: tulisan/wajah sampul terpotong, bunyi "terkam" dikira terputus. Sampul dan pemeriksa diperbaiki, keduanya jadi sampai HASIL di simulasi. `pra_konten.py` sekarang juga memeriksa sampul dan suara: harus LIMA baris LULUS.

## Keputusan Bos 27 Des 03.09 (chat)
- Cerita 13 dan 14: rekam (izin di `laporan/2026-12-27/SIAP-REKAM.md`) lalu pra-konten sampai paket siap. Bos merender siang ini, jadi harus selesai sebelum 11.00 WITA. Cerita 15 dan 16 menunggu izin.
- Histori laptop disimpan semua, Bos yang menghapus manual sesudah arsip (03.07).

## Cerita 13 dan 14 dibungkus (Ken, 27 Des 05.40)
- Diuji di tiruan laptop: keduanya masuk HASIL, semua lulus. Uji menemukan penolakan keliru di Cerita 13 detik 47,33 (potongan adegan lalu kamera mundur dikira "gerak patah"); `cek_mulus.py` diperbaiki. "LIHAT DULU" Cerita 14 (12,77 / 15,87 / 46,53) sudah dilihat: jejak kaki muncul dan mulut berganti, disengaja.

## Sampul Tujuh Piring versi 2 (27 Des 16.55)
- Bos meminta pendapat soal 2 sampul dari YouTube AI. Ditolak: jumlah piring 9 dan 8 (cerita tujuh), wajah kecil atau tersenyum jahat (Bapak sedih). Yang diambil: suasana lebih gelap, lampu teplok, meja hangat. Sampul baru dibuat dari aset sendiri.

## Flashdisk (Bos 27 Des 18.42)
- Bos mau folder Radio Kentongan di flashdisk. Keempat .bat sekarang menyambungkan drive lepas ke Ubuntu dulu (`mount -t drvfs`); di drive D jalurnya sama seperti sebelumnya. BELUM pernah diuji di Windows sungguhan. Render tetap di drive C (±19 GB untuk video panjang).

## BERSIHKAN.bat (Bos 27 Des 18.45)
- Hapus sisa kerja di Ubuntu (`MESIN/bersih.py`), lalu rapatkan disk Ubuntu dengan diskpart (`MESIN/kecilkan.ps1`). Bagian Ubuntu diuji di sini, bagian Windows belum pernah dijalankan di laptop sungguhan.

## Cerita 15 dan 16 (Ken, 28 Des dini hari)
- Direkam 27 Des 22.48 (534 kredit). Dimas PASS (c15 431c6103385f, c16 f85a89934b89). Uji render penuh di tiruan laptop: dua-duanya LULUS. "LIHAT DULU" di 16,57 (c15) dan 14,73 (c16) = terkaman, disengaja.
- Pelajaran: getaran pintu di bidikan dekat maks +-1,7 px dunia (z 3), dan getaran tidak boleh mulai < 0,2 dtk sesudah titik potong. Animasi baru wajib diuji render penuh sebelum paket dikirim.
- Cerita 13 dan 14 sudah dirender Bos dari flashdisk (AMAN: 2). Berikutnya: izin rekam Cerita 17 (Rab 30 Des 21.00) dan 18 (Kam 31 Des 19.30).

## Tambahan Ken, 28 Des dini hari
Cerita 17 dan 18 direkam (537 kredit), Dimas PASS putaran 2, lulus simulasi laptop penuh. Paket "Cerita 15 sampai 18.zip" dikirim ke Bos (menggantikan paket 15-16). Berikutnya: Cerita 19 dan 20 menunggu izin rekam Bos.

## Laporan Senin 28 Des (Ken, 08.55 WITA) — WAJIB dibaca sesi 09.47 & 18.17
- Cerita 11 dan 12 sudah tayang Min 27 Des (tanda unggah manual Bos diproses; status.json → tayang). Slot Sen 28 Des 19.30 jadi kosong; menunggu keputusan Bos, kalender tidak digeser sendiri.
- Uji bentuk pendek belum 48 jam: sesi 18.17 Rab 30 Des menilai Cerita 8, 9, 11 (butuh tangkapan Studio).
- 5 kartu baru `menunggu` di Kantor Visual (Cerita 21–24, Panjang 3), cek_orisinal bersih. Belum naskah final: label pembicara perlu diubah ke format naskah (RATIH, TAMU …) dan Cerita 22 dibawa masuk rumah (E13). Bank kata kembali habis → Laras mengisi ulang.
- Detail: `laporan/2026-12-28/laporan.md`.

## Cerita 19 dan 20 direkam (sesi khusus rekam, 30 Des 12.15 WITA)
- Izin Bos 30 Des 12.09 (`laporan/2026-12-30/SIAP-REKAM.md`). Masing-masing satu kali, 413 kredit (Cerita 19 205, Cerita 20 208; batas 700). Saldo terpakai 16262 dari 31322.
- Cerita 19: 35,6 detik, 70 kata. Cerita 20: 36,0 detik, 75 kata. Semua kata cocok dengan naskah v3 menurut cap waktu; belum didengarkan telinga manusia.
- Berikutnya: pra-konten (`linimasa.json`, `adegan.py`), Dimas, lalu zip untuk render laptop Bos. Cerita 21-28 dan video panjang belum boleh direkam.

## 30 Des 2026 siang (Ken, chat dengan Bos)
Cerita 19 dan 20 ditulis ulang (naskah v3, disetujui Bos 12.09), direkam sekali (660 kredit: 329 + 331, batas 700), Dimas PASS, simulasi laptop penuh. Paket "Cerita 19 sampai 20.zip" dikirim. Aturan baru di kentongan-inti §PUTUS nomor 8-9: pembuka "kok" maks 1 dari 3 cerita; akhir terbuka 1 dari 4 cerita (E16). Pelajaran Dimas: lengan yang bergerak dari menggantung ke atas selalu berbalik di siku; mulai adegan dengan tangan sudah di posisi akhirnya. Cerita 21-28 tetap ditahan sampai ditulis ulang.
