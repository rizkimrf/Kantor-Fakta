KEPUTUSAN: PASS
SHA256: be08b0a727ebe4224784c56ffd7b4897e2a4930117a21a9b7f644a5d52bd4bb8 (render visual DNA 14 Des, 18.50; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · versi "cerita & suara persis e712ed1, ganti visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir II 2/9, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri):** cek_mulus LULUS (67,3 dtk, 23 transisi; frame dobel 64,63–64,67 hilang) · cek_video LULUS (16,3 MB, audio ada) · sampul.py LULUS (C1 3 kata, C2 y 1000–1302, C3 33,8, C4 34,4, C6 92,9, C5 "NOMOR SERINYA|*SAMA*") · `git diff e712ed1 --stat` naskah_suara.txt & audio/narasi.mp3 KOSONG → cerita & suara = versi Bos · dilihat: lembar 2 dtk (8x6), 60–67 dtk @3 fps (7x3); YAVG 63,5–65,7 dtk mulus tanpa balik arah. Gerbang S1/S2/S5/S12 `cek_standar --suntingan` gagal by design (keputusan Bos 14.01), bukan temuan.
**Temuan lama 64,40–64,87 dtk: BERES** — tamutangan (jam tangan) → potong keras ke kakek ±63,9 dtk pada "tujuh sembilan."; tidak ada denyut gelap/frame dobel.
**Judul (akan dipasang Ken):** "Jam satu malam, seorang kakek datang membawa radio Upik" — jujur (jam tangan, kakek membawa radio Upik tampil), tidak mengulang kata sampul. Setuju.
**Temuan wajib:** tidak ada.
**Catatan (tidak menghalangi):** ±64,7–65,5 dtk kilat statis terang lembut di kakek pada kata terakhir (YAVG naik-turun halus 35→63→35), dibaca sebagai hantaman, bukan glitch. Akhir: larut kakek → kartu ON AIR/jam "Masih ada yang belum tidur?" rapi. Wajah: Ratih cemas/takut di 60–63 dtk, Dodi cemas, Upik kaget; kakek tersenyum mata tertutup (±14, ±42–46, 64–66 dtk) sesuai narasi "Kakek itu tersenyum", dibaca seram. 0–1,4 dtk judul pembuka & teks bawah menimpa tepi pelat/label UPIK/TAMU — 790113 tetap terbaca. Tidak ada tulisan aneh.
**PASS — PENGECUALIAN rubrik no. 5, keputusan Bos (Ratih bukan satu-satunya narator).** Versi baru wajib disetujui ulang Bos.

## Riwayat QC

### QC sebelumnya (render visual DNA 14 Des, 18.02)
KEPUTUSAN: REVISI
SHA256: 6c9df4ac7994f47efc3db13515d990e224f9c3c5257630972a43ca3484193d0d (render visual DNA 14 Des, 18.02; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · versi "cerita & suara persis e712ed1, ganti visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir II 2/9, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu):** **cek_mulus TIDAK LULUS: "gerak tersendat (frame dobel) di 64,63 & 64,67 dtk"** (67,3 dtk, 22 transisi) · cek_video LULUS (16,3 MB, audio ada) · sampul.py LULUS (C1 3 kata, C2 y 1000–1302, C3 33,8, C4 34,4, C6 92,9, C5 "NOMOR SERINYA|*SAMA*") · `git diff e712ed1` naskah_suara.txt & audio/narasi.mp3 KOSONG → cerita & suara = versi Bos · `eks_tegang_14des.py --cek` ubah 0 · dilihat: lembar 2 dtk (8x6), 0–3 dtk @4 fps, 63,5–65,9 dtk @10 fps, 64,5–64,8 per frame, thumbnail.png. Gerbang S1/S2/S5/S12 `cek_standar --suntingan` gagal by design (keputusan Bos 14.01), bukan temuan.
**Judul (akan dipasang Ken):** "Jam satu malam, seorang kakek datang membawa radio Upik" — jujur (jam tangan 01.13, kakek membawa radio Upik tampil), tidak mengulang kata sampul. Bukan temuan render.
**Temuan wajib (Kiki/Ken, 0 kredit):**
1. **64,40–64,87 dtk (bidikan `tamutangan` diam, "…tujuh sembilan.", tepat sebelum potong ke kakek 64,93):** penyebab frame dobel BUKAN gerak tangan (bidikan sudah diam) melainkan denyut gelap: kecerahan rata-rata 39 → 19 → 33 dengan dasar datar 2 frame (64,63–64,70, selisih 0,49/0,39 vs ±2–3 di kiri-kanan). Hilangkan denyut gelap itu di potongan tamutangan (atau potong keras ke kakek tepat di dasar gelap ±64,63) sehingga kecerahan tidak berbalik arah; render visual ulang, cek_mulus wajib LULUS.
**Catatan (tidak menghalangi):** 0–1,4 dtk judul pembuka menimpa tepi atas pelat & teks bawah menimpa label UPIK/TAMU — angka 790113 tetap terbaca, berubah merah ±0,75 dtk (sampul merah). Wajah: tidak ada baris tegang ≤ 0,1; Ratih/Dodi cemas-takut, Upik kaget; kakek tersenyum mata tertutup (±14, ±42–46, ±62 dtk) sesuai narasi, dibaca seram. Tidak ada tulisan aneh.
**Rubrik no. 5:** PENGECUALIAN keputusan Bos (Ratih bukan satu-satunya narator). Versi baru wajib disetujui ulang Bos.

### QC sebelumnya (render susun ulang DNA putaran 3, 11.07)
KEPUTUSAN: PASS
SHA256: 2eb5e740a52f55ede5fef2a1d6bfd6d29a1523c31f5df0bc4912b72943201cab (render susun ulang DNA 14 Des putaran 3, 11.07; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 3 · fiksi Pendengar Terakhir II 2/9, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (76,0 dtk, 30 transisi; temuan 74,63 hilang) · cek_standar --suntingan LULUS (S1 10 kata, S2, S4 noseri tajam, S5 1,04, S6, S12 2 hantaman, S13 44 bidikan zoom 25%/diam 1/sentak 12/potong keras 98%/noir, C5, D1 76,0, D2 1,74) · cek_video LULUS (18,1 MB) · sampul.py LULUS (C1 3 kata, C2 y 1000–1302, C3 33,8, C4 34,4, C6 92,9, C5). Dilihat: lembar 1/4 dtk, 0–3 dtk @4 fps, 66–76 dtk @2 fps, 70–76 dtk @5 fps, thumbnail.png.
**Naskah vs e712ed1:** sama dengan putaran 1–2 — baris "Pabrik nggak pernah…" jadi kalimat 1, perkenalan Ratih dibuang; acuan utuh ("Pintu kubuka" ↔ kakek di pintu), puncak "tahun tujuh sembilan" + baju kering tidak bocor, jawaban kanon tetap.
**Temuan lama 74,2–75,0 dtk: BERES** — siluet kakek → kilat statis 73,4 dtk → siluet diam → larut ke kartu ON AIR 74,6–75,0 tanpa gerak berbalik. Temuan 67,8–70,1 tetap beres (Ratih cemas di hening).
**Sampul/judul:** pelat 790113 UPIK/TAMU "NOMOR SERINYA SAMA" (ada di 0–3 & ±44 dtk, jujur). Judul "Jam satu malam, seorang kakek datang membawa radio Upik" (55 huruf): jujur (lewat jam satu, kakek membawa radio milik Upik), kait di 40 huruf pertama, tidak mengulang kata sampul. Setuju.
**Rubrik 10/10 (penilaian ulang mandiri):** 1 ✓ Ratih 10 kata mulai ≤0,3 dtk · 2 ✓ pelat kembar bergerak + teks sejak frame 0 · 3 ✓ · 4 ✓ · 5 PENGECUALIAN, keputusan Bos (Ratih 101/132 kata = 77%, ada Upik & Dodi; tak bisa tanpa suara baru) · 6 ✓ · 7 ✓ "tahun tujuh sembilan" di close-up jam tangan · 8 ✓ 44 bidikan · 9 ✓ · 10 ✓.
**Temuan wajib:** tidak ada.
**Catatan (tidak menghalangi):** 0–2,7 dtk teks bawah menimpa label UPIK/TAMU pelat (terbaca). Kakek tersenyum mata tertutup 55–57 & 70–72 dtk sesuai narasi, dibaca seram. Skrip lanjut_render_14des.sh menulis "selesai v2" walau cek_mulus GAGAL (lihat M2-07) — Ken perlu menjadikan cek_mulus syarat "selesai".
**PASS — PENGECUALIAN rubrik no. 5, keputusan Bos.** Versi baru wajib disetujui ulang Bos.

KEPUTUSAN: REVISI
SHA256: 8ddf840aefbaff2fe82a9ce7ce1b6bddc13ea92afe287df4d3be3c7e67bed553 (render susun ulang DNA 14 Des putaran 2; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 2 · fiksi Pendengar Terakhir, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, 14 Des putaran 2):** **cek_mulus TIDAK LULUS: "gerak patah/berbalik arah di 74,63 dtk"** (76,0 dtk, 30 transisi; render pagi LULUS) · cek_standar --suntingan LULUS (S1 10 kata, S2 ok, S4 noseri tajam, S5 1,04, S6, S12 2 hantaman, S13 44 bidikan zoom 25%/potong keras 98%/noir, C5, D1 76,0, D2 1,74) · cek_video LULUS · sampul.py LULUS (C1 3 kata, C3 33,8, C4 34,4, C6 92,9, C5); thumbnail identik byte.
**Naskah:** sama dengan putaran 1 (logika utuh, puncak "tahun tujuh sembilan" tidak bocor).
**Temuan lama 67,8–70,1 dtk: BERES** — Ratih kini cemas/takut di hening sebelum "Jawabnya pelan. Tahun tujuh sembilan" (lembar 1 fps 63–75 dtk).
**Sampul/judul:** pelat 790113 UPIK/TAMU, jujur. Judul "Jam satu malam, seorang kakek datang membawa radio Upik" (55 huruf): jam tangan 01.13 tampil, tidak mengulang kata sampul. Setuju.
**Temuan wajib (Kiki/Ken, 0 kredit):**
1. 74,2–75,0 dtk: sambungan bidikan siluet kakek (hujan) → kartu penutup ON AIR — potongan terakhir hasil pecah_bidikan berbalik arah gerak tepat saat larut ke penutup (cek_mulus 74,63). Samakan arah gerak potongan terakhir dengan potongan sebelumnya atau jadikan `diam`, lalu potong keras/larut ke penutup; render ulang, cek_mulus harus LULUS.
**Catatan:** kakek tersenyum mata tertutup di 55–57 dan ±70–72 dtk — sesuai narasi "Kakek itu tersenyum", dibaca seram; biarkan. 0–2,7 dtk teks bawah menimpa label UPIK/TAMU (terbaca).
**Rubrik no. 5 (Ratih satu-satunya narator):** Ratih 101/132 = 77%, ada Upik & Dodi kata — PENGECUALIAN keputusan Bos (bukan cacat render).

KEPUTUSAN: REVISI
SHA256: 67aa7e20f8e84e68aa1f42f0029d30e368bfcea66fa6cc8a43c2ea1ea5d6df39 (render susun ulang DNA 14 Des; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · fiksi Pendengar Terakhir II 2/9; isi, suara & fakta tidak berubah dari QC lama
**Bukti (dijalankan Dimas sendiri, 14 Des ±07.50):** cek_mulus LULUS (76,0 dtk, 30 transisi) · cek_standar --suntingan LULUS (S1 10 kata, S2 ok, S4 noseri tajam, S5 1,04, S6 judul 0–3 dtk/label 3 dtk, S12 2 hantaman sesudah hening, S13 44 bidikan zoom 25%/potong keras 98%/noir, C5 cocok, D1 76,0, D2 1,74) · cek_video LULUS · sampul.py LULUS (C1 3 kata, C2 y 1000–1302, C3 33,8, C4 34,4, C6 92,9, C5).
**Naskah baru vs e712ed1:** baris lama 11 ("Pabrik nggak pernah…") dipindah ke kalimat 1, baris perkenalan Ratih dibuang. Urutan logis, tidak ada rujukan yang hilang ("Pintu kubuka" tetap menyambung "Kakek di pintu studio"). Puncak (tahun 79, baju kering) tidak bocor.
**Sampul:** dua pelat 790113 UPIK/TAMU — ada di video (0–3 dtk & ±44 dtk), jujur, tidak menunjuk A1–A5. Catatan: 790113 juga detail II-E03 (79 + 01.13); tidak ditunjuk/dijelaskan, boleh.
**Judul baru Ken** "Jam satu malam, seorang kakek datang membawa radio Upik" (55 huruf): jujur (latar naskah "lewat jam satu", jam tangan 01.13 tampil, kalimat 2 = kakek membawa radio milik Upik), tidak mengulang kata sampul. Setuju; judul lama mengulang "nomor serinya sama".
**Temuan wajib (Kiki/Ken, 0 kredit):**
1. 67,8–70,1 dtk (hening 0,7 dtk tepat sebelum hantaman "Jawabnya pelan. Tahun tujuh sembilan"): bidikan Ratih hasil pecah_bidikan kehilangan `eks takut` — wajah Ratih tenang/tersenyum tipis di detik paling tegang. Perbaikan: beri `eks: {ratih: takut}` pada potongan kedua (atau ganti dengan `tamutangan`/jam tangan 01.13), render ulang, QC ulang. Pola sama terlihat di M2-05 — kemungkinan bug pecah_bidikan.py (eks tidak diwariskan ke potongan); cek semua folder.
**Catatan:** 0–2,7 dtk teks bawah menimpa label "UPIK/TAMU" pelat (terbaca, tidak kritis). Kakek tampil utuh & tersenyum (52–67 dtk) sama seperti versi lama yang lulus; tanpa darah.
**Rubrik no. 5 (Ratih satu-satunya narator):** Ratih 101/132 kata = 77% (< 80%), ada Dodi & Upik. Tidak bisa dipenuhi tanpa suara baru — PENGECUALIAN, keputusan diserahkan ke Bos (bukan cacat render).

## Riwayat QC versi lama (e712ed1)

KEPUTUSAN: PASS
SHA256: 67d53ed5de500989d0fc09bd3fbb3dc9398529821f0f75574e45eba98a28eb57 (QC ulang setelah REVISI ke-1; hash lama f0ff6979…e0fe9160 GUGUR; render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 21 hari) · QC Dimas 10 Des 2026 · fiksi Pendengar Terakhir II 2/9, tanpa klaim fakta · label_ai true · untuk_anak false
Bukti (dicek sendiri): cek_video LULUS (67,3 dtk, 17,2 MB) · cek_mulus LULUS (5 transisi) · cek_standar LULUS (H9 0 bisikan) · 1080x1920 30 fps, 2020 frame · cropdetect 2018/2018 crop=1080:1920 · freezedetect/blackdetect/silencedetect(-50 dB) bersih · -14,2 LUFS, LRA 2,8. Frame: 0–9 dtk (2 fps), 19–25 dtk (3 fps), 53–60 dtk (3 fps), 60–67 dtk (2 fps), lembar tiap 3 dtk, full-res 0,5/7,6/22,6 dtk.
| Rubrik | Nilai | Bukti |
|---|---|---|
| 1 Hook suara · 2 Hook gambar | ✓ ✓ | Ratih 8 kata, normal, mulai ±0,05 dtk · frame 0 sosok kakek + subtitle; 1,5 dtk close-up radio + jam tangan 01.13 |
| 3 Berdiri sendiri · 4 Kejelasan | ✓ ✓ | baris 2 = siapa Ratih + rekap ganjil · H9 LULUS |
| 5 Pencerita · 6 Taruhan & tanjakan | ✓ ✓ | Ratih + Upik + Dodi · kembar → no. seri 790113 → goresan + bekas pegawai kantor pos → baju & sepatu kering; tanpa selingan lucu |
| 7 Puncak · 8 Tempo gambar | ✓ ✓ | baju & sepatu kering + "tahun tujuh sembilan" di close-up jam tangan · ±27 adegan/67 dtk; radio kedua kini punya close-up `duaradio` |
| 9 Teks & suara · 10 Kemasan | ✓ ✓ | subtitle zona cetakan, chip per tokoh, -14,2 LUFS · judul 54 huruf tanpa nomor; sampul wajah Ratih + RADIO KEMBAR; komentar tersemat di dalam cerita |
**RUBRIK 10/10.** Status temuan lama:
1. [SELESAI] 20,6–23,7 dtk: di "Tapi" (±21,5 dtk) potong ke `duaradio` sampai ±23,7 dtk (>2 dtk), label UPIK/TAMU di y ±980, di atas zona UI. Model konsisten: radio Upik, radio tamu, radio di tangan kakek & close-up 1,5/16–20/61–64 dtk semua berantena, tali merah, goresan "//"; radio Upik punya gantungan (pembeda yang wajar).
Saran (a) [SEBAGIAN] kakek naik, tapi chip KAK RATIH masih menutupi separuh bawah radio kakek di shot `tamu` (0–1,5 · 13–16 · 53–60 dtk); radio tetap terbaca. Klaim review.md "tidak tertutup label" kurang tepat. Tidak menghalangi. (b) [SELESAI] 4,5–8,5 dtk close-up radio Upik (tutup baterai KOSONG = kanon cetakan). (c) [SELESAI] "Tahun tujuh sembilan" di close-up tangan + jam tangan, lalu dentum + kakek tajam.
Temuan baru: tidak ada kerusakan (tanpa frame beku/hitam, crossfade halus, tanpa bingkai). Catatan kecil: teks "KOSONG" di radio 4,5–8,5 dtk setengah tertutup chip — bisa dibaca sebagai detail ulang-tonton, biarkan.
Kanon: II 1 → II 2 nyambung; II-E02 jam tangan 01.13 terlihat ✔; kakek tidak seram, tanpa hantu/darah, Upik aman ✔. SUARA PUBLIK bersih ✔. "Cerita fiksi…" ada ✔.
CQS (diagnostik, BUKAN syarat lulus): akurasi/kanon 19/20 (fiksi, kanon rapi) · ide 13/15 (radio kembar segar) · naskah 21/25 (tanjakan jelas, penutup kuat) · visual 17/20 (close-up lengkap, chip masih tumpang di radio kakek) · kemasan 13/15 (sampul tanpa radio) · teknis 5/5 (semua cek bersih).
Sisa non-blokir: aset_manifest.md belum ada (Ken; aset dari cetakan sendiri + suara ElevenLabs akun Bos).
