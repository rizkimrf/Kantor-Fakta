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

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], `cepat` 1.0, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
15 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "SUDAH ADA SEJAK 1979" (adegan `duagantungan`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.74 kata/dtk) · `cek_mulus` LULUS · `cek_video` 80.4 dtk | 18.0 MB | audio: ada · -14.10 LUFS.
- Sampul: C1 4 kata · ok C2 y 1000-1396 · ok C3 L 30.6 · ok C4 kontras 26.3 · ok C6 p95 89.8 · ok C5 "SUDAH ADA|SEJAK *1979*".
- 43 bidikan / 80 dtk ≈ 32 per menit · 44 bidikan: zoom pelan 23%, diam 1, sentak 15, potong keras 98%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Gantungan radio Upik sudah ada di foto tahun tujuh sembilan." (10 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `duagantungan` bercahaya sampul + judul "SUDAH ADA SEJAK 1979" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Nek Ijah, Upik). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 32 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.10 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
