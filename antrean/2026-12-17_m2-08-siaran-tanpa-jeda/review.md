# Review Ken — M2-08 "Radio studio membacakan nama penyiar yang hilang" (Pendengar Terakhir II 8/9)
Min 13 Des 2026. `cek_video.py` LULUS (Shorts 65,8 dtk, 17,0 MB, audio ada) · `cek_mulus.py` LULUS (putaran 2 Kiki; diulang Ken setelah koreksi loudness: LULUS) · **-14,0 LUFS** (Kiki -14,7 → Ken: audio +0,75 dB + limiter -1 dBTP, video tidak dirender ulang; True peak -0,9 dBFS, LRA 3,1) · SHA256 d884edf83a583e13… (menggantikan 918af70fa3ef4848…).
Dilihat: sampul + bingkai 0,1 · 13 · 31 · 52 · 63 dtk.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | 10 | Ratih "Radio studio membacakan nama-nama penyiar yang pernah hilang." 8 kata, tanpa bisik, mulai frame 0. |
| 2 Hook gambar | 10 | Adegan 0: wajah Ratih dekat kaget + radio kuning bergetar di meja, ON AIR, teks "Radio" sejak frame 0. |
| 3 Berdiri sendiri | 10 | Kalimat 1–2 utuh: radio membacakan nama orang hilang; kentongan berbunyi sendiri. |
| 4 Kejelasan suara | 10 | H9 LULUS, 0 bisikan; Penelepon `[flat]` + efek telepon; penutup jelas (subtitle PENELEPON "Tinggal satu nama lagi."). |
| 5 Pencerita | 10 | Ratih menuntun; 3 suara (Ratih, Penelepon, Nek Ijah). Laila tidak terlihat (rekaman = gelombang suara di laptop). |
| 6 Taruhan & tanjakan | 10 | N1: detik 4–10 kentongan berbunyi sendiri (kentonganketuk, tanpa tangan). Taruhan ±12 dtk "Kalau siaran putus…". Lampu padam 1 → 2 → studio gelap; nama Wiryo → Hendra/Sumarni → Laila → Upik. Tanpa selingan lucu. |
| 7 Puncak tuntas | 10 | Nama Upik dibacakan → dial radio memerah, radio bergetar ([gasps]); jawaban kanon: suara di rekaman 2019 = suara Laila sendiri; Nek Ijah: Wiryo kakaknya. |
| 8 Tempo gambar | 10 | 35 adegan / 65,8 dtk ≈ 32 ganti/menit; close-up radio, dial, kentongan, lampu, kursi di kaca, foto 1979, jam tangan, laptop rekaman, jam, telepon. |
| 9 Teks & suara | 10 | Subtitle y 1110 berlabel & berwarna per tokoh, kata kunci oranye, tidak menutupi benda; -14,0 LUFS. |
| 10 Kemasan | 10 | Judul 47 huruf tanpa nomor seri; sampul wajah Ratih tegang + radio kuning, "NAMA PENYIAR / 101,3 FM" (tidak membocorkan nama terakhir); komentar tersemat kalimat Ratih di dunia cerita. |
**Total 10/10.**

- Tokoh konsisten (Ratih hijab marun + headphone merah). Tidak ada tulisan aneh; tahun di layar hanya 2019 (laptop rekaman) & 1979. Tanpa darah, hantu tidak tampil.
- Easter egg: tanam II-E08 (jamtanganw "W 1979", tidak ditunjuk); bayar utang kanon rekaman 2019.

## Gaya visual DNA (14 Des 2026)
Keputusan Bos (chat 14 Des 14.01): cerita & suara ASLI versi yang Bos setujui (git e712ed1) — naskah, urutan, cepat, jeda tidak diubah, 0 kredit ElevenLabs.
Yang diganti hanya visual DNA: sampul "TINGGAL SATU NAMA" (adegan `radiodial`) = judul pembuka detik 0–3 + bidikan pembuka, noir, subtitle DNA, potong keras,
8 potong tambahan supaya bidikan ≤ 2,5 dtk, ekspresi takut di potongan wajah.
- `cek_mulus` LULUS · `cek_video` 65.8 dtk | 15.3 MB | audio: ada · sampul: C1 3 kata · ok C2 y 1000-1396 · ok C3 L 38.3 · ok C4 kontras 33.8 · ok C6 p95 91.8 · ok C5 "TINGGAL|SATU *NAMA*".
- 43 bidikan / 66 dtk ≈ 39 per menit.
- Gerbang suara/naskah DNA (S1, S2, S5, S12 di `cek_standar --suntingan`) tidak berlaku: suara & naskah sengaja tidak diubah (keputusan Bos). Rubrik isi cerita tetap nilai versi yang sudah lulus QC Dimas dan disetujui Bos.
