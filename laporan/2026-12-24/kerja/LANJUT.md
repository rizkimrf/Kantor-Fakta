# PERINTAH BOS 24 Des 02.09 (dikerjakan mulai 05.00, SEBELUM langkah render di bawah)
"riset ulang lagi secara detail dan mendalam semua aspek, langkah langkah apa kekurangan kita sehingga konten kita masih stuck di 1.2-1.3 [ribu] views saja di youtube, temukan sampai akar masalahnya baru perbaiki konten kita yang belum terupload"
**Urutan: (A) akar masalah → (B) tulis putusan → (C) baru perbaiki K04–K07 dan konten lama yang belum terunggah (M2-06 dst.) → (D) render, QC, Kantor Visual.** Tetap 0 kredit ElevenLabs. Jangan mengulang isi `laporan/2026-12-23/evaluasi-penonton-pergi.md`; mulai dari yang BELUM diuji.
## A. Dugaan yang harus dibuktikan atau digugurkan dengan data (tulis tabel: dugaan · bukti · putusan)
1. **Mentok di gelombang uji pertama.** Hampir semua video, fakta maupun horor, berhenti di 1,2–1,8 rb. Cek `data/snapshot_youtube.csv`: berapa jam sampai mendatar, berapa ukuran gelombang pertama. Bandingkan 4 yang tembus (Eskalator 27,2 rb · Layar mati 4,0 rb · Jari keriput 3,9 rb · Barkod 2,9 rb) dengan sisanya: tetap menonton, sisa 5→10, rata-rata ditonton, bingkai pertama, topik.
2. **Salah penonton karena ganti niche.** Channel ini channel fakta sampai 5 Des. Bila YouTube masih menguji video horor ke penonton lama, mereka menggeser. Uji: video yang sama di YouTube vs Instagram vs TikTok (P1: IG 2,4 rb, YT 1,4 rb); tren sebelum/sesudah 8 Des; Studio → Penonton ("channel/video lain yang ditonton penonton Anda"). Bila terbukti: timbang channel baru khusus horor (keputusan Bos).
3. **Bingkai & kalimat pertama** (digeser di detik 0–2) terpisah dari **bocor detik 5–8**: hitung sumbangan masing-masing terhadap kegagalan.
4. **Durasi:** 50–60 dtk vs 25–35 dtk. Simulasikan dari kurva sendiri: berapa rata-rata ditonton bila video berhenti di puncak.
5. **Bentuk visual & suara:** gambar siluet + suara AI vs yang dipakai pemenang horor Indonesia 60 hari terakhir dari channel kecil (foto/rekaman nyata, gambar AI realistis, suara manusia). Sandingkan 10 dtk pertama mereka dengan K04–K07.
6. **Kebijakan & label:** label AI, "konten tidak autentik/berulang", peringatan di Studio, dua unggahan dalam satu jam yang saling memakan.
7. **Pasar:** apakah horor berbahasa Indonesia di Shorts memang mendapat jutaan views dari channel < 1.000 subscriber; berapa persen yang berhasil.
## Sumber & kuota
Data sendiri dulu (gratis). Web: resmi YouTube dulu, maks 20 panggilan. **vidIQ & Supermetrics baru pulih ±08.00 WITA**: bila dibutuhkan, kerjakan yang lain lebih dulu lalu jadwalkan lanjutan 08.10. Kredit vidIQ harian boleh dipakai sebatas jatah gratis; di atas itu tanya Bos.
## B. Hasil
Satu akar masalah utama + yang ikut memperparah + yang digugurkan, tiap butir dengan angka. Lalu maks 5 perubahan, urut dampak, dan apa yang TIDAK bisa diperbaiki dari dalam video. Simpan `laporan/2026-12-24/akar-masalah-youtube.md`, perbarui dokumen strategi. Jujur bila putusan malam 23 Des ternyata kurang tepat.
**K04 harus siap disetujui paling lambat sore ini untuk tayang 19.30.** Bila riset belum tuntas, kerjakan perbaikan yang sudah pasti dulu.

---
# Lanjutan 05.00 WITA, 24 Des 2026 (perintah Bos 02.07: limit menipis, sambung jam 05.00)
**Tujuan:** K04–K07 versi 2 (0 kredit ElevenLabs) selesai dirender, lulus QC, masuk Kantor Visual untuk disetujui Bos. K04 dijadwalkan 19.30 malam ini.
**Keadaan 02.10:** ronde QC-1 = REVISI untuk keempatnya; semua perbaikan sudah ada di mesin (`noir.js`, `mesin.py`, `cetakan.html`) dan di folder ini. Yang tersisa hanya render ulang + pemeriksaan:
- k04: render terakhir memuat semua perbaikan (cek `/tmp/ev/uji/k04/ok.txt` & `.mulus.txt`).
- k06b, k05b, k07b: WAJIB dirender ulang sekali lagi (perbaikan sesudah render sebelumnya: cahaya kolong & warna kulit K06; getar puncak & teks kaki K05; hantaman & lambaian K07).
**Langkah (hemat):**
1. Bila `/tmp/ev` hilang: `mkdir -p /tmp/ev/uji`, salin `alat/*` ke `/tmp/ev/`, salin k04 k05b k06b k07b ke `/tmp/ev/uji/`.
2. Untuk tiap folder yang belum jadi: `bash /tmp/ev/final.sh /tmp/ev/uji/<k>` (±5,5 menit, satu per satu, latar belakang).
3. Lihat lembar `<k>.aud_*.jpg` sekali. `python3 scripts/sampul.py /tmp/ev/uji/<k>`. `python3 /tmp/ev/pasang.py <KODE> /tmp/ev/uji/<k> antrean/<folder>` (tambah `--uji` dulu bila ragu).
4. Satu agen `qc` baru, dibatasi: ±30 pemakaian alat untuk 4 video; bandingkan dengan daftar temuan ronde 1 di `antrean/*/qc.md`.
5. Unggah 4 final.mp4 + thumbnail.png ke Kantor Visual, tulis id-nya ke status.json, `kv.py`, `db_write_files`; tandai dua `unggah_manual` K04 (facebook, instagram) `diproses: true`; commit & push.
6. Laporan singkat ke Bos: minta persetujuan K04 (lalu K05–K07) dan izin suara untuk K08–K10.
