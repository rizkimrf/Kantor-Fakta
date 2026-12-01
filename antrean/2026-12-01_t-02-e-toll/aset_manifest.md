# Manifest aset — T-02 kartu e-toll (Kiki, 1 Des 2026)
| ID | Aset | Sumber/lokasi | Lisensi/dasar pakai | Status |
|---|---|---|---|---|
| S1 | Narasi dua suara: Tebe (Dakocan) + Nadia (Cahaya), eleven_v4, dibuat SEKALI (949 huruf ≈ 493 kredit) | `audio/narasi_asli.mp3` + `audio/waktu_kata_asli.json` | ElevenLabs berbayar akun channel; label konten AI saat unggah | asli disimpan |
| S2 | Narasi dipadatkan: 26 celah hening → 0,12 dtk (crossfade 15 ms), TANPA dipercepat; 59,4 → 55,9 dtk | `audio/narasi.mp3` + `audio/waktu_kata.json` via `scripts/padatkan_narasi.py --sisa 0.12` | turunan S1, tanpa kredit tambahan | dipakai |
| V1 | Tebe (rig) di jendela sopir + layar penampang | `studio-aset/tebe-rig.js` lewat `studio-aset/cetakan-shorts/cetakan.js` | maskot asli buatan tim | dipakai |
| V2 | Nadia di jendela penumpang | `studio-aset/tokoh-nadia.js` lewat cetakan | tokoh asli buatan tim (disetujui Bos 28 Nov) | dipakai |
| V3 | Set BARU gerbang tol hijau (kanopi, pulau beton, tiang pembaca, lampu, palang) + kartu e-money GENERIK (tanpa logo/merek bank) + penampang kumparan antena & chip + medan magnet + kartu ditekuk/kawat putus + mobil oranye | `studio-aset/aset-etoll.js`, `visual/video.html` | buatan tim (kode SVG) | dipakai |
| V4 | Set jalan raya, cetakan Shorts (chip bab, kata kunci, subtitle, transisi, ikon YouTube + "Ternyata Begitu") | `studio-aset/cetakan-shorts/`, `studio-aset/aset-set.js`, `studio-aset/kerangka-shorts.js` | buatan tim; ikon YouTube bentuk resmi tanpa diubah | dipakai |
| V5 | Sampul "NYALANYA DARI MANA?" (kartu tembus pandang di pembaca, chip menyala, gelombang medan, Tebe kaget) | `visual/video.html#sampul` → `thumbnail.png` via `studio-aset/cetakan-shorts/sampul.py` | buatan tim | dipakai |
| A1 | Musik `aset/musik/jenaka-ringan.wav` | `aset/sfx/SUMBER.md` | sintesis sendiri tim | dipakai |
| A2 | SFX bip, wus, kres, pop, nging, ping, whoosh, bzzt, tek | `aset/sfx/` (SUMBER.md; nging dari `scripts/buat_sfx_nyamuk.py`) | sintesis sendiri tim | dipakai |
| F1 | Font Poppins | `aset/font/` | SIL Open Font License | dipakai |

Tanpa gambar AI, tanpa merek/logo bank/nama jalan tol, tanpa angka di layar (jarak hanya "BEBERAPA SENTI" sesuai K2; tanpa frekuensi/batas saldo).
Ikon baterai, ikon gerbang, koin saldo, gelembung "?" = simbol tanpa tulisan. Subtitle menulis "e-toll", "chip", "HP-mu" (suara: i-tol, cip, hape-mu).

Render: final.mp4 57,4 dtk · 14,9 MB · 1080x1920 30 fps (crf 23, maxrate 3M) · cek_mulus LULUS (putaran 2; putaran 1 tersendat 8,77 dtk → kamera dibuat bergerak terus + kata kunci bersilang) · cek_video LULUS · SHA256 776bc7d24e7460a2afea03259d4f6155d7dac04e9959a9817a52e352edc2d360.
