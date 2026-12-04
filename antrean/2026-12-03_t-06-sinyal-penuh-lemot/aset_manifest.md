# Manifest aset — T-06 sinyal penuh, kok internet lemot? (Kiki, 4 Des 2026)
| ID | Aset | Sumber/lokasi | Lisensi/dasar pakai | Status |
|---|---|---|---|---|
| S1 | Narasi dua suara: Tebe (Dakocan) + Nadia (Cahaya), eleven_v4, dibuat SEKALI (866 huruf ≈ 450 kredit), 55,4 dtk; revisi-1 (4 Des): 'atau tempat wisata' & 'Tawernya sama persis.' dipotong + hening dirapatkan ke 0,12 dtk (crossfade 12–15 ms, TIDAK dipercepat, tanpa kredit baru) → 49,6 dtk; rekaman asli `audio/narasi_elevenlabs.mp3` | `audio/narasi.mp3` + `audio/waktu_kata.json` | ElevenLabs berbayar akun channel; label konten AI saat unggah | dipakai |
| V1 | Tebe (rig) sebagai pelaku "kamu" (HP terangkat, menyedot, di kasur, menyeruput, pom bensin) | `studio-aset/tebe-rig.js` lewat `studio-aset/cetakan-shorts/cetakan.js` | maskot asli buatan tim | dipakai |
| V2 | Nadia ("provider jelek" → kaget; "Ooh… ternyata begitu") | `studio-aset/tokoh-nadia.js` lewat cetakan | tokoh asli buatan tim (disetujui Bos 28 Nov) | dipakai |
| V3 | Set BARU: konser malam (panggung, lampu sorot, kerumunan siluet + HP), tower BTS generik, HP generik (garis sinyal, loading, speedometer tanpa angka), gelas es teh + sedotan, sedotan tidur, pantai senja, truk tower keliling, kamar jam 3 (jam tanpa angka), bola dunia + grafik kualitatif (tanpa angka), kompleks rumah tidur, pom bensin generik | `studio-aset/aset-sinyal.js`, `visual/video.html` | buatan tim (kode SVG) | dipakai |
| V4 | Cetakan Shorts (chip bab, kata kunci, subtitle, transisi, ikon YouTube + "Ternyata Begitu") | `studio-aset/cetakan-shorts/`, `studio-aset/kerangka-shorts.js`, `studio-aset/aset-set.js` | buatan tim; ikon YouTube bentuk resmi tanpa diubah | dipakai |
| V5 | Sampul "KOK MUTER TERUS?" (HP raksasa garis penuh + loading, tower & lautan HP di konser malam, Tebe kesal kecil) | `visual/video.html#sampul` → `thumbnail.png` | buatan tim | dipakai |
| A1 | Musik `aset/musik/teras-malam.wav` | `aset/sfx/SUMBER.md` (tercatat 4 Des), dibuat `scripts/buat_sfx_nyamuk.py` | sintesis sendiri tim | dipakai |
| A2 | SFX tiktik, dug, whoosh, gelembung (2x), wus (2x), ping, klik | `aset/sfx/` (SUMBER.md) | sintesis sendiri tim | dipakai |
| F1 | Font Poppins | `aset/font/` | SIL Open Font License | dipakai |

Tanpa gambar AI, tanpa merek HP/logo operator/nama band/nama tempat wisata/merek SPBU, tanpa angka di layar (grafik hanya bentuk + ikon bulan/matahari, sesuai K4 "di banyak negara"). "3" di chip "jam 3 pagi" = ucapan naskah.
Subtitle menulis "tower", "HP", "providernya" (suara: tawer, hape, provaider).

Render: final.mp4 56,7 dtk · 17,7 MB · 1080x1920 30 fps · cek_mulus LULUS (putaran 2; putaran 1 tersendat 45,23 dtk = skala gelas dibulatkan 0,1 → toFixed(4), dan berbalik arah 25,63 dtk = pegas kamera "Pantesan" dibuang) · cek_video LULUS · SHA256 4c9d533fc72e96003868ba0128e703fd2801a53b892348fbd640895de301d7a6.
