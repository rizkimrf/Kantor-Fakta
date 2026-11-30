# Manifest aset — S-1 eskalator (Kiki, 30 Nov 2026)
| ID | Aset | Sumber/lokasi | Lisensi/dasar pakai | Status |
|---|---|---|---|---|
| S1 | Narasi dua suara: Tebe (Dakocan) + Nadia (Cahaya), eleven_v4, dibuat sekali sebelum tahap ini | `audio/narasi_asli.mp3` + `audio/waktu_kata_asli.json` | ElevenLabs berbayar akun channel; label konten AI saat unggah | asli disimpan |
| S2 | Narasi dipadatkan: 24 celah hening dipotong ke 0,12 dtk (crossfade 15 ms), TANPA dipercepat; 59,1 → 55,9 dtk | `audio/narasi.mp3` + `audio/waktu_kata.json` via `scripts/padatkan_narasi.py --sisa 0.12` | turunan S1, tanpa kredit tambahan | dipakai |
| V1 | Tebe (rig) + helm proyek oranye (tambahan di video, bentuk Tebe tidak diubah) | `studio-aset/tebe-rig.js`, `visual/video.html` | maskot asli buatan tim | dipakai |
| V2 | Nadia | `studio-aset/tokoh-nadia.js` (lewat `aset-cegukan.js` nadiaDi) | tokoh asli buatan tim (disetujui Bos 28 Nov) | dipakai |
| V3 | Set BARU mal-eskalator-baja (3 lantai, toko tanpa papan nama, kisi AC) + mesin eskalator SATU lingkaran (anak tangga, rantai, gir atas/bawah, dua rel, lantai tembus pandang, tangga berbintang) + bengkel "kamu yang bikin" (motor, terguling, rel melandai) + tampak atas (alur, celah, pelat sisir, garis kuning 4 sisi) | `visual/video.html` (kode SVG); pengunjung latar `studio-aset/aset-mal.js` | buatan tim | dipakai |
| V4 | Kerangka (waktu kata, transisi, vinyet, ikon YouTube) | `studio-aset/kerangka-shorts.js` | buatan tim; ikon YouTube bentuk resmi tanpa diubah | dipakai |
| V5 | Sampul "TANGGA BEKAS?" (tangga berbintang terbalik di bawah sepatu Tebe) | `visual/video.html#sampul` → `thumbnail.png` | buatan tim | dipakai |
| A1 | Musik BARU `aset/musik/eskalator-naik.wav` (arpeggio marimba naik, F–Am–Bb–C, melodi gubahan Kiki) | `scripts/buat_sfx_eskalator.py` | sintesis sendiri (numpy), tanpa sampel | dipakai |
| A2 | SFX BARU klak | `scripts/buat_sfx_eskalator.py` | sintesis sendiri | dipakai |
| A3 | SFX lama boing, bzzt, pop, ding, whoosh, klang, brak, dug, tiktik, wus, tepuk, fwoosh | `aset/sfx/` (lihat `aset/sfx/SUMBER.md`) | sintesis sendiri tim | dipakai |
| F1 | Font Poppins | `aset/font/` | SIL Open Font License | dipakai |

Tanpa gambar AI, tanpa merek/nama mal/tulisan di dalam gambar, tanpa angka di layar. Tidak ada orang/kaki terjepit; "terguling" & "nabrak" = benda.
Gudang tangga hanya di gelembung khayalan Nadia (dicoret). Subtitle menulis "AC-nya" (suara "a-se").

Render: final.mp4 57,4 dtk · 14,0 MB · 1080x1920 30 fps · SHA256 a86f4dc8cc4cac93d4fc44193902b363cfcce1aff752f4db9be831e6d99f8693 (QC mengunci versi).
