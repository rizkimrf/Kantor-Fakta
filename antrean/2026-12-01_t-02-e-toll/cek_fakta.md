# Cek fakta & mutu — T-02 Kartu e-toll (Ken, Sel 1 Des 2026 10.55 WITA)
**Hasil: LULUS → produksi.** `scripts/cek_standar.py`: LULUS (setelah perbaikan parser ID klaim bersufiks huruf, mis. K1b — bug skrip, bukan naskah).

| Kalimat naskah | Klaim | Status | Catatan Ken |
|---|---|---|---|
| Gerbang "nyalain" kartu, tanpa baterai | K1, K1b | VERIFIED / PARTIAL | kartu pasif ISO 14443, daya dari medan pembaca; benar |
| Medan magnet tak kelihatan, gulungan kawat tipis menangkap → setrum kecil → chip menyala sebentar | K1 | VERIFIED | bahasa lisan untuk induksi; tidak menyesatkan |
| Makin jauh makin lemah, ditempel, paling jauh beberapa senti | K2 | VERIFIED | tanpa angka 10 cm — aman |
| Kartu "nggak bisa teriak balik", jawab dengan mengganggu medan | K3 | VERIFIED | load modulation; benar |
| Ditekuk berkali-kali, kawat/sambungan **bisa** putus; saldo masih di chip | K7, K4 | PARTIAL / VERIFIED | kata "bisa" dipertahankan, tanpa "pasti" |
| Tol tertutup: chip mencatat gerbang masuk, keluar dibaca dari kartu yang sama | K5 | PARTIAL | sesuai keterangan Jasa Marga/BPJT di berita; tanpa angka denda |
| Penutup janji seri T-06 "besok" | — | — | T-06 terjadwal Rab 2 Des (usulan disetujui Bos) |

Tidak dipakai: K6 (UNVERIFIED), K9, K10 (CONFLICTING), K8 (tahun). Tanpa merek bank/chip, tanpa nasihat keuangan.
Cocok dengan `seo.md` Rudi: judul "Kartu e-toll, kok bisa jalan tanpa baterai?", teks layar pertama "TANPA BATERAI?", sampul "NYALANYA DARI MANA?", penutup T-06.
Resep viral (format B): frame 0 aksi kartu di gerbang · bantah "Bukan." ±4,6 dtk (≤ 6) · penampang · celah terpanjang ±13 dtk · pertanyaan kedua 55% · Nadia ≤ 3 kalimat, ditutup "Ooh… ternyata begitu." · penutup 1 kalimat janji seri tanpa perintah.
Baca keras: terdengar seperti teman di antrean tol, bukan pelajaran — lulus. Catatan sumber: domain Wikipedia/BI/bank diblokir jaringan sesi; isi K1–K4 cocok dengan pengetahuan teknis standar ISO/IEC 14443 & regulasi BI chip-based.
