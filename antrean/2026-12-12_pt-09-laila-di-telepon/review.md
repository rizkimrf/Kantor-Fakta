# Review Ken — PT-09 "Semua telepon studio berdering, kabelnya sudah dicabut" (10 Des 2026)
Ringkas: finale Musim 1 — semua telepon berdering walau kabel dicabut, bisikan menyebut nama penyiar lama sampai nama Ratih, telepon merah menjawab "Ini Laila": Penelepon 01.13 ternyata Laila yang menjaga siaran; Nek Ijah mengaku ada di sana malam itu; gantungan radio Upik sama dengan di foto penyiar pertama → "Yang dipilih tahun ini... bukan Kakak."
- `cek_video.py` LULUS (Shorts 86,0 dtk, 18,0 MB) · `cek_mulus.py` LULUS · `cek_standar.py` LULUS · -14,4 LUFS, LRA 3,6.
- Putaran perbaikan (tanpa kredit): 1) kompres ulang 21,3 → 18,0 MB; 2) teks sampul terpotong di tepi → ukuran 86; goresan kursi kini sudah "2026" saat Ratih bilang "tahun ini giliranku" (sebelumnya masih "20").
- Sampul: wajah Ratih takut + "KABELNYA DICABUT · 101,3 FM" — tidak membocorkan Laila, tidak menyesatkan (kabel dicabut memang ada).
- Adegan dicek (0, 9–17, lembar tiap 3 dtk): Ratih hijab marun & headphone merah ✔ · Nek Ijah kebaya cokelat ✔ · log "01.13 LAILA · 10 DES 2019" ✔ · kursi 2026/1998/2005/2012/2019 ✔ · jam 01.13 ✔ · potongan foto "Penyiar pertama: Wiryo" ✔ · radio saku kuning + gantungan ✔ · Penelepon = siluet merah + telepon putar, tidak tampil utuh ✔. Ejaan benar.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih, 10 kata, tanpa bisik, suara mulai ±0,05 dtk. |
| 2 Hook gambar | ✓ | Frame 0 = wajah Ratih dekat + subtitle sejak frame 0 → telepon → kabel putus. |
| 3 Berdiri sendiri | ✓ | Baris 2–3: siapa Ratih, adik hilang 7 th lalu, tahun ini gilirannya. |
| 4 Kejelasan suara | ✓ | H9 LULUS, 0 bisikan; Penelepon [flat]. |
| 5 Pencerita | ✓ | Ratih menuntun; 3 suara (Ratih, Nek Ijah, Penelepon). |
| 6 Taruhan & tanjakan | ✓ | Taruhan ±9 dtk; 4 tingkat; tanpa selingan lucu. |
| 7 Puncak tuntas | ✓ | Penelepon = Laila (dijawab), gantungan = penyiar pertama; penutup 6 kata jelas. |
| 8 Tempo gambar | ✓ | ±30 ganti gambar / 86 dtk (≈ 21/menit); tiap benda disebut punya close-up (telepon, kabel, log, kursi, jam, foto, radio). |
| 9 Teks & suara | ✓ | Subtitle cetakan y 1110 px, chip warna per tokoh, kata kunci oranye, -14,4 LUFS. |
| 10 Kemasan | ✓ | Judul 54 huruf tanpa nomor seri; sampul wajah + 2 kata; komentar tersemat di dalam cerita. |
**Nilai: 10/10 → QC Dimas.**

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 4, 5, 6, 2, 7, 8, 10, 1, 11, 12, 13, 15, 17, 18, 19, 20, 21, 22], `cepat` 1.04, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
20 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "KABEL DICABUT, MASIH BERDERING" (adegan `kabel`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.90 kata/dtk; S1 kalimat 1 = pantangan atau keanehan berangka (<= 12 kata)  — "Semua telepon di studio berdering." (suara asli dipertahankan, 0 kredit)) · `cek_mulus` LULUS · `cek_video` 87.2 dtk | 17.9 MB | audio: ada · -14.00 LUFS.
- Sampul: C1 4 kata · ok C2 y 1000-1287 · ok C3 L 26.3 · ok C4 kontras 24.6 · ok C6 p95 89.4 · ok C5 "KABEL DICABUT,|MASIH *BERDERING*".
- 46 bidikan / 87 dtk ≈ 32 per menit · 48 bidikan: zoom pelan 15%, diam 2, sentak 16, potong keras 98%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Semua telepon di studio berdering. Termasuk yang kabelnya sudah dicabut." (10 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `telepon` bercahaya sampul + judul "KABEL DICABUT, MASIH BERDERING" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Nek Ijah, Penelepon). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 32 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.00 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
