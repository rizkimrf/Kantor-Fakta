KEPUTUSAN: PASS
SHA256: c380d19bbf860e478b6e5d7c4c7c35180060b30ce01b60ac09c3887205fecdbe (render v2 revisi subtitle; render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 21 hari) · QC Dimas 10 Des 2026 14.15 WITA, QC ulang ±14.30 WITA (audit pertama REVISI SHA b1146178…: subtitle 3 baris) · fiksi Pendengar Terakhir 3/9, tanpa klaim fakta
Bukti QC ulang (dicek sendiri): cek_video LULUS (64,5 dtk, 15,9 MB) · cek_mulus LULUS · cek_standar LULUS · 1080x1920 30 fps, 1934 frame · cropdetect 1932/1932 crop=1080:1920 · blackdetect/freezedetect/silencedetect bersih · -14,1 LUFS, LRA 2,4 · pindai baris subtitle ke-3 (y 1360–1400, 4 fps, seluruh video): 0 kemunculan (hanya tagline outro 63,8 dtk) · lembar tiap 2 dtk penuh: tanpa regresi gambar/urutan. Audio tidak diputar.
| Rubrik | Nilai | Bukti |
|---|---|---|
| 1 Hook suara · 2 Hook gambar | ✓ ✓ | "Ada surat untuk radio kami. Dikirim sebelum radio ini ada." 10 kata, Ratih, [tanpa tag] · frame 0 wajah Ratih cemas dekat + ON AIR + teks "Ada"; 1,75 dtk amplop "Radio Kentongan 101,3 FM" |
| 3 Berdiri sendiri · 4 Kejelasan | ✓ ✓ | kalimat 1 utuh tanpa bagian lain; baris 2 rekap "penelepon 01.13 tahu namaku" · H9 LULUS, 1 bisikan 4 kata (baris 12) |
| 5 Pencerita · 6 Taruhan & tanjakan | ✓ ✓ | Ratih menuntun; 3 suara (Ratih/Nek Ijah/Dodi; Upik hanya disebut) · taruhan ±4 dtk (namaku diketahui); gudang terkunci → amplop untuk radio sebelum radio ada → tulisan = sobekan log → penyiar yang membuka hilang; tanpa selingan lucu |
| 7 Puncak · 8 Tempo gambar | ✓ ✓ | jawaban Bagian 2 (penulis log = penulis amplop) + kejutan cap pos "10 DES" = besok, kata jelas [gasps] · ±30 gambar/64 dtk; close-up kunci, lentera, karung POS, amplop, perangko, 01.13 di balik amplop, cap pos |
| 9 Teks & suara · 10 Kemasan | ✓ ✓ | -14,1 LUFS, chip per tokoh, kata kunci oranye; subtitle kini maks 2 baris di seluruh video (render awal: 3 baris di 5 titik, sudah diperbaiki) · judul 56 huruf tanpa nomor seri; sampul wajah Ratih + SEBELUM RADIONYA ADA (tidak membocorkan "besok"); komentar tersemat di dalam cerita |
**RUBRIK 10/10 (dinilai ulang mandiri, QC ulang).** Kanon cocok PT-02 (sobekan log) & PT-04 ("cap posnya tanggal hari ini… Sepuluh Desember"). Hantu hanya siluet merah Penelepon (3 dtk); tanpa darah; SUARA PUBLIK bersih (unggah.json semua platform); "Cerita fiksi…" di semua platform; untuk_anak false; label_ai & label_konten_ai true.
CQS (diagnostik, BUKAN syarat lulus): akurasi/kanon 18/20 · ide 13/15 · naskah 21/25 · visual 16/20 · kemasan 13/15 · teknis 5/5.
Temuan wajib: tidak ada (temuan subtitle 3 baris dari audit pertama: SELESAI, dicek di render baru).
Catatan (tidak menghalangi PASS berikutnya):
1. Chip "DODI" menutupi tulisan "KANTOR POS" di cap pos (58–63 dtk) — geser chip/cap sedikit ke atas bila sempat. (Kiki)
2. Jam outro (64 dtk) menunjuk ±02.00, bukan 01.13 — cetakan; samakan ke 01.13 di cetakan berikutnya. (Kiki)
3. Frame 0 teks hanya "Ada" (karaoke per kata); sama dengan cetakan PT-09 yang lulus — pertimbangkan kata kunci besar sejak frame 0. (Kiki/Putri)
4. aset_manifest.md belum ada di folder. (Ken)

5. Potongan subtitle kini kadang menyambung dua kalimat ("Suaranya gemetar. Ada", "tiga. Perangkonya perangko") — utamakan potong di titik kalimat di mesin.py. (Kiki)