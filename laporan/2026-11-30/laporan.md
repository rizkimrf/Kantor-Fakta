# Laporan Mingguan — Senin 30 Nov 2026 (Rudi menghitung dengan skrip, Ken memeriksa)
Sumber: snapshot otomatis 29 Nov 18.19 WITA (`data/snapshot_*.csv`, `data/akun_sosial.csv`). **Pagi ini data baru tidak bisa ditarik** (kunci YouTube/TikTok/IG/FB kosong di environment sesi) dan Supermetrics sudah tidak dipakai. Instagram & Facebook insight: UNKNOWN. "Tetap menonton": hanya tangkapan layar 28 Nov. Rincian per video: `data.json`.

## Angka utama — YouTube
- Subscriber **41** (23 Nov: 24 → **+17** minggu ini). TikTok 48 follower, Facebook 25, Instagram UNKNOWN.
- Views total 24 Shorts: 39.738; menit ditonton (20 video ber-Analytics) 15.785 = ±263 jam — **semua Shorts, tidak dihitung** untuk 8.000 jam.
- **Jam tonton video panjang 365 hari: 0 jam / 8.000** (Pedas & Sambal panjang ditunda Bos 28 Nov; belum ada video panjang tayang). Ini penghambat terbesar monetisasi.
- Views Shorts 90 hari ≈ 39.738 / 20 juta (bonus, bukan andalan).
- Kredit ElevenLabs Nov (log): ±14.816 kredit perkiraan; sisa paket tidak tercatat di log → Ken minta Bos cek di dasbor ElevenLabs (rem otomatis < 15%).

## Per format — median organik (tanpa 3 video iklan E3)
| Kelompok | n | Views | % ditonton | Rata dtk | Subs/1.000 | Share/1.000 | Komen/1.000 |
|---|---|---|---|---|---|---|---|
| Format lama (15–18 Nov) | 9 | 1.461 | 51,0% | 37 | 1,49 | 0,76 | 0,74 |
| A pra-resep (21–25 Nov) | 4 | 1.575 | 53,2% | 34 | 0,62 | 1,14 | 0 |
| B pra-resep (21–25 Nov) | 5 | 1.386 | **63,6%** | 36 | 0,68 | 0,72 | 0 |
| Semua organik | 18 | 1.459 | 54,4% | 36,5 | 1,37 | 0,74 | 0 |
| Diiklankan E3 (bukan pembanding) | 3 | 2.884 | 74,4% | 43 | 1,04 | 1,39 | 0 |
| **Resep viral (28 Nov dst.)** | 3 | Kedutan 1.318 (22 j) · Layar mati 638 (1 j) · Cegukan belum terbaca | UNKNOWN | — | — | — | — |
- Format lama vs resep viral: **belum bisa dibandingkan** (n=1 dengan views, 0 dengan % ditonton). Kedutan 24 jam ≈ Presto pra-resep 24 jam (1.318 vs 1.458).
- Format A vs B (resep): **belum ada data** — ketiga video resep semuanya format B. Pra-resep: B unggul % ditonton (+10,4 poin), A unggul views & share.

## YouTube: 3 terbaik & 3 terlemah (organik, skor views+retensi)
- Terbaik: Pintu minimarket 81,3% (aksi penonton + "kok tahu?") · Cabai 70,2% (TikTok 3.019) · Lupa ambang pintu 72,3% (pengalaman sehari-hari).
- Terlemah: Ketchup 38,3% · Odol 44,7% · Danau Toba 54,1% dengan views terendah 1.313 — semuanya format lama "asal-usul nama".
## TikTok (jaring): 23.254 views (17 video cocok), 87 share, 47 komentar. Terbaik: Harga 99.900 (3.320), Cabai (3.019), Pintu (2.460, 0 share). Share/1.000 tertinggi: Toba 18,4 · Sabun 10,1 · Rem 9,0 (iklan).

## 5 langkah minggu depan
1. Shorts berikutnya **format A resep** (minimal 2 dari 5 minggu ini) supaya E2 punya kelompok A; buka dengan aksi penonton + "kok tahu?" (pola Pintu).
2. Bos kirim tangkapan layar Studio "tetap menonton" Kedutan, Layar mati, Cegukan + 3 video iklan E4 → E1 bisa dinilai.
3. Bos/Ken cek pengaturan environment: kunci YT_CLIENT_ID, TikTok, IG, token Halaman hilang di sesi pagi → snapshot otomatis berhenti.
4. Video panjang: ajukan L-A/L-1 di gerbang usulan minggu ini — tanpa itu jam tonton tetap 0.
5. Penutup janji seri yang menyebut episode berikutnya secara konkret (target subs/1.000 ≥ 1,4; median pra-resep A/B hanya 0,6–0,7).

## Tinjauan agent (KPI `panduan/koordinasi.md`, 23–29 Nov)
| Agent | Tugas | KPI | Catatan |
|---|---|---|---|
| Laras | riset 14 video tayang + 2 ditunda | 2 ide ditunda karena sumber (Plat nomor, Hujan panas) · 0 koreksi fakta setelah tayang | sumber < 2 → tunda, sesuai aturan |
| Rudi | seo/cek_seo/paket 14 video, rapor | "tetap menonton" vs median: UNKNOWN (tak ada Studio baru) · prediksi R1: belum bisa dinilai | butuh data Studio |
| Putri | naskah 14 video | 10 dari 14 video kembali ≥ 1x ke naskah/produksi di riwayat (Suara rekaman 2x; pembagian naskah vs visual belum tercatat terpisah) | **revisi terbanyak → perbaikan: cek_standar + baca keras sebelum serah; riwayat wajib menyebut bagian yang direvisi** |
| Kiki | 14 render | cek_mulus lulus (semua tayang); kredit ±460–500 per Shorts resep | stabil |
| Dimas | QC 3 video resep | 3 PASS · temuan terbukti: belum bisa dinilai (tetap menonton UNKNOWN) | mulai 28 Nov |
| Ken | 14 video tayang, 0 slot kosong sejak 28 Nov | data otomatis gagal pagi ini | eskalasi kunci ke Bos |

## Keputusan Ken
1. Iklan E4: Pintu minimarket, Cabai, Lupa ambang pintu (lihat `pilih-iklan.md`); angka ketiganya keluar dari median organik.
2. Format A resep diproduksi minimal 2x minggu ini; E2 tidak boleh disimpulkan dari data pra-resep.
3. Tidak ada perubahan resep/SOP: semua pola masih L1–L2.
