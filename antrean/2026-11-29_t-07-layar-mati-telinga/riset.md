Status riset: READY

# Riset T-07 — "Layar HP, kok mati sendiri pas nelpon?" (Format B, Katanya vs Ternyata)
Laras · 29 Nov 2026 · Pilar: Benda & teknologi sehari-hari (cara kerja + kegunaan)
Catatan akses: banyak situs (samsung.com, mi.com, sony, asus, engadget, tomsguide, USPTO) diblokir di sesi ini untuk dibuka penuh. Kutipan di bawah diambil dari dokumentasi Android yang BISA dibuka (developer.android.com) dan ringkasan hasil pencarian atas halaman vendor/paten. Teks penuh halaman vendor belum saya baca langsung; itu dicatat di kolom Batasan.

## Skor Faktor Ternyata: 8/10
Kejutan 2/3 (anggapan "panas pipi" kuat, jawaban "pantulan cahaya yang tak terlihat" membalik cukup jauh) · Kedekatan 3/3 (semua pengguna HP telepon pernah) · Bukti 1/2 (dokumentasi Android + beberapa support vendor + paten, tetapi tidak ada satu jurnal primer, banyak teks penuh tak terbuka) · Visual 2/2 (penampang kepala + HP + berkas cahaya).

## Uji 5 pertanyaan
1. Anggapan: "Layar mati karena kena panas pipi/telinga" (atau "karena pipi nyentuh layar").
2. Fakta: ada sensor jarak (proximity) di atas layar yang memancarkan cahaya inframerah tak terlihat dan mengukur seberapa banyak pantulannya; pantulan kuat = ada benda sangat dekat = layar & sentuhan dimatikan.
3. Kenapa: pantulan melewati ambang batas -> sistem mematikan layar supaya pipi tidak menekan tombol (mute, speaker, tutup telepon) sekaligus hemat baterai.
4. Hubungan hidup penonton: pipi yang pernah "nggak sengaja matiin telepon" di HP lama, dan layar yang kadang hitam terus setelah pasang anti-gores.
5. Kejutan kedua: anti-gores/kaca tebal, tak berlubang, kotor atau berbulir udara di dekat sensor bisa bikin sensor salah baca (layar mati terus ATAU tidak mau mati).

## Uji T1-T3 (resep viral)
- T1 LOLOS: pengalaman "layar gelap pas telepon" dialami hampir semua orang; sulit dijelaskan dalam satu kalimat.
- T2 LOLOS (format B): mitos populer "panas pipi"; jawaban 1-2 kata: "PANTULAN" / "CAHAYA GAIB"; pertanyaan kedua nyambung (anti-gores).
- T3 LOLOS: belum ada Shorts kita soal ini (riwayat: remote TV & layar tangan basah berdekatan tetapi beda topik; boleh tautan seri). Cek viral akun lain 30 hari: tidak dicek via web (tidak ada alat); Rudi/Ken perlu cek.
- pengalaman bersama: Telepon ditempel ke pipi, layar gelap sendiri, lalu kamu menjauhkan HP dan layar menyala lagi.
- pertanyaan pengalaman (penutup janji seri): "Terus, kenapa HP bisa tahu kamu menjauh? / kenapa layar nyala lagi tepat saat dijauhkan? Itu besok." (lihat catatan seri di bawah; janji harus dibayar 1-3 hari).

## Anggapan umum -> fakta
Anggapan: layar mati karena merasakan panas atau sentuhan pipi. Fakta: sensor di atas layar memancarkan cahaya inframerah dan mengukur pantulannya; yang diukur bukan panas, bukan sentuhan (sentuhan malah ikut dimatikan).

