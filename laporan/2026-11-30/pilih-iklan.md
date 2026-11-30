# Pilih video iklan E4 — Senin 30 Nov 2026 (Rudi menghitung dengan skrip, Ken memeriksa)
**Data:** `data/snapshot_youtube.csv` + `data/snapshot_tiktok.csv` snapshot **29 Nov 10.19 UTC (18.19 WITA)** — angka terbaru yang ada.
Pagi ini `statistik_youtube.py` & `statistik_sosial.py` **tidak bisa menarik data baru** (kunci YT_CLIENT_ID, TikTok, Instagram, token Halaman kosong di environment sesi ini). Angka % ditonton & subscriber YouTube Analytics telat ±2 hari. "Tetap menonton": belum ada tangkapan layar baru (yang terakhir 28 Nov). Instagram & Facebook: UNKNOWN.
Rumus (Bos 28 Nov: views & retensi tertinggi): skor = 50 × views (dinormalkan 0–1) + 50 × % rata-rata ditonton YouTube (dinormalkan 0–1), dihitung di antara 18 video ORGANIK yang sudah punya angka Analytics. Syarat tambahan Ken: % ditonton ≥ median 54,4% (iklan ke video yang ditinggal penonton = buang uang).
Tidak dinilai: Presto, Kedutan, Layar mati, Cegukan (belum ada angka % ditonton), video lain yang YouTube-nya belum terbaca.

## Pemeriksaan Ken
- **Jari keriput (131) & Barcode (101) skornya tertinggi, tetapi sedang diiklankan E3 s.d. 1 Des** → angkanya tercampur iklan (Barcode naik 1.654 → 2.875 views antara 27–28 Nov) dan bila diiklankan lagi, E3 ("subscriber naik SETELAH iklan berhenti") tidak bisa dibaca. Tidak diusulkan; Bos boleh memperpanjang bila mau, tapi E3 batal.
- **Pedas (61,2) dikeluarkan:** views tinggi (2.691) tetapi % ditonton 48,0% < median. Gunting (53,1%), Layar HP (51,2%), Micin (klaim kesehatan) juga keluar.
- **Saring kebijakan:** Nyamuk (63,6%) dikeluarkan karena menyinggung tubuh/kesehatan (bisa ditinjau ketat oleh iklan). Ketiga pilihan: cek_fakta.md LULUS, musik & SFX buatan sendiri (`scripts/buat_audio_aset.py`), gambar animasi buatan tim, tanpa logo minimarket/merek di naskah, tanpa klaim kesehatan/keuangan.
- Views organik sangat rapat (1.274–1.953), jadi retensi lebih menentukan. Sampel subscriber per video 0–3 orang → jangan dibaca sebagai pola.

## Usulan 3 video
| # | Video | Skor | YT views | YT % ditonton | Rata dtk | Subs (per 1.000) | TikTok views · share | Iklan cocok |
|---|---|---|---|---|---|---|---|---|
| 1 | Pintu Minimarket Kok Tahu Kamu Mau Masuk? (A) | 59,1 | 1.431 | **81,3%** (tertinggi organik) | 43 | 3 (2,1) | 2.460 · 0 | **YouTube Shorts** (TikTok 0 share → jangan TikTok) |
| 2 | Cabai Asli Indonesia atau Bukan? (B) | 44,7 | 1.386 | 70,2% | 38 | 0 (0) | **3.019** · 2 | **YouTube Shorts + TikTok** (kuat di dua platform) |
| 3 | Lupa Mau Ngapain Pas Masuk Kamar (B) | 43,6 | 1.274 | 72,3% | 38 | 0 (0) | UNKNOWN (tak cocok folder) | **YouTube Shorts** |

**Cadangan:** (a) Asal Nama Indonesia (lama) — 40,4 · 1.400 views · 66,1% · 2 subs · juara TikTok 27 Nov (4.147 views, 22 share) → **TikTok**. (b) Suara Sendiri di Rekaman (B) — 39,8 · 1.476 views · 63,4% · 3 share → YouTube.

Catatan: Cabai & Lupa 0 subscriber walau retensi tinggi (pola L2 "retensi ≠ subscriber"). Itulah yang diuji E4: apakah iklan pada video ber-retensi tinggi menaikkan subscriber.
Ketiga usulan ditandai `diiklankan` di status.json dan dikeluarkan dari median organik mulai hari ini. Bila Bos menukar pilihan, tanda ikut dipindah.
**Ke Bos:** mohon tangkapan layar YouTube Studio → Konten → Shorts ("tetap menonton") untuk 3 video ini sebelum iklan jalan, sebagai patokan sebelum-sesudah.
