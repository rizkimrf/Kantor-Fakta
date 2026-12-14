KEPUTUSAN: REVISI
SHA256: 55b4b0a58ca483bb90592447d61009edd52a71fd373ff5c61efd6d47aa2f15ab (render susun ulang DNA 14 Des; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · fiksi Pendengar Terakhir II 7/9; isi, suara & fakta tidak berubah dari QC lama
**Bukti (dijalankan Dimas sendiri, 14 Des):** cek_mulus LULUS (78,3 dtk, 26 transisi) · cek_standar --suntingan LULUS (S1 SARAN "Bangku warung itu kosong.", S2 ok, S4 bangkuradio tajam, S5 1,0, S6, S12 1 hantaman, S13 43 bidikan zoom 19%/potong keras 98%, C5, D1 78,3, D2 1,85) · cek_video LULUS · sampul.py LULUS (C1 2 kata, C3 29,0, C4 25,7, C6 89,8, C5).
**Naskah baru vs e712ed1:** baris PENUTUP lama ("Bangku warung itu kosong. Radio kuning Upik masih menyala.") dipindah menjadi kalimat 1; selingan Nek Ijah "Minum dulu" dibuang (baik). Masalah: kalimat penutup itu adalah PUNCAK bagian ini (Upik hilang 01.12, alur II 7). Kini puncak bocor di detik 0, dan diulang oleh sampul/judul pembuka "BANGKUNYA KOSONG"; akhir video tinggal "Upik!" di atas jam lalu kartu studio — bangku kosong tidak muncul lagi, sehingga puncak tidak tuntas di akhir (rubrik no. 7). Bertentangan dengan aturan "jangan bocorkan puncak di kalimat 1" dan sampul "tidak membocorkan puncak".
**Sampul:** radio kuning menyala + sarung di bangku warung — ada di video, jujur, tidak menunjuk A1–A5; tetapi isinya = puncak. Judul "Telepon merah berdering sendiri, suaranya Laila" (47 huruf) jujur, tidak mengulang kata sampul.
**Temuan wajib (Ken/Kiki, 0 kredit):**
1. Kembalikan "Bangku warung itu kosong. Radio kuning Upik masih menyala." ke akhir (sesudah "Upik!", dengan hening + hantaman). Buka dengan "Telepon merah studio berdering sendiri. Suaranya adikku yang hilang." (9 kata, keanehan) dengan ancaman telepon merah di frame 0.
2. Sampul & judul pembuka baru (C5) dari kejanggalan pembuka, mis. telepon merah berdering tanpa orang — teks 2–4 kata yang tidak mengulang kata judul YouTube (judul lalu perlu disesuaikan, mis. dibuka "Suara adikku yang hilang…"). Bila Bos sengaja memilih pembuka "kilas maju", tulis keputusan itu di status.json; Dimas akan menilai ulang dengan catatan tersebut.
**Catatan:** Nek Ijah tersenyum (±60 dtk) & Ratih/Dodi kecil tersenyum (±12 dtk) — pertimbangkan eks takut; periksa bug eks pecah_bidikan.
**Rubrik no. 5:** Ratih 115/145 kata = 79%, ada Penelepon & Nek Ijah — PENGECUALIAN, keputusan Bos.

## Riwayat QC versi lama (e712ed1)

KEPUTUSAN: PASS
SHA256: de3bbdec1596a0f92d56516f40072a9a083aa695fd5bca72fd43304080e14694 (render ulang 12 Des 12.25; render ulang lagi = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 23 hari) · QC ulang Dimas 12 Des 2026 · fiksi Pendengar Terakhir II 7/9, tanpa klaim fakta
## QC ulang putaran 1 (render lama 6f0b22d8…b534 = REVISI 9/10; temuan 1–2 + 2 catatan kecil)
Bukti (dicek sendiri): cek_video LULUS (63,3 dtk, 16,5 MB) · cek_mulus LULUS (6 transisi) · cek_standar LULUS · 1080x1920 30 fps · cropdetect 1080:1920:0:0 di 1897/1897 sampel · black/freeze bersih · -14,1 LUFS, LRA 4,1 · audio tidak disuarakan ulang; waktu_kata = naskah_suara 152/152 kata. Frame: 0; 4,2; 4,8; 5,3; 16,3; 17; 18; 19,3; 21,6; 22,3; 23; 37,5; 39; 39,6 + lembar tiap 2,5 dtk.
| Temuan lama | Status | Bukti |
|---|---|---|
| 1 Subtitle menutupi telepon | BERES | 4,2–5,4 & 21,5–23,1 dtk: telepon merah utuh (gagang, dial, lampu) di atas kotak subtitle; chip PENELEPON pink terbaca di latar gelap |
| 2 II-E06 belum dibayar | BERES | data/easter_egg.json II-E06 status "dibayar", dibayar_di 2026-12-16_m2-07-yang-menggantikan |
| Catatan ON AIR fasad | BERES | 17–19,3 dtk papan fasad kantor pos padam; 37,5 dtk papan studio redup → 39,6 dtk menyala saat "kunyalakan" |
| Catatan Upik tersenyum | BERES | 16,3–19,3 dtk "Tahun ini Upik" Upik takut, tidak tersenyum |
RUBRIK 10/10: 1 ✓ Ratih 9 kata mulai 0,1 · 2 ✓ wajah Ratih kaget + telepon berdering, teks frame 0 · 3 ✓ · 4 ✓ H9 · 5 ✓ 3 suara · 6 ✓ taruhan 16,2 dtk, tanjakan rencana→L→ON AIR→kalender 14→jam · 7 ✓ "Upik!" → bangku kosong + radio kuning · 8 ✓ ±28 ganti/mnt, close-up tiap benda · 9 ✓ subtitle zona cetakan tidak menutupi benda, chip per tokoh, -14,1 LUFS · 10 ✓ judul 47 huruf, sampul wajah Ratih + LAILA MENELEPON, komentar di dunia cerita. Nilai 10/10.
Kerusakan baru: tidak ada (lembar penuh 0–63 dtk; meja naik tidak memotong tokoh/benda lain, tanpa glitch/bingkai hitam). Kanon & easter egg tetap (II-E04 & II-E06 dibayar, II-E07 "W" tertanam tak disebut). Aman iklan ✓; SUARA PUBLIK ✓; untuk_anak false; label_ai true.
Catatan kecil (tidak menghalangi): aset_manifest.md belum ada (Ken).
CQS (diagnostik, BUKAN syarat lulus): akurasi/kanon 19/20 · ide 14/15 · naskah 22/25 · visual 19/20 · kemasan 14/15 · teknis 5/5.
