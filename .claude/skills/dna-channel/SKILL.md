---
name: dna-channel
description: Sistem DNA channel Ternyata Begitu (Bos 1 Des 2026) — tiga mesin KLIK·TAHAN·PERCAYA, radar pola channel kecil yang meledak, kemasan judul+sampul, retensi berlapis, peta retensi per kalimat, garis merah hak cipta, dan cara memakai DNA ini untuk channel baru. Dipakai Rudi/Laras saat usulan, Putri saat naskah, Kiki saat sampul, Ken/Dimas saat gerbang mutu & evaluasi.
---
# DNA Channel — cara kerja yang bisa direplikasi
Sumber: ebook "Faceless YouTube Blueprint" + "Fair Use Formula" yang Bos beli (bagian yang aman saja), digabung dengan data TEBE.
Perbandingan lengkap: `laporan/2026-12-01/bedah-ebook-dna.md`. Kartu DNA TEBE: `referensi/kartu-dna-tebe.md`. Rincian judul/sampul/hook: `referensi/kemasan.md`.

## 1. Tiga mesin — satu sistem
**KLIK** (judul + sampul → impresi & CTR) → **TAHAN** (hook + cerita → % ditonton, rata-rata durasi) → **PERCAYA** (jadwal tetap → YouTube berani mendorong).
Satu mesin putus, seluruh sistem berhenti. Diagnosa dulu, baru perbaiki:
| Gejala | Mesin rusak | Yang diperbaiki |
|---|---|---|
| Impresi ada, CTR rendah (video panjang) | KLIK | judul/sampul (§3) — BUKAN animasi |
| CTR bagus tapi banyak pergi di 30 dtk pertama | TAHAN | janji judul-sampul tidak ditepati di 5 dtk pertama |
| Bocor di tengah (lihat peta retensi) | TAHAN | kalimat/adegan di titik bocor (§4) |
| Ditonton bagus tapi impresi kecil & naik-turun | PERCAYA | jadwal tetap, seri, jangan bolong (§5) |
Shorts: ±95% penonton datang dari feed → TAHAN (frame 0 + kalimat 1) jauh lebih penting daripada sampul. Video panjang: KLIK sama penting dengan TAHAN.
**Jangan habiskan 80% tenaga di animasi dan 5 menit di kemasan.** Video panjang wajib 3 calon judul + 2 konsep sampul + uji sampul.

## 2. Radar pola (mirroring yang sah) — setiap Jumat sebelum usulan
1. `python scripts/radar_pola.py --hari 7` (sebulan sekali juga `--hari 30`). Kata kunci: `data/radar_kata.json`. Hasil `laporan/radar/<tgl>.md` + `.html` (grid sampul).
2. Fokus channel KECIL (< 100 rb subscriber) yang views-nya jauh di atas subscriber-nya dan muncul ≥ 2 video → polanya terbukti, bukan untung sekali. Channel besar hanya pembanding.
3. Dari 5–10 video teratasnya catat: struktur judul (sebagai SLOT), emosi + warna + komposisi sampul, durasi, 5 detik pertama (tonton manual bila perlu).
4. Pakai strukturnya dengan topik & riset KITA. Contoh slot: `[benda sehari-hari], kok [hal yang terasa mustahil]?`.
5. **Setiap kartu usulan wajib punya `bukti pola`:** "struktur X dipakai channel Y (Z views dalam N hari, W subscriber)" atau angka rapor/peta retensi kita. Ide tanpa bukti = slot uji (maks 30%).
Yang ditiru: cara penyampaian. Yang TIDAK ditiru: judul persis, naskah, gambar, tokoh, nama seri. Topik yang baru meledak di akun lain: tunggu ≥ 30 hari atau ambil sudut lain.

