# PERINTAH BOS 24 Des 02.09 (dikerjakan mulai 05.00, SEBELUM langkah render di bawah)
"riset ulang lagi secara detail dan mendalam semua aspek, langkah langkah apa kekurangan kita sehingga konten kita masih stuck di 1.2-1.3 [ribu] views saja di youtube, temukan sampai akar masalahnya baru perbaiki konten kita yang belum terupload"
**Urutan: (A) akar masalah → (B) tulis putusan → (C) baru perbaiki K04–K07 dan konten lama yang belum terunggah (M2-06 dst.) → (D) render, QC, Kantor Visual.** ElevenLabs hanya sesuai A2 butir 5. Jangan mengulang isi `laporan/2026-12-23/evaluasi-penonton-pergi.md`; mulai dari yang BELUM diuji.
## ATURAN LIMIT (Bos 24 Des 02.13)
"kalo di jam 10.00 nanti mendekati limit lagi langsung jadwalkan lagi riset otomatisnya di jam 15.05"
- Lanjutan 15.05 WITA SUDAH dijadwalkan sebagai cadangan (limit bisa habis mendadak sebelum sempat menjadwalkan). Bila semua selesai lebih awal, batalkan jadwal itu.
- **Simpan setiap tahap:** begitu satu bagian selesai (data, bedah pesaing, bedah naskah, naskah baru, tiap render), tulis hasilnya ke `laporan/2026-12-24/`, isi "Catatan kemajuan" di bawah, commit & push. Jangan menumpuk hasil hanya di chat atau /tmp.
- Sekitar 10.00: rapikan, push, lalu lanjut hanya bila masih ada limit.
- **Urutan & tenggat (Bos 02.14: "kemudian baru lanjut perbaiki kontennya, agar bisa kejar tayang di jam 19.00/20.00")** — mengalahkan urutan di pesan pengingat 15.05: riset dulu, BARU perbaiki. Bila riset belum tuntas saat 15.05: selesaikan paling lambat 16.30 dengan bukti yang ada, lalu K04 (naskah → suara → render → QC). K04 masuk Kantor Visual paling lambat 18.30 supaya Bos sempat menonton dan menyetujui; tayang 19.00–20.00. K05–K07 sesudahnya.
**Catatan kemajuan:**
- **05.25 (selesai: data sendiri + riset web; berikutnya: bedah naskah K04–K07 → naskah v3).** Temuan sementara, angka di `data/pintu_vs_kalimat.txt`:
  1. ±1,2–1,3 rb = jatah tayang gelombang pertama, bukan ukuran mutu. P1 1.429 · P2 1.276 · P3 1.385 jatuh di kotak yang sama. Median 41 video tanpa iklan = 1.385; hanya 5 yang lewat ±1.900.
  2. Dari 100 orang yang ditunjukkan video horor: 58 geser di pintu, 13 lagi hilang sebelum detik 10 (fakta: 34 dan 10). Memperbaiki PINTU menaikkan yang tersisa di dtk 10 dari 29 → 44; memperbaiki bocor detik 5–10 hanya 29 → 36. **Putusan 23 Des (bocor detik 5–8 sebagai masalah utama) kurang tepat: pintu dua kali lebih besar.**
  3. Yang membedakan pintu = KALIMAT PERTAMA, bukan gaya gambar: benda biasa + hal mustahil tanpa nama 58,0% (50–77) · larangan/pamali 51,2% · suasana dulu 41,0% · memakai nama tokoh asing 38,5% (27–48). Selisih 18 poin, uji acak p=0,0006 (kategori dibuat sesudah melihat angka → harus diuji lagi lewat K04–K07).
  4. Noir (P1 51,2%) tidak lebih baik dari kartun (rata-rata ±50%) → gambar bukan akar masalah.
