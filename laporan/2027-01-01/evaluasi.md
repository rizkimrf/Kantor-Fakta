# Evaluasi seluruh konten yang sudah tayang (Ken, Jum 1 Jan 2027, dini hari)
Permintaan Bos 00.24: "mulai evaluasi secara menyeluruh dari konten yang sudah di publish". Halaman untuk Bos: https://claude.ai/artifact/2XvnmcTxtyuqC3tFMwUopQ
Data mentah `data/`, tabel `tabel_induk.csv`, hitungan `hitung.py`, `kurva.py`, `bingkai.py`. Angka dibaca 1 Jan 00.26-00.30 WITA (YouTube Analytics s.d. 31 Des).

## Putusan
Arah benar, belum viral. 32 Shorts, 261.828 tayangan (47.590 di antaranya lonjakan TikTok yang bercirikan iklan, lihat bagian 2). Gaya kertas (13 cerita, 8 hari) menyumbang 79% tanpa lonjakan itu. YouTube tembus 2.000 views: 9 dari 13, dulu 1 dari 19. Subscriber 110 ke 161, pengikut TikTok 791 ke 1.326 (24 ke 31 Des; 532 dari 535 datang sesudah 28 Des, bersama lonjakan).

## 1. Gambar pertama (petunjuk terkuat, BELUM bukti)
Tayangan di luar YouTube = IG + FB + TikTok, **tanpa lonjakan TikTok** (Cerita 6 dan 12 memakai angka 29 Des: 3.903 dan 3.165).

| Kelompok | Cerita | Nilai tengah di luar YouTube | Nilai tengah YouTube |
|---|---|---|---|
| Rara + hantu dalam satu gambar, atau hantu berposisi tidak biasa | 5, 6, 7, 12, 13 | 10.899 | 1.599 |
| Hantu abu-abu menghadap depan sendirian | 8, 9, 10, 11, 14, 15, 16 | 3.276 | 5.237 |

- Uji peringkat p = 0,015 (12 cerita, tanpa Cerita 17). Dengan lonjakan: 28.850 lawan 3.276, p = 0,005. IG + FB saja: 9.648 lawan 2.933, p = 0,13. Lewat 8.000: 4 dari 5 lawan 1 dari 7.
- Malam yang sama: Cerita 12 13.293 lawan Cerita 11 4.444 (27 Des); Cerita 13 8.602 lawan Cerita 14 3.124 (28 Des).
- Ukuran kedua, kemiripan piksel dengan pembuka sebelumnya: rho -0,75 (n=11, p = 0,005). Kemiripan >= 0,70 (Cerita 10, 11, 14, 15, 17): 0 dari 5 yang lewat 8.000.
- **Batas:** kelompok dibuat sesudah hasil terlihat; kelompok "sendirian" rata-rata lebih muda (1-5 hari lawan 3-7 hari); di YouTube arahnya terbalik.
- Pengamatan tambahan (hipotesis): di Cerita 5-7 kalimat pertama terbaca UTUH di bingkai 0 ("Nek... ada yang manggil Rara."); di Cerita 8-17 cuma potongannya ("Pak, tangga kita"). Dicoba di pembuka baru Cerita 18.
- Koreksi: 30 Des 11.54 Bos menduga penonton bosan karena gaya yang berulang, dan Ken menjawab itu bukan sebab utama yang terbukti. Data malam ini mendukung dugaan Bos, khusus untuk susunan gambar pertama.

## 2. Platform
IG + FB 125.135 (48%), YouTube 72.334 (28%), TikTok 64.359 (25%). Pemenangnya berbeda: IG 5, 8, 12 · YouTube 10, 13, 11 · TikTok 6, 12, 7. Peringkat antar platform tidak berhubungan (rho sekitar 0). YouTube selesai di 24 jam (nilai tengah 94% dari tayangannya).
**Lonjakan TikTok bercirikan iklan Promosikan (belum dipastikan Bos):** Cerita 6 dan 12 naik bersamaan mulai 30 Des (47.590 tayangan); suka per 1.000 tayangan tambahan Cerita 12 4,7 (sebelumnya 37), Cerita 6 14,8 (sebelumnya 42); pengikut +532 dalam 3 hari (4 hari sebelumnya +3). Tanpa lonjakan, TikTok sekitar 16.800 tayangan. Jangan dipakai sebagai bukti cerita disukai sampai Bos menjawab.
Instagram "dilewati" ukuran paling cocok dengan tayangan (rho -0,87 dengan IG + FB, n=9): <= 22% = Cerita 8, 12, 13.

## 3. Bertahan menonton (YouTube, 28 video)
Detik 10: siaran 56%, siluet 54%, kertas panjang 67%, kertas pendek 70%. Lubang terbesar di detik 5-10. Yang membuat pergi: Ratih memperkenalkan diri (8,9-14,2 poin), menyebut isi rumah (7,2-12,2), bantahan orang dewasa (3,4-6,1), penutup sesudah cerita selesai (3,3-5,2). Semuanya sudah tidak ada mulai Cerita 19.

## 4. Jenis cerita (hipotesis)
Cerita 5-7 = rahasia keluarga terbongkar + pamali. Yang benar-benar meledak tanpa ciri iklan baru satu: Cerita 5 di Instagram (33.800). TikTok dibagikan + disimpan 6,7 lawan 3,4 per 1.000 (sebagian dari lonjakan).

## 5. Belum jalan
Lulus syarat YouTube (60% tetap menonton, 75% rata-rata ditonton): 0. Tujuh Piring 160 views, 39,8%, 7,8 jam. Komentar YouTube 6 (kanal sejenis 1-10 rb views: 62% tanpa komentar). Cerita 15 dan Pilot 4 tidak ada di TikTok. Subscriber +51 per minggu = 1.000 sekitar akhir April.

## Keputusan
1. Bingkai 0 = orang hidup + hantu dalam satu gambar, susunan baru; gerbang `alat/pembuka.py` (< 0,70 terhadap semua pembuka), sudah terpasang di `pra_konten.py`.
2. Pembuka Cerita 18 (0,82 mirip Cerita 15) diganti sebelum tayang. Gratis. Menunggu jawaban Bos; dikerjakan Ken di chat.
3. Dua naskah baru jenis "rahasia keluarga terbongkar" (Cerita 29, 30), bentuk "putus", tanpa perkenalan. Cerita 25-28 tetap urutan rekam pertama: bingkai 0-nya sudah memuat Rara + bagian tubuh hantu.
4. Semua cerita diunggah ke semua platform.
5. YouTube dan IG dinilai hari ke-3, TikTok hari ke-7; tayangan iklan dicatat terpisah. Cerita tidak diubah karena angka satu platform.

**Ujian:** Cerita 19 dan 20 (Rara + hantu di gambar pertama, kemiripan 0,67 dan 0,57), tanpa iklan sampai 8 Jan. Dibaca 8 Jan: dua-duanya >= 8.000 di luar YouTube = aturan 1 tetap; kalau tidak, ditinjau ulang.
