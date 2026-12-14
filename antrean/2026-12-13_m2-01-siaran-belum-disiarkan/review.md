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

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], `cepat` 1.0, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
18 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "3 DETIK LEBIH DULU" (adegan `radioupik`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.82 kata/dtk; S1 kalimat 1 = pantangan atau keanehan berangka (<= 12 kata)  — "Radio saku Upik memutar suaraku." (suara asli dipertahankan, 0 kredit)) · `cek_mulus` LULUS · `cek_video` 62.1 dtk | 15.1 MB | audio: ada · -14.00 LUFS.
- Sampul: C1 4 kata · ok C2 y 980-1400 · ok C3 L 26.3 · ok C4 kontras 31.8 · ok C6 p95 91.8 · ok C5 "3 DETIK|LEBIH *DULU*".
- 33 bidikan / 62 dtk ≈ 32 per menit · 35 bidikan: zoom pelan 9%, diam 2, sentak 15, potong keras 100%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Radio saku Upik memutar suaraku. Kalimat yang belum kuucapkan." (9 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `radioupik` bercahaya sampul + judul "3 DETIK LEBIH DULU" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Upik, Dodi). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 32 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.00 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
