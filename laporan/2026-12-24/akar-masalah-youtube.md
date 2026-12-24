# Akar masalah: kenapa YouTube mentok di 1,2–1,3 ribu (Ken, 24 Des 2026, diperbarui 10.30 dengan data penuh)
Perintah Bos 02.09–02.14. Sumber: YouTube Analytics API (`data/akar_youtube.json`, 43 video, ditarik sesi 09.47), 45 kurva retensi (`data/retensi/`). Skrip & keluaran: `laporan/2026-12-24/data/` (`pintu_43.py`, `corong_ulang.py`). Versi pagi (sebelum data penuh): `data/akar-masalah-versi-pagi.md`; bagian yang salah ada di §Koreksi.

## Jawaban singkat
1. **1,2–1,3 ribu bukan jumlah penonton, tetapi jumlah video ditampilkan di gelombang pertama.** YouTube menghitung views Shorts sejak video mulai diputar, tanpa minimum waktu tonton ([bantuan resmi](https://support.google.com/youtube/answer/10059070?hl=en)). Median dari feed Shorts: horor 1.216, fakta 1.486.
2. **Video kita yang lanjut ke gelombang berikutnya hampir selalu ditonton jauh lebih lama.** Rata-rata ditonton ±70% ke atas: 4 dari 7 menembus 2.500 views; di bawah itu 2 dari 36 (p = 0,004). Horor kita 44,5%, tertinggi 52%. Fakta 62%. Eskalator 93% → 20 ribu dari feed (27 ribu dengan iklan).
3. **Akar masalahnya: orang yang sudah berhenti untuk menonton pergi di detik 5–12, tepat saat cerita berhenti untuk memperkenalkan tokoh dan tempat.** Di detik 5 horor dan fakta masih sama; seluruh selisihnya terjadi sebelum detik 12. Sesudah detik 35 cerita kita menahan lebih baik daripada kebanyakan video YouTube sepanjang itu.
4. Kebocoran kedua yang sama besarnya: **pintu** (langsung digeser). Horor 42 dari 100 berhenti menonton, fakta 57.

| Dari 100 orang yang ditunjukkan | Horor (17 video) | Fakta (26) |
|---|---|---|
| berhenti dan menonton (pintu) | 42 | 57 |
| masih ada di detik 10 | 28 | 50 |
| masih ada di detik 40 | 15 | 30 |

| Dari 100 yang lewat pintu (median kurva) | dtk 5 | 8 | 10 | 12 | 15 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|
| Fakta | 110 | 94 | 89 | 82 | 75 | 68 | 59 | 52 |
| Horor | 107 | 77 | 67 | 60 | 54 | 49 | 40 | 36 |
| P2 Bel Kamar 7 | 108 | 76 | 63 | 60 | 54 | 50 | 46 | 44 |
| Eskalator | 122 | 116 | 113 | 110 | 107 | 100 | 90 | 87 |

**Dibanding semua video YouTube sepanjang itu** (0 = terburuk, 50 = biasa, 100 = terbaik): P1 59 di detik 1 → 20–26 di detik 6–16 → 51–59 sesudah detik 36. P2 61 → 33–37 → 67–84 sesudah detik 30. Isi ceritanya kuat; 10 detik sesudah kalimat pertama yang lemah.

## Kalimat pertama (tetap menonton = engagedViews ÷ views di feed Shorts, umur penuh)
| Jenis (horor) | Video | Rata-rata | Rentang |
|---|---|---|---|
| Larangan / pamali | 2 | 48,3% | 44,7–52,0 |
| Benda + hal mustahil, tanpa nama | 6 | 46,9% | 43,4–53,6 |
| Suasana dulu | 3 | 40,1% | 38,4–41,2 |
| Memakai nama tokoh yang belum dikenal | 6 | **35,9%** | 27,5–43,9 |
- Tanpa nama lawan bernama: +9,4 poin (p = 0,003). Larangan dan benda mustahil setara.
- **"Kamu".** Video fakta yang menyapa "kamu/-mu" di 12 kata pertama (16) lawan yang tidak (10): pintu 57,9 lawan 54,8 (p = 0,09); rata-rata ditonton 65,3 lawan 56,7% (p = 0,07). Belum pasti, tetapi searah di dua ukuran. Tidak satu pun video horor kita pernah memakainya.
- Kedekatan: pembuka tentang hidup penonton sendiri (jarimu, dompetmu, pintu minimarket, jangan bersiul) 52–65%; tentang studio, radio, atau rumah sakit orang lain 27–54%.
- **Penonton horor kita: 46% berumur 13–17 tahun** (akun yang umurnya terbaca). Cerita perawat, penyiar, dan ibu muda jauh dari hidup mereka; ibu, adik, tugas rumah, kamar sendiri dekat.

**Kalimat kedua:** perkenalan paling merugikan. "Malam ini Salma menjaga adiknya, Udin, di rumah pinggir sungai di Martapura." = 39% penonton P1 hilang dalam satu kalimat. P2 memakai pola yang sama ("Malam ini Sinta jaga malam…") dan bocor di detik yang sama.

## Dugaan lain
| Dugaan | Bukti | Putusan |
|---|---|---|
| Salah penonton karena ganti niche | 19 Des 27,5%, besoknya 52,0%; channel & penonton sama, pembuka berbeda. 99,6% penonton bukan pelanggan di kedua masa | Bukan sebab utama |
| Gambar kurang bagus / terlalu seram | Noir 48,4% (2 video), kartun tanpa nama tokoh 44,6% (9 video) | Belum terbukti berbeda; bukan sebab utama |
| Dibatasi YouTube | Tidak ada pemberitahuan; "Upik hilang" paling banyak digeser justru 3.161 views | Tidak ada bukti |
| Terlalu panjang | Puncak di detik 50+ hanya dilihat 1 dari 7 orang yang ditunjukkan | Memperparah |
| Menurun sejak akhir November | Pintu turun ±3 poin per 10 hari sejak 15 Nov, sebelum ganti niche juga (47–49% di awal Des) | Ada, sebabnya belum diketahui; belum pasti (selang mencakup nol) |

## Lima perubahan (urut dampak)
1. **Detik 5–12 berisi kejadian berikutnya, bukan siapa dan di mana.** Tidak ada kalimat perkenalan sama sekali.
2. **Ratih menceritakan malam penontonnya sendiri: "kamu".** Tidak ada tokoh yang perlu dikenalkan, Ratih tetap penyiar, dan ucapan makhluknya mengenai penonton langsung.
3. **Kalimat pertama = hal sehari-hari di rumah + satu hal mustahil**, tanpa nama.
4. **35–48 detik**, tiap kalimat satu bukti atau langkah baru; puncak tidak dijelaskan, tetapi diperlihatkan.
5. **Kalimat terakhir menyambung ke kalimat pertama**, bukan nasihat.

## Yang tidak bisa diperbaiki dari dalam video
Channel belum punya penonton tetap, dan ukuran gelombang pertama ditentukan YouTube. Tidak ada jaminan viral: dari 42 video tanpa iklan, 5 menembus 2.500 views.

## Dicocokkan dengan pemenang (24 Des 08.10; rincian `data/pemenang_24des.md`)
- Dari 6 cerita horor Indonesia bernarasi yang meledak dari akun kecil, dua dengan kelipatan tertinggi (5.269x dan 22x) memakai keluarga di dalam rumah + hal mustahil. (TikTok, bukan YouTube.)
- Dua naskah yang dibedah sama-sama memberi rasa aman palsu tepat sebelum belokan terakhir → ada di keempat naskah.
- Komentar ±7 per 1.000 views muncul saat pilihan penonton menentukan kelanjutan cerita, bukan saat hanya ditanya. Usulan ujian, belum diterapkan.

## Koreksi atas tulisan saya sebelumnya
- **Versi pagi ini (05.50):** angka "benda + hal mustahil 58% (sampai 77%)" terlalu tinggi. Dua video dibaca dari tangkapan layar tujuh hari yang isinya hanya 9 dan 11 views; umur penuhnya 43,6 dan 45,2%. Selisihnya 11 poin, bukan 20, dan larangan ternyata setara.
- **Versi pagi ini:** "pintu dua kali lebih besar daripada bocor detik 5–10" salah. Keduanya sama besar (yang tersisa di detik 10 bila hanya satu yang diperbaiki: 38 lawan 37), dan yang membedakan video tembus adalah lama ditonton. **Evaluasi 23 Des (bocor detik 5–8) benar.**
- **19 Des:** perkenalan di detik 2–10 salah; itu titik bocor terbesar P1 dan P2. Larangan sebagai kalimat pertama tidak salah.

## Cara membuktikannya (72 jam sesudah tayang)
| Ukuran | P1 · P2 | Target K05, K04, K06, K07 | Dasar target |
|---|---|---|---|
| Rata-rata ditonton | 47% · 51% | **≥ 70%** | batas video kita yang tembus |
| Detik 5 → 10 | 61% · 58% | ≥ 80% | rata-rata video fakta (81%) |
| Tetap menonton | 52% · 45% | ≥ 57% | rata-rata video fakta |
- Dua dari empat mencapai 70% rata-rata ditonton → pola dipakai seterusnya.
- Tidak ada yang mencapai 60% → naskah bukan jawabannya; yang diuji berikutnya bentuknya (suara manusia, rekaman nyata).
Batas bukti: sampel kecil, hubungan bukan sebab-akibat, dan di dalam masing-masing masa (fakta saja, horor saja) hubungan views dengan ukuran tonton tidak cukup kuat untuk dipastikan.
