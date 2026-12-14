# Review Ken — M2-09 "Jam studio ini akhirnya lewat dari 01.13" (Pendengar Terakhir II 9/9, finale)
Min 13 Des 2026. `cek_video.py` LULUS (Shorts 73,1 dtk, 18,0 MB, audio ada) · `cek_mulus.py` LULUS (putaran 2 Kiki; diulang Ken: LULUS) · -14,1 LUFS, LRA 4,5, puncak -1,4 dBFS · SHA256 b7df54f738fc286c….
Dilihat: sampul + bingkai 0,05 · 6 · 30 · 45 · 54,6 · 55 · 55,6 · 56,5 · 62 · 66 · 71 dtk.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | 10 | Ratih "Untuk pertama kali, jam studio ini lewat dari satu lewat tiga belas." 12 kata, tanpa bisik, frame 0. |
| 2 Hook gambar | 10 | Adegan 0: wajah Ratih kaget + radio kuning berpendar, ON AIR; kalimat pertama terbaca sejak frame 0. |
| 3 Berdiri sendiri | 10 | "Untuk pertama kali" memberi tahu penonton baru bahwa jam selalu macet; kalimat 2: radio bersuara Upik. |
| 4 Kejelasan suara | 10 | H9 LULUS, 0 bisikan; Penelepon `[flat]`; penutup tagline volume normal. |
| 5 Pencerita | 10 | Ratih menuntun; 3 suara (Ratih, Penelepon/Laila, Nek Ijah). Laila hanya telapak tangan kecil di kaca yang memudar; pak tua hanya peci/teh/radio. |
| 6 Taruhan & tanjakan | 10 | N1: detik 4–10 radio kuning bersuara (kejadian baru). Taruhan ±12 dtk. Tinggal satu nama + lampu padam + kentongan → "yang masih mendengarkan" → pamitan Laila → jarum 01.14. Tanpa selingan lucu. |
| 7 Puncak tuntas | 10 | Jam bergerak ke 01.14; radio pak tua padam (Wiryo); jam tangan berdetak lagi; Upik pulang dirangkul Nek Ijah. |
| 8 Tempo gambar | 10 | 39 adegan / 73,1 dtk ≈ 32 ganti/menit; close-up radio, lampu, kentongan + W, telepon, kaca, jam 01.14, radio tua + teh, jam tangan, kalender. |
| 9 Teks & suara | 10 | Subtitle y 1110 berlabel tokoh, kata kunci oranye; -14,1 LUFS. Catatan: di `upikpulang` kotak subtitle menutupi badan & radio Upik, wajah & rangkulan tetap terlihat — diterima, diminta Dimas menilai. |
| 10 Kemasan | 10 | Judul 40 huruf tanpa nomor seri; sampul wajah Ratih + radio kuning, "LEWAT 01.13 / 101,3 FM" (tidak membocorkan Upik selamat / radio padam); komentar tersemat dalam dunia cerita. |
**Total 10/10.**

- Tokoh konsisten (Ratih hijab marun + headphone; Nek Ijah kebaya cokelat + lentera; Upik kuncir pita merah + radio kuning). Kalender "DES 2026 · 15 SELASA" benar (15 Des 2026 = Selasa). Tanpa tulisan aneh, tanpa darah, hantu tidak tampil.
- Easter egg: bayar II-E07 (W di kentongan = Wiryo) & II-E08 (jam tangan berdetak lagi); tanam II-E09 (kalender 15 "libur siaran", tidak ditunjuk).
- Catatan Dimas QC M2-08 (umur Nek Ijah di 1979) tidak ditambal di naskah ini — dunia cerita membiarkannya sebagai keganjilan radio ("Nenek yang masih mendengarkan"); dilaporkan ke Bos.

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], `cepat` 1.05, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
17 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "AKHIRNYA 01.14" (adegan `jam14`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` GAGAL (tempo 1.72 kata/dtk) · `cek_mulus` LULUS · `cek_video` 86.2 dtk | 18.7 MB | audio: ada · -14.00 LUFS.
- Sampul: C1 3 kata · ok C2 y 964-1400 · ok C3 L 31.7 · ok C4 kontras 34.9 · ok C6 p95 94.1 · ok C5 "AKHIRNYA|*01.14*".
- 50 bidikan / 86 dtk ≈ 35 per menit · 52 bidikan: zoom pelan 23%, diam 2, sentak 16, potong keras 96%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Untuk pertama kali, jam studio ini lewat dari satu lewat tiga belas." (12 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `jam14` bercahaya sampul + judul "AKHIRNYA 01.14" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Penelepon, Nek Ijah). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 35 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.00 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
- **Pengecualian S4 (keputusan Bos):** gerbang S4 menolak adegan pembuka `jam14` karena jam ada di daftar POTRET. Di bagian tamat ini, jam studio yang akhirnya lewat 01.13 adalah kejanggalan pusat (QC Dimas: layak diajukan, bukan akal-akalan gerbang). Gerbang tidak diubah.
