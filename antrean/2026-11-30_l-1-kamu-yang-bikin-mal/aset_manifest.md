# Aset manifest — L-1 "Cara Kerja Mal: kamu yang bikin" (video panjang 16:9)
Disusun Kiki, 30 Nov 2026. Semua aset buatan tim sendiri atau sintesis sendiri; tidak ada gambar AI, footage, atau musik pihak ketiga.

## Visual (animasi kode, orisinal)
| Aset | Sumber | Status |
|---|---|---|
| `studio-aset/kerangka-panjang.js` | kerangka 16:9 buatan Kiki (kamera, transisi, chip bab, subtitle) | orisinal |
| `studio-aset/aset-mal.js` | set mal: gedung penampang, eskalator, AC sentral, parkir, sprinkler, genset, tangga darurat, lapak hujan | orisinal (SVG kode) |
| `studio-aset/tebe-rig.js`, `studio-aset/tokoh-nadia.js` | maskot Tebe & tokoh Nadia | orisinal milik channel |
| `visual/video.html`, `visual/bab1.js`–`bab8.js`, `visual/sampul.html` | adegan per bab + sampul | orisinal |
| Tunjungan Plaza | siluet generik berlabel "ilustrasi", tanpa logo/merek | aman merek |

## Suara
| Aset | Sumber | Lisensi |
|---|---|---|
| `audio/narasi.mp3` | ElevenLabs TTS (Tebe + Nadia "Cahaya" iWydkXKoiVtvdn4vLKp9), naskah tim | lisensi komersial akun ElevenLabs berbayar |
| `aset/musik/belanja-ceria.wav` | 108 BPM marimba + bas + pad, sintesis sendiri `scripts/buat_audio_aset.py` | milik sendiri |
| SFX (aset/sfx/): alarm, bip, brak, bzzt, cring, derit, desis, ding, dug, fwoosh, hujan, klang, klik, kres, langkah, plop, pop, receh, srek, tek, tetes, tit, tok, tuut, whoosh, wus | semua sintesis numpy sendiri, rincian per file di `aset/sfx/SUMBER.md` (klang & tok dicatat 30 Nov) | milik sendiri |

## Catatan keselamatan
Bab 5 (±332–337 dtk) memuat teks layar: "Minyak terbakar di rumah? JANGAN disiram air. Matikan kompor, tutup wajan." (permintaan QC Dimas).
