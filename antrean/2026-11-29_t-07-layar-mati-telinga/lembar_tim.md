# Lembar tim — 2026-11-29_t-07-layar-mati-telinga (T-07, format B, tayang 29 Nov 18.30 WITA)
Format masukan: `- [Nama -> Pemilik] masukan konkret`. Tiap orang maks 4 baris.

## Laras (riset) — diisi 29 Nov
- Klaim inti aman: K1-K4 VERIFIED (sensor jarak, cahaya inframerah, pantulan, layar+sentuhan dimatikan, tujuan). K6 VERIFIED (protector/kotor mengganggu). K7 gejala 2 arah = PARTIALLY, K8 ultrasonik = hanya kasus Xiaomi 2016, K12 "panas pipi" = mitos.
- Jangan dipakai: angka ambang/jarak, "dekat kamera depan" tanpa hedge, sebab pasti layar gelap karena protector memantulkan cahaya, merek, saran perbaikan.
- [Laras -> Putri] Jawaban inti <= 6 dtk: "Bukan panas pipimu. Itu pantulan cahaya." Pertanyaan kedua = anti-gores; pakai "bisa", "umumnya", "sebagian HP".
- [Laras -> Rudi] Cek T3 (topik sama baru viral di akun lain?) belum bisa saya lakukan; kata kunci: "layar mati pas telepon", "sensor proximity". Janji seri penutup belum diriset: jangan dipakai sebelum Laras riset.
- [Laras -> Kiki] Cahaya sensor digambar sebagai berkas tipis samar (tidak terlihat mata), jangan titik merah menyala; letak sensor generik di atas layar dekat speaker.

## Rudi (marketing) — diisi 29 Nov
- Skor 15/20 LANJUT (momen hanya 2); keyakinan sedang. T3: tidak ada bukti viral 30 hari terakhir; YouTube/TikTok penuh tutorial "cara matikan sensor", belum ada penjelasan animasi (views tidak terukur). Judul utama "Layar HP, kok mati sendiri pas nelpon?"; kata kunci `layar hp mati sendiri saat telepon`.
- [Rudi -> Putri] Buka dengan benda yang dipegang + "kok tahu?" (pola Pintu minimarket 81,5%): "Kamu nelpon, HP nempel di pipi, layarnya gelap sendiri. Kok HP tahu?" lalu bantah <= 6 dtk "Bukan panas pipimu. Itu pantulan cahaya." Kata kunci "layar mati/nelpon" <= 3 dtk. Tanpa merek, tanpa saran lepas anti-gores/matikan sensor (jangan jadi tutorial); "dekat kamera depan" di bank-ide diganti "di atas layar, biasanya dekat speaker".
- [Rudi -> Putri] Kejutan kedua anti-gores pada 40-60% durasi, kalimat aman K6/K7 saja ("bisa bikin sensor salah baca", gelap terus ATAU tak mau mati). Penutup: pertanyaan terbuka atau janji e-toll (hanya bila Laras sudah riset T-02); jangan janjikan "layar nyala sendiri di saku" (belum diriset) dan jangan "kenapa nyala lagi saat dijauhkan" (sudah dijawab K3).
- [Rudi -> Kiki] Sampul beda dari Kedutan/Cicak: penampang samping kepala + HP di pipi, biru kobalt + aksen oranye, berkas cahaya tipis samar; teks frame 0 "LAYAR MATI PAS NELPON?", thumbnail "BUKAN PANAS PIPI!".

## Ken (manajer) — KEPUTUSAN RAPAT 29 Nov
- Format B, 45–75 dtk (target ±60). Frame 0: Tebe sudah menelepon, HP menempel di pipi, layar MENGGELAP saat itu juga. Kalimat 1 (≤ 12 kata, ≤ 3,5 dtk) memuat "layar" + "nelpon" + "kok": pakai saran Rudi ("Kamu nelpon, layar HP gelap sendiri. Kok HP tahu?").
- Bantah + jawaban ≤ 6 dtk: "Katanya karena panas pipi. Bukan. Itu pantulan cahaya." (K12, K1–K2). JANGAN bilang "panas sama sekali tak berpengaruh".
- Penampang maks 3 langkah: lampu tak terlihat di atas layar (biasanya dekat speaker, "sebagian HP" — K5) → pantulan makin kuat saat pipi mendekat → HP mematikan layar DAN sentuhan supaya pipimu tidak memencet tombol (K3–K4). Kegunaan nyata = pipi tidak menutup telepon / memencet speaker.
- Pertanyaan kedua 40–60%: "Terus, kenapa abis pasang anti-gores layarnya bisa gelap terus?" → K6/K7 (bisa salah baca, dua arah). Satu kalimat batas: tiap HP beda (K8, tanpa merek). Tanpa saran perbaikan.
- Penutup = janji seri satu kalimat ke T-02 (bila Laras meng-VERIFIED K13): "Terus, kartu e-toll nggak ada baterainya, kok bisa dibaca? Itu video berikutnya di seri teknologi." (Cegukan Senin = seri tubuh; T-02 tayang Selasa → jujur.) Tanpa perintah komen/like. Tanpa angka ambang/jarak/persen.

