# Bedah performa Radio Kentongan — 10 Des 2026 (Ken)

Dokumen lengkap (diagnosis + strategi + rencana uji 14 hari): https://claude.ai/artifact/DHDjdCjfH9C5ZEYEGgtqsx

## Isi folder
| File | Isi |
|---|---|
| `metrik.py` | Alat ukur teknis satu video: durasi, LUFS, LRA, detik suara pertama, porsi bicara, perkiraan suku kata/dtk, jarak suara ke latar, potongan per menit, gerak gambar, porsi detik diam, kecerahan. Pakai: `python3 metrik.py "Nama=path.mp4" ...` (butuh ffmpeg, numpy). |
| `akurasi.py` | Uji dengar: mencocokkan transkrip otomatis dengan `naskah_suara.txt` kata per kata, hasil per baris (baris bisikan vs biasa). |
| `akurasi.json` | Hasil uji dengar PT-01 (83%; bisikan 68%, biasa 87%) dan PT-02 (85%; bisikan 76%, biasa 87%). |
| `metrik_1868.json`, `metrik_5406.json` | Ukuran teknis PT-01 dan PT-02 (render ulang dari mesin yang sama). |
| `metrik_6484.json` | Ukuran teknis video referensi (hanya angka; potongan gambar referensi tidak disimpan di repo). |
| `pt01_lembar.jpg`, `pt02_awal.jpg` | Lembar adegan PT-01 dan detik awal PT-02. |
| `subtitle_baru.jpg`, `akhir_baru.jpg` | Cek posisi subtitle (y 1110 px) dan kartu penutup (y 1060 px) setelah cetakan diperbaiki. |

## Perubahan yang sudah dipasang 10 Des
- `scripts/cek_standar.py`: H8 tidak lagi mewajibkan `[whispers]`; H9 baru (baris pertama & terakhir tidak berbisik, maks 2 bisikan ≤ 6 kata).
- `studio-aset/cetakan-horor/cetakan.html`: subtitle `top` 1395 → 1110 px; kartu penutup 1150 → 1060 px.
- `.claude/skills/kentongan-inti/SKILL.md`: aturan kejelasan suara, kalimat pertama berdiri sendiri, adegan pertama bukan jam, zona aman teks, selingan lucu tidak wajib.

Menunggu keputusan Bos: pilot format "Ratih bercerita" + menahan Musim 2; perbaikan cepat video seri yang sudah disetujui tapi belum tayang (render ulang tanpa kredit ElevenLabs, perlu disetujui ulang).