## 3. KLIK — judul + sampul satu tim (`referensi/kemasan.md`)
- Judul ≤ 60 karakter, kata kunci di depan, memuat ≥ 1: celah penasaran · kontradiksi ("Bukan…", "Ternyata…") · skala/underdog. Tidak menipu (isi wajib menepati).
- Sampul: ≥ 1 dari 4 pemicu (kontras warna · emosi kuat · hal aneh · "ini apa?"), SATU fokus, teks 2–5 kata yang BUKAN judul.
- Judul memberi konteks, sampul memberi emosi; jangan mengulang kata yang sama.
- Video panjang & sampul baru: `python scripts/uji_sampul.py antrean/<folder>` → lihat 3 gambar di `_kerja/`; tenggelam di grid = ganti KONSEP.

## 4. TAHAN — retensi berlapis
- 0–5 dtk: langsung konflik/kontradiksi, tanpa salam, tanpa "tahukah kamu". Template hook: `referensi/kemasan.md` §Hook.
- Belokan baru: Shorts ≤ 18 dtk (U6 resep viral); video panjang tiap 60–90 dtk ("Tapi yang jarang orang tahu…").
- **Jebakan retensi:** di setiap pergantian bab, BUKA pertanyaan baru sebelum MENUTUP yang lama.
- Pertanyaan hook dijawab di akhir + 1 pertanyaan baru untuk video berikutnya (janji seri).
- Alur: hook → konflik → eskalasi → jawaban. Semua bagian menuju jawaban hook; yang tidak relevan dibuang.
- Video panjang: titik rawan 0:30, 1:00, menit 2–3 → taruh momen terkuat kedua di menit 2–3, jangan simpan semua di akhir.
- Tempo: akhir adegan ditekan, jeda napas singkat, adegan berikutnya sedikit lebih cepat.
- **Setelah tayang:** `scripts/peta_retensi.py` (sesi 18.17) → `antrean/<folder>/peta_retensi.md` menunjukkan kalimat tempat orang pergi. Pola kalimat yang bocor ≥ 2 video → aturan baru di `laporan/harian.md` dan resep (L2→L3).

## 5. PERCAYA — konsistensi & produksi
- Shorts 18.30 setiap hari; video panjang 1×/minggu di hari & jam yang SAMA (keputusan Bos).
- Cetakan tetap (HEMAT KUOTA 30 Nov): keputusan kreatif dibuat sekali, lalu diisi.
- Stok 1–2 hari ke depan supaya slot tidak bolong saat kuota/API bermasalah.

## 6. GARIS MERAH — bagian ebook yang TIDAK kita pakai
⛔ Mengunduh video/film orang (y2mate, situs film bajakan) · ⛔ "oplosan" potongan video orang + selingan stok tiap 15 dtk / mirror / color grading supaya lolos Content ID · ⛔ menyalin transkrip video pesaing lalu ditulis ulang AI · ⛔ sampul menyesatkan atau sensual ("DON'T WATCH IF UNDER 18", wanita di kawasan kumuh) · ⛔ "disclaimer fair use" sebagai tameng · ⛔ label tidak benar ("No Ads" padahal ada iklan).
Alasan: 3 teguran hak cipta dalam 90 hari = channel dihapus; konten ulang = ditolak monetisasi; menipu penonton = kebijakan metadata menyesatkan. Keunggulan kita justru 100% orisinal: riset sendiri, naskah sendiri, animasi Tebe sendiri.

## 7. Memakai DNA untuk channel baru (mis. drama plot twist)
1. Salin `referensi/kartu-dna-tebe.md` → isi versi channel baru: penonton, janji channel, format & durasi, slot judul, gaya sampul, template hook, mekanik retensi, jadwal, target angka.
2. Radar 3–5 channel kecil yang meledak di niche itu (§2) → isi slot dari bukti, bukan selera.
3. Cerita 100% orisinal (tokoh & plot sendiri). Twist ditanam sejak awal (petunjuk kecil) dan dibayar di akhir; narasi bercerita (bukan dialog), sudut orang ketiga, kalimat sambung pendek ("Singkat cerita…", "Tanpa ia sadari…").
4. Uji 10–20 video dengan jadwal tetap sebelum menilai; nilai pakai tiga mesin (§1) dan peta retensi.
