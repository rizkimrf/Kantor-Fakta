# Pekerjaan lanjutan Bos 25 Des — dikerjakan di jadwal 05.15, lalu 10.30 (Bos 02.43: "karena sudah limit kamu kerjakan di jadwal berikutnya saja")
Selesai 02.45: riset 116 akun, peta niche, video panjang, kasus viral (dokumen https://claude.ai/artifact/APk28L7Gp4VctfXdJJzGCx).

## 1. Kantor Visual dibuat seamless seperti kantor akun Bos yang satunya (Bos 02.43)
- "ini tampilan kantor akun saya satunya, coba buat jadi simless seperti ini". Rekaman layar: `/home/claude/kiriman/rujukan/kantor-akun-satunya.mp4` (salinan dari unggahan Bos; tidak dimasukkan ke repo).
- Langkah: ambil bingkai tiap ±1 detik, catat susunan, navigasi, perpindahan, warna, gerak → terapkan ke Kantor (artifact 12437b80-71f0-4521-b8b7-3909ace02b93, halaman di `_kv/terbit/`). Semua fungsi & data tetap: persetujuan, Kalender, tombol Salin, centang platform, kartu usulan, pesan. Uji tampilan HP dulu, lalu perbarui halaman dan kabari Bos.

## 2. Riset lebih dalam (Bos 02.39)
- Gaya gambar video panjang DIPUTUSKAN = panggung kertas ("gaya visual menggunakan hasil evaluasi terbaru biar senada dan ciri khas"). Perbarui: `panduan/standar-video-panjang.md` §0, dokumen (bagian Biaya dan batasnya), kartu PANJANG-01/02.
- "pelajari lebih detail lagi, jangan sampai miss atau setengah setengah": cek ulang **gaya naskah**, **efek suara & akting suara karakter**, **pola viral**, **sisi emosional & kedekatan ke penonton**.
- [ ] A. Gaya naskah: korpus `/tmp/ev/riset/tr_malam.json` (24 video + views) + `/tmp/ev/akun/*naskah*` + `laporan/2026-12-24/data/youtube/`
- [ ] B. Suara: `/tmp/ev/riset/audio/*.mp3` (dan 5 berkas lama di `/tmp/ev/suara/`), lawan Cerita 5, 6, 7. Ukur nada, tempo, jeda, bisik, jumlah suara, efek, latar, hening. Alat: parselmouth, onnxruntime sudah ada. Audio hanya untuk diukur, tidak masuk repo.
- [ ] C. Pola viral: `/tmp/ev/riset/*.heat.json` = grafik "paling sering diputar ulang" YouTube (100 titik). Ambil lagi lewat Firecrawl `youtube/read` formats rawHtml, SATU video per panggilan (1 kredit); digabung lebih dari satu = gagal karena terlalu besar. Belum: AAe05qFB9cs, 4M8uB3rEykw, 6PRmswh_zm4, nTJ0n7Mz__8, uqg0o3rTjnA, JSj0mh4HE1Q, hF6a4pa-u10, ZCxtD0mHWUA, 9FXTagDqhgA, JXFpPk1WCY8. Alat baca: `/tmp/ev/riset/ambil.py`.
- [ ] D. Emosi & kedekatan: komentar video ramai (Firecrawl `youtube-com/videos/video_comments` 5 kredit per halaman, atau lewat Chrome Bos kalau tersambung), dikelompokkan tanpa menyimpan nama.
- [ ] E. Terapkan ke Cerita 8, 9, 10 (naskah + arahan suara + daftar efek), mesin suara, skill `kentongan-inti`, standar video panjang, dokumen Bos.
- [ ] F. Lapor singkat, tanya lagi izin rekam Cerita 8 & 9 (±630 kredit). Izin BELUM ada: jangan direkam.