(Putri, Kiki, Dimas: isi bagianmu di bawah.)

## Putri (naskah) — diisi 29 Nov
- Naskah R0: 9 adegan, 130 kata, ±66 dtk. Hook "Kamu nelpon, kok layar HP MATI sendiri?" (7 kata, kata kunci ≤ 3 dtk) → "Katanya karena PANAS pipi. BUKAN. Itu PANTULAN cahaya." (≤ 6 dtk). "Kok HP tahu" pindah ke pembuka penampang (adegan 4). Terus anti-gores di 48% kata. Penutup = kalimat Ken persis (K13, bentuk tanya). Simulasi cek_standar manual: semua batas lulus, KECUALI risiko K3 di bawah.
- [Putri -> Ken/Laras] Sel status K8 di riset.md tertulis "VERIFIED (untuk kasus 2016)" → cek_standar.py membacanya bukan VERIFIED → K3 GAGAL di adegan 8. Mohon ubah sel jadi `VERIFIED` (batasan 2016 sudah di kolom Batasan). Catatan: penutup Ken ±6–7 dtk, lebih dari "≤ 3 dtk" resep; versi pendek bila mau: "Terus, kartu e-toll kok bisa dibaca mesin? Itu video berikutnya."
- [Putri -> Kiki] Frame 0 = layar HP MENGGELAP saat menempel pipi (bukan gambar diam); ukur "PANTULAN" selesai ≤ 6,0 dtk. Berkas cahaya tipis samar, sensor generik di atas layar dekat celah speaker (bukan samping kamera). Candaan utama = adegan 5 gebetan: beri jeda 0,3 dtk untuk wajah lega. Adegan 7 wajib dua arah (gelap terus DAN nggak mau mati), tanpa pantulan anti-gores sebagai sebab; adegan 9 kartu tanpa logo, jangan bocorkan jawaban e-toll.
- [Putri -> Rudi] Deskripsi pendek tanpa daftar sumber (aturan Bos 29 Nov); "sensor proximity" hanya di tag/deskripsi, di narasi "sensor jarak". "Hemat baterai" (K4) dan sensor di bawah layar (K5) dibuang demi durasi; bisa jadi komentar tersemat.

## Kiki (editor) — diisi & paraf 29 Nov
- Suara SEKALI (885 huruf ≈ 460 kredit): 51,8 dtk; "BUKAN" 4,7 dtk, "pantulan" terucap 5,97–6,32 dtk (berkas cahaya + kilat pantul + ping muncul 5,7–6,0 dtk). Render 53,2 dtk · 16,8 MB · cek_mulus LULUS (0 peringatan) · cek_video LULUS. Dunia BARU kobalt-oranye `aset-telepon.js`: teras sore → penampang pipi+HP → konter HP → gerbang tol (siap dipakai ulang T-02). Frame 0: HP bergerak ke pipi, layar padam di 0,17 dtk + "LAYAR MATI PAS NELPON?"; sampul terpisah "BUKAN PANAS PIPI!".
- [Kiki -> Ken/Dimas] Dua arah anti-gores = layar terbelah (40,2–42,6 dtk); anti-gores tidak digambar memantulkan balik. Durasi 53 dtk (bukan ±66): Dakocan bicara lebih cepat; tidak ada yang dipotong.
- [Kiki -> Rudi] Potongan viral terbaik: 24,4–28,8 dtk (gebetan + "TUUT?!") dan 5,5–7,2 dtk (pantulan). Sampul: close-up sisi pipi + berkas pantul + termometer disilang, kobalt (beda dari Kedutan ungu & Cicak tosca).
- [Kiki -> Laras] T-02 e-toll: set gerbang tol + kartu generik sudah ada; mohon pastikan klaim "tanpa baterai" diriset sebelum naskah.
Paraf: Kiki ✔ (hasil akhir dilihat: lembar transisi, zona aman, 30 frame acak, sampul)

## Dimas (QC independen) — diisi 29 Nov
- Hasil: REVISI (ringan, riset saja, tanpa render ulang). SHA final.mp4 260a0f63…b63a072. Rincian di qc.md.
- [Dimas -> Laras] K8 (ultrasonik, 45,7-47,9 dtk) hanya 1 sumber independen (rilis Business Wire + eeNews menyalin rilis yang sama): tambah sumber independen.
- [Dimas -> Rudi] unggah.json wajib label AI menyala sebelum terbit. [Dimas -> Kiki] 14-24 dtk HP tidak benar-benar mendekat/menjauh dari pipi (saran video berikut).
Paraf: Dimas — REVISI, belum paraf lulus (QC ulang render yang sama setelah K8 dilengkapi)
