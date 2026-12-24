# Akar masalah: kenapa YouTube mentok di 1,2–1,3 ribu (Ken, 24 Des 2026)
Perintah Bos 02.09–02.14. Data mentah & skrip: `laporan/2026-12-24/data/`. Status: putusan dari 45 kurva retensi + tangkapan layar Bos; data "bertahan vs geser" untuk semua video ditarik sesi 09.47 (`scripts/tarik_akar.py`) dan dipakai untuk menguji ulang putusan ini.

## Jawaban singkat
**Akar masalahnya pembuka naskah: 12 detik pertama ditulis untuk orang yang sudah kenal cerita kita, padahal 99,7% penonton baru pertama kali melihat channel ini.** 1,2–1,3 ribu bukan jumlah penonton. YouTube menghitung "views" Shorts sejak video mulai diputar, tanpa minimum waktu tonton ([bantuan resmi](https://support.google.com/youtube/answer/10059070?hl=en)). Jadi itu kira-kira jatah percobaan: video ditampilkan ±1.200 kali, lalu YouTube berhenti karena kebanyakan orang pergi.

Dari 100 orang yang ditunjukkan video horor kita (rata-rata 14 video):
| Titik | Masih menonton | Pergi di bagian ini |
|---|---|---|
| ditampilkan | 100 | |
| lewat detik awal ("tetap menonton") | 48 | **52** |
| detik 12 | 29 | 19 |
| akhir video | 11 | 18 |
**79% dari semua yang pergi sudah pergi sebelum detik 12.** Isi ceritanya sendiri kuat: di P1, sesudah detik 16 yang hilang < 1% per detik, setara Eskalator (27 ribu views).

## Dugaan · bukti · putusan
| # | Dugaan | Bukti | Putusan |
|---|---|---|---|
| 1 | Mentok di gelombang uji pertama | Fakta maupun horor mendatar dalam 20–24 jam di ±1.100–1.480. P1 1.429 · P2 1.276 · P3 1.385. Median 41 video tanpa iklan 1.385; hanya 5 lewat ±1.900. YouTube tidak mengumumkan ukuran uji ini; ini pola data kita sendiri | **Terbukti** (gejala, bukan sebab) |
| 2 | Salah penonton karena ganti niche fakta → horor | Channel sama, minggu sama, gaya sama: yang bertahan 27% sampai 77%. "Surat tua itu tahu semua lagu…" 76,7% mengalahkan rata-rata era fakta (65,7%). Kalau penontonnya yang salah, semua video akan rendah. YouTube menyatakan tiap video dinilai sendiri | **Gugur** sebagai sebab utama. Channel baru tidak diperlukan |
| 3 | Pintu (detik 0–2) lawan bocor detik 5–8 | Yang tersisa di detik 10: sekarang 29 dari 100. Pintu diperbaiki ke tingkat fakta → 44. Bocor diperbaiki ke tingkat fakta → 36 | **Dua-duanya, pintu dua kali lebih besar** |
| 4 | Terlalu panjang | Rata-rata ditonton horor: 47% untuk video utuh (±66 dtk), 57% bila berhenti di 45, 62% di 35. Studi luar 16.537 Shorts: median views 46–60 dtk hampir sama dengan 1–15 dtk | **Memperparah.** Puncak di detik 50+ hanya dilihat 1 dari 7 orang yang ditunjukkan |
| 5 | Gambar kurang bagus / terlalu seram | Noir P1 51,2%, kartun rata-rata 48%. Tiga video bersampul wajah Ratih yang hampir sama: 63,6 · 50,4 · 50,1% | **Gugur** sebagai sebab utama. Kerja gambar kita selama ini tidak menaikkan yang bertahan |
| 6 | Dibatasi YouTube (label AI, kebijakan, dua unggahan berdekatan) | Tidak ada pemberitahuan pembatasan; jatah yang sama didapat hari dengan 1 atau 2 unggahan; "Upik hilang" yang paling banyak digeser justru 3.161 views | **Tidak ada bukti** |
| 7 | Pasarnya kecil | IG/TikTok horor Indonesia dari akun 728–3.400 pengikut tembus 171 ribu–1,9 juta (vidIQ 19 Des). Untuk YouTube Shorts datanya masih tipis | **Gugur** untuk IG/TikTok; YouTube belum pasti |

## Kenapa pembukanya gagal
**Kalimat pertama** (14 video, % yang bertahan):
| Jenis kalimat pertama | Rata-rata | Rentang | Contoh |
|---|---|---|---|
| Benda biasa + hal mustahil, tanpa nama | **58,0%** | 50–77 | "Surat tua itu tahu semua lagu yang kami putar malam ini." |
| Larangan / pamali | 51,2% | 1 video | "Jangan bersiul setelah magrib." |
| Suasana dulu, keanehan belakangan | 41,0% | 40–43 | "Jarum jam dinding studio berhenti lagi." |
| Memakai nama tokoh yang belum dikenal | **38,5%** | 27–48 | "Jam satu kurang lima, Upik hilang." |
Selisih kelompok teratas dengan dua terbawah 18 poin (uji acak p = 0,0006). Kelompoknya dibuat sesudah melihat angka, jadi ini dugaan kuat yang harus diuji lagi oleh K04–K07.

**Kalimat kedua** (1.357 kalimat di 45 video, % penonton hilang per detik selama kalimat itu):
- Median detik 4–11: horor **6,7%**, fakta 3,3%. Kita kehilangan penonton dua kali lebih cepat.
- Terburuk: perkenalan. "Upik biasa tidur di bangku warung Nek Ijah…" 12,8% · "Aku Ratih, penyiar malam Radio Kentongan." 10,3% · "Malam ini Salma menjaga adiknya, Udin, di rumah pinggir sungai di Martapura." 8,1% selama 5,8 detik = **39% penonton hilang di satu kalimat**.
- Terbaik: kalimat pendek yang menambah keanehan atau memotong bicara. "Rat, jangan ngomong dulu." 3,5% · "Nomor serinya sama." 4,4%.

**Kenapa Eskalator ditonton 93%:** tiap 2–4 detik satu jawaban sekaligus satu masalah baru ("Tapi siapa yang narik rantainya?" → "Gampang, pasang motor listrik." → "Tapi kalo cuma ditarik, tangganya oleng"), bicara ke "kamu", tidak ada satu pun kalimat perkenalan.

## Lima perubahan (urut dampak)
1. **Kalimat 1 = benda atau keluarga yang semua orang punya + satu hal mustahil.** Tanpa nama, tanpa larangan, tanpa suasana. Selesai ≤ 4 detik.
2. **Orang pertama ("aku").** Tidak ada tokoh yang perlu diperkenalkan, jadi kalimat perkenalan hilang dengan sendirinya. Ratih tetap satu-satunya suara.
3. **Setiap kalimat = satu bukti atau satu langkah baru.** Kalimat yang hanya menjelaskan gambar, mengulang, atau menasihati dibuang.
4. **Tamat 35–45 detik, puncak sebelum detik ±32.**
5. **Kalimat terakhir menyambung ke kalimat pertama** (diputar ulang, artinya berubah), bukan nasihat pamali.

## Dicocokkan dengan pemenang (24 Des 08.10; rincian `data/pemenang_24des.md`)
- Dari 6 cerita horor Indonesia bernarasi yang meledak dari akun kecil, dua dengan kelipatan tertinggi (5.269x dan 22x) memakai keluarga di dalam rumah + hal mustahil = pola kalimat 1 kita. Pembuka larangan juga bisa menang (1,2 jt), tetapi hanya 5x dari biasanya. (TikTok, bukan YouTube.)
- Dua naskah yang dibedah sama-sama memberi rasa aman palsu tepat sebelum belokan terakhir → ditambahkan ke K05 dan K07 sebelum direkam.
- Komentar ±7 per 1.000 views muncul saat pilihan penonton menentukan kelanjutan cerita, bukan saat hanya ditanya (P1–P3: 4, 0, 0 komentar). Usulan ujian, belum diterapkan.

## Yang tidak bisa diperbaiki dari dalam video
- Channel belum punya penonton tetap (0 reguler), jadi setiap video mulai dari nol di depan orang asing. Ini baru berubah kalau beberapa video tembus gelombang kedua.
- Ukuran jatah pertama ditentukan YouTube. Yang bisa kita kendalikan hanya hasilnya.

## Koreksi untuk putusan saya sebelumnya
- **23 Des:** saya menyebut bocor detik 5–8 sebagai masalah utama. Itu nyata, tetapi hanya setengah dari masalah pintu.
- **19 Des:** saya menaruh larangan/pamali sebagai kalimat 1 dan perkenalan di detik 2–10. Keduanya salah menurut data; perkenalan di detik 6–12 adalah titik bocor terbesar P1.
- Gaya noir tidak saya batalkan (Bos menyukainya dan cocok dengan niche), tetapi jangan lagi dianggap obat untuk views.

## Cara membuktikannya (72 jam sesudah tayang)
| Ukuran | P1 (lama) | Target K05, K04, K06, K07 |
|---|---|---|
| Tetap menonton | 51,2% | ≥ 65% |
| Detik 5 → 10 | 61% | ≥ 80% |
| Rata-rata ditonton | 47% | ≥ 65% |
- Dua dari empat mencapai target pertama → pola kalimat 1 dipakai seterusnya.
- Tidak ada yang mencapai 60% → dugaan ini salah, dan yang diuji berikutnya adalah bentuknya (suara manusia/rekaman nyata), bukan naskahnya lagi.
Tidak ada jaminan viral: Eskalator adalah satu dari 41 video.
