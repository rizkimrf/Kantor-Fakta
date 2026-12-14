# Review Ken — M2-01 "Radio anak ini memutar suaraku sebelum aku bicara" (10 Des 2026)
Ringkas: pembuka Musim 2 — jam akhirnya jalan lewat 01.13; radio saku Upik mengucapkan kalimat Ratih tiga detik sebelum Ratih; Dodi membuktikan di laptop; radio meramal telepon berdering lalu tetap bicara saat Ratih diam: "Dan malam ini, studio kedatangan tamu." Tiga ketukan dari pintu yang sudah dikunci.
- `cek_video.py` LULUS (Shorts 61,4 dtk, 15,2 MB) · `cek_mulus.py` LULUS · `cek_standar.py` LULUS (tempo 2,46 kata/dtk) · -14,2 LUFS, LRA 2,5.
- Putaran perbaikan (tanpa kredit): 1) celah narasi 1,4 dtk & tempo 2,18 → padatkan_narasi + cepat 1,27; 2) **adegan wedang jahe menampilkan 5 gelas = menyentuh telur abadi A2** → diganti wajah Nek Ijah tersenyum di studio; teks sampul diperkecil (terpotong di tepi).
- Sampul: wajah Upik kaget + radio kuning + "SUARAKU SENDIRI · 101,3 FM" — sesuai isi.
- Adegan dicek: Ratih ✔ · Upik pita merah + radio kuning ✔ · Dodi kacamata kotak + hoodie abu + laptop ✔ · layar rekaman "REKAMAN · 01.13 · 11-12-2026" ✔ · jam bergerak lewat 01.13 ✔ · pintu STUDIO ✔. Tidak ada gelas/kursi kelima. Tanpa hantu tampil.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih, 9 kata, tanpa bisik, suara mulai ±0,05 dtk. |
| 2 Hook gambar | ✓ | Frame 0 wajah Ratih + subtitle → close-up radio saku. |
| 3 Berdiri sendiri | ✓ | Baris 2: siapa Ratih + rekap satu kalimat yang ganjil. |
| 4 Kejelasan suara | ✓ | H9 LULUS, 0 bisikan. |
| 5 Pencerita | ✓ | Ratih menuntun; 3 suara (Ratih, Upik, Dodi). |
| 6 Taruhan & tanjakan | ✓ | Taruhan sejak kalimat 1; 3 tingkat (kalimat → peristiwa → bicara sendiri); momen hangat Nek Ijah ±12 dtk, sebelum tanjakan. |
| 7 Puncak tuntas | ✓ | Ramalan radio terbukti (ketukan datang); penutup 6 kata jelas. |
| 8 Tempo gambar | ✓ | ±20 ganti gambar / 61 dtk; tiap benda disebut punya close-up (radio, telepon, jam, laptop, pintu). |
| 9 Teks & suara | ✓ | Subtitle zona aman cetakan, chip warna per tokoh, -14,2 LUFS. |
| 10 Kemasan | ✓ | Judul 49 huruf tanpa nomor seri; sampul wajah + 2 kata; komentar tersemat di dalam cerita. |
**Nilai: 10/10 → QC Dimas.**

## Revisi setelah QC Dimas (REVISI ke-1)
Baris 3 kini "Malam ini jam dinding jalan terus. Lewat satu tiga belas, nggak berhenti lagi." (tidak bertabrakan dgn PT-07); tanggal rekaman 12-12-2026; layar laptop = dua gelombang RADIO UPIK/RATIH +3 DETIK (adegan baru `rekamandua`); close-up satu gelas jahe (`jahesatu`). Render baru 60,9 dtk, cek_mulus/cek_video/cek_standar LULUS, -14,3 LUFS. Rubrik tetap 10/10. QC ulang Dimas: PASS.

## Gaya visual DNA (14 Des 2026)
Keputusan Bos (chat 14 Des 14.01): cerita & suara ASLI versi yang Bos setujui (git e712ed1) — naskah, urutan, cepat, jeda tidak diubah, 0 kredit ElevenLabs.
Yang diganti hanya visual DNA: sampul "3 DETIK LEBIH DULU" (adegan `radioupik`) = judul pembuka detik 0–3 + bidikan pembuka, noir, subtitle DNA, potong keras,
14 potong tambahan supaya bidikan ≤ 2,5 dtk, ekspresi takut di potongan wajah.
- `cek_mulus` LULUS · `cek_video` 60.9 dtk | 13.6 MB | audio: ada · sampul: C1 4 kata · ok C2 y 980-1400 · ok C3 L 26.3 · ok C4 kontras 31.8 · ok C6 p95 91.8 · ok C5 "3 DETIK|LEBIH *DULU*".
- 35 bidikan / 61 dtk ≈ 34 per menit.
- Gerbang suara/naskah DNA (S1, S2, S5, S12 di `cek_standar --suntingan`) tidak berlaku: suara & naskah sengaja tidak diubah (keputusan Bos). Rubrik isi cerita tetap nilai versi yang sudah lulus QC Dimas dan disetujui Bos.
