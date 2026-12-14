KEPUTUSAN: PASS
SHA256: 41945c07ad42a3f47814773e69fe6f8fa02231742627ffe370c6281021aee985 (render visual DNA 14 Des, 17.56; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · versi "cerita & suara persis e712ed1, ganti visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir II 8/9, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (65,9 dtk, 22 transisi) · cek_video LULUS (15,3 MB, audio ada) · sampul.py LULUS (C1 3 kata, C2 y 1000–1396, C3 38,3, C4 33,8, C6 91,8, C5 "TINGGAL|SATU *NAMA*") · `git diff e712ed1` naskah_suara.txt & audio/narasi.mp3 KOSONG → cerita & suara = versi Bos · `eks_tegang_14des.py --cek` ubah 0 · dilihat: lembar 2 dtk (8x6), 0–3 dtk @4 fps, thumbnail.png. Gerbang S1/S2/S5/S12 `cek_standar --suntingan` gagal by design (keputusan Bos 14.01), bukan temuan.
**Temuan wajib lama (0–3 dtk judul menutup dial, dial tidak merah): BERES** — bidikan pembuka `radiodial` kini `merah:1`, jendela dial merah dengan siluet Upik terbaca di atas judul "TINGGAL SATU NAMA" (diturunkan) sejak frame 0, sama dengan sampul; tepi atas "TINGGAL" hanya menyentuh bingkai bawah dial.
**Wajah:** tidak ada baris tegang ≤ 0,1. Upik takut (±20–22 dtk), Ratih takut/kaget, Nek Ijah menangis (±42–50 dtk), Dodi tidak tersenyum. Tidak ada senyum di dalam kasus ✓.
**Judul YouTube:** "Radio studio membacakan nama penyiar yang hilang" (unggah.json) — jujur; siluet Upik di dial tampil di video (0–3, ±22, ±54 dtk) → sampul jujur.
**Temuan wajib:** tidak ada.
**Catatan (tidak menghalangi):** kata "nama" terulang judul–sampul (aturan 7, ringan). Teks bawah 0–2,5 dtk berada di atas speaker, terbaca.
**Rubrik no. 5:** PENGECUALIAN keputusan Bos. **PASS** — versi baru wajib disetujui ulang Bos.

## Riwayat QC

### QC visual DNA 14 Des 16.10 (render ±14.3x–15.4x)
KEPUTUSAN: REVISI
SHA256: 1312ee581c430e76e6963d3a9ae1b5d8e8aa304c999842440f9843ef6f01a915 (render visual DNA 14 Des, ±14.3x–15.4x; PASS hanya untuk render ini — render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 16.10 · versi "pakai versi ini, ganti gaya visual DNA" (Bos 14 Des 14.01) · fiksi Pendengar Terakhir, tanpa klaim fakta; SUARA PUBLIK, label_ai & "Cerita fiksi…" tidak berubah
**Bukti (dijalankan Dimas sendiri, satu per satu, 14 Des 15.48–16.10):** cek_mulus LULUS (65,9 dtk, 22 transisi) · cek_video LULUS (15,3 MB, audio ada) · sampul.py LULUS (C1 3 kata, C2 y 1000–1396, C3 38,3, C4 33,8, C6 91,8, C5 "TINGGAL|SATU *NAMA*") · `git diff e712ed1` naskah_suara.txt & narasi.mp3 KOSONG, `cepat`/`jeda` sama, susun_ulang `visual_saja` urutan baris 0..n utuh → cerita & suara = versi yang Bos setujui · dilihat: lembar frame tiap 2 dtk, 3 dtk pertama (4 fps), thumbnail.png, potongan wajah di detik yang dicurigai. Gerbang audio/naskah DNA (S1, S2, S5, S12 `cek_standar --suntingan`) GAGAL by design = keputusan Bos 14 Des 14.01, bukan temuan.
**Judul YouTube:** "Radio studio membacakan nama penyiar yang hilang" (unggah.json) — jujur; kata "nama" terulang dengan sampul (aturan 7, ringan).
**Temuan wajib (detik):**
1. **0–3,0 dtk (judul pembuka "TINGGAL SATU NAMA"):** judul menimpa tepat jendela dial radio — siluet Upik di dial (kejanggalan sampul) tidak terlihat sama sekali di bingkai pertama; dial juga tidak merah seperti sampul (`eks merah`). Bingkai pertama kehilangan kejanggalannya. Perbaikan Kiki (0 kredit): bidikan pertama `radiodial` pakai kamera & eks sampul (`kamera {y:-220, z:0.95}`, `eks {merah:1}`) sehingga dial di y ±250–500 dan judul di bawahnya, atau turunkan judul_awal ke y ≥ 1000 seperti sampul; render visual ulang.
**Catatan:** Upik ±20–22 dtk kini takut (temuan `upikx` putaran 3 BERES) ✓; Nek Ijah menangis ±42–50 dtk ✓; Ratih takut ✓. Siluet Upik di dial tampil di video (±22 dtk, ±54 dtk) → sampul jujur. Sampul tidak menyebut siapa nama terakhir; tidak ada telur ditunjuk / tulisan aneh.

### QC sebelumnya (render sebelum visual DNA 14 Des)
KEPUTUSAN: REVISI
SHA256: 937b65276cfa55e9c85e43c8f5191cea43a6600e1e4c65d4f6c2e9c432dfb6a0 (render perbaikan 14 Des putaran 3, 13.44; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 3 · fiksi Pendengar Terakhir II 8/9, tanpa klaim fakta
**ESKALASI KE BOS:** REVISI ke-3 berturut-turut sejak susun ulang DNA 14 Des. Sisa cacat satu kunci JSON (0 kredit, ±5 menit); Bos memutuskan: Kiki perbaiki sekali lagi ATAU terima apa adanya.
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (87,8 dtk, 35 transisi) · cek_standar --suntingan LULUS (S1 SARAN, S2, S4 radiodial tajam, S5 1,0, S6, S12 3 hantaman, S13 50 bidikan zoom 24%/diam 4/sentak 14/potong keras 98%/noir, C5, D1 87,8, D2 1,75) · cek_video LULUS (19,3 MB) · sampul.py LULUS (C1 3 kata, C2 y 1000–1396, C3 38,3, C4 33,8, C6 91,8, C5). Dilihat: lembar 2 dtk (8x6), 28,9–31,1 & 61,0–63,8 dtk per 0,25 dtk. review.md kini punya bagian "Susun ulang DNA tanpa kredit (14 Des 2026)" (baris 22) ✓.
**Temuan wajib putaran 2 no. 1 — BERES:** 61,4–63,4 dtk ("…Itu Nenek yang masih mendengarkan.") Nek Ijah sedih/takut, menangis, tidak tersenyum ✓.
**Temuan wajib (Kiki, 0 kredit):**
1. **29,3–30,7 dtk ("…Suaranya masih samar dari radio", bidikan `upikdekat` potongan ke-2) — BELUM BERES:** Upik masih tersenyum (mata terpejam di ±29,8, lalu senyum). Penyebab pasti: di adegan `upikdekat` tokohnya bernama `upikx` (`cetakan.html` baris 1105 mengganti `upik`→`upikx`; baris 1125 membaca `s.eks[id]`), jadi `eks {upik: takut}` di `linimasa.json` baris 5 potongan kata 10 diabaikan dan wajah kembali `tenang`. Perbaikan: ganti/tambah `"upikx": "takut"` di potongan itu (seperti potongan kata 5 yang sudah benar, wajah takut 27,1–29,3 dtk); render ulang.
**Wajah lain (lembar 2 dtk):** Dodi, Ratih, Nek Ijah takut di seluruh kasus; tidak ada senyum lain ✓.
**Rubrik 10/10:** 1–5, 7–10 ✓ · 6 ✗ (tanjakan rusak oleh senyum Upik di 29,3 dtk). **Rubrik no. 5:** Ratih 120/154 kata = 78%, ada Penelepon & Nek Ijah — PENGECUALIAN keputusan Bos.


### QC 14 Des putaran 2
KEPUTUSAN: REVISI
SHA256: 78d0d9542e8a3f8bafa8aad214138b002906d9fbd3c8bb88a0c012b305adaf64 (render perbaikan 14 Des putaran 2; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 putaran 2 · fiksi Pendengar Terakhir II 8/9, tanpa klaim fakta
**Bukti (dijalankan Dimas sendiri, satu per satu):** cek_mulus LULUS (87,8 dtk, 35 transisi; mpdecimate 3,5–5,5 & 72,5–74,5 dtk: 60/60 frame berbeda) · cek_standar --suntingan LULUS (S1 SARAN, S2, S4 radiodial tajam, S5 1,0, S6, S12 3 hantaman, S13 50 bidikan zoom 24%/diam 4/sentak 14/potong keras 98%/noir, C5, D1 87,8, D2 1,75) · cek_video LULUS (19,3 MB) · sampul.py LULUS (C1 3 kata, C2 y 1000–1396, C3 38,3, C4 33,8, C6 91,8, C5). Dilihat: lembar 1/4 dtk, 0–2,9 dtk, 4,4–4,6, 28–30,6, 57,5–63,3, 65–75, 86,6 dtk, thumbnail.png.
**Naskah vs e712ed1:** IDENTIK (diff kosong) — dua jawaban kanon kembali: "Yang di kaca itu bukan Nenek yang berdiri. Itu Nenek yang masih mendengarkan." (57,1–62,8 dtk, di atas bidikan fotokaca → nekdekat) dan "Suara yang menjawab Laila di rekaman tujuh tahun lalu... itu suaranya sendiri." (65,0–72,6 dtk, di atas bidikan rekaman 10 DES 2019). Utang kanon II-E05 & rekaman 2019 terbayar ✓. Frame dobel 4,5 & 73,3 dtk hilang ✓. Catatan perintah: review.md bagian lama masih menyebut versi lama; bagian baru Ken harus menggantikannya sebelum diajukan.
**Sampul/judul:** dial radio kuning + siluet kuncir + "TINGGAL SATU NAMA" — ada di video 0–4 dtk, jujur. Judul "Radio studio membacakan nama penyiar yang hilang" (48 huruf) jujur, tidak mengulang kata sampul ✓.
**Temuan wajib (Kiki, 0 kredit):**
1. **61,4–63,4 dtk ("…Itu Nenek yang masih mendengarkan."):** Nek Ijah TERSENYUM (mata bulat, senyum lebar) tepat di baris kanon paling menyeramkan, sesudah menangis takut di 60–61,4 dtk. Penyebab: `linimasa.json` baris 11 potongan kata 12 `nekdekat` tanpa `eks` → isi `{nek: takut}` (atau `sedih`). Senyum yang disengaja sebagai "seram" tidak diizinkan DNA; bila Ken ingin efek itu, ajukan ke Bos.
2. **29,3–30,7 dtk ("…Suaranya masih samar dari radio"):** Upik tersenyum mata terpejam (dicatat putaran 1, belum diperbaiki). Penyebab sama: baris 5 potongan kata 10 `upikdekat` tanpa `eks` → isi `{upik: takut}` (kunci `upikx` di potongan kata 5 bekerja, wajah takut 27–29,3 dtk). Render ulang.
**Rubrik 10/10 (dinilai ulang):** 1–5, 7–10 ✓ · 6 ✗ (tanjakan rusak oleh dua wajah tersenyum di detik 29 & 61). **Rubrik no. 5:** Ratih 120/154 kata = 78%, ada Penelepon & Nek Ijah — PENGECUALIAN keputusan Bos.

### QC 14 Des putaran sebelumnya
KEPUTUSAN: REVISI
SHA256: bea28873db35a3c84966211be9d14bac1cc3106a7fd5c649a102ffa41e7a8c12 (render susun ulang DNA 14 Des; PASS hanya untuk render ini)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 25 hari) · QC Dimas 14 Des 2026 · fiksi Pendengar Terakhir II 8/9; isi, suara & fakta tidak berubah dari QC lama
**Bukti (dijalankan Dimas sendiri, 14 Des):** cek_mulus **TIDAK LULUS: gerak tersendat (frame dobel) di 4,50 dtk** (73,9 dtk, 30 transisi; juga tercatat di _kerja/susun_log.txt, tetapi render tetap ditandai "selesai v2") · cek_standar --suntingan LULUS (S1 SARAN, S2 ok, S4 radiodial tajam, S5 1,0, S6, S12 3 hantaman, S13 42 bidikan zoom 26%/potong keras 98%, C5, D1 73,9, D2 1,72) · cek_video LULUS · sampul.py LULUS (C1 3 kata, C3 38,3, C4 33,8, C6 91,8, C5).
**Naskah baru vs e712ed1:** dua baris lama DIBUANG: 12 Nek Ijah "Yang di kaca itu bukan Nenek yang berdiri. Itu Nenek yang masih mendengarkan." dan 14 Ratih "Suara yang menjawab Laila di rekaman tujuh tahun lalu... itu suaranya sendiri." Keduanya adalah pembayaran utang kanon (data/easter_egg.json kanon_v2 13 Des; syarat QC Dimas "II 8–9 wajib menjelaskan" kaca foto 1979 & rekaman 2019) dan TIDAK ada di naskah M2-09. Tanpa itu, misteri kaca foto (II-E05) dan rekaman 2019 (Musim 1) tidak pernah terjawab; review.md no. 7 Ken masih mengklaim jawaban kanon ada. Urutan sisa logis, puncak tidak bocor di kalimat 1.
**Sampul:** dial radio kuning merah dengan siluet kuncir + "TINGGAL SATU NAMA" — ada di video, jujur, tidak menunjuk A1–A5. Teks = kalimat terakhir video (penggoda akhir, bukan jawaban); boleh, catat sebagai pilihan Bos. Judul "Radio studio membacakan nama penyiar yang hilang" (48 huruf) jujur, tidak mengulang kata sampul.
**Temuan wajib (Ken/Kiki, 0 kredit):**
1. Kembalikan baris lama 12 (sesudah "Wiryo itu kakakku…", ±52 dtk) dan baris lama 14 (sesudah PENELEPON "Laila.", ±58 dtk) — suara sudah ada. Durasi ±82 dtk, masih ≤ 90.
2. 4,3–4,7 dtk (bidikan kentongan teras masuk/radio bergetar): perbaiki frame dobel (gerak bidikan/potongan di sambungan), render ulang sampai cek_mulus LULUS.
**Catatan:** Upik tersenyum mata tertutup (±28 dtk, "masih samar dari radio") — tidak menakutkan; pertimbangkan wajah takut/siluet. Periksa bug eks pecah_bidikan.
**Rubrik no. 5:** Ratih 106/127 kata = 83%, ada Penelepon & Nek Ijah — PENGECUALIAN, keputusan Bos.

### Riwayat QC versi lama (e712ed1)
KEPUTUSAN: PASS
SHA256: d884edf83a583e133e0bf03b12b85ba8784c7c3dc25e54ab78d0ecc57fa9e579 (render 13 Des + koreksi loudness Ken; render ulang = QC ulang)
KEPATUHAN: CLEAR (kebijakan diperiksa 19 Nov 2026, 24 hari) · QC Dimas 13 Des 2026 · fiksi Pendengar Terakhir II 8/9, tanpa klaim fakta
Bukti (dicek sendiri): cek_video LULUS (65,8 dtk, 17,0 MB) · cek_mulus LULUS (7 transisi) · cek_standar LULUS (154 kata, 17 tag, 0 bisikan) · 1080x1920 30 fps, stereo · cropdetect 1080:1920:0:0 di 1973/1973 sampel · blackdetect/freezedetect/silencedetect bersih · -14,0 LUFS, LRA 3,1. Frame dilihat: 0–2,75 (tiap 0,25), 2,5; 4; 6; 7,5; 9; 14; 19,5; 25,8; 28; 30,5; 35,6; 35,8; 36,1; 40,5; 44; 52; 55,8; 58,5; 62,5; 65,5 + lembar tiap 2 dtk 0–65 + sampul.
RUBRIK 10/10: 1 ✓ Ratih 8 kata mulai 0,1 dtk, volume normal · 2 ✓ wajah Ratih kaget + radio kuning menyala, subtitle sejak frame 0 · 3 ✓ "Radio studio membacakan nama-nama penyiar yang pernah hilang" berdiri sendiri · 4 ✓ H9 · 5 ✓ 3 suara (Ratih, Penelepon, Nek Ijah) · 6 ✓ taruhan 11,6–14,6 dtk ("Kalau siaran putus…tidak kembali"), tanjakan lampu 1 padam (28) → 2 lampu (34) → "Laila" (47) → "Upik" + radio bergetar (54–57), tanpa selingan lucu · 7 ✓ jawaban: suara di rekaman 2019 = suara Laila sendiri + Wiryo kakak Nek Ijah, lalu "Tinggal satu nama lagi." · 8 ✓ 36 ganti/65,8 dtk (±33/mnt); close-up kentongan, rundown, ON AIR, jam, radio, lampu, kursi di kaca, jam tangan, foto, rekaman, telepon · 9 ✓ subtitle zona cetakan, chip per tokoh, kata kunci oranye, -14,0 LUFS · 10 ✓ judul 47 huruf tanpa nomor seri, sampul wajah Ratih + NAMA PENYIAR/101,3 FM (tidak membocorkan puncak), komentar tersemat kalimat Ratih di dunia cerita. Nilai 10/10.
Aturan N1 ✓: 3,4–8,4 dtk kentongan teras berbunyi sendiri 3x (kejadian baru, tanpa "kemarin/tapi/padahal"); 8,5 dtk "Malam ini…".
Kanon ✓: Wiryo = kakak Nek Ijah = penyiar pertama (sesuai kanon_v2 13 Des). Catatan QC II 6–7 dijawab: "Yang di kaca itu bukan Nenek yang berdiri. Itu Nenek yang masih mendengarkan." + 44 dtk bayangan anak berkuncir memegang radio di kaca foto. Rekaman 52 dtk bertanggal 10 DES 2019 = II-E03/log PT-07. Upik hanya takut, tidak terluka; Laila tidak terlihat (hanya nama & gelombang suara); tanpa darah; hantu tidak tampil (kursi/kaca kosong, siluet kecil di kaca foto).
Easter egg: II-E08 "W 1979" terlihat di tali jam (35,5–36,4 dtk, jam 01.13), tidak disebut → data/easter_egg.json diubah ke "ditanam". II-E07 "W" di kentongan tetap terlihat samar (4 dtk), tidak ditunjuk. Bayar utang kanon rekaman 2019 ✓.
SUARA PUBLIK ✓: judul/deskripsi/caption/komentar tanpa ajakan frontal & tanpa menyebut strategi; baris 1 deskripsi "Pendengar Terakhir II · Bagian 8/9"; "Cerita fiksi. Semua tokoh dan kejadian rekaan." ada di semua platform. untuk_anak false · label_ai true. Ramah iklan ✓ (tanpa darah/kekerasan/kata kasar). Orisinal ✓ (tokoh & dunia sendiri; teror baru: pembacaan nama + lampu padam bertahap, beda dari II 7).
Kerusakan: tidak ada bingkai hitam, glitch, frame beku, tulisan aneh (teks layar "Penyiar pertama: Wiryo", "REKAMAN 10 DES 2019", "RENCANA SIARAN" terbaca rapi).
Temuan kecil (tidak menghalangi):
1. 2,2–3,4 / 25,2–27,3 / 47,2–48,2 / 54,4–55,4 dtk: kotak subtitle menyentuh tepi atas kisi speaker radio kuning (dial & jarum tetap utuh). Video berikut: naikkan close-up radiodial ±80 px di cetakan (Kiki).
2. "Tahun tujuh sembilan, dia yang menggantikan Nenek" mengunci Nek Ijah kecil di 1979, padahal ia ±75 dan dewasa di foto yang sama. II 9 sebaiknya menutupnya dengan satu kalimat/gambar "waktu siaran" (Laras/Putri), tanpa angka umur.
3. Adegan 3 (fader musik di nol) diganti rundown "TANPA LAGU" — tetap sesuai naskah. aset_manifest.md belum ada (Ken, sama seperti II 7).
CQS (diagnostik, BUKAN syarat lulus): akurasi/kanon 18/20 (catatan umur 1979) · ide 14/15 · naskah 23/25 (tanjakan nama demi nama kuat) · visual 18/20 (subtitle menyentuh speaker) · kemasan 14/15 · teknis 5/5.