## Rantai cerita (Format B, 45-75 dtk)
1. (0-2 dtk) Tebe nelepon, pipi menempel, layar gelap tiba-tiba. "Kenapa layar mati pas nelpon?"
2. (2-6 dtk) Bantah: "Bukan karena panas pipimu. Itu pantulan." (jawaban inti <= 6 dtk) [K1, K2]
3. Penampang: di atas layar dekat speaker telepon ada sensor kecil: satu bagian memancarkan cahaya inframerah (mata kita tak lihat), satu bagian menangkap pantulan. [K2, K5]
4. Makin dekat benda, makin kuat pantulan. Lewat ambang -> layar dan sentuhan dimatikan. Jauhkan HP -> pantulan lemah -> layar nyala lagi. Gunanya: pipi tidak mencet tombol; hemat baterai. [K3, K4]
5. Pertanyaan kedua (40-60% durasi): "Terus, kenapa abis pasang anti-gores layar malah gelap terus / nggak mau mati?" Anti-gores tebal, kotor, bergelembung, atau menutupi sensor bisa mengacaukan cahaya itu. [K6]
6. Batas aman/variasi: "Tapi nggak semua HP sama: ada yang pakai sensor di bawah layar, ada yang pernah pakai gelombang ultrasonik lewat speaker." [K7, K8] (satu kalimat, tanpa saran perbaikan atau klaim merek)
7. Penutup janji seri (<= 3 dtk): pertanyaan ketiga yang riset-nya terpisah; Laras belum meriset topik besok. Usulan aman: "Terus, kenapa layar HP kadang nyala sendiri di saku? Itu besok." -> BELUM diriset (UNVERIFIED), Putri/Ken putuskan; bila dipakai, wajib dibuat 1-3 hari.

