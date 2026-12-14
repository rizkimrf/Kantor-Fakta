# ✅ SELESAI 14 Des 19.00 — Lanjut otomatis — susun ulang DNA + sampul baru 10 video belum tayang (Bos 14 Des 01.06 & 01.55)

Dibaca oleh jadwal lanjut otomatis 06.00 WITA (kredit Bos reset 05.40; perintah Bos 01.55 & 01.58: "jadwalkan saja mulai jam 06.00").
Kerjakan dari langkah pertama yang belum ✓. Tandai ✓ di file ini setiap selesai satu langkah (lalu commit), supaya jadwal berikutnya tidak mengulang.

Folder: PT-09 `2026-12-12_pt-09-laila-di-telepon` · M2-01…M2-09 (`2026-12-13_m2-01…` s/d `2026-12-17_m2-09…`).
Versi lama (sudah disetujui Bos 10 Des) ada di git `e712ed1`. Rencana tiap video: `antrean/<folder>/susun_ulang.json`.

## Temuan 02.00 (sebelum jeda)
PT-09 & M2-01 render pertama: `cek_standar --suntingan` LULUS, tapi `cek_mulus` TIDAK LULUS "layar monoton > 3 dtk" (PT-09 di 6,5 / 21,5 / 61 dtk;
M2-01 di 25 / 28 / 56 dtk + frame dobel 60,7 dtk) karena `cepat` 1,0 membuat bidikan > 3 dtk dengan `geser` pelan. Sampul gagal tipis:
PT-09 C3 L 25,5 & C4 kontras 23,5; M2-01 C3 L 23,9. Perbaikan (putaran 2, tanpa kredit): `mesin.py --hitung-saja` → `scripts/pecah_bidikan.py`
(potong tambahan di kata terdekat supaya bidikan ≤ 2,5 dtk) → `scripts/setel_sampul.py` (naikkan terang/kontras sampai C3/C4/C6 lulus, SEBELUM render
karena bidikan pembuka memakai cahaya sampul) → render ulang. Skrip lanjut di bawah sudah memuat urutan ini bila skrip-skrip itu ada.

## Status 10.00 (putaran QC Dimas ke-2)
- QC Dimas PASS (render sekarang, SHA256 di qc.md): M2-01, M2-03, M2-04, M2-05.
- Diperbaiki & dirender ulang 10.00 (lalu QC Dimas ulang): PT-09 (Nek "Karena…" → tanpa "Karena", eks takut di bidikan lebar & Nek), M2-02 (potong terakhir sebelum penutup dibuang: gerak berbalik 74,6 dtk), M2-06 (bidikan hpgrup tidak dipecah: frame dobel; nekdekat eks nek takut).
- Belum QC Dimas: M2-07 (puncak bangku kembali ke akhir, sampul baru "YANG HILANG MENELEPON" — C6 p95 78,8 tetap < 80 walau teks putih besar; catat di review), M2-08 (dirender ulang 09.49; cek frame dobel 4,5 dtk), M2-09 (S4 GAGAL: adegan pembuka jam14 masuk daftar POTRET — jam yang lewat 01.13 memang ancamannya; pengecualian diputuskan Bos, jangan akali gerbang).
- 10.15: M2-08 render 09.49 masih frame dobel 4,5 & 73,3 dtk (potong geser→geser/guncang) → baris 1 & 14 diganti gerak `tajam`, antre render ulang.
- Semua render lanjut: `bash scripts/lanjut_render_14des.sh` (maks 3 render bersamaan; 4 = OOM). Jangan jalankan QC saat 3 render jalan.

## Selesai 19.00
Keputusan Bos 14.01: cerita & suara asli e712ed1, hanya visual DNA (`scripts/visual_dna_14des.py`). 10/10 QC Dimas PASS, Kantor Visual v159 (menunggu Setujui ulang), dokumen sampul lengkap, laporan/harian.md. Langkah di bawah = riwayat rencana awal.

## Langkah
1. [x] **Render selesai semua** (putaran 2; sisa render ulang perbaikan QC di Status 10.00). `bash scripts/lanjut_render_14des.sh` (aman diulang; 2 pekerja; melewati yang sudah selesai dan yang masih dirender).
   Selesai = tabel akhir skrip menulis SELESAI untuk 10 folder. Log tiap video: `antrean/<folder>/_kerja/susun_log.txt`.
2. [ ] **Cek Ken per video:** gerbang `cek_standar --suntingan` (S1 boleh SARAN), `cek_mulus` LULUS (tanpa hening mati/patah/beku),
   `cek_video` (≤ 90 dtk, ≤ 20 MB), sampul C1–C6 di log. Sampul yang gagal C3/C4/C6 (calon: kabel PT-09, radioupik M2-01, jarum M2-06):
   naikkan `terang`/`sorot` di `linimasa.json` → `python3 scripts/sampul.py antrean/<folder>` (beberapa detik, tanpa render ulang video).
   Lihat lembar frame: `python3 /tmp/susun/lembar_qc.py <out.jpg> <folder…>` (bila /tmp hilang: ambil frame 0,1,2,3 dtk + tiap 5 dtk dengan ffmpeg).
3. [ ] **review.md** (tambahkan bagian "Susun ulang DNA 14 Des" di bawah review lama): bukti angka + rubrik 10/10 arti DNA.
   Jujur: no. 5 DNA "Ratih satu-satunya narator" TIDAK bisa tanpa suara baru (tokoh lain tetap bicara, ≤ 3 suara) → 9/10, keputusan Bos.
4. [ ] **QC Dimas mandiri** (CLAUDE.md: QC Dimas PASS wajib sebelum `menunggu_persetujuan`): SATU agen (peran `.claude/agents/qc.md`) memeriksa
   10 render baru sekaligus, fokus yang berubah: urutan/potongan tidak merusak logika cerita, sambungan suara, frame pembuka & hening puncak,
   sampul jujur (benda & kata ada di video), judul tidak menyesatkan. Hasil `qc.md` per folder (KEPUTUSAN + SHA256 final.mp4 baru).
5. [ ] **Terapkan:** `python3 scripts/terapkan_susun_ulang_14des.py` → status `menunggu_persetujuan`, judul baru (hanya PT-09, M2-02, M2-03, M2-09
   yang judulnya mengulang sampul), unggah.json, paket_unggah.md, jadwal usulan 14–22 Des.
6. [ ] **Kantor Visual** (slug `12437b80-71f0-4521-b8b7-3909ace02b93`, https://claude.ai/artifact/3Foimf6mkjVzkA1X6vFhfx): unggah final.mp4 +
   thumbnail.png 10 video (`upload_asset`; ruang 470 MB / 1 GB, cukup), isi `video_asset_id`/`thumb_asset_id` di status.json,
   perbarui `kantor/status` (kartu → menunggu persetujuan, judul/sampul/jadwal baru, log, ringkasan, agen santai).
7. [ ] **Dokumen riset sampul** https://claude.ai/artifact/DPdtJqwLxk4MpqnvhPpgVD (doc `6456c1ff-ebe2-4e69-bdf3-e99716e4c658`, body `acbf064a-4dcb`):
   isi blok pending `mz3wj7kba34.80` "Sebelum dan sesudah" = gambar `python3 scripts/sampul.py <10 folder> --lembar /tmp/lembar.png --lama-dari-git e712ed1`
   (upload_asset ke slug dokumen → blob) + tabel teks/benda/judul lama → baru. Bagian Sumber sudah ✓.
8. [ ] **laporan/harian.md**: blok "Riset sampul & susun ulang DNA — Sen 14 Des" di atas. Commit & push `main`.
9. [ ] **Laporan ke Bos** (format baris CLAUDE.md): Selesai | Menunggu persetujuan (10 video + 5 keputusan riset niche: video panjang mingguan,
   jam tayang tetap 19.30, daftar monetisasi Facebook, Kotak Surat 101,3, pengisi suara manusia) | Stok | Tertunda | Biaya (vidIQ ±15 kredit, sisa ±20;
   ElevenLabs 0). Ingatkan: Bos memasang sampul di tiap platform (YouTube ikon pensil, TikTok Edit cover > Upload, IG Add from camera roll, FB Business Suite).

## Catatan
- Sudah ✓ sebelum jeda: riset sampul + aturan (skill, CLAUDE.md, README), `scripts/sampul.py`, `scripts/susun_ulang.py`, rencana 10 video,
  dokumen bagian Ringkasan/Temuan/Aturan/Cara memasang/Sumber, jadwal lanjut otomatis.
- Jangan pernah mengubah status ke `disetujui`. Jangan tampilkan `.env`. Unggah ke platform tetap manual oleh Bos.
