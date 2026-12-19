# Review Ken — P1 "Jangan Bersiul" (19 Des 2026) · GERBANG PASAR
Gerbang Pasar menggantikan Rubrik 10/10 sebagai penentu lulus (Keputusan Bos 19 Des). Rubrik lama hanya daftar cek.

## (a) Sebelum render — bingkai 0 + kalimat 1 + 3 dtk suara
Bahan: `pratinjau_bingkai0.jpg`, `pratinjau_3dtk.mp3` (suara Ratih sampel A).
| | Bingkai 0–3 dtk | Kalimat/teks pertama | Paham ancaman ≤ 2 dtk? |
|---|---|---|---|
| **P1 kita (putaran 2)** | makhluk terlalu tinggi, kepala miring, mata pantul, berdiri di dermaga dengan bulan berkabut di belakangnya; riak bergerak ke warung lanting yang menyala; hujan lurus | judul "JANGAN BERSIUL" + Ratih: "Jangan bersiul setelah magrib. Yang membalas... akan mendekat." | Ya — pantangan + akibat + sosok terlihat |
| @keponalar (TT, 1,2 jt) | siluet rumah panggung, bulan penuh | "Kalau ada yang memanggil namamu dari kolong rumah… jangan menyahut" | Ya |
| @bayangmalamm.id (TT, 940 rb) | jenazah berkafan berdiri di hujan + kilat | "Jenazah itu tidak berlari." | Ya |
| @kelamantara.id (IG, 267 rb) | kepala kuyang melayang, mata merah | "Kata orang tua di Kalimantan, kuyang tidak bisa mati…" | Ya |

**Putaran 1 — KALAH:** makhluk kecil di pojok atas & tertutup judul; warung hanya kotak oranye; adegan dalam rumah hampir hitam di layar HP; selimut terbaca seperti jaring. → tidak dirender.
**Putaran 2 — LULUS (Ken; Dimas menilai ulang di qc.md):** makhluk jadi pusat bingkai berlatar bulan (siluet terbaca di HP), di bawah judul (judul tidak menutup ancaman); mata pantul diperbesar; dinding dalam rumah diberi cahaya bulan; selimut sarung bergaris. Setara dengan pembanding dalam kejelasan (pantangan + sosok di 2 dtk), lebih kuat dari @keponalar karena sosoknya sudah terlihat. Lebih lemah dari @kelamantara dalam detail gambar (gambar kode, bukan ilustrasi) — risiko yang diuji lewat Gerbang Pasar (b).
Fase pilot: Bos meminta produksi langsung (perintah 19 Des 12.44), pratinjau tetap dilampirkan di kartu.

## Daftar cek (rubrik lama, bukan penentu)
Ratih satu-satunya suara · tanpa perkenalan diri/lore radio · hening 0,7 dtk lalu hantaman di "Bibir di balik tangannya" · twist membalik kalimat 1 · detail janggal (Udin tidur di pojok, ±36 dtk) · pertanyaan dilema + 3 ketukan + "101,3" kecil · tanpa like/subscribe/share/tag/bersambung.

## (b) 48 jam setelah tayang — diisi evaluasi 18.17
Target: tetap menonton ≥ 65% · IG rata-rata ditonton ≥ 50% durasi · komentar ≥ 5/1.000 views.

## Sesudah render penuh (Ken)
- `cek_standar.py` LULUS semua (S4–S6/S12/S13 kini terbaca: 20 bidikan, zoom pelan 35%, potong keras 79%, gaya_visual noir). `scripts/sampul.py` LULUS C1–C6 (L 26,5 · kontras 28,9 · p95 93,3). `cek_video.py` LULUS (69,7 dtk, 13,7 MB). `cek_mulus.py` LULUS di putaran 2 — putaran 1 gagal: ketukan kentongan penutup serangan 3 ms ("terpotong kasar" 66,7 & 67,5 dtk) + 4 layar monoton > 3 dtk (29, 44,5, 52, 56,5 dtk) → serangan ketukan 14 ms + 4 potongan gambar baru (seberang, tangan, dalam, mata).
- -14,1 LUFS, LRA 4,5. SHA256 b059b07b2c17c81e….
- Dilihat sendiri dari final.mp4 (0, 8, 28,5, 36,6, 43,5, 47,2, 51, 55,5, 60, 68 dtk): ancaman di bingkai 0 terbaca, tanpa wajah kartun, tanpa darah, tanpa tulisan aneh, hujan lurus. **Kelemahan jujur:** bidikan tengah (tangan, telinga) masih abstrak — bentuk geometris sederhana, kalah detail dari ilustrasi pembanding (@kelamantara). Hook & hantaman kuat; bagian tengah bergantung pada suara. Dicatat sebagai risiko Gerbang Pasar (b).