## Tabel klaim
| ID | Klaim | Status | Sumber (penerbit, judul, URL, tanggal) + bagian yang mendukung | Batasan | Kalimat aman untuk naskah |
|---|---|---|---|---|---|
| K1 | Layar mati saat telepon karena sensor jarak (proximity), bukan karena panas atau sentuhan pipi | VERIFIED | (1) Android Developers, "Position sensors", https://developer.android.com/guide/topics/sensors/sensors_position : produsen "usually include a proximity sensor to determine when a handset is being held close to a user's face (for example, during a phone call)". (2) Samsung Support (halaman "proximity sensor not working properly"/"What is this proximity sensor", via ringkasan pencarian, teks penuh belum dibuka): sensor terdiri dari bagian pemancar & penerima cahaya inframerah; Android PowerManager (PROXIMITY_SCREEN_OFF_WAKE_LOCK): layar mati saat sensor mendeteksi benda dekat | "Bukan panas" adalah kesimpulan dari mekanisme (sensor mengukur pantulan cahaya) — tidak ada sumber yang menulis "bukan panas" secara eksplisit | "Layarmu nggak ngerasain panas pipi. Ada sensor kecil yang ngecek: ada benda deket nggak?" |
| K2 | Sensor memancarkan cahaya inframerah dan menghitung pantulannya; makin dekat benda, makin banyak pantulan balik | VERIFIED | (1) Samsung Support (ringkasan): "Infrared rays from the light-emitting component analyze the light reflected from physical objects and measure the distance". (2) Paten AS 11159672 "Method for controlling proximity sensor, device, and mobile terminal" (ringkasan pencarian USPTO, teks penuh diblokir): LED inframerah memancar, penerima mengukur energi pantulan; nilai dekat ke skala penuh ketika wajah sangat dekat; ambang "mati" dan "nyala" berbeda supaya layar tidak berkedip. (3) Wikipedia/situs lain hanya petunjuk | Angka ambang (mis. 400/1024) hanya contoh dari satu paten, beda tiap HP: JANGAN dipakai | "Sensor itu nembakin cahaya inframerah yang nggak kelihatan, terus ngitung seberapa banyak yang mantul balik." |
| K3 | Saat sensor aktif, layar langsung mati dan menyala lagi tak lama setelah benda menjauh | VERIFIED | (1) Android Developers, PowerManager.PROXIMITY_SCREEN_OFF_WAKE_LOCK (kutipan dari ringkasan pencarian arsip developer.android.com: "If the proximity sensor detects that an object is nearby, the screen turns off immediately. Shortly after the object moves away, the screen turns on again"). (2) Kode AOSP Dialer/InCallUI ProximitySensor.java (mirror aicp-rom, bukan repositori resmi): menahan PROXIMITY_SCREEN_OFF_WAKE_LOCK saat panggilan "to avoid false touches during a call" | Halaman PowerManager lengkap tak terbaca rapi (file besar); kutipan dari ringkasan. Nama kelas & detail bisa beda antar versi Android; iPhone memakai sistem sendiri (hanya forum & ringkasan) | "Pipimu deket, layar langsung mati. Dijauhin, nyala lagi." |
| K4 | Tujuan: mencegah sentuhan tak sengaja saat telepon dan menghemat baterai | VERIFIED | (1) Kode AOSP InCallUI (mirror): komentar "avoid false touches". (2) Samsung Support (ringkasan): layar dimatikan untuk mencegah sentuhan tak sengaja dan mengurangi konsumsi energi; paten 11159672 (ringkasan) menyebut hal sama | "Hemat baterai" disebut Samsung/paten, bukan dihitung angkanya: jangan sebut berapa persen | "Biar pipimu nggak mencet tombol, sekalian hemat baterai." |
| K5 | Sensor umumnya terletak di bagian atas depan HP dekat speaker telepon (earpiece); pada sebagian model ada di bawah layar | PARTIALLY_SUPPORTED | (1) Android Developers (catatan): "On some device models, the proximity sensor is located underneath the screen, which can cause a blinking dot to appear on the screen if enabled while the screen is on." (2) Samsung Support (ringkasan): di banyak model di bagian atas depan dekat earpiece; thread Apple Community: sensor di atas earpiece iPhone (forum, hanya petunjuk) | "Dekat kamera depan" tidak ditulis sumber secara umum: letak beda tiap model — JANGAN bilang "di samping kamera" tanpa hedge | "Di bagian atas layar, biasanya dekat speaker telepon, ada sensor kecil." |
| K6 | Pelindung layar/kaca anti-gores/casing yang menutupi sensor, tidak berlubang, tebal/bertinta, tidak menempel rapi, atau kotor bisa mengganggu sensor | VERIFIED | (1) Samsung Support (ringkasan): "Third-party protective films, cases, stickers, or glass screen protectors may block the sensor and should be removed"; static dari aksesori juga disebut. (2) ASUS Support FAQ "Why does my phone screen turn black during incoming and outgoing calls?" (ringkasan): periksa apakah protector menutup sensor, bersihkan area sensor. (3) Realme Support & Sony Support (ringkasan): protector pihak ketiga/case bisa memengaruhi sensor | "Tebal/bertinta mengubah transmisi inframerah" berasal dari satu jawaban forum Apple (hanya petunjuk, bukan bukti); jangan dipakai sebagai fakta | "Anti-gores yang nutupin sensor, atau sensornya kotor, bisa bikin sensor salah baca." |
| K7 | Gejala saat protector/kotoran mengganggu bisa dua arah: layar gelap terus/tak mau menyala, atau layar tidak mau mati saat telepon | PARTIALLY_SUPPORTED | ASUS Support FAQ (ringkasan: sensor terhalang protector -> layar tidak berfungsi normal; mematikan opsi sensor di pengaturan = layar selalu nyala); Samsung "Samsung phone screen doesn't turn off or on during calls" (samsung.com/us/support/troubleshoot/TSG10004936, hanya judul terlihat); thread Apple Community (forum): layar hitam terus pada iPhone. Paten Tiongkok (ringkasan): film pelindung/noda menggeser ambang jarak | Mekanisme "protector memantulkan cahaya sehingga sensor mengira ada benda" TIDAK terverifikasi (hanya sebuah thread iFixit soal pantulan dari bintik putih di dalam layar). Pengguna iPhone dan Android beda | "Hasilnya bisa kacau: layar gelap terus, atau malah nggak mau mati." (tanpa menyebut sebab pantulan protector) |
| K8 | Tidak semua HP memakai sensor inframerah: ada yang memakai ultrasonik lewat speaker & mikrofon (Elliptic Labs, Xiaomi Mi MIX 2016) | VERIFIED (untuk kasus 2016) | (1) Business Wire, "Xiaomi MIX Phone First to Use Advanced Elliptic Labs Ultrasound Proximity Software" 25 Okt 2016, https://businesswire.com/news/home/20161025006141/en/ : software ultrasound menggantikan sensor jarak perangkat keras, speaker memancar & mikrofon merekam pantulan. (2) eeNews Europe "Xiaomi phone replaces proximity sensor with ultrasound software" https://www.eenewseurope.com/en/xiaomi-phone-replaces-proximity-sensor-with-ultrasound-software/ (ringkasan); Digital Trends serupa | Itu klaim vendor + berita 2016; belum ada pengujian independen yang saya temukan; model HP saat ini yang memakai ultrasonik/"virtual proximity": UNVERIFIED | "Sebagian HP malah pernah ngandelin gelombang ultrasonik dari speaker, bukan cahaya." |
| K9 | Android: sebagian sensor jarak hanya melaporkan "dekat/jauh" (biner), bukan angka jarak | VERIFIED | Android Developers "Position sensors": "Some proximity sensors provide only binary values representing near and far"; "Typically, the far value is a value > 5 cm, but this can vary" | Hanya untuk latar; tidak perlu masuk naskah. Jangan sebut "5 cm" sebagai jarak mati layar | (tidak dipakai di naskah) |
| K10 | Saat loudspeaker atau earphone Bluetooth dipakai, sensor dinonaktifkan | PARTIALLY_SUPPORTED | Samsung Support (ringkasan): "when talking on speakerphone or through Bluetooth earphones, the proximity sensor will be deactivated" | Hanya satu vendor; iPhone/lainnya belum dicek | Hanya opsional: "Pakai speaker, sensornya diam" (hindari kalau ragu) |
| K11 | Cahaya inframerah dari sensor tak terlihat mata; pada sebagian HP titik/kedip terlihat samar | PARTIALLY_SUPPORTED | Android Developers: sensor di bawah layar bisa menimbulkan "blinking dot" bila sensor diaktifkan saat layar menyala; hasil pencarian Engadget (flashing dot Samsung, teks tak dibuka). Inframerah memang di luar spektrum tampak (pengetahuan umum; sudah ada di riset remote TV 26 Nov) | Titik kedip di layar kadang ada: jangan klaim "pasti tak terlihat". Kamera HP dapat menangkap inframerah (riset remote TV, tidak diuji di sini) | "Cahaya yang nggak kelihatan sama mata" (aman dengan kata "biasanya") |
| K12 | "Layar mati karena kena panas pipi/telinga" | FALSE_OR_MISLEADING | Semua sumber K1-K4 menjelaskan mekanisme pantulan cahaya, bukan panas. Namun tidak ada sumber yang menguji panas secara khusus | Dilarang menyatakan "panas tubuh sama sekali tak berpengaruh" tanpa sumber | "Bukan panas pipimu. Itu pantulan cahaya." (aman sebagai bantahan mitos) |
| K13 | Kartu e-toll/e-money (kartu nirsentuh NFC) tidak punya baterai; chipnya mendapat daya dari medan elektromagnetik pembaca | PARTIALLY_SUPPORTED | Prinsip umum (VERIFIED): (1) STMicroelectronics, "ST25 NFC guide" (technical note dm00190233) https://www.st.com/resource/ja/technical_note/dm00190233-st25-nfc-guide-stmicroelectronics.pdf (ringkasan pencarian, PDF belum dibuka): NFC memakai kopling induktif 13,56 MHz, koil pembaca = primer, koil tag = sekunder, tegangan induksi disearahkan untuk menjalankan sirkuit tag. (2) IEEE Technology Navigator, "Passive RFID tags" https://technav.ieee.org/topic/passive-rfid-tags/ (ringkasan pencarian): tag pasif mengambil energi dari medan pembaca, tanpa catu daya sendiri. Kartu Indonesia: Bank Indonesia/media hanya menyebut e-money bisa berbasis chip di kartu (Lampiran SEBI e-money, bi.go.id; hasil pencarian) | Tidak ada sumber yang saya temukan yang menyatakan secara langsung "kartu e-toll/e-money tertentu tidak berbaterai" atau jenis chip tiap penerbit (Mandiri, BCA Flazz, BNI TapCash, Brizzi). Itu inferensi dari prinsip kartu nirsentuh pasif. "NFC" vs standar kartu (ISO 14443) tidak dibedakan. Jangan generalisasi ke perangkat tol OBU/tanpa henti (jenis lain). Teks penuh ST/IEEE belum dibaca | "Kartu e-toll umumnya nggak punya baterai: dayanya datang dari medan magnet mesin pembacanya." (hindari "semua kartu"; jangan sebut penerbit) |

