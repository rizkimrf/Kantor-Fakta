# LANJUT — keadaan 24 Des 2026, 20.10 WITA (Ken)
- **K06 Potong Kuku (Bandung 1996)**: versi yang disetujui Bos (chat 18.51) = `laporan/2026-12-24/kerja/v5/k06` → `antrean/2026-12-23_k06-potong-kuku-malam`. Usul urutan baru = `v5/k06b` (wajah menerkam detik 22, perkenalan sesudahnya); hanya dipakai bila Bos memilihnya.
- **K07 Cermin Ditutup Kain (Medan 1997)**: `v5/k07` → `antrean/2026-12-23_k07-cermin-ditutup-kain`; QC Dimas PASS (master 0f7b5a75…); disetujui Bos lewat chat 20.06; siap diunggah 21.30.
- **Cerita 5 Dipanggil Sekali (Yogyakarta 1994)**: SEDANG DIKERJAKAN Ken di chat (25 Des 00.05), gambar kertas selesai (`v5/k05/adegan.py`, `studio-aset/kertas/pagar.py`), suara disusun ulang tanpa rekaman baru, dirender di LAPTOP Bos. Sesi 09.47 JANGAN membuatnya lagi. Versi siluet di `antrean/2026-12-22_k05-dipanggil-sekali` tidak boleh diunggah.
- K08–K10: suara belum boleh direkam (izin kredit belum ada).
- Mesin: `studio-aset/cetakan-horor/mesin.py <folder>`; `--cek t…` lihat bingkai, `--tambal a-b,c-d` gambar ulang detik tertentu (bingkai lama di /tmp/bingkai_kertas, hilang bila komputer berganti → render penuh ±12 menit), `--suara-ke file.wav` ukur suara. Pindah ke antrean: `scripts/pasang_antrean.py`.
- Hantu: K06 `kakek_hantu` (mata dicungkil), K07 `studio-aset/kertas/rias.py` (mata & senyum digambar). K05 harus punya cacat lain yang ada sebabnya di cerita.
- **Malam ini:** K06 20.30, K07 21.30 (kartu lengkap di Kantor Visual, `kantor/status` versi 183; berkas mutu penuh dikirim di chat). Serial siaran II 6/9–9/9 DIHAPUS dari Kantor (Bos 20.08).
- **Ruang aset Kantor Visual 92% penuh** (990 MB dari 1.074 MB; sisa ±4 video). Sebelum mengunggah lebih banyak: minta izin Bos menghapus aset video lama yang sudah tayang / versi yang diganti (penghapusan permanen, wajib izin). Yang jelas tidak dipakai: ab08bdd3, 91372eda, ffc67443, b19120b4 (K06 versi antara), 7999dd02, f196eea7, 1c4bf790, 574f9813 (K06/K07 siluet).
- Evaluasi 25 Des malam: nilai K04 di 48 jam; 26 Des malam: K06 & K07 di 48 jam. Bandingkan bocornya penonton di detik 10–21 (K06) dengan K07 (perkenalan baru di 16,5).

## Rencana laptop (chat Bos 21.15–22.05)
- Tujuan Bos: hemat token. Claude hanya cerita, naskah, daftar adegan; laptop (Ryzen 7 7735HS, 16 GB, tanpa NVIDIA) mengerjakan suara, gambar, render Short & long. Gaya tetap mesin kertas, BUKAN Blender/Remotion.
- Tahap: (1) uji K07 di laptop dengan `alat/laptop/` (zip dikirim di chat), (2) kalau lolos: katalog adegan + program laptop + 16:9. Produksi tetap di cloud sampai uji lolos. Tahap 2 belum disetujui Bos.
- Chat belum tersambung ke laptop. Bagian Windows (`MULAI.bat`) belum pernah dijalankan; bagian Ubuntu lulus di lingkungan bersih (Python 3.12, gambar identik).
- Hati-hati: `/tmp/kertas_cache` bisa menyimpan sprite dari kode lama (kunci hanya memuat isi fungsi pembuat, bukan fungsi bantu). Kosongkan sebelum render akhir.
- Brand kit gaya kertas: `aset/brand-kertas/`, dibuat `alat/buat_brand_kertas.py`. Menunggu pendapat Bos; kit lama `aset/brand-rk/` belum dihapus.
- **HASIL UJI LAPTOP 24 Des 23.05: LOLOS.** K07 di laptop Bos: 14/14 gambar sama, 1080x1920 60 fps, suara ada, 9 menit 17 detik (7 pekerja, pakai baterai; cloud 22 menit). `MULAI.bat` jalan di Windows 11 setelah WSL diperbaiki. Ubuntu-24.04 sudah terpasang, mesin di `/opt/radio-kentongan`. Tahap 2 (katalog adegan + program laptop + 16:9) menunggu persetujuan Bos; sebaiknya setelah kuota reset Jum 25 Des 13.00.

