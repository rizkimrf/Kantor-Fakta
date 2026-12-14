# Review Ken — M2-03 "Radio tamu kami pernah dijual adikku yang hilang" (10 Des 2026)
Ringkas: Dodi mencari nomor seri radio si kakek di Lapak Loak (fiktif) — satu iklan, 7 tahun lalu, penjual "laila", foto di meja siaran studio. Nek Ijah menolak melihat radio itu (pamali). Kakek lenyap dari bangku teras: teh masih mengepul, jam tangan tertinggal di 01.13, tanpa jejak kaki. Dua radio menyala sendiri, memutar siaran besok malam dengan suara Ratih.
- `cek_video.py` LULUS (Shorts 68,2 dtk, 16,8 MB) · `cek_mulus.py` LULUS (putaran 0) · `cek_standar.py` LULUS (156 kata, tempo 2,29) · -14,3 LUFS, LRA 3,3 · 1080x1920 30 fps, cropdetect 2044/2044 penuh, tanpa hening.
- Sebelum render (tanpa kredit): adegan pertama diganti dari layar laptop ke wajah Ratih (rubrik 2); 3 adegan > 6 dtk dipotong (radio di iklan, radio yang ditolak Nek Ijah, close-up radio Upik saat siaran besok).
- Sampul: wajah Dodi takut + "AKUN LAILA · 101,3 FM" — sesuai isi, tidak membocorkan puncak.
- Adegan dicek: Ratih hijab marun + headphone ✔ · Dodi kacamata kotak + hoodie ✔ · Nek Ijah kebaya + sanggul ✔ · layar LAPAK LOAK (merek fiktif) ✔ · foto iklan + stempel 10 12 2019 ✔ · satu gelas teh di bangku teras (tidak ada deretan gelas, A2 aman) ✔ · jam tangan 01.13 ✔ · teras tanpa jejak ✔. Tanpa hantu tampil, tanpa tulisan rusak.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih, 9 kata, tanpa bisik, suara mulai ±0,05 dtk. |
| 2 Hook gambar | ✓ | Frame 0 wajah Ratih + teks besar → layar Lapak Loak di kata "adikku". |
| 3 Berdiri sendiri | ✓ | Baris 2 rekap (kakek, radio kembar, nomor seri sama); baris 7 menjelaskan Laila. |
| 4 Kejelasan suara | ✓ | H9 LULUS, 0 bisikan. |
| 5 Pencerita | ✓ | Ratih menuntun; 3 suara (Ratih, Dodi, Nek Ijah). |
| 6 Taruhan & tanjakan | ✓ | Taruhan detik 0; tingkat: iklan akun Laila → kakek lenyap, jam 01.13, tanpa jejak → radio menyala sendiri. Tanpa selingan lucu. |
| 7 Puncak tuntas | ✓ | Radio memutar siaran besok malam, penyiarnya Ratih; penutup 5 kata jelas. |
| 8 Tempo gambar | ✓ | 25 adegan / 68 dtk ≈ 22/mnt; benda disebut punya close-up (radio, laptop, foto iklan, teh, jam tangan, teras). |
| 9 Teks & suara | ✓ | Subtitle zona cetakan y 1110, chip per tokoh, -14,3 LUFS. |
| 10 Kemasan | ✓ | Judul 48 huruf tanpa nomor seri; sampul wajah + 2 kata; komentar tersemat di dalam cerita. |
**Nilai: 10/10 → QC Dimas.**

## Revisi setelah QC Dimas (REVISI ke-1)
- 33,3–41,7 dtk: adegan baru `nekpaling` (Nek Ijah membelakangi kamera) di kata "memalingkan" → `duaradio` di "padahal" → close-up tangan gemetar `nektangan` di "Tangannya" (≥ 1,2 dtk).
- 59,7–61,1 dtk: "Suaraku sendiri" kini dorong ke satu radio kembar yang menyala (`radiokembar`), bukan radio berlatar luar. Radio kembar diberi antena seperti radio Upik.
- Render baru: cek_video LULUS (68,2 dtk, 16,7 MB) · cek_mulus LULUS · -14,3 LUFS · SHA256 d7430d8b…969d. Rubrik tetap 10/10 → QC ulang Dimas.
- Keputusan Ken atas catatan QC ulang: "kenop samping" di radio UPIK = gantungan kentongan berbenang merah (kanon E02/E12); radio TAMU benangnya putus tanpa gantungan (II 2). Itu pembeda yang disengaja, bukan pelanggaran "kembar" (nomor seri, bentuk, goresan, antena sama). QC ulang Dimas: PASS.

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15], `cepat` 1.0, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
20 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "PENJUALNYA ADIKKU" (adegan `lapak`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.76 kata/dtk) · `cek_mulus` LULUS · `cek_video` 79.1 dtk | 17.7 MB | audio: ada · -14.00 LUFS.
- Sampul: C1 2 kata · ok C2 y 1000-1365 · ok C3 L 35.2 · ok C4 kontras 36.1 · ok C6 p95 94.1 · ok C5 "PENJUALNYA|*ADIKKU*".
- 41 bidikan / 79 dtk ≈ 31 per menit · 44 bidikan: zoom pelan 20%, diam 1, sentak 16, potong keras 98%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Radio kakek itu pernah dijual adikku, tujuh tahun lalu." (9 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `lapak` bercahaya sampul + judul "PENJUALNYA ADIKKU" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Dodi, Nek Ijah). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 31 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.00 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
