KEPUTUSAN: PASS
SHA256: fe8266c5a4208e44421a60b68547676c97dc151510266b194c24a846e83aa80e (render visual DNA 14 Des + eks tegang Ken, 17.43; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 17.54 · versi "pakai versi ini, ganti gaya visual DNA" (Bos 14 Des 14.01) · fiksi, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah · Pendengar Terakhir 9/9
**Bukti (dijalankan Dimas sendiri, satu per satu, 14 Des 17.46–17.54):** cek_mulus LULUS (86,0 dtk, 22 transisi) · cek_video LULUS (18,9 MB, audio ada) · sampul.py LULUS (C1 4 kata, C2 y 1000–1287, C3 26,3, C4 24,6, C6 89,4, C5 "KABEL DICABUT,|MASIH *BERDERING*") · `git diff e712ed1` naskah_suara.txt & narasi.mp3 KOSONG → cerita & suara = versi yang Bos setujui · dilihat: lembar 2 dtk (8x6), 0–3 dtk (4 fps), 57,5–61,5 dtk (2 fps), thumbnail.png. Gerbang S1/S2/S5/S12 `cek_standar --suntingan` gagal by design (Bos 14 Des 14.01), bukan temuan. `eks_tegang_14des.py --cek`: ubah 0 (semua baris tegang sudah takut).
**Judul YouTube (dipasang Ken):** "Bisikan di telepon memanggil nama penyiar, terakhir namaku" — jujur, tidak mengulang kata sampul.
**Temuan lama:** Nek Ijah ±59–60,3 dtk ("…waktu Laila pergi") kini takut/sedih, tanpa senyum ✓ BERES (`linimasa.json` baris 15 eks & kedua potong = `nek: takut`). Ratih 4–7 & 51–53 dtk tetap takut ✓.
**Temuan wajib:** tidak ada.
**Catatan:** lembar 2 dtk: tidak ada wajah tersenyum di seluruh video; bidikan pembuka = colokan & kabel tercabut seperti sampul, judul tidak menutupi kabel; puncak ("Wiryo", "bukan Kakak") tidak bocor di sampul; tidak ada telur A1–A5 ditunjuk, tulisan aneh, atau lompatan. Larut Nek→Ratih ±60,5 dtk = transisi.

## Riwayat QC

### QC visual DNA 14 Des 16.53 (render perbaikan eks 16.36)
KEPUTUSAN: REVISI
SHA256: 4bc82d6d91e27bd02abdadc7de7bf9be75ee714372ae1ac4ee91eb68065424aa (render visual DNA 14 Des + perbaikan eks, 16.36; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 16.53 · versi "pakai versi ini, ganti gaya visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu, 14 Des 16.43–16.53):** cek_mulus LULUS (86,0 dtk, 22 transisi) · cek_video LULUS (18,9 MB, audio ada) · sampul.py LULUS (C1 4 kata, C2 y 1000–1287, C3 26,3, C4 24,6, C6 89,4, C5 "KABEL DICABUT,|MASIH *BERDERING*") · `git diff e712ed1` naskah_suara.txt & narasi.mp3 KOSONG → cerita & suara = versi yang Bos setujui · dilihat: lembar 2 dtk (8x6), 0–3 dtk (4 fps), thumbnail.png, potongan wajah 4–7 · 51–53 · 58,4–60,4 dtk (2–4 fps). Gerbang S1/S2/S5/S12 `cek_standar --suntingan` gagal by design (Bos 14 Des 14.01), bukan temuan.
**Judul YouTube:** "Bisikan di telepon memanggil nama penyiar, terakhir namaku" — jujur, tidak mengulang kata sampul.
**Temuan wajib lama:** (1) Ratih ±4,3–6,5 dtk kini takut ✓ BERES · (2) Ratih ±51,5–52,5 dtk kini takut/sedih ✓ BERES · (3) Nek Ijah ±58,5–60 dtk **BELUM BERES** (lihat bawah).
**Temuan wajib (Kiki, 0 kredit):**
1. **±59,0–60,3 dtk (Nek Ijah: "…waktu Laila pergi", [sad], tegang 0,55):** Nek Ijah masih tersenyum. "Nenek. Nenek ada di sini" (±58,5 dtk) sudah takut, tapi potongan berikut tidak. Sebab: `linimasa.json` baris 15 hanya `eks` induk yang diganti `nek: takut`; `potong[1]` (kata 7, `nekstudio`, `geser`) tidak punya `eks` → jatuh ke bawaan `tenang` (senyum). Perbaikan: tambah `"eks": {"nek": "takut"}` di baris 15 `potong[1]`, render visual ulang. Dasar: kentongan-inti §Visual (tidak ada wajah tersenyum di dalam kasus).
**Catatan:** Judul pembuka 0–3 dtk di atas colokan, kabel tercabut tetap terbaca ✓. Sampul jujur (bidikan pembuka sama), puncak ("Penyiar pertama: Wiryo", "bukan Kakak") tidak bocor, tidak ada telur A1–A5 ditunjuk, tidak ada tulisan aneh/lompatan. Lainnya di lembar 2 dtk: tidak ada wajah tersenyum lain. Saran untuk Kiki: periksa semua `potong` yang memakai adegan tokoh tanpa `eks` (bawaan `tenang`). REVISI ke-2 berturut-turut untuk versi visual DNA.

### QC visual DNA 14 Des 16.10 (render sebelum perbaikan eks)
KEPUTUSAN: REVISI
SHA256: 2bbd450345b80c60765e859566345952c59cd15a03907b32608cecdcfe70ccc7 (render visual DNA 14 Des, ±14.3x–15.4x; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 16.10 · versi "pakai versi ini, ganti gaya visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu, 14 Des 15.48–16.10):** cek_mulus LULUS (86,0 dtk, 22 transisi) · cek_video LULUS (18,9 MB, audio ada) · sampul.py LULUS (C1 4 kata, C2 y 1000–1287, C3 26,3, C4 24,6, C6 89,4, C5 "KABEL DICABUT,|MASIH *BERDERING*") · `git diff e712ed1` naskah_suara.txt & narasi.mp3 KOSONG, `cepat`/`jeda` sama, susun_ulang `visual_saja` urutan baris 0..n utuh → cerita & suara = versi yang Bos setujui · dilihat: lembar frame tiap 2 dtk, 3 dtk pertama (4 fps), thumbnail.png, potongan wajah di detik yang dicurigai. Gerbang audio/naskah DNA (S1, S2, S5, S12 `cek_standar --suntingan`) GAGAL by design = keputusan Bos 14 Des 14.01, bukan temuan.
**Judul YouTube:** "Bisikan di telepon memanggil nama penyiar, terakhir namaku" (58 huruf) — jujur (bisikan menyebut nama satu per satu, lalu namaku ±18–24 dtk), tidak mengulang kata sampul; unggah.json masih judul lama → Ken ganti sebelum diajukan.
**Temuan wajib (detik):**
1. **±4,3–6,5 dtk ("Aku Ratih, penyiar Radio Kentongan. Tujuh tahun lalu…", [nervous]):** Ratih tersenyum tipis di sela kata — `linimasa.json` baris 1 eks `ratih: tenang` (juga di potongan). Ganti `takut`.
2. **±51,5–52,5 dtk ("Tujuh tahun, suaranya nggak berubah sedikit pun", [sad], tegang 0,5):** Ratih tersenyum — baris 14 eks `tenang` (+ potongan). Ganti `takut`/sedih.
3. **±58,5–60 dtk (Nek Ijah: "…Nenek ada di sini waktu Laila pergi", [sad], tegang 0,55):** Nek Ijah tersenyum saat pengakuan — baris 15 eks `nek: tenang`. Ganti `takut`.
4. Dasar: kentongan-inti §Visual "di dalam kasus … tidak ada wajah kartun tersenyum". Eks ini sama dengan e712ed1 (lolos QC lama saya — kekeliruan saya), tetap wajib karena visual kini diaudit ulang. Perbaikan Kiki: 3 kunci eks, render visual ulang, 0 kredit.
**Catatan:** Bidikan pembuka = colokan & kabel tercabut seperti sampul ✓; judul 0–3 dtk di atas benda, tidak menutupi kabel ✓; subtitle aman; puncak ("Penyiar pertama: Wiryo", "bukan Kakak") tidak dibocorkan sampul; tidak ada telur A1–A5 ditunjuk; tidak ada tulisan aneh. Larut ganda Ratih/Nek ±66 dtk = transisi, bukan kedip.

### QC sebelumnya (render sebelum visual DNA 14 Des)
KEPUTUSAN: PASS
SHA256: 19ad0df6028097ac424c9febf44ff2f824216d0bc5bb7c1fa925e7e098388851 (render perbaikan 14 Des putaran 4, 13.18; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 4 · fiksi Pendengar Terakhir 9/9, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (87,2 dtk, 36 transisi) · cek_standar --suntingan LULUS (S1 SARAN suara asli, S2, S4 telepon tajam, S5 1,04, S6, S12 3 hantaman, S13 48 bidikan zoom 15%/diam 2/sentak 16/potong keras 98%/noir, C5, D1 87,2, D2 1,90) · cek_video LULUS (17,9 MB) · sampul.py LULUS (C1 4 kata, C2 y 1000–1287, C3 26,3, C4 24,6, C6 89,4, C5). Dilihat: lembar 2 dtk (8x6), 4,5–10,5 & 49,5–61,5 dtk per 0,5 dtk, potongan wajah 5,5/7/8,5/9,8/50/51,5/53/53,7 dtk. Gelombang (puncak per 10 ms) final.mp4 59,8–61,4 dtk & narasi.mp3 61,55–61,95 dtk.
**Temuan wajib putaran 3 — BERES:** ekor "-na" hilang. Final: ekor "pergi." 60,15–60,28 dtk → hanya latar ±-26 dBFS 60,29–60,78 → "yang" mulai 60,78–60,80 dtk (tanpa letupan). narasi.mp3: hening digital 61,55–61,68, sisa ±-50 dBFS 61,69–61,75 (tak terdengar, tenggelam di bawah latar), "yang" 61,76 — `susun_ulang.json` baris 17 `geser0: 0.1` bekerja, awal "yang" tidak terpotong.
**Wajah:** 5–10 dtk & 49,5–54 dtk Ratih & Dodi takut ✓ · 54–61 dtk Nek Ijah sedih/takut, menangis ✓ · lembar 2 dtk: tidak ada wajah tersenyum di seluruh kasus ✓.
**Temuan wajib:** tidak ada.
**Catatan (tidak menghalangi):** subtitle 60,8 dtk masih huruf kecil "yang dipilih radio ini" — boleh dibiarkan (ikut gaya potongan subtitle), ubah jadi "Yang" hanya bila ada render ulang lain. Sampul/judul tetap setuju (putaran 2).
**Rubrik 10/10:** 1–10 ✓. **Rubrik no. 5 (Ratih satu-satunya narator):** Ratih 108/166 kata = 65%, ada Nek Ijah & Penelepon — PENGECUALIAN keputusan Bos (bukan cacat render).


### QC 14 Des putaran 3
KEPUTUSAN: REVISI
SHA256: 1a8837ae3b98e7bdb5d7f12aed4b34118972f3ff6f043550a15becca27450aa1 (render perbaikan 14 Des putaran 3; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 3 · fiksi Pendengar Terakhir 9/9, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (87,2 dtk, 36 transisi; monoton 21,5 dtk dari log render sebelumnya sudah hilang — kursigores dipecah diam→guncang) · cek_standar --suntingan LULUS (S1 SARAN suara asli, S2, S4 telepon tajam, S5 1,04, S6, S12 3 hantaman, S13 48 bidikan zoom 15%/diam 2/potong keras 98%/noir, C5, D1 87,2, D2 1,90) · cek_video LULUS (17,9 MB) · sampul.py LULUS (C1 4 kata, C2 y 1000–1287, C3 26,3, C4 24,6, C6 89,4, C5). Dilihat: lembar 1/4 dtk, 0–2,9 dtk, 5–10, 21–25, 50–55, 58–61, 65 dtk, thumbnail.png. Gelombang suara diukur di 60,0–61,2 dtk (final.mp4) dan 61,3–61,9 (audio/narasi.mp3), dibandingkan dengan narasi e712ed1.
**Naskah vs e712ed1:** sama dengan putaran 2 kecuali "Karena" dibuang → "yang dipilih radio ini nggak bisa ditolak, Nak." sesudah "Nenek ada di sini waktu Laila pergi." Logika kini utuh (pengakuan → alasan). Temuan 1 putaran 2 BERES di naskah.
**Visual perbaikan:** 4,9–10,2 dtk & 49,4–53,8 dtk Ratih & Dodi takut (bukan senyum) ✓ · 54–61 dtk Nek Ijah sedih/takut, menangis ✓ · 21,2–25,1 dtk kursigores dipecah, tidak monoton ✓. Bingkai 0 = sampul (telepon merah + "KABEL DICABUT, MASIH BERDERING"), jujur ✓.
**Temuan wajib (Kiki, 0 kredit):**
1. **60,64–60,70 dtk (final), tepat sebelum "yang dipilih…":** sisa suku kata akhir "Karena" ("-na") tertinggal ±60–80 ms, puncak ±-7 dBFS (setara suara bicara), muncul dari hening digital lalu putus — terdengar sebagai letupan/potongan kata. Bukti: di narasi.mp3 ada ledakan 61,69–61,76 dtk yang pola peluruhannya identik dengan ekor "Karena" di narasi e712ed1 (79,95–80,37 dtk). Perbaikan: geser titik potong awal baris 13 (NEK IJAH "yang dipilih…") ±0,12 dtk lebih lambat (mulai tepat di "yang", ±61,78 di narasi) atau potong dengan fade 10 ms; render ulang, cek ulang gelombang di titik itu.
**Catatan:** subtitle 60,8 dtk diawali huruf kecil "yang dipilih radio ini" — ubah jadi "Yang" (opsional, ikut render ulang). Sampul/judul tetap setuju (lihat putaran 2).
**Rubrik 10/10 (dinilai ulang):** 1–8 ✓ · 9 ✗ (potongan suara 60,64 dtk) · 10 ✓. **Rubrik no. 5 (Ratih satu-satunya narator):** Ratih 108/166 kata = 65%, ada Nek Ijah & Penelepon — PENGECUALIAN keputusan Bos (bukan cacat render).

### QC 14 Des putaran sebelumnya
KEPUTUSAN: REVISI
SHA256: 921a30e0d5b24cfb7adac6bdc7d7385e60e76114cddbe683a26f329efe32f2e8 (render susun ulang DNA 14 Des putaran 2; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 2 · fiksi Pendengar Terakhir, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, 14 Des putaran 2):** cek_mulus LULUS (87,9 dtk, 37 transisi) · cek_standar --suntingan LULUS (S1 SARAN suara asli, S2 ok, S4 telepon tajam, S5 1,04, S6 label 3 dtk/judul 0–3, S12 3 hantaman, S13 48 bidikan zoom 15%/diam 2/potong keras 98%/noir, C5, D1 87,9, D2 1,90) · cek_video LULUS · sampul.py LULUS (C1 4 kata, C2 y 1000–1287, C3 26,3, C4 24,6, C6 89,4, C5); thumbnail hasil sampul.py identik byte dengan sebelumnya.
**Naskah baru vs e712ed1:** perkenalan Ratih dibuang, "Tujuh tahun lalu, adikku Laila hilang…" dipindah sesudah "Ini Laila" (37,4 dtk) — berdiri sendiri tetap terjaga; kalimat 1 tidak membocorkan puncak (Laila = penelepon; "yang dipilih bukan Kakak"). Tetapi pertanyaan Ratih "Nek tahu dari dulu? Kenapa diam tujuh tahun?" ikut dibuang, sehingga jawaban Nek Ijah "**Karena** yang dipilih radio ini nggak bisa ditolak, Nak." (61,8–66,0 dtk) menggantung tanpa pertanyaan — logika putus.
**Sampul/judul:** telepon merah + kabel tercabut "KABEL DICABUT, MASIH BERDERING" — ada di video 0–4,6 dtk, jujur, bingkai pertama = sampul. Judul "Bisikan di telepon memanggil nama penyiar, terakhir namaku" (58 huruf): jujur (5–21 dtk), tidak mengulang kata sampul, tidak membocorkan puncak. Setuju.
**Temuan wajib (Ken/Kiki, 0 kredit):**
1. 61,8 dtk: kembalikan potongan suara lama "Nek tahu dari dulu? Kenapa diam tujuh tahun?" sebelum "Karena…", ATAU potong kata "Karena" sehingga menjadi "Yang dipilih radio ini nggak bisa ditolak, Nak."
2. 5,1–10,1 dtk ("Di bawah deringnya, ada yang berbisik…") dan 50,3–54,3 dtk (Penelepon "Aku yang jaga siarannya…"): bidikan `lebar` tanpa `eks` → Ratih & Dodi tersenyum di dalam kasus (DNA: tidak ada wajah kartun tersenyum). Beri `eks {ratih: takut, dodi: takut}` atau ganti bidikan (telepon/kabel). 
3. ±58–61 dtk ("Nenek ada di sini waktu Laila pergi" [sad]): Nek Ijah tersenyum tipis (eks `tenang`) → `sedih`/`takut`.
**Catatan:** S1 hanya SARAN (suara asli). Lainnya sesuai QC 10 Des (gantungan E12 terbuka di sini; Penelepon 4 kalimat untuk finale).
**Rubrik no. 5 (Ratih satu-satunya narator):** Ratih 108/167 = 65%, ada Nek Ijah & Penelepon kata — PENGECUALIAN keputusan Bos (bukan cacat render).

### QC lebih lama
KEPUTUSAN: PASS
SHA256: 35479a198cc70774aa662d3aaa73ae87c528093053fc7c3440cb81598d450f12 (PASS hanya untuk render ini; render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 21 hari) · QC Dimas 10 Des 2026, audit pertama · fiksi Pendengar Terakhir 9/9 (finale M1), tanpa klaim fakta
Bukti (dicek sendiri): cek_video LULUS (86,0 dtk, 18,0 MB) · cek_mulus LULUS · cek_standar LULUS (203 kata, H8 20 tag, H9 0 bisik) · 1080x1920 30 fps, 2580 frame · cropdetect 2578/2578 crop=1080:1920 · blackdetect/freezedetect/silencedetect bersih · -14,4 LUFS, LRA 3,7 · suara mulai 0,10 dtk. Frame: 0–3 dtk (4 fps), lembar tiap 3 dtk, 77–86 dtk (2 fps), zoom jam/kursi/latar lebar/radio, sampul. Audio tidak bisa diputar di sesi ini (dinilai dari pengukuran + naskah + linimasa).
| Rubrik | Nilai | Bukti |
|---|---|---|
| 1 Hook suara · 2 Hook gambar | ✓ ✓ | Ratih 10 kata, tanpa bisik, mulai 0,10 dtk · frame 0 wajah Ratih takut + "Semua" besar; 1,4 dtk telepon merah, 2,9 dtk kabel tercabut |
| 3 Berdiri sendiri · 4 Kejelasan | ✓ ✓ | baris 2 siapa Ratih + Laila hilang 7 th; baris 3 taruhan "tahun ini giliranku" · H9 LULUS, Penelepon [flat] |
| 5 Pencerita · 6 Taruhan & tanjakan | ✓ ✓ | Ratih menuntun; 3 suara · taruhan 9,6–12,6 dtk; nama dipanggil → nama Ratih (25 dtk) → "Ini Laila" (39 dtk) → Nek Ijah mengaku → gantungan; tanpa selingan lucu |
| 7 Puncak · 8 Tempo gambar | ✓ ✓ | Penelepon 01.13 = Laila terjawab; penutup 6 kata jelas · 32 adegan/86 dtk ≈ 22/mnt; close-up telepon, kabel, kursi "2026", jam 01.13, foto "Penyiar pertama: Wiryo", radio + gantungan |
| 9 Teks & suara · 10 Kemasan | ✓ ✓ | subtitle mulai ±y 1180, maks 2 baris, chip warna per tokoh, kata kunci oranye, -14,4 LUFS · judul 54 huruf tanpa nomor seri; sampul wajah Ratih + KABELNYA DICABUT; komentar tersemat di dalam cerita |
**RUBRIK 10/10 (dinilai ulang mandiri).** Kanon cocok PT-07 (log 10 DES 2019, senandung → Nek Ijah) & PT-08 (2026, Wiryo, jam berhenti lagi); 01.14 tidak tampil; A1–A5 tidak disinggung/ditampilkan. Hantu hanya siluet merah; tanpa darah; SUARA PUBLIK bersih; "Cerita fiksi…" di semua platform; untuk_anak false; label_ai true; SFX/musik buatan mesin cetakan.
CQS (diagnostik, BUKAN syarat lulus): akurasi/kanon 18/20 · ide 14/15 · naskah 22/25 · visual 17/20 · kemasan 13/15 · teknis 5/5.
Temuan wajib: tidak ada.
Catatan (tidak menghalangi PASS):
1. E13 (radio menyala sendiri, 83,5–84,5 dtk) nyaris tak terbaca: dial sama dengan close-up 72–76 dtk dan subtitle Penelepon masih menutupi bawah radio. Bila ada render ulang: dial berpendar, bingkai tanpa subtitle. (Kiki)
2. Penelepon bicara 4 kalimat (ciri tokoh "satu kalimat per episode") — wajar untuk finale; catat sebagai pengecualian. (Ken)
3. Latar lebar 15–20 dtk: Dodi tersenyum tenang saat "ada yang berbisik" (Standar Mutu 5); kotak subtitle menutupi gagang telepon (39/48/69/81 dtk) — geser objek close-up ke atas di cetakan. (Kiki)
4. E12 praktis sudah dibuka di sini ("gantungan sama di foto penyiar pertama"); II 5 wajib membawa hal baru. aset_manifest.md masih belum ada. (Ken/Putri)
