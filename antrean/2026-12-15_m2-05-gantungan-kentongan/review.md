# Review Ken — M2-05 "Gantungan Upik kembar dengan foto penyiar pertama kami" (Jum 11 Des 2026)
Ringkas: Nek Ijah merajut tali merah baru untuk gantungan Upik. Upik menempelkan gantungannya ke foto peresmian 1979 di laptop Dodi: sama persis, di samping tulisan "Penyiar pertama: Wiryo". Kakek berpeci kembali, baju kering: tiap tujuh tahun radio memilih penyiar baru; siaran besok yang putus berarti pilihannya pindah. Radio menyala sendiri — suara Upik membuka siaran besok, padahal mulut Upik diam.
- `cek_video.py` LULUS (Shorts 70,5 dtk, 17,9 MB) · `cek_mulus.py` LULUS (putaran 2: celah 1,2 dtk di narasi mentah dipangkas 0,5 dtk, tanpa kredit) · `cek_standar.py` LULUS · -14,2 LUFS · SHA256 6a6e39d7c75cb9e9…
- Sampul: wajah Upik takut + radio kuning bergantungan + "GANTUNGAN KEMBAR · 101,3 FM" — sesuai isi. Catatan kecil: "101,3 FM" jatuh di dagu/leher Upik; masih terbaca, wajah tidak tertutup.
- Adegan dicek (12, 33, 47, 61 dtk + sampul): tangan Nek Ijah merajut tali merah + gantungan ✔ · sobekan "Penyiar pertama: Wiryo" + gantungan ✔ · Ratih hijab marun + headphone ✔ · radio kuning Upik + gantungan benang merah ✔ · Upik kuncir ✔. Tanpa hantu tampil, tanpa darah, tanpa tulisan rusak.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih, 10 kata, tanpa bisik. |
| 2 Hook gambar | ✓ | Frame 0 wajah Upik kaget + teks sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Baris 2 rekap siaran besok yang putus. |
| 4 Kejelasan suara | ✓ | H9 LULUS, 0 bisikan. |
| 5 Pencerita | ✓ | Ratih menuntun; 3 suara (Ratih, Nek Ijah, Upik). |
| 6 Taruhan & tanjakan | ✓ | Gantungan kembar → kakek kembali kering → aturan 7 tahun → pilihan pindah → radio menyala. Tanpa selingan lucu. |
| 7 Puncak tuntas | ✓ | Suara Upik membuka siaran besok; close-up mulut Upik diam. Penutup 6 kata. |
| 8 Tempo gambar | ✓ | 35 ganti gambar / 70,5 dtk ≈ 30/mnt; benda disebut punya close-up. |
| 9 Teks & suara | ✓ | Subtitle zona cetakan y 1110, chip per tokoh, -14,2 LUFS. |
| 10 Kemasan | ✓ | Judul 54 huruf tanpa nomor seri; sampul wajah + 2 kata; komentar tersemat di dalam cerita. |
**Nilai: 10/10 → QC Dimas.**

## Revisi setelah QC Dimas (REVISI ke-1) — Kiki, 11 Des
Perbaikan gambar saja, tanpa suara baru/kredit ElevenLabs.
- 28,8–30,4 dtk `foto79`: bingkai & isi foto diturunkan 120–160 px; judul foto "PERESMIAN RADIO KENTONGAN 101,3 FM" kini di bawah label seri (tidak bertumpuk). Bayangan anak berkuncir + radio di kaca jendela (II-E05) tetap terlihat, tidak ditunjuk.
- 33,4–36,6 dtk: adegan baru `tamubelakang` — kakek berpeci dari belakang, gelap/siluet di teras hujan, tangan kosong (radio tamu tetap di meja sejak II 3). `tamukaki` di "Bajunya tetap kering" tidak berubah.
- 64,5–66,5 dtk: adegan baru `ratihupik` — Ratih dan Upik berdampingan di studio, Upik tanpa radio di tangan (varian tokoh `upikx`); close-up `upikdekat` sesudahnya juga memakai Upik tanpa radio, mulut diam.
- Render baru: cek_video LULUS (70,5 dtk, 17,9 MB) · cek_mulus LULUS · -14,2 LUFS, LRA 2,7 · SHA256 75351b9e9eff2ca182b6658bf054c8b43171a65555c88357d7ba13e966e7c2f5. Bingkai dicek di 29,3 / 34,5 / 65,5 dtk (`_kerja/rev_*.png`). → QC ulang Dimas.

## Gaya visual DNA (14 Des 2026)
Keputusan Bos (chat 14 Des 14.01): cerita & suara ASLI versi yang Bos setujui (git e712ed1) — naskah, urutan, cepat, jeda tidak diubah, 0 kredit ElevenLabs.
Yang diganti hanya visual DNA: sampul "SUDAH ADA SEJAK 1979" (adegan `duagantungan`) = judul pembuka detik 0–3 + bidikan pembuka, noir, subtitle DNA, potong keras,
10 potong tambahan supaya bidikan ≤ 2,5 dtk, ekspresi takut di potongan wajah.
- `cek_mulus` LULUS · `cek_video` 70.5 dtk | 16.6 MB | audio: ada · sampul: C1 4 kata · ok C2 y 1000-1396 · ok C3 L 30.6 · ok C4 kontras 26.3 · ok C6 p95 89.8 · ok C5 "SUDAH ADA|SEJAK *1979*".
- 44 bidikan / 70 dtk ≈ 37 per menit.
- Gerbang suara/naskah DNA (S1, S2, S5, S12 di `cek_standar --suntingan`) tidak berlaku: suara & naskah sengaja tidak diubah (keputusan Bos). Rubrik isi cerita tetap nilai versi yang sudah lulus QC Dimas dan disetujui Bos.