## Bagian yang berbeda antar HP / diperdebatkan
- Jenis sensor: inframerah (umum), ultrasonik/"virtual" (kasus Xiaomi Mi MIX 2016, yang lain UNVERIFIED), ada yang di bawah layar. Naskah: pakai "umumnya" dan "sebagian HP".
- Letak sensor beda tiap model; ambang jarak beda tiap pabrikan (angka dari paten tidak dipakai).
- Penyebab pasti "layar gelap terus" setelah pasang protector: belum ada sumber kuat yang memisahkan antara terhalang, pantulan, atau kotor.

## Detail konkret
- Android: "Some proximity sensors provide only binary values representing near and far" (pernyataan resmi dokumentasi Android).
- Xiaomi Mi MIX (25 Okt 2016): HP pertama yang membuang sensor jarak fisik demi ultrasonik buatan Elliptic Labs.
- Paten 11159672: dua ambang berbeda (mati vs nyala) supaya layar tidak berkedip di batas.

## Kejutan akhir (pilih satu)
Anti-gores (anti-gores kaca di konter HP) bisa membuat sensor salah baca. Alternatif: HP pernah memakai suara yang tak terdengar (ultrasonik) sebagai sensor (K8).

## Sudut Indonesia
Anti-gores kaca (tempered glass) dan casing yang dipasang di konter HP adalah kebiasaan sehari-hari orang Indonesia (pengamatan umum, TIDAK ada data jumlah: jangan sebut angka/persentase). Adegan: konter HP kecil, tukang pasang anti-gores. Bahasa: "ditempel ke pipi", "layar gelap". Tidak mengaitkan merek.

