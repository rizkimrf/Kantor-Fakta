# Review Ken — M2-04 "Penelepon Banjarmasin tahu siaran yang belum kami putar" (Jum 11 Des 2026)
Ringkas: Dodi menulis nama Bu Ina (Banjarmasin, rumah lanting) di buku log dari siaran "besok". Malam 12 Des, 01.13, HP Dodi berdering: Bu Ina mendengar namanya dipanggil di siaran yang belum pernah diputar. Tanggal file rekaman radio Upik = hari ini. Dua radio menyala lagi; suara Ratih dari besok malam terputus: "Malam ini aku akan—".
- `cek_video.py` LULUS (Shorts 66,5 dtk, 17,5 MB) · `cek_mulus.py` LULUS (putaran 0, 14 transisi) · `cek_standar.py` LULUS · -13,9 LUFS · SHA256 95d3165e4e5e3eb1…
- Sampul: wajah Dodi takut + "TELEPON BESOK · 101,3 FM" — sesuai isi, tidak membocorkan puncak.
- Adegan dicek (12, 33, 47, 61 dtk + sampul): telepon merah studio ✔ · buku log "01.13 Bu Ina, rumah lanting, tepi Sungai Martapura", garis bawah ✔ · radio kuning Upik menyala + gantungan kentongan ✔ · Dodi kacamata kotak ✔. Tanpa hantu tampil, tanpa tulisan rusak, aplikasi HP fiktif (KABARIN).

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih, 10 kata, tanpa bisik. |
| 2 Hook gambar | ✓ | Frame 0 wajah Ratih takut + teks sejak frame 0 (Kiki). |
| 3 Berdiri sendiri | ✓ | Baris 2–3 rekap dua radio kembar & siaran besok. |
| 4 Kejelasan suara | ✓ | H9 LULUS, 0 bisikan; baris Bu Ina dibawakan Ratih (tidak memakai suara Penelepon 01.13). |
| 5 Pencerita | ✓ | Ratih menuntun; 2 suara. |
| 6 Taruhan & tanjakan | ✓ | Nama tercatat → 01.12 → HP berdering 01.13 → siaran belum diputar → tanggal file hari ini → radio menyala. Upik tidur = tenang, tidak lucu. |
| 7 Puncak tuntas | ✓ | Siaran besok terbukti sungguhan; penutup terpotong, potong keras ke radio padam. |
| 8 Tempo gambar | ✓ | 31 ganti gambar / 66,5 dtk ≈ 28/mnt; benda disebut punya close-up (buku log, HP, radio, file rekaman, kalender). |
| 9 Teks & suara | ✓ | Subtitle zona cetakan y 1110, chip per tokoh, -13,9 LUFS. |
| 10 Kemasan | ✓ | Judul 55 huruf tanpa nomor seri; sampul wajah + 2 kata; komentar tersemat di dalam cerita. |
**Nilai: 10/10 → QC Dimas.**

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], `cepat` 1.0, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
19 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "DICATAT SEBELUM MENELEPON" (adegan `logbaru`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.96 kata/dtk; S1 kalimat 1 = pantangan atau keanehan berangka (<= 12 kata)  — "Namanya sudah ditulis Dodi di buku log, sebelum teleponnya masuk." (suara asli dipertahankan, 0 kredit)) · `cek_mulus` LULUS · `cek_video` 82.0 dtk | 18.1 MB | audio: ada · -14.00 LUFS.
- Sampul: C1 3 kata · ok C2 y 1000-1287 · ok C3 L 45.4 · ok C4 kontras 39.4 · ok C6 p95 93.7 · ok C5 "DICATAT SEBELUM|*MENELEPON*".
- 47 bidikan / 82 dtk ≈ 34 per menit · 48 bidikan: zoom pelan 25%, diam 3, sentak 13, potong keras 98%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Namanya sudah ditulis Dodi di buku log, sebelum teleponnya masuk." (10 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `logbaru` bercahaya sampul + judul "DICATAT SEBELUM MENELEPON" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 2 suara (Ratih, Dodi). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 34 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.00 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
