# Review Ken — M2-06 "Di jadwal siaran besok tertulis nama Upik" (Pendengar Terakhir II 6/9)
Sab 12 Des 2026. `cek_video.py` LULUS (Shorts 63,9 dtk, 15,8 MB, audio ada) · `cek_mulus.py` LULUS (7 transisi) · -14,1 LUFS (Kiki) · SHA256 c86d7a85…c811.
Dilihat: sampul + bingkai 0,05 · 3 · 11 · 24,8 · 45,9 · 47,5 · 55 · 61 dtk.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | 10 | Ratih "Di jadwal siaran besok, penyiarnya anak sembilan tahun: Upik." 9 kata, tanpa bisik, kata pertama di frame 0. |
| 2 Hook gambar | 10 | Adegan 0: wajah Ratih kaget + HP "JADWAL SIARAN · 23.00 PENYIAR: UPIK" terbaca sejak frame 0. |
| 3 Berdiri sendiri | 10 | Kalimat 1 utuh; baris 5 rekap Laila 7 tahun lalu. |
| 4 Kejelasan suara | 10 | H9 LULUS, 0 bisikan; penutup Nek Ijah volume normal. |
| 5 Pencerita | 10 | Ratih menuntun; 3 suara (Ratih, Upik, Nek Ijah). |
| 6 Taruhan & tanjakan | 10 | Taruhan detik 0; detik 4–10 HP bergetar + grup RT (kejadian nyata, bukan sahut-sahutan); jarum tetap 101,3 → suara Upik makin jelas → stempel 2019 → pengakuan 1979. |
| 7 Puncak tuntas | 10 | Kakak Nek Ijah menggantikan (1979) → "Tujuh tahun lalu... Laila menggantikan kamu." |
| 8 Tempo gambar | 10 | 26 adegan / 63,9 dtk ≈ 23,5 ganti/menit; close-up HP, pemancar, kabel, saklar, jarum, stempel, foto, kaca. |
| 9 Teks & suara | 10 | Subtitle y 1110 berlabel warna tokoh, kata kunci oranye; -14,1 LUFS, LRA 2,9. |
| 10 Kemasan | 10 | Judul 41 huruf tanpa nomor seri; sampul wajah Upik + "PENYIAR CILIK"; komentar tersemat dalam cerita. |
**Total 10/10.**

- Tokoh konsisten: Ratih jilbab marun + headphone merah; Upik kuncir dua + radio kuning bergantungan kentongan; Nek Ijah sanggul putih. Tidak ada tulisan aneh; tidak ada hantu utuh/darah (bayangan anak di kaca = siluet).
- Easter egg terlihat: II-E06 goresan 'L' kecil di dasar pemancar (24,8 dtk, tidak ditunjuk); II-E05 siluet anak berkuncir di kaca foto 1979 (47,5 dtk).
- Catatan kecil (tidak menurunkan nilai): label seri bertumpuk dengan jam dinding di 55 dtk; teks "101,3 FM" di sampul agak menimpa radio.

## Setelah revisi QC putaran 1 (Ken)
Render baru 64,3 dtk, 15,9 MB, -14,2 LUFS, SHA256 34996c42…49ba (menggantikan c86d7a85…c811). cek_video & cek_mulus LULUS; bingkai temuan dilihat Ken. Nilai tetap **10/10**. QC ulang Dimas PASS → `menunggu_persetujuan`.

## Gaya visual DNA (14 Des 2026)
Keputusan Bos (chat 14 Des 14.01): cerita & suara ASLI versi yang Bos setujui (git e712ed1) — naskah, urutan, cepat, jeda tidak diubah, 0 kredit ElevenLabs.
Yang diganti hanya visual DNA: sampul "SAKLAR MATI, MASIH SIARAN" (adegan `jarum`) = judul pembuka detik 0–3 + bidikan pembuka, noir, subtitle DNA, potong keras,
11 potong tambahan supaya bidikan ≤ 2,5 dtk, ekspresi takut di potongan wajah.
- `cek_mulus` LULUS · `cek_video` 64.3 dtk | 14.4 MB | audio: ada · sampul: C1 4 kata · ok C2 y 1000-1334 · ok C3 L 37.0 · ok C4 kontras 29.1 · ok C6 p95 80.4 · ok C5 "SAKLAR MATI,|MASIH *SIARAN*".
- 38 bidikan / 64 dtk ≈ 35 per menit.
- Gerbang suara/naskah DNA (S1, S2, S5, S12 di `cek_standar --suntingan`) tidak berlaku: suara & naskah sengaja tidak diubah (keputusan Bos). Rubrik isi cerita tetap nilai versi yang sudah lulus QC Dimas dan disetujui Bos.
