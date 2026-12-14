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

## Gaya visual DNA (14 Des 2026)
Keputusan Bos (chat 14 Des 14.01): cerita & suara ASLI versi yang Bos setujui (git e712ed1) — naskah, urutan, cepat, jeda tidak diubah, 0 kredit ElevenLabs.
Yang diganti hanya visual DNA: sampul "DICATAT SEBELUM MENELEPON" (adegan `logbaru`) = judul pembuka detik 0–3 + bidikan pembuka, noir, subtitle DNA, potong keras,
9 potong tambahan supaya bidikan ≤ 2,5 dtk, ekspresi takut di potongan wajah.
- `cek_mulus` LULUS · `cek_video` 66.5 dtk | 15.6 MB | audio: ada · sampul: C1 3 kata · ok C2 y 1000-1287 · ok C3 L 45.4 · ok C4 kontras 39.4 · ok C6 p95 93.7 · ok C5 "DICATAT SEBELUM|*MENELEPON*".
- 39 bidikan / 66 dtk ≈ 35 per menit.
- Gerbang suara/naskah DNA (S1, S2, S5, S12 di `cek_standar --suntingan`) tidak berlaku: suara & naskah sengaja tidak diubah (keputusan Bos). Rubrik isi cerita tetap nilai versi yang sudah lulus QC Dimas dan disetujui Bos.
