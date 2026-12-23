# Kenapa penonton pergi & jangkauan mentok (Ken, 23 Des 2026 malam)
Permintaan Bos 23 Des 23.33: apa kekurangan konten yang sudah tayang, kenapa tidak tembus 80% sampai akhir, kenapa jangkauan ±1,5 ribu.
**Status: bagian "Usulan" MENUNGGU KEPUTUSAN BOS. Aturan format di skill belum diubah.** Laporan ini mengoreksi `laporan/2026-12-19/bedah-total.md`.

## 1. Titik bocor (kurva YouTube, 16 video horor & 28 Shorts fakta di `data/retensi/`)
| Median, % dari penonton yang bertahan di awal | dtk 5 | dtk 10 | sisa 5→10 | dtk 30 | akhir | sisa 10→akhir |
|---|---|---|---|---|---|---|
| Horor (16) | 107 | 68 | **62%** | 40 | 23 | 33% |
| Fakta (28) | 110 | 89 | **81%** | 59 | 21 | 24% |
| Eskalator (27.202 views) | 122 | 113 | **93%** | 90 | 56 | 49% |
- Bocor TERBESAR jatuh di detik 5,1–8,0 di **16 dari 16** video horor. Setelah detik 10 horor menahan lebih baik daripada fakta. Selisih kita terjadi di 5 detik itu.
- Kalimat kedua di titik itu: 6× "Aku Ratih, penyiar…", P1 "Malam ini Salma menjaga adiknya, Udin, di rumah pinggir sungai di Martapura", sisanya latar/penjelasan. Dua yang paling sedikit bocor, PT-07 (sisa 76%) dan PT-08 (71%), kalimat keduanya langsung **kejadian** ("Malam ini jarumnya jalan sendiri", "Malam ini goresannya bertambah sendiri").
- Eskalator, Barkod, Pintu minimarket (sisa 88–93%): tiap 1,5–3,5 dtk satu jawaban lalu pertanyaan baru ("Nggak ada gudang." "Bukan." "Tapi siapa yang narik rantainya?").
- Kalimat pertama bernama tokoh (Upik/Dodi, 6 video) bertahan rata-rata 36%, tanpa nama (9 video) 46% (engaged ÷ views, Supermetrics; n kecil).
- P1 per 100 orang yang kebagian (perkiraan, 51,2% × kurva): dtk 5 ±54 · dtk 10 ±33 · dtk 30 ±21 · akhir ±13.
- Kejadian aneh pertama (waktu narasi): P1 dtk 16 · P2 dtk 15 · P3 dtk 25 · K04 dtk 18 · K05 dtk 8–15 · K06 dtk 13 · K07 dtk 21. "Kos Bu Darmi" (6,5 jt): dtk 2–4.

## 2. Yang SUDAH DICEK dan bukan penyebab utama
- Jumlah potongan gambar: M2-04 punya 5 bidikan di 10 dtk pertama, bocornya paling parah (sisa 51%); P1 cuma 2 bidikan, sisa 61%.
- Gelap: petak hampir hitam sampul pemenang 4–85%; Malam Lampor (1,9 jt) yang 85%. Punya kita 56–59%.
- Durasi: pemenang 65–150 dtk. Pengikut: @arsipmencekam 728 pengikut, ada video 193,7 rb.
- Komentar: 429 rb views = 6 komentar; 193,7 rb = 14. **Syarat Gerbang Pasar "≥ 5 komentar/1.000" salah** dan jangan dipakai lagi untuk meluluskan/menggagalkan.
- Wajah tokoh saja: PT/M2 punya wajah berekspresi dan tetap 28–54% di awal.

## 3. Ukuran yang masuk akal
- Studio 19 Des: tetap menonton 42,4%. Studi Paddy Galloway (2023, 5.400 Shorts): yang terbaik 70–90%, < 60% jarang naik. Era fakta kita median 65,7%.
- 80% sampai detik terakhir bukan patokan: Eskalator pun 56%.
- Dua akun horor pembanding, 24 reel terakhir: 3 tembus 100 rb, 16 di 5–50 rb. Jangan menjanjikan jutaan.
- **Patokan baru (usulan):** tetap menonton ≥ 65%; sisa detik 5→10 ≥ 80%; lalu rata-rata ditonton ≥ 80%.

## 4. Kesalahan Ken
- Skill §FORMAT 19 DES "Ketukan" menulis kalimat 1 = pantangan dan "2–10: siapa, di mana, malam ini". Itu titik bocornya. Gerbang Pasar 21 Des sudah melarang perkenalan di kalimat 2, tetapi dua aturan itu bertabrakan di dokumen yang sama dan K04–K07 tetap diloloskan. `cek_standar.py` S2 juga meloloskan "Malam ini, …".
- P3 diproduksi dua kali 20 Des: 979 huruf, ±509 kredit terbuang.

## 5. Usulan
1. **K04–K07 disusun ulang, 0 kredit** (`scripts/susun_ulang.py`, resep `laporan/2026-12-23/susun-ulang/k04–k07.json`): mulai dari kejadian, kalimat kedua kejadian berikutnya, latar masuk hanya saat dibutuhkan, pantangan jadi kalimat penutup yang menyambung ke gambar pertama. K04 sudah dirender sebagai contoh untuk Bos (52 dtk; `cek_standar` LULUS; `cek_mulus` menolak render kedua di puncak dtk 35–36: hening 0,6 dtk & potong keras, render pertama LULUS → setel saat produksi; belum QC Dimas). Hanya pembuka yang berubah → uji bersih atas dugaan ini. K05: ganti gambar pertama (lorong kosong terlalu sepi; coba `k05_mata`).
2. **Dua cerita baru** (orang pertama "aku", rumah/keluarga sendiri): *Asin* (galon habis tiap malam) dan *Kak, Silau* (yang di pojok kamar). Pencarian web singkat tidak menemukan cerita yang sama.
3. Bila disetujui: perbaiki §Ketukan di skill, hapus syarat komentar, tambah gerbang otomatis (kejadian pertama ≤ 3 dtk; kalimat 2 tidak boleh berawalan "Malam ini/Aku Ratih" atau memuat nama tempat).
4. Hasil dibaca dari kurva K04 ±48–72 jam sesudah tayang. Bila sisa 5→10 tidak naik, dugaan ini salah dan ditulis apa adanya.