## Alur laptop yang diminta Bos (24 Des 23.18) — SUDAH DIBUAT & DIUJI di cloud
- `D:\Radio Kentongan\` = ANTREAN.bat, ARSIP.bat, CERITA, HASIL, ARSIP, MESIN. Program: `alat/laptop/antrean/`. Pemasangan pertama: `python alat/laptop/bungkus_cerita.py "Radio Kentongan.zip" --lengkap ...`; cerita baru: tanpa `--lengkap` (zip berisi folder CERITA saja).
- Tiap cerita membawa mesinnya sendiri (`bahan.tgz`) + suara jadi; laptop tidak perlu kunci ElevenLabs dan tidak perlu internet. Cerita baru: suara dibuat sesi cloud yang punya kunci, lalu dibungkus.
- Alur Bos: ganti CERITA -> ANTREAN.bat (bisa dilanjutkan setelah mati) -> tonton -> unggah ke Google Drive -> ARSIP.bat -> hapus HASIL -> ganti CERITA.
- Bos menyebut arsip untuk "kompilasi" video long. Keputusan 14 Des: video panjang memakai cerita BERBEDA dari Shorts. Belum ditanyakan mana yang berlaku.
- Folder Google Drive Bos: 1SBvKS7NYZ8zgZ5jEyXQ7ZIach0vWq_9z, belum bisa dibuka dari sambungan Drive ini (24 Des 23.30).

## 25 Des 2026, 00.10 — produksi pindah ke laptop (chat Bos 23.46–00.05)
- Nama folder/berkas/kartu: **"Cerita N - Judul"** (bukan K0N; titik dua tidak boleh di Windows). K07 selesai, dilewati.
- Gambar, suara, dan pemeriksaan di laptop WAJIB sama dengan di sini: `scripts/periksa_akhir.py` dipakai di dua tempat. Urutan sebelum membungkus: render final dengan `KERTAS_CACHE` kosong → `python scripts/periksa_akhir.py <folder> --bingkai <folder bingkai> --sampul <sampul.jpg> --buat-acuan` → LULUS → `alat/laptop/bungkus_cerita.py`. Tanpa itu pembungkus menolak.
- Laptop: tidak lulus = video tidak masuk HASIL (disimpan di MESIN/gagal). Cerita lama tanpa tanda `periksa` dilewati.
- Bos 00.05: logika gambar & emosi akting dicek per kalimat (aturan di skill `kentongan-inti` §DNA TERKUNCI).
- K08 Asin, K09 Kak Silau, K10 Hitungan Kedua: kerangka lama tidak sesuai DNA, naskah ditulis ulang oleh Ken; suara menunggu izin kredit Bos.
- **00.38: Cerita 5 LULUS dan dikirim** (`Radio Kentongan.zip`, sidik 3c1e07d04d88). Uji di lingkungan mirip laptop: 30/30 gambar contoh digambar ulang dengan gudang kosong = COCOK, semua gerbang LULUS; uji sengaja menukar satu gambar = ditolak dengan benar. Menunggu Bos menjalankan ANTREAN.bat di Windows (pertama kali).
- Naskah Cerita 8, 9, 10: `laporan/2026-12-25/naskah/` (ringkasan di BACA.md), kartu di Kantor berstatus `menunggu`. JANGAN merekam suara sebelum Bos menulis izin kredit di chat (±1.200 kredit, sekali rekam). Setelah izin: sesi yang punya kunci merekam memakai `scripts/suara.py`, menyimpan narasi + waktu kata di folder naskah itu, lalu push; Ken yang membuat adegannya.
- **25 Des 00.51: ANTREAN.bat BERHASIL di Windows Bos (pertama kali).** Cerita 5: 30/30 gambar COCOK, suara selisih 0,0 dB, sampul COCOK, semua gerbang LULUS, 9 menit 30 detik (7 pekerja; gambar 5 m 40 d, rakit 1 m 11 d). Produksi laptop resmi dipakai. ARSIP.bat belum pernah dijalankan di Windows.
- Bos 00.47 bertanya soal menyimpan gambar per bingkai: dijawab tidak perlu (2,1 GB per cerita, bisa dibuat ulang dari bahan.tgz di ARSIP). Bentuk 16:9 untuk video long belum dibuat.
- Tab Kalender di Kantor (00.51) = tempat Bos menyalin teks & menandai progres; aturan di `.claude/commands/sinkron-visual.md`. 28-30 Des masih kosong: siapkan usulan Cerita 11-13.
- **25 Des 01.25: sampul dibuat ulang (Bos 01.05) dan aturannya berlaku di laptop (Bos 01.08).** Profil Instagram memotong sampul 1080x1920 jadi 3:4 dari tengah (diukur di profil kita: petak 311x414, `object-fit: cover`, tengah). Sampul lama Cerita 5, 6, 7 terpotong, yang baru utuh. Letak wajah & tulisan dicatat `gambar.py --sampul` (`*.letak.json`), diperiksa `scripts/periksa_akhir.py` di sini dan di laptop; uji: tiga sampul lama ditolak, tiga sampul baru lulus.
- Ganti sampul tanpa render ulang: ubah `sampul()` / `SAMPUL`, buat sampulnya, `periksa_akhir.py … --acuan-sampul`, lalu bungkus seperti biasa. `alat/laptop/riwayat_bungkus.json` mengenali video yang sama, laptop hanya membuat sampul (24 detik di uji). Zip baru: sidik 7340a70fba3f, menggantikan 3c1e07d04d88.
- Rambut Rara punya celah kecil di pelipis (tembok tembus). Ditutup lewat `RAPAT` di `pemeran.py`: otomatis untuk cerita baru; Cerita 5-7 mematikannya di `adegan.py` supaya gambar videonya tetap sama.
- Hasil Cerita 6 jam 01.06: `laporan/2026-12-25/hasil-konten-0106.md`. Sampul Cerita 6 di Instagram dan TikTok menunggu diganti Bos.