- **05.50 (selesai: bedah naskah, naskah v3, uji pembaca, gambar, render uji).** Putusan lengkap: `laporan/2026-12-24/akar-masalah-youtube.md`. Naskah v3 + linimasa + paket teks: `kerja/v3/{k04,k05,k06,k07}` (semua LULUS cek_standar & cek_monetisasi). Alat: `kerja/alat/lini3.py` (tulis linimasa), `paket3.py <KODE> <folder> [--pra]` (naskah.json, seo, unggah, paket), `suara_palsu.py` (uji gambar tanpa kredit), `final.sh <folder>` (render + cek).
  **BERIKUTNYA, sesudah sesi 09.47 merekam suara (`git pull`; cek `kerja/v3/<k>/audio/narasi.mp3`):**
  1. Salin `kerja/v3/k05` ke `/tmp/ev/uji/v3_k05`, `bash /tmp/ev/final.sh /tmp/ev/uji/v3_k05` (±5,5 menit), lalu `paket3.py K05 /tmp/ev/uji/v3_k05` (tanpa --pra), `cek_standar`, `cek_mulus`, `cek_monetisasi`, `scripts/sampul.py`. Lihat lembar `.aud_*.jpg` sekali. Sama untuk K04, lalu K06, K07.
  2. Baca `data/akar_youtube.json`; perbarui tabel di `akar-masalah-youtube.md` (tetap menonton semua video, pelanggan vs bukan, sumber trafik). Bila bertentangan dengan putusan, tulis jujur.
  3. Pasang ke `antrean/` (status `menunggu_persetujuan`, versi 3), satu agen `qc` (±30 alat), Kantor Visual, commit.
  4. **Malam ini: K05 19.00 dan K04 20.00** (K04 hanya YouTube & TikTok). K06 25 Des, K07 26 Des.
- **05.55:** dokumen untuk Bos (akar masalah + 4 naskah baru): https://claude.ai/artifact/TtpqELXQVefT6DtR2SwgQZ (container d9ca03c1-6ce8-4d53-bdc4-be9ad5a389f2, node 6316cc83-4f6a). Pengingat terjadwal: 08.03 (cek naskah pemenang sebelum rekam), 10.06 (render), 15.05 (cadangan). Web dipakai 18 dari 20 panggilan.
- **08.45:** naskah dicocokkan dengan pemenang (`data/pemenang_24des.md`). Diubah sebelum rekam: K05 baris 2 ("Nanti dia masuk") & baris 5 ("Berhenti. Kukira… dia sudah pergi.", adegan baru `k05d_lega` + `k05b_kaki` param `tiba`,`cengkeram`), K07 baris 5 ("Aman."). lini3, paket3 --pra, cek_standar, cek_monetisasi: LULUS semua. `pratinjau_noir.py` kini menerima param: `adegan@detik@kunci=nilai,…`. Kredit vidIQ hari ini habis; web 18/20. K04 & K06 tidak berubah.
- **Kunci API:** sesi chat ini TIDAK punya kunci ElevenLabs/YouTube; hanya sesi 09.47/18.17 yang punya. Rekaman suara K04–K07 v3 (izin Bos 24 Des 02.12, maks 2.000 kredit) + tarik data YouTube dititipkan ke sesi 09.47 lewat `laporan/harian.md`.

