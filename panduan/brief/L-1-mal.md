# BRIEF VIDEO PANJANG L-1 — "Kamu yang Bikin MAL" (disetujui Bos 29 Nov 22.25)
Tayang: **Sen 30 Nov 19.00 WITA, diunggah manual Bos → WAJIB masuk Kantor Visual ≤ 18.30.** Dikerjakan PERTAMA, kuota/token diprioritaskan untuk video ini.
Shorts jembatan S-1 "Eskalator, kok anak tangganya nggak pernah habis?" dibuat SETELAH video panjang (tayang 18.30).

## Permintaan Bos
- Masukkan mal besar Indonesia supaya penonton merasa dekat: **Senayan City (Jakarta), PIK Avenue (Jakarta Utara), Tunjungan Plaza (Surabaya)**. Sebut sebagai contoh yang dikenal ("kayak di Sency…", "parkir di TP Surabaya…"). Angka/fakta khusus mal itu HANYA bila bersumber (situs resmi / berita kredibel, dicatat di riset.md); tanpa sumber → sebut umum, tanpa angka. Netral: tidak memuji/menjelekkan mal.
- Strategi terbaru untuk retensi & engagement tinggi.

## Struktur (8–9 menit, Tebe narator + Nadia "sok tau", nada kawan)
0:00–0:30 HOOK: langsung aksi — kamu jualan di lapak pinggir jalan, hujan deras, daganganmu basah. "Gimana kalau kita bikin sendiri satu mal, dari nol?" + janji akhir: "Di ujung video, kamu bakal tahu kenapa mal hampir nggak pernah gelap, walaupun PLN padam." Tanpa salam, tanpa logo intro.
Bab (chip di layar, tiap bab = 1 KEGAGALAN yang bisa digambar → "Jadi kamu…" → "Ini namanya…"):
1. Atap & tembok → toko. Tapi pembeli sedikit → tumpuk banyak toko jadi satu gedung.
2. 5 lantai → orang malas naik tangga, yang di atas sepi → eskalator (anak tangga muter kayak rantai; jembatan ke Shorts S-1) + kenapa eskalator dibuat zig-zag/menyeberang (supaya kamu lewat toko).
3. Ribuan orang + lampu → panas & pengap → AC sentral raksasa (air dingin dialirkan lewat pipa ke tiap lantai).
4. Pengunjung bawa mobil → muter-muter cari parkir → gedung parkir bertingkat + lampu hijau/merah di atas tiap slot.
5. Kebakaran kecil → sprinkler: bohlam kaca kecil pecah sendiri kena panas, hanya yang di atas api.
6. PLN padam → gelap, eskalator berhenti, orang panik → genset nyala dalam hitungan detik + lampu darurat.
7. Rahasia penataan: kenapa toilet & food court sering di lantai atas/ujung (kamu jalan melewati toko) — HANYA bila ada sumber desain ritel yang kredibel; kalau tidak, ganti bab "pintu & lorong evakuasi".
Penutup (±20 dtk): "Mal itu kayak kota kecil yang kamu masuki tiap weekend." + janji seri video panjang berikutnya (rumah tahan gempa).

## Taktik retensi & engagement (wajib)
- Gambar berubah tiap 3–5 dtk; tiap bab ≤ 75 dtk; akhir bab = celah terbuka ("Tapi masalah paling ngeri baru mulai pas…").
- Nadia muncul ±tiap 90 dtk dengan tebakan salah yang lucu (pemecah pola), maks 3 kalimat ≤ 8 kata per kemunculan.
- Mal nyata disisipkan 3–4 kali sebagai pembanding yang penonton kenal.
- 1 pertanyaan obrolan di tengah (bukan perintah): "Mal mana di kotamu yang parkirnya paling bikin pusing?" dan 1 di penutup. Tanpa "like/subscribe/komen ya".
- Nada kawan (skill naskah-viral "GAYA BICARA"), jawaban tegas, KAPITAL hemat, tanpa nama hukum/tahun, tanpa jargon sebelum diperagakan.
- Deskripsi: 2 kalimat kata kunci + ajakan share ke teman yang hobi ngemal + pertanyaan komentar + **bab/timestamp** + 3 hashtag. Komentar tersemat: pertanyaan parkir.
- Thumbnail: penampang mal (orisinal, gaya Tebe) dengan bagian bawah tanah/atap terlihat + teks besar ≤ 4 kata, mis. "MAL KOK NGGAK GELAP?" — beda dari 2 thumbnail terakhir.
- Judul usulan Rudi (pilih 1, uji di cek_seo): "Kamu yang Bikin Mal: Kok Eskalator, Parkir & AC-nya Nggak Pernah Gagal?" / "Kalau Kamu Bikin Mal dari Nol, Ini yang Bakal Bikin Pusing".
- End screen: Shorts eskalator + video panjang terbaru.

## Mutu render — TIDAK BOLEH NYENDAT/GLITCH (Bos 29 Nov 22.27)
- Render 1920×1080, **30 fps konstan**, H.264 + AAC 48 kHz; render per bab lalu gabung TANPA encode ulang yang beda setelan (setelan semua bab identik), atau render sekali utuh.
- `python scripts/cek_mulus.py antrean/<folder>` WAJIB LULUS (kini juga memeriksa: frame hilang/dobel, audio vs gambar tidak sinkron > 0,25 dtk, file rusak/error dekode, gerak tersendat, beku, transisi kasar, hening mati, layar monoton).
- Kiki & Dimas menonton **seluruh** video sekali di kecepatan normal (bukan hanya sampel) + memeriksa 10 dtk di setiap sambungan bab; catat di qc.md "ditonton penuh: ya" dan daftar detik sambungan yang dicek.
- Gerak Tebe/Nadia & kamera pakai easing; tidak ada lompatan posisi antar adegan; teks/chip tidak berkedip.
- Bila satu bab gagal → render ulang bab itu saja, lalu ulangi cek_mulus untuk file gabungan.