## Miskonsepsi / yang TIDAK boleh diklaim
- "Layar mati karena panas" (K12) atau "karena sentuhan pipi" (sentuhan malah ikut dimatikan).
- "Semua HP memakai inframerah" atau "semua HP sama" (K8).
- "Sensor ada di sebelah kamera depan" tanpa hedge (K5).
- Angka ambang, jarak (cm), "400/1024" dari paten (K2, K9).
- Penyebab pasti layar gelap terus akibat anti-gores memantulkan cahaya (K7: belum bersumber).
- Saran perbaikan atau "lepas anti-gores" sebagai nasihat; boleh hanya "bisa mengganggu". Tidak menyebut merek (Samsung, Apple) di video.
- Cerita HP lama "layar sentuh pertama": tidak diriset.
- Tidak diklaim: "hemat baterai sekian persen".

## Fakta cadangan (komentar tersemat)
Android punya aturan "wake lock" khusus (PROXIMITY_SCREEN_OFF_WAKE_LOCK) untuk layar yang dimatikan sensor jarak; tidak semua HP mendukungnya (aplikasi diminta mengecek dulu). Atau: sebagian sensor hanya tahu "dekat/jauh".

## Bahan video panjang
Kandidat bab untuk video "Satu Hari Bersama HP-mu" (L-A): bab telepon (sensor jarak), layar tangan basah (sudah Shorts), sensor cahaya pengatur kecerahan, giroskop/auto-rotate, sensor sidik jari. Belum diriset.

## Sumber (judul + URL + status akses)
- Android Developers, "Position sensors" https://developer.android.com/guide/topics/sensors/sensors_position (dibuka penuh)
- Android Developers, "PowerManager" https://developer.android.com/reference/android/os/PowerManager (dibuka, kutipan wake lock lewat ringkasan pencarian atas arsip halaman yang sama)
- Samsung Support, "What is this Proximity Sensor on your Samsung smartphone" https://www.samsung.com/ae/support/mobile-devices/what-is-this-proximity-sensor-on-your-samsung-smartphone/ (domain diblokir, ringkasan pencarian)
- Samsung Support, "The proximity sensor is not working properly" https://www.samsung.com/ae/support/mobile-devices/the-proximity-sensor-is-not-working-properly/ (ringkasan pencarian)
- ASUS Support FAQ 1018395 https://www.asus.com/support/faq/1018395/ dan Realme Support https://realme.com/in/support/kw/doc/2137218 (ringkasan pencarian)
- Paten AS 11159672, "Method for controlling proximity sensor, device, and mobile terminal" https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11159672 (ringkasan pencarian)
- Business Wire, "Xiaomi MIX Phone First to Use Advanced Elliptic Labs Ultrasound Proximity Software", 25 Okt 2016, https://businesswire.com/news/home/20161025006141/en/Xiaomi-MIX-Phone-First-to-Use-Advanced-Elliptic-Labs-Ultrasound-Proximity-Software-Enabling-a-Cleaner-Design (ringkasan pencarian)
- eeNews Europe, "Xiaomi phone replaces proximity sensor with ultrasound software" https://www.eenewseurope.com/en/xiaomi-phone-replaces-proximity-sensor-with-ultrasound-software/ (ringkasan pencarian)
- STMicroelectronics, "ST25 NFC guide" https://www.st.com/resource/ja/technical_note/dm00190233-st25-nfc-guide-stmicroelectronics.pdf dan IEEE Technology Navigator "Passive RFID tags" https://technav.ieee.org/topic/passive-rfid-tags/ (K13, ringkasan pencarian)
- Hanya petunjuk, bukan bukti: Apple Community threads (discussions.apple.com/thread/8264313, /251650012), thread iFixit 25747.