## A. Dugaan yang harus dibuktikan atau digugurkan dengan data (tulis tabel: dugaan · bukti · putusan)
1. **Mentok di gelombang uji pertama.** Hampir semua video, fakta maupun horor, berhenti di 1,2–1,8 rb. Cek `data/snapshot_youtube.csv`: berapa jam sampai mendatar, berapa ukuran gelombang pertama. Bandingkan 4 yang tembus (Eskalator 27,2 rb · Layar mati 4,0 rb · Jari keriput 3,9 rb · Barkod 2,9 rb) dengan sisanya: tetap menonton, sisa 5→10, rata-rata ditonton, bingkai pertama, topik.
2. **Salah penonton karena ganti niche.** Channel ini channel fakta sampai 5 Des. Bila YouTube masih menguji video horor ke penonton lama, mereka menggeser. Uji: video yang sama di YouTube vs Instagram vs TikTok (P1: IG 2,4 rb, YT 1,4 rb); tren sebelum/sesudah 8 Des; Studio → Penonton ("channel/video lain yang ditonton penonton Anda"). Bila terbukti: timbang channel baru khusus horor (keputusan Bos).
3. **Bingkai & kalimat pertama** (digeser di detik 0–2) terpisah dari **bocor detik 5–8**: hitung sumbangan masing-masing terhadap kegagalan.
4. **Durasi:** 50–60 dtk vs 25–35 dtk. Simulasikan dari kurva sendiri: berapa rata-rata ditonton bila video berhenti di puncak.
5. **Bentuk visual & suara:** gambar siluet + suara AI vs yang dipakai pemenang horor Indonesia 60 hari terakhir dari channel kecil (foto/rekaman nyata, gambar AI realistis, suara manusia). Sandingkan 10 dtk pertama mereka dengan K04–K07.
6. **Kebijakan & label:** label AI, "konten tidak autentik/berulang", peringatan di Studio, dua unggahan dalam satu jam yang saling memakan.
7. **Pasar:** apakah horor berbahasa Indonesia di Shorts memang mendapat jutaan views dari channel < 1.000 subscriber; berapa persen yang berhasil.
## A2. NASKAH = PRIORITAS UTAMA (Bos 24 Des 02.10)
"terutama dibagian naskah cerita harus benar benar kuat, dan cari dimana kurang menariknya dan naskah cerita seperti apa yang membuat orang tertarik menonton sampai selesai"
1. **Bedah K04–K07 kalimat demi kalimat.** Tiap kalimat: apa yang baru, pertanyaan apa yang terbuka di kepala penonton, apa yang dipertaruhkan. Tandai kalimat mati (hanya menjelaskan gambar, mengulang, atau menutup pertanyaan terlalu cepat). Cocokkan dengan kurva video yang sudah tayang.
2. **Bedah 5–8 naskah pemenang** (horor Indonesia ≥ 500 rb views, utamakan channel kecil) + Eskalator milik sendiri (sisa 5→10 = 93%): detik kejadian pertama, jumlah belokan, sudut pandang (aku/dia), dialog, benda konkret, pilihan tokoh, kalimat akhir. Ambil POLA saja, jangan menyalin cerita atau kalimat.
3. **Dugaan kelemahan kita yang diuji:** narator merangkum, bukan tokoh yang ingin sesuatu dan harus memilih · tanpa dialog · orang ketiga terasa jauh · akhir mudah ditebak dari judul pamali · puncak dijelaskan, bukan dibiarkan disadari penonton · tokoh tidak punya sesuatu yang bisa hilang · semua kalimat berirama sama · akhir berupa nasihat.
4. **Hasil:** (a) satu halaman "naskah yang ditonton habis" dengan bukti, (b) naskah baru K04–K07 berdampingan dengan yang lama + alasan tiap perubahan, (c) dicek satu pembaca independen: di kalimat mana ia ingin berhenti.
5. **Suara: DIIZINKAN BERSYARAT (Bos 24 Des 02.12).** "kalo memang perlu di buat ulang naskahnya dan memerlukan beberapa kredit elevenlabs, silahkan saja asalkan semua sudah sesuai dengan riset yang mendalam". Aturan pakainya: (a) riset A + A2 selesai dan tertulis dulu; (b) naskah baru lolos pembaca independen, `cek_standar.py`, dan `cek_monetisasi.py` SEBELUM direkam; (c) batas ±2.000 kredit untuk K04–K07 (angka yang diajukan ke Bos), satu kali rekam per video, kalimat lama yang masih kuat dipakai ulang; (d) catat kredit sebelum & sesudah. Hanya untuk sesi ini dan K04–K07: sesi 09.47/18.17 serta K08–K10 tetap menunggu izin Bos.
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
