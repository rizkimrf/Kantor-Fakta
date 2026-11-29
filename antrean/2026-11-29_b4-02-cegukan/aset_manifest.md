# Manifest aset — B4-02 cegukan (Kiki, 29 Nov 2026)
| ID | Aset | Sumber/lokasi | Lisensi/dasar pakai | Status |
|---|---|---|---|---|
| S1 | Narasi dua suara: Tebe (Dakocan) + Nadia (Cahaya), eleven_v4, sekali buat 921 huruf ≈ 479 kredit | `audio/narasi_asli.mp3` + `audio/waktu_kata_asli.json` dari `naskah_suara.txt` | ElevenLabs berbayar akun channel; label konten AI saat unggah | dipakai (asli disimpan) |
| S2 | Narasi dipadatkan: 31 celah hening dipotong ke 0,09 dtk (crossfade 15 ms), TANPA dipercepat; 59,2 → 54,5 dtk | `audio/narasi.mp3` + `audio/waktu_kata.json` via `scripts/padatkan_narasi.py --sisa 0.09` | turunan S1, tanpa kredit tambahan | dipakai |
| V1 | Tebe (rig) | `studio-aset/tebe-rig.js` | maskot asli buatan tim | dipakai |
| V2 | Nadia | `studio-aset/tokoh-nadia.js` | tokoh asli buatan tim (disetujui Bos 28 Nov) | dipakai |
| V3 | Set warung makan koral, klinik palang hijau generik, penampang Tebe tembus pandang (paru, otot kubah, 2 daun pintu pita suara, lambung, partikel udara), piring/gelas/sendok, gelembung obrolan kosong, payung, kalender, siluet generik, stempel, kartu & pembaca generik, kata efek komik | `studio-aset/aset-cegukan.js` (BARU) | buatan tim (kode SVG) | dipakai |
| V4 | Kerangka (waktu kata, transisi, vinyet, ikon YouTube) | `studio-aset/kerangka-shorts.js` | buatan tim; ikon YouTube bentuk resmi tanpa diubah | dipakai |
| V5 | Sampul "OTOTMU KEJANG!" | `visual/video.html#sampul` → `thumbnail.png` | buatan tim | dipakai |
| A1 | Musik `aset/musik/warung-koral.wav` (Bb–Gm–Eb–F, melodi gubahan Kiki) | `scripts/buat_sfx_cegukan.py` | sintesis sendiri (numpy), tanpa sampel | dipakai |
| A2 | SFX baru wus, brak, plop, dor, sendok | `scripts/buat_sfx_cegukan.py` → `aset/sfx/` | sintesis sendiri, bukan rekaman | dipakai |
| A3 | SFX lama hik, cap, tit | `scripts/buat_sfx_kedutan.py`, `buat_sfx_barcode.py`, `buat_sfx_telepon.py` | sintesis sendiri | dipakai |
| F1 | Font Poppins | `aset/font/` | SIL Open Font License | dipakai |

Render: final.mp4 56,0 dtk · 17,0 MB · 1080x1920 30 fps · SHA256 b2a49187fca5c3c5a8988aba3ccb908d0070ba58be589a4b4915a96aad4e5834 (QC mengunci versi).
Tanpa gambar AI, tanpa tulisan/merek di dalam gambar. Angka di layar hanya "68" (K11) dan "2 HARI" (K9). Kartu & pembaca tanpa merek bank/tol. Tanpa trik/obat cegukan diperagakan.
