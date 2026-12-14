KEPUTUSAN: PASS — bersyarat: pengecualian C6 tertulis dari Bos + judul unggah.json diganti
SHA256: e9503d8c8cee5d2fcc8fe515289e1d790e8020e2b3f9a07425c7ee93c1a05001 (render visual DNA 14 Des, ±14.3x–15.4x; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 16.10 · versi "pakai versi ini, ganti gaya visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu, 14 Des 15.48–16.10):** cek_mulus LULUS (63,3 dtk, 21 transisi) · cek_video LULUS (15,1 MB, audio ada) · sampul.py GAGAL hanya C6 p95 78,8 (= pengecualian yang diajukan ke Bos; C1 3 kata, C2 y 1000–1357, C3 31,2, C4 25,3, C5 "YANG *HILANG*|MENELEPON" ok) · `git diff e712ed1` naskah_suara.txt & narasi.mp3 KOSONG, `cepat`/`jeda` sama, susun_ulang `visual_saja` urutan baris 0..n utuh → cerita & suara = versi yang Bos setujui · dilihat: lembar frame tiap 2 dtk, 3 dtk pertama (4 fps), thumbnail.png, potongan wajah di detik yang dicurigai. Gerbang audio/naskah DNA (S1, S2, S5, S12 `cek_standar --suntingan`) GAGAL by design = keputusan Bos 14 Des 14.01, bukan temuan.
**Judul YouTube:** "Adikku pergi 7 tahun lalu supaya aku selamat" (44 huruf) — jujur (pengakuan ±8–11 dtk, bukan puncak), tidak mengulang kata sampul; unggah.json MASIH "Telepon merah berdering sendiri, suaranya Laila" → Ken ganti sebelum diajukan.
**Temuan wajib (detik):**
1. Tidak ada temuan render. Syarat: C6 disetujui Bos secara tertulis (catat di status.json) & judul unggah.json diganti.
**Catatan:** Bidikan pembuka = telepon merah seperti sampul (di sampul lebih pucat — itu sebab C6) ✓; judul tidak menutupi telepon. Upik tidur tersenyum ±40–53 dtk (`upikpeluk`) = sesuai naskah, pengecualian Bos → temuan putaran 4 GUGUR. Nek Ijah tersenyum ±12–14 dtk ("Minum dulu, Ratih…", tegang 0,1, sesudah pengakuan) = jeda hangat; sarankan `takut`/sedih bila file dibuka lagi. Upik & Nek takut di tanjakan ✓. Tidak ada telur ditunjuk / tulisan aneh.

## Riwayat QC

### QC sebelumnya (render sebelum visual DNA 14 Des)
KEPUTUSAN: REVISI
SHA256: 089c3564ded5cd47c0cd2536326d4c73d3c560140c5d2307fb1ec52e9546d8a7 (render perbaikan 14 Des putaran 4, 13.41; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 4 · fiksi Pendengar Terakhir II 7/9, tanpa klaim fakta
**ESKALASI KE BOS:** REVISI ke-4 berturut-turut untuk video ini (susun ulang DNA 14 Des: lebih lama, putaran 2, 3, 4). Cacat tiap putaran kecil & 0 kredit, tetapi wajah tersenyum di kasus muncul lagi dari aset lain; Bos memutuskan: perbaiki aset `upikpeluk` sekali lagi ATAU terima apa adanya.
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (78,7 dtk, 28 transisi) · cek_standar --suntingan LULUS (S1 SARAN, S2, S4 telepon tajam, S5 1,0, S6, S12 2 hantaman, S13 43 bidikan zoom 16%/diam 3/sentak 13/potong keras 98%/noir, C5, D1 78,7, D2 1,84) · cek_video LULUS (17,6 MB) · sampul.py GAGAL hanya C6 p95 78,8 < 80 (C1 3 kata, C2 y 1000–1357, C3 32,7, C4 26,2, C5 ok). Dilihat: lembar 2 dtk (8x6), 8,8–11 & 18,8–21 dtk per 0,25 dtk, potongan wajah 9,3/10,5 dtk, wajah Upik 52,5 & 63,5 dtk (diperbesar & diputar tegak).
**Temuan wajib putaran 3 — BERES:** 9,0–10,8 dtk ("Aku yang menggantikan") Ratih & Dodi takut ✓ · 19,0–20,8 dtk ("putus… lewat siaran yang") Upik takut ✓.
**Temuan wajib (Kiki, 0 kredit):**
1. **50,5–54,3 dtk dan 62,5–65,1 dtk (bidikan `upikpeluk`, "Upik tidur di bangku warung, memeluk radionya" & "…empat belas. Malam ini"):** Upik tidur TERSENYUM (mata terpejam, mulut ◡) tepat di tanjakan menuju hilangnya Upik — melanggar DNA "di dalam kasus tidak ada wajah kartun tersenyum". `eks {upik: takut}` sudah terisi di keempat potongan tetapi tidak berpengaruh: `studio-aset/cetakan-horor/cetakan.html` baris 965 menggambar `upikp` dengan `B.anak('tidur')` yang mulutnya tetap senyum. Perbaikan: buat varian tidur gelisah khusus `upikpeluk` (alis berkerut, mulut datar/sedikit terbuka; `upiktidur` PT-02 jangan diubah), render ulang. Cacat ini sudah ada di render putaran 2–3 dan terlewat olehku — bukan regresi Kiki. Perhatian: naskah M2-09 juga memakai `upikpeluk`.
**Sampul C6 & judul:** C6 78,8 diajukan sebagai PENGECUALIAN keputusan Bos (bukan temuan render). Judul "Adikku pergi 7 tahun lalu supaya aku selamat" akan dipasang Ken di unggah.json saat menerapkan (kini masih judul lama) — wajib sebelum diajukan.
**Rubrik 10/10:** 1–5, 7–9 ✓ · 6 ✗ (tanjakan rusak oleh senyum Upik tidur) · 10 menunggu C6 Bos & judul Ken. **Rubrik no. 5:** Ratih 115/145 kata = 79%, ada Penelepon & Nek Ijah — PENGECUALIAN keputusan Bos.


### QC 14 Des putaran 3
KEPUTUSAN: REVISI
SHA256: 084c7e084e28ebe8c7bf973102ed76c2029b8c6cff686ee2f643e975dfd7f961 (render perbaikan 14 Des putaran 3; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 3 · fiksi Pendengar Terakhir II 7/9, tanpa klaim fakta
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (78,7 dtk, 28 transisi; frame dobel 70,37 dtk hilang) · cek_standar --suntingan LULUS (S1 SARAN, S2, S4 telepon tajam, S5 1,0, S6, S12 2 hantaman, S13 43 bidikan zoom 16%/diam 3/sentak 13/potong keras 98%/noir, C5, D1 78,7, D2 1,84) · cek_video LULUS (17,6 MB) · **sampul.py GAGAL hanya C6 p95 78,8 < 80** (C1 3 kata, C2 y 1000–1357, C3 32,7, C4 26,2, C5 ok). Dilihat: lembar 1/4 dtk, 0–2,9 dtk, 8–10,2, 17,3–20,5, 70,30–73 dtk per frame, thumbnail.png.
**Naskah vs e712ed1:** hanya selingan Nek Ijah "Minum dulu…" dibuang (baik); puncak tidak bocor, tuntas.
**Perbaikan putaran 2:** kilat putih mulai 70,33 dtk (1 frame sebelum potong keras 70,36) dan berlanjut di bidikan Ratih & Dodi; "Upik!" 70,41 dtk — hantaman kini satu kesatuan, tidak patah ✓. Judul baru "Adikku pergi 7 tahun lalu supaya aku selamat" (44 huruf): jujur, tidak mengulang kata sampul, puncak tidak bocor ✓ — TETAPI `unggah.json` masih "Telepon merah berdering sendiri, suaranya Laila"; wajib diganti Ken sebelum diajukan ke Bos (paket_unggah.md juga).
**Sampul C6:** satu-satunya gerbang gagal; teks putih besar ada, telepon pucat salmon. Diterima sebagai PENGECUALIAN HANYA bila Bos menyetujuinya secara tertulis (bukan keputusan QC/Ken) — catat di status.json.
**Temuan wajib (Kiki, 0 kredit):**
1. **9,0–10,8 dtk ("Aku yang menggantikan", bidikan `lebar`):** Ratih tersenyum tipis, Dodi datar — di dalam kasus (DNA: tidak ada wajah kartun tersenyum). Penyebab: `linimasa.json` baris 1 potongan kata 6 `lebar` tanpa `eks` → isi `{ratih: takut, dodi: takut}`. (Putaran 2 kutulis sebagai catatan; kunaikkan menjadi wajib karena aturan & penyebabnya sama dengan temuan PT-09 yang sudah diperbaiki.)
2. **19,0–20,8 dtk ("putus… lewat siaran yang", `upik`):** potongan baris 3 kata 5 tanpa `eks` → Upik kembali ke wajah datar/senyum kecil sesudah takut di 17–19 dtk. Isi `eks {upik: takut}`; render ulang.
**Rubrik 10/10 (dinilai ulang):** 1–8 ✓ · 9 ✓ · 10 ✗ sampai judul unggah.json diganti & C6 diputus Bos; tanjakan (no. 6) cacat ringan oleh wajah tersenyum. **Rubrik no. 5:** Ratih 115/145 kata = 79%, ada Penelepon & Nek Ijah — PENGECUALIAN keputusan Bos.

### QC 14 Des putaran sebelumnya
KEPUTUSAN: REVISI
SHA256: 87f079a019d61e63b1dcbbf6d5880d2b8d9a34d4e0a3c1b4f32ea950ec0f41cc (render susun ulang DNA 14 Des putaran 2, 09.33; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 2 · fiksi Pendengar Terakhir II 7/9, tanpa klaim fakta
**Bukti (dijalankan Dimas sendiri, satu per satu):** **cek_mulus TIDAK LULUS: "gerak tersendat (frame dobel) di 70,37 dtk"** (78,7 dtk, 28 transisi; ulang 2x hasil sama; log render juga GAGAL tapi skrip tetap menulis "selesai v2") · cek_standar --suntingan LULUS (S1 SARAN, S2, S4 telepon tajam, S5 1,0, S6, S12 2 hantaman, S13 43 bidikan zoom 16%/diam 3/sentak 13/potong keras 98%/noir, C5, D1 78,7, D2 1,84) · cek_video LULUS (17,5 MB) · **sampul.py GAGAL: C6 p95 78,8 < 80** (C1 3 kata, C2 y 1000–1357, C3 32,7, C4 26,2, C5 ok). Dilihat: lembar 1/4 dtk, 0–3 dtk @4 fps, 62–78,7 @2 fps, 69,4–71,4 @10 fps, 70,2–70,57 per frame, thumbnail.png.
**Naskah vs e712ed1:** sama persis kecuali selingan Nek Ijah "Minum dulu…" dibuang (baik). Pembuka telepon merah, "Bangku warung itu kosong…" kembali di akhir sesudah "Upik!" → puncak tidak bocor, tuntas (rubrik 7 ✓). Temuan putaran 1 no. 1 BERES.
**Judul baru "Adikku hilang 7 tahun lalu supaya aku selamat" (45 huruf):** jujur (baris 3 naskah), tidak membocorkan puncak (Upik hilang) — TETAPI mengulang kata sampul "HILANG" (aturan sampul no. 7). Usul: "Adikku pergi 7 tahun lalu supaya aku selamat" atau "Tujuh tahun kucari, ternyata adikku pergi supaya aku selamat". unggah.json masih judul lama "Telepon merah berdering sendiri, suaranya Laila" — samakan.
**Temuan wajib (Kiki/Ken, 0 kredit):**
1. 70,30–70,37 dtk: potong keras jam "…dua belas" → Ratih & Dodi "Upik!" — 2 frame bidikan Ratih/Dodi tampil normal, baru kilat putih hantaman mulai di frame ke-3 (frame dobel/patah tepat di hantaman). Mulai kilat tepat di frame pertama bidikan (atau potong keras tanpa jeda 2 frame), render ulang; cek_mulus harus LULUS.
2. Sampul C6 78,8: teks putih besar ada, tetapi telepon pucat salmon (beda dari merah pekat di video). Karena render ulang sudah wajib, naikkan p95 lewat setel_sampul (telepon lebih terang/teks sedikit lebih besar) sebelum render — 0 kredit. Penilaianku: C6 LAYAK diajukan ke Bos sebagai pengecualian bila penyetelan gagal (maksud aturan "ada putih" terpenuhi secara visual), tetapi jangan dipakai bila bisa diperbaiki.
3. Ganti judul (lihat atas) + perbarui unggah.json/paket_unggah.md.
**Catatan:** ±8 dtk Ratih & Dodi kecil tampak tersenyum tipis saat "Aku yang menggantikan" — pertimbangkan eks takut. Rubrik no. 5: Ratih 115/145 kata = 79%, ada Penelepon & Nek Ijah — PENGECUALIAN, keputusan Bos. Rubrik lain 10/10 kecuali no. 9/10 tertahan temuan 1–3.

### QC lebih lama
KEPUTUSAN: REVISI
SHA256: 55b4b0a58ca483bb90592447d61009edd52a71fd373ff5c61efd6d47aa2f15ab (render susun ulang DNA 14 Des; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · fiksi Pendengar Terakhir II 7/9; isi, suara & fakta tidak berubah dari QC lama
**Bukti (dijalankan Dimas sendiri, 14 Des):** cek_mulus LULUS (78,3 dtk, 26 transisi) · cek_standar --suntingan LULUS (S1 SARAN "Bangku warung itu kosong.", S2 ok, S4 bangkuradio tajam, S5 1,0, S6, S12 1 hantaman, S13 43 bidikan zoom 19%/potong keras 98%, C5, D1 78,3, D2 1,85) · cek_video LULUS · sampul.py LULUS (C1 2 kata, C3 29,0, C4 25,7, C6 89,8, C5).
**Naskah baru vs e712ed1:** baris PENUTUP lama ("Bangku warung itu kosong. Radio kuning Upik masih menyala.") dipindah menjadi kalimat 1; selingan Nek Ijah "Minum dulu" dibuang (baik). Masalah: kalimat penutup itu adalah PUNCAK bagian ini (Upik hilang 01.12, alur II 7). Kini puncak bocor di detik 0, dan diulang oleh sampul/judul pembuka "BANGKUNYA KOSONG"; akhir video tinggal "Upik!" di atas jam lalu kartu studio — bangku kosong tidak muncul lagi, sehingga puncak tidak tuntas di akhir (rubrik no. 7). Bertentangan dengan aturan "jangan bocorkan puncak di kalimat 1" dan sampul "tidak membocorkan puncak".
**Sampul:** radio kuning menyala + sarung di bangku warung — ada di video, jujur, tidak menunjuk A1–A5; tetapi isinya = puncak. Judul "Telepon merah berdering sendiri, suaranya Laila" (47 huruf) jujur, tidak mengulang kata sampul.
**Temuan wajib (Ken/Kiki, 0 kredit):**
1. Kembalikan "Bangku warung itu kosong. Radio kuning Upik masih menyala." ke akhir (sesudah "Upik!", dengan hening + hantaman). Buka dengan "Telepon merah studio berdering sendiri. Suaranya adikku yang hilang." (9 kata, keanehan) dengan ancaman telepon merah di frame 0.
2. Sampul & judul pembuka baru (C5) dari kejanggalan pembuka, mis. telepon merah berdering tanpa orang — teks 2–4 kata yang tidak mengulang kata judul YouTube (judul lalu perlu disesuaikan, mis. dibuka "Suara adikku yang hilang…"). Bila Bos sengaja memilih pembuka "kilas maju", tulis keputusan itu di status.json; Dimas akan menilai ulang dengan catatan tersebut.
**Catatan:** Nek Ijah tersenyum (±60 dtk) & Ratih/Dodi kecil tersenyum (±12 dtk) — pertimbangkan eks takut; periksa bug eks pecah_bidikan.
**Rubrik no. 5:** Ratih 115/145 kata = 79%, ada Penelepon & Nek Ijah — PENGECUALIAN, keputusan Bos.

## Riwayat QC versi lama (e712ed1)

KEPUTUSAN: PASS
SHA256: de3bbdec1596a0f92d56516f40072a9a083aa695fd5bca72fd43304080e14694 (render ulang 12 Des 12.25; render ulang lagi = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 23 hari) · QC ulang Dimas 12 Des 2026 · fiksi Pendengar Terakhir II 7/9, tanpa klaim fakta
## QC ulang putaran 1 (render lama 6f0b22d8…b534 = REVISI 9/10; temuan 1–2 + 2 catatan kecil)
Bukti (dicek sendiri): cek_video LULUS (63,3 dtk, 16,5 MB) · cek_mulus LULUS (6 transisi) · cek_standar LULUS · 1080x1920 30 fps · cropdetect 1080:1920:0:0 di 1897/1897 sampel · black/freeze bersih · -14,1 LUFS, LRA 4,1 · audio tidak disuarakan ulang; waktu_kata = naskah_suara 152/152 kata. Frame: 0; 4,2; 4,8; 5,3; 16,3; 17; 18; 19,3; 21,6; 22,3; 23; 37,5; 39; 39,6 + lembar tiap 2,5 dtk.
| Temuan lama | Status | Bukti |
|---|---|---|
| 1 Subtitle menutupi telepon | BERES | 4,2–5,4 & 21,5–23,1 dtk: telepon merah utuh (gagang, dial, lampu) di atas kotak subtitle; chip PENELEPON pink terbaca di latar gelap |
| 2 II-E06 belum dibayar | BERES | data/easter_egg.json II-E06 status "dibayar", dibayar_di 2026-12-16_m2-07-yang-menggantikan |
| Catatan ON AIR fasad | BERES | 17–19,3 dtk papan fasad kantor pos padam; 37,5 dtk papan studio redup → 39,6 dtk menyala saat "kunyalakan" |
| Catatan Upik tersenyum | BERES | 16,3–19,3 dtk "Tahun ini Upik" Upik takut, tidak tersenyum |
RUBRIK 10/10: 1 ✓ Ratih 9 kata mulai 0,1 · 2 ✓ wajah Ratih kaget + telepon berdering, teks frame 0 · 3 ✓ · 4 ✓ H9 · 5 ✓ 3 suara · 6 ✓ taruhan 16,2 dtk, tanjakan rencana→L→ON AIR→kalender 14→jam · 7 ✓ "Upik!" → bangku kosong + radio kuning · 8 ✓ ±28 ganti/mnt, close-up tiap benda · 9 ✓ subtitle zona cetakan tidak menutupi benda, chip per tokoh, -14,1 LUFS · 10 ✓ judul 47 huruf, sampul wajah Ratih + LAILA MENELEPON, komentar di dunia cerita. Nilai 10/10.
Kerusakan baru: tidak ada (lembar penuh 0–63 dtk; meja naik tidak memotong tokoh/benda lain, tanpa glitch/bingkai hitam). Kanon & easter egg tetap (II-E04 & II-E06 dibayar, II-E07 "W" tertanam tak disebut). Aman iklan ✓; SUARA PUBLIK ✓; untuk_anak false; label_ai true.
Catatan kecil (tidak menghalangi): aset_manifest.md belum ada (Ken).
CQS (diagnostik, BUKAN syarat lulus): akurasi/kanon 19/20 · ide 14/15 · naskah 22/25 · visual 19/20 · kemasan 14/15 · teknis 5/5.
