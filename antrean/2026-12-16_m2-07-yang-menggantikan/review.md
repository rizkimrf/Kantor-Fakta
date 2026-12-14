# Review Ken — M2-07 "Telepon merah berdering sendiri, suaranya Laila" (Pendengar Terakhir II 7/9)
Sab 12 Des 2026. `cek_video.py` LULUS (Shorts 63,3 dtk, 16,4 MB, audio ada) · `cek_mulus.py` LULUS (7 transisi; putaran 2 Kiki) · -14,1 LUFS, LRA 4,1 · SHA256 6f0b22d8…b534.
Dilihat: sampul + bingkai 0,03 · 8 · 20 · 33,4 · 45 · 52 · 57,6 · 61 dtk.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | 10 | Ratih "Telepon merah studio berdering sendiri. Suaranya adikku yang hilang." 9 kata, tanpa bisik, frame 0. |
| 2 Hook gambar | 10 | Adegan 0: wajah Ratih kaget + telepon merah bergetar berdering, teks sejak frame 0. |
| 3 Berdiri sendiri | 10 | Kalimat 1–2 utuh tanpa bagian lain. |
| 4 Kejelasan suara | 10 | H9 LULUS, 0 bisikan; Penelepon `[flat]` + efek telepon, kata jelas. |
| 5 Pencerita | 10 | Ratih menuntun; 3 suara (Ratih, Penelepon/Laila, Nek Ijah). Laila tidak pernah terlihat. |
| 6 Taruhan & tanjakan | 10 | Detik 4–10 suara Laila; taruhan "Tahun ini Upik" < 20 dtk; rencana siaran → goresan L → kalender 14 → jarum 01.12. Momen hangat jahe, tanpa lucu. |
| 7 Puncak tuntas | 10 | "Upik!" + kilat → potong keras ke bangku kosong; "Radio kuning Upik masih menyala." |
| 8 Tempo gambar | 10 | 30 adegan / 63,3 dtk ≈ 28 ganti/menit; close-up telepon, jahe, laptop rencana, goresan L, lampu ON AIR, kentongan, kalender, jam, radio. |
| 9 Teks & suara | 10 | Subtitle y 1110 berlabel tokoh, kata kunci oranye; -14,1 LUFS. |
| 10 Kemasan | 10 | Judul 47 huruf tanpa nomor seri; sampul wajah Ratih + "LAILA MENELEPON" (tidak membocorkan Upik hilang); komentar tersemat dalam cerita. |
**Total 10/10.**

- Tokoh konsisten (Ratih jilbab marun + headphone merah, Dodi kacamata, Upik kuncir + radio kuning bergantungan). Tidak ada tulisan aneh, tanpa darah, hantu tidak tampil.
- Easter egg: bayar II-E06 (goresan L) & II-E04 (kalender sobek sampai 14); tanam II-E07 (W kecil di kentongan teras, tidak ditunjuk).
- Lampu ON AIR studio padam sampai Ratih menyalakannya (sesuai cerita).

## Setelah revisi QC putaran 1 (Ken)
Render baru 63,3 dtk, 16,5 MB, -14,1 LUFS, SHA256 de3bbdec…4694 (menggantikan 6f0b22d8…b534). cek_video & cek_mulus LULUS; bingkai temuan dilihat Ken. Nilai tetap **10/10**. QC ulang Dimas PASS → `menunggu_persetujuan`.

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], `cepat` 1.0, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
19 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "YANG HILANG MENELEPON" (adegan `telepon`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.84 kata/dtk; S1 kalimat 1 = pantangan atau keanehan berangka (<= 12 kata)  — "Telepon merah studio berdering sendiri." (suara asli dipertahankan, 0 kredit)) · `cek_mulus` LULUS · `cek_video` 78.7 dtk | 17.6 MB | audio: ada · -14.10 LUFS.
- Sampul: C1 3 kata · ok C2 y 1000-1357 · ok C3 L 32.7 · ok C4 kontras 26.2 · X C6 p95 78.8 · ok C5 "YANG *HILANG*|MENELEPON".
- 43 bidikan / 79 dtk ≈ 33 per menit · 43 bidikan: zoom pelan 16%, diam 3, sentak 13, potong keras 98%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Telepon merah studio berdering sendiri. Suaranya adikku yang hilang." (9 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `telepon` bercahaya sampul + judul "YANG HILANG MENELEPON" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Penelepon, Nek Ijah). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 33 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.10 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
- **Pengecualian C6 (keputusan Bos):** p95 petak 78,8 (< 80) walau teks putih besar ada; penyetelan cahaya sudah dicoba berulang. Terang 29,4, kontras 25,3 lulus.
- Judul baru: "Adikku pergi 7 tahun lalu supaya aku selamat" (tidak mengulang kata sampul "HILANG").
