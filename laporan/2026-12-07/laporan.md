# Laporan mingguan — Sen 7 Des 2026 (Rudi menghitung, Ken memeriksa)
Sumber: `statistik_youtube.py` & `statistik_sosial.py` **tidak jalan** (kunci YT/TikTok/IG/FB kosong di environment sesi Senin ini). Angka di bawah dari snapshot terakhir sesi 18.17 Min 6 Des (`data/snapshot_youtube.csv`, 10.18 UTC). Mentah: `data.json`.

## 1. Radio Kentongan (mulai 10 Des) — per playlist
| Playlist | Video tayang | % ditonton | Views | Subs/1.000 | Komentar/1.000 |
|---|---|---|---|---|---|
| Telepon Masuk | 0 | — | — | — | — |
| Belum Terjawab | 0 | — | — | — | — |
| Pendengar Terakhir | 0 (Siaran Pertama tayang hari ini; PT-01/02 Rab 9 Des) | — | — | — | — |
Belum ada angka: tidak ada video Radio Kentongan yang tayang ≥ 24 jam. Perbandingan per playlist dimulai laporan Sen 14 Des.

## 2. Channel fakta lama (DIPISAHKAN, hanya patokan, tidak dibandingkan langsung)
Snapshot 6 Des, 28 video yang punya % ditonton: median **58,1%** ditonton · views **1.547** · subs/1.000 **1,15** · komentar/1.000 **0**.
Terbaik: Eskalator 27.194 views / 92,9% · Layar mati telinga 4.040 / 70,1% · Jari keriput 3.934 / 74,5% (diiklankan).
Terlemah: Video panjang Mal 58 views / 40,1% · Odol 1.168 / 45,1% · E-toll 1.218 / 56,7%.
Minggu ini (30 Nov–6 Des): Eskalator, E-toll, T-06 Sinyal (1.804 views, % belum masuk), Pom bensin (manual, belum cocok ID). Subscriber channel 90 (snapshot 6 Des; 91 sehari sebelumnya).
TikTok (snapshot 6 Des): Eskalator 1.622, E-toll 781, T-06 465 views.

## 3. DNA CHANNEL — KLIK · TAHAN · PERCAYA (Ken)
- **KLIK:** belum terukur untuk Radio Kentongan (CTR sampul tidak bisa lewat API; belum ada tayangan). Aset siap: sampul tiap PT + label seri.
- **TAHAN:** satu-satunya bukti adalah data lama: video yang bercerita tanpa perintah di penutup (resep) median 62,5% vs format lama ±51%; penutup perintah = titik bocor terbesar (6 video). Aturan SUARA PUBLIK sudah mengunci ini.
- **PERCAYA (jadwal tetap):** **mesin terlemah.** Channel baru saja ganti nama & niche; penonton lama datang untuk fakta, bukan horor. Jadwal 18.30 & 19.30 baru dimulai 10 Des, dan unggahan masih manual sehingga jam bisa meleset (Pom bensin, Layar HP tayang ±1 jam terlambat).
- **1 perbaikan minggu ini:** jam tayang dijaga tepat 18.30 & 19.30 WITA tiap hari mulai 10 Des — Bos memakai fitur **Jadwalkan** di YouTube Studio saat mengunggah (bukan Publikasikan langsung), supaya penonton belajar "jam radio" tanpa diajak. Diukur: selisih jam tayang nyata vs jadwal (target 0 menit) + views 24 jam bagian 2 vs bagian 1 tiap hari.

## 4. Radar pola (Senin pertama Desember)
`radar_pola.py --hari 30` **tidak jalan** (kunci YouTube kosong). Kata kunci radar sudah diganti ke horor/misteri Indonesia (`data/radar_kata.json`) supaya jalan otomatis saat kunci tersedia. Pola sementara dari bedah 10 video horor (5 Des, hanya pola): (1) kalimat pertama = cerita sudah jalan + waktu/tempat konkret; (2) tokoh & dunia tetap → penonton kembali; (3) detail kecil yang "ditemukan" penonton sendiri memicu komentar.

## 5. Keputusan Ken
1. E1/E2/E3/E4 (channel fakta) **ditutup** dengan hasil apa adanya; eksperimen baru E6–E8 untuk Radio Kentongan.
2. Usulan 15–20 Des di Kantor Visual: Pendengar Terakhir II 1–4 + BELUM TERJAWAB #01 (Dentuman 11 April 2020, 4 sumber). Sisa slot menunggu arah Musim 2 dari Bos.
3. Telepon Masuk belum bisa: belum ada kiriman asli berizin di saluran telepon studio.
4. Iklan: tidak ada permintaan Bos minggu ini; untuk Radio Kentongan baru bisa dipilih setelah ada angka asli (≥ 48 jam tayang).
