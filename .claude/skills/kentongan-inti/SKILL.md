---
name: kentongan-inti
description: Inti channel RADIO KENTONGAN 101,3 FM (horor & misteri, mulai 5 Des 2026) — identitas, 5 tokoh, suara, gaya siaran untuk teks publik, aturan naskah horor, tiga playlist, easter egg, garis merah. DNA TERKUNCI 24 DES (panggung kertas & batik) di bagian paling atas mengalahkan aturan lain yang bertentangan. Baca sekali di awal setiap tugas konten sebelum skill peran. Menggantikan kentongan-inti.
---

# Radio Kentongan — 1 halaman yang wajib diingat semua orang
Blueprint lengkap: https://claude.ai/artifact/EmbxXWNoj1bmZWqYaq1whD · identitas & teks profil: `panduan/identitas-radio-kentongan.md`.
Channel Ternyata Begitu sudah diganti total. **Tebe & Nadia tidak dipakai lagi dan tidak disebut.**

**Dunia:** radio komunitas kecil 101,3 FM di gedung bekas kantor pos, ujung pasar sebuah kota kecil. Siaran 23.00–02.00. Jam studio selalu macet di **01.13**. Semua cerita **berlatar Indonesia** (Bos 5 Des).
**Tagline:** "Masih ada yang belum tidur?"

## DNA TERKUNCI 24 DES — PANGGUNG KERTAS (Bos 24 Des 13.55, 14.06, 14.09 — mengalahkan SEMUA aturan di bawah bila bertentangan)
Bukti: `laporan/2026-12-24/dna-akun.md` (16 akun, 25 naskah). Bos: "saya tidak ingin kita terus berubah-ubah gayanya". **Gambar, pemeran, suara, dan bentuk cerita dikunci sampai 24 Jan 2027**; hanya Bos yang boleh membukanya. Yang boleh diperbaiki tiap minggu: cerita, kalimat pertama, judul.
**Gambar — kertas sobek & batik ("gaya D").** Potongan kertas berserat dengan tepi sobek, bayangan antar lapisan, baju & taplak bermotif batik; tiap kota memakai kainnya sendiri (sasirangan, batik Malangan, ulos, parang). Ukuran layar: terang 30–38, kontras 16–20, warna 34–42 (kusam, bukan cerah). Wajah tokoh yang bicara ≥ 45% lebar layar. Mesin `laporan/2026-12-24/kerja/alat/gaya/` (tanpa biaya). DILARANG: siluet noir, kartun anak, RUMAH NENEK, sendi boneka berpaku, mata hantu bolong hitam (ciri akun lain).
**Hantu — "salah tempel", tingkat sedang.** Orang yang dikenal, kertasnya sobek dan ditempel miring, mata tidak searah, senyum terlalu lebar; terlihat jelas, tanpa darah/taring. Satu hantu per video.
**Pemeran tetap.** Rara & Nenek seperti pemain panggung: tiap video cerita & kota baru, wajah sama. Paling banyak satu orang baru per video (paman, bapak, om), punya rambut & motif sendiri, dikenalkan dengan dipanggil.
**Cerita (60–80 dtk, 110–140 kata, ≤ 1.050 huruf, tamat di video itu juga).**
1. Kalimat 1, selesai ≤ 5 dtk, diucapkan tokoh: pamali yang semua orang kenal + satu hal mustahil. Tanpa salam, tanpa nama kanal.
2. Detik 5–12: satu keanehan lagi. Kota + tahun 90-an 2–4 kata, paling cepat detik ±10, menempel pada masalahnya.
3. *Satu orang dewasa berbohong* dengan kalimat pendek dan suaranya sendiri ("Paling tikus, Bu."). Kesalahannya dekat dengan rumah penonton: pelit, serakah, mengabaikan orang tua, berkhianat. Hantu = akibatnya.
4. Tiap ±8 dtk kejadian baru yang terlihat. Kebenaran terbuka di 60–75% durasi; di situ emosi keluarganya, bukan kaget-kagetan.
5. Kalimat akhir cerita = *kebohongan itu kembali* atau kalimat 1 yang berubah arti.
6. Penutup ≤ 4 dtk: Ratih di meja radio, satu pertanyaan yang membawa takutnya ke rumah penonton. Bukan ajakan komen/suka/bagikan.
**Suara.** Ratih pelan ±100–110 kata/menit, rendah, tanpa nada ceria; tokoh berbicara sendiri. Hening ±0,6 dtk sebelum kebohongan kembali.
**Gerak.** Kamera menyambung antar adegan (benda yang sama diikuti), adegan berganti tiap 5–9 dtk, tokoh selalu bernapas/berkedip/menggerakkan tangan; tidak ada gambar diam dengan suara.
**Tidak menyalin.** Sebelum rekam, naskah dicek terhadap `data/akun` (tidak ada 5 kata berurutan yang sama) dan ujung cerita tidak sama dengan video pesaing.
Contoh: `laporan/2026-12-24/kerja/v5/{k06,k05,k07}/naskah_suara.txt`. Nilai 72 jam: rata-rata ditonton 70%, detik 5→10 80%, tetap menonton 57%. Dua dari tiga video lewat 5.000 = lanjut; kalau tidak, yang diganti CERITANYA, bukan gambarnya.

## STANDAR 24 DES (v3) — PEMBUKA UNTUK ORANG ASING (mengalahkan SEMUA aturan di bawah bila bertentangan)
Bukti: `laporan/2026-12-24/akar-masalah-youtube.md` (43 video, data penuh). 99,6% penonton bukan pelanggan, 46% berumur 13–17. Di detik 5 horor kita sama dengan video fakta; seluruh selisihnya terjadi di **detik 5–12**, saat naskah memperkenalkan orang/tempat. Video kita yang tembus 2.500 views hampir selalu ditonton rata-rata ≥ 70% durasi (horor kita 44,5%). Contoh naskah: `laporan/2026-12-24/kerja/v3/k05/naskah_suara.txt` dan `k04`. Gerbang: `cek_standar.py` (naskah.json `"pembuka": "kejadian"`, `kasus.sudut: "aku"` → S1, S14–S19), `scripts/cek_monetisasi.py`, `scripts/audit_gerak.py`.
**Cerita (35–48 dtk, 60–100 kata).**
1. *Kalimat 1 = hal sehari-hari di rumah penonton + satu hal mustahil*, selesai ≤ 5 dtk ("Ibu memanggilmu dari dapur. Padahal Ibu… tidur di sebelahmu."). Tanpa nama tokoh (yang bertahan 35,9% lawan 45,3%), tanpa suasana, tanpa kata yang butuh kenal channel. Larangan yang semua orang pernah dengar dari orang tuanya setara (48%), larangan tentang tempat asing tidak (P2 44,7%).
2. *Ratih menceritakan malam penonton sendiri: "kamu"* (`kasus.sudut: "kamu"`). Tidak ada yang perlu diperkenalkan, Ratih tetap penyiar, dan ucapan makhluk (bisikan pendek) mengenai penonton langsung. Video fakta yang menyapa "kamu" ditonton 65% lawan 57%; pembaca uji memilih "kamu" di 4 dari 4 cerita. Tokoh = penonton remaja: anak, kakak, adik, tugas rumah, kamar, HP; bukan perawat, penyiar, atau ibu muda.
3. *Tiap kalimat = satu bukti atau satu langkah baru.* Kalimat yang menjelaskan gambar, mengulang, atau menasihati dibuang. Kalimat perkenalan ("Malam ini Salma menjaga adiknya…") menghilangkan 39% penonton P1.
4. *Bom terlihat sejak detik ±6* (aturan, hitungan, atau siapa yang terancam), lalu hitung mundur yang bisa dilihat: langkah, jumlah, jarak.
5. *Puncak sebelum detik ±32*, sesudah hening. Yang paling menakutkan diucapkan makhluknya atau dilihat penonton, BUKAN dijelaskan narator ("Kuyang cuma punya kepala. Makanya…" terdengar seperti guru; ganti "Di dalamnya… tidak ada badan."). Nama makhluk boleh tidak disebut: biar penonton yang menyebutnya di komentar. Tiap tindakan tokoh harus punya alasan yang terdengar (kenapa kain dibuka lagi: karena berhenti bergerak).
6. *Kalimat terakhir menyambung ke kalimat pertama* dan mengubah artinya ("Kecuali… malam ini."). Bukan nasihat, bukan pertanyaan, tanpa kartu/logo/ketukan. Gambar terakhir menyambung ke gambar pertama.
7. *Latar* tidak dipakai kecuali benar-benar perlu, paling cepat detik 12, dan harus berurutan waktu (jangan mundur: "kukira video lain").
8. *Satu detail janggal* (≥ 0,5 dtk, 15–75% durasi) yang tidak disebut narasi. *Satu emosi utama* (`kasus.emosi`) dan *satu calon penerima kiriman* (`kasus.dikirim_ke`).
9. *Bentuk puncak beda dari 3 kasus terakhir* (`data/variasi_kasus.json`).
10. *Sebelum rekam:* satu pembaca yang tidak tahu apa-apa menandai di kalimat mana ia berhenti dan menceritakan ulang dalam 1 kalimat. Kalau ceritanya salah, naskahnya yang diperbaiki. Label "KASUS NN" baru muncul di detik 12 (`label_mulai: 12`).
11. *Rasa aman palsu tepat sebelum belokan terakhir:* narator mengira sudah selesai ("Kukira… dia sudah pergi.", "Aman."), sementara gambar membantahnya tanpa disebut (kakinya masih di celah pintu). Ada di dua dari dua naskah pemenang yang dibedah 24 Des (`laporan/2026-12-24/data/pemenang_24des.md`). Aturan makhluk harus konsisten dari awal sampai puncak.
12. Gambar yang bagus belum terbukti menaikkan yang bertahan (noir 48% dari 2 video, kartun tanpa nama 45% dari 9): waktu lebih banyak untuk kalimat 1–4.
**Gambar (hasil audit 24 Des; Kiki & Dimas mengecek satu-satu).**
- Yang disebut narasi harus terlihat saat itu juga. Benda tetap di tempat yang sama antar bidikan (daster yang sudah dekat pintu tidak boleh mundur lagi). Lampu yang dimatikan tetap mati.
- Tidak ada tokoh membeku: bernapas, berkedip, gemetar (`profil()` sudah otomatis). `audit_gerak.py`: %beku ≤ 25 per bidikan > 1 dtk, tanpa lonjakan.
- Wajah di puncak memakai `wajahHalus`/`wajahTia` (kulit, mata manusia). DILARANG lagi `wajahDekat`/`wajah7` (terbaca topeng). Mulut terbuka memakai `mulut` milik `profil()`, bukan oval hitam.
- Tangan memakai `tangan6`/`tanganJepit`, kaki `kakiDepan` (satu bentuk menyatu; ruas pipa bercincin terbaca robot). Ibu jari di sisi yang benar; telapak menempel di kaca = jempol ke arah wajah. Gemetar ≤ 22 rad/dtk (lebih cepat = patah-patah di 30 fps).
- *Tepat di katanya:* benda bergerak, mulut terbuka, atau bunyi jatuh terjadi saat katanya diucapkan (±0,1 dtk), bukan sebelum. Yang melakukan harus terlihat melakukan ("Tia menutup cermin" = tangannya yang mengangkat kain).
- *Jumlah hanya bertambah:* benda yang dihitung penonton (kuku, langkah, bayangan) memakai satu susunan yang sama dari bidikan ke bidikan.
- *Rahasia puncak tidak bocor:* arah tangan/rambut/mata sebelum puncak tidak boleh menunjuk tempat makhluknya. Detail janggal terlihat ≥ 0,5 dtk TANPA tertutup teks bawah.
- *Hening sebelum puncak tetap segelap bidikan sebelumnya* dan wajah puncak tidak digelapkan (kurva gambar `teg_v` di mesin, terpisah dari kurva suara).
- `audit_gerak` menghitung geseran kamera sebagai gerak: tokoh yang diam total tetap harus dicari dengan mata.
- Teks bawah satu kalimat per kotak (`sub_kalimat`, bawaan) dan tidak menutup wajah/benda penting (`sub_y`). `penutup` memakai `durasi: 0, jeda: .45` supaya gambar akhir tidak melompat.
**Teks publik.** Judul = kejadian (≤ 60 huruf). Caption baris 1 = peringatan di dalam dunia cerita yang pantas diteruskan ("Yang jemurannya masih di luar jam segini… masukkan dulu."). **Maks 5 tagar** (batas TikTok & Instagram). Komentar tersemat = *pernyataan* Ratih yang membuat orang memutar ulang, bukan pertanyaan. `unggah.json.pendukung` wajib: 3 balasan siap pakai, 1 teks Threads, 1 Story.
**Ukuran 48–72 jam.** Rata-rata ditonton ≥ 70% durasi (yang utama); bertahan detik 5→10 ≥ 80%; tetap menonton ≥ 57% (rata-rata video fakta); dibagikan ≥ 5/1.000 views. (Syarat lama "komentar ≥ 5/1.000" dicabut: angkanya tidak punya dasar.) Rencana lengkap: `panduan/strategi-percepatan.md`.

## FORMAT 19 DES — SATU VIDEO, SATU CERITA TAMAT (Bos 19 Des — mengalahkan SEMUA aturan di bawah, termasuk DNA 13 Des, bila bertentangan)
Bukti & pembanding: `laporan/2026-12-19/bedah-total.md` (baca tabel §2 sebelum menulis/menggambar). DNA 13 Des di bawah tetap berlaku untuk hal yang tidak diubah di sini.
**Cerita.** 1 video = 1 kasus tamat, 60–90 dtk, ≤ 1.000 huruf. Bahan: pantangan/folklor yang dikenal luas (pamali, magrib, 40 hari, kuyang, pocong, genderuwo, kuntilanak, palasik…) atau keanehan di rumah/keluarga sendiri, sering dengan benda/teknologi sehari-hari (VN, shareloc, CCTV, bel, absen). Tokoh orang biasa; yang dipertaruhkan nyawa/keluarga. Penonton yang belum pernah melihat akun harus paham ancamannya ≤ 2 dtk. DILARANG di Shorts: lore radio (nomor seri, buku log, Laila, 01.13, kantor pos), Dodi/Nek Ijah/Upik/Penelepon, label "Bagian x/9", kalimat "Aku Ratih, penyiar…" (bocor −9,9 poin di 0:06), pengantar tempat/asal-usul di detik 3–10 (bocor −11 s.d. −12 poin).
**Ketukan.** 0–2 dtk: bingkai 0 = ancaman/benda terlarang sudah terlihat & bergerak + kalimat 1 (pantangan + akibat, ≤ 12 kata) · 2–10: siapa, di mana, malam ini — kala kini · tiap ±10 dtk pertanyaan baru · 45–70: hening 0,6 dtk → hantaman → makhluk terlihat sebagian 0,5–1 dtk → twist yang mengubah arti kalimat 1 · akhir: lihat STANDAR 24 DES (tanpa pertanyaan & ketukan). Tanpa like/subscribe/share/tag, tanpa "bersambung".
**Ratih (satu-satunya suara).** Bercerita sebagai "aku" (24 Des; dulu orang ketiga). Nada rendah, setengah berbisik, 1,8–2,2 kata/dtk, `cepat` 1,0, stability 0,5–0,6, tag `[low voice] [slowly] [softly] [whispers]`; tanpa intonasi ceria. Sebelum pilot: 3 sampel kalimat yang sama (A: pengaturan di atas; B: A + nada diturunkan ±1,5 semiton; C: lebih berbisik/ekspresif) → Bos memilih. Efek bunyi selalu di bawah suara; tanpa bunyi konyol.
**Visual — siluet noir di-upgrade (Bos 19 Des).** Bingkai 0 = sosok/mata pantul/bayangan/benda terlarang, BUKAN poster judul, wajah kartun, atau dokumen/layar teks. Palet hitam–biru kehijauan + satu sumber cahaya hangat (pelita, senter, neon RS) yang dingin saat gaib datang; kabut berlapis yang bergerak, partikel debu, butir film, vinyet berat; manusia hanya siluet/dari belakang/wajah tenggelam bayangan (tanpa mata bulat kartun); makhluk proporsi salah (terlalu tinggi, leher/jari terlalu panjang, kepala miring), tak pernah utuh, tak lucu; bayangan bergerak di dinding; tiap ≤ 2,5 dtk ada perubahan (dorong lambat + goyang genggam halus, kedip pelita — bukan glitch); hujan jatuh ke bawah. Judul layar 2–4 kata boleh, tidak menutup ancaman.
**Judul, caption, SEO.** Judul = kalimat hook ≤ 60 huruf berisi pantangan/makhluk + daerah ("Jangan bersiul setelah magrib di Martapura"). Caption, tagar (maks 5), dan komentar tersemat: lihat STANDAR 24 DES; tetap memuat "Cerita fiksi. Semua tokoh dan kejadian rekaan."
**Format yang dikenali (pengganti serial).** Label "KASUS NN · DAERAH" muncul setelah dtk 3; daerah bergilir (±1 dari 3 Kalimantan Selatan); narator, palet, dan 3 ketukan kentongan selalu sama.
**BAHASA & VISUAL MUDAH DIPAHAMI (Bos 19 Des 18.41 — berlaku untuk semua konten).** Bukti: P1 "Jangan Bersiul" v1 membingungkan karena "pelita", "warung lanting", dan twist yang harus dipikir dua kali.
- *Bahasa:* kata sehari-hari yang langsung dipahami remaja 17 tahun di Jakarta, Medan, Surabaya, dan Makassar tanpa berpikir. Dilarang kata lama/sastra/daerah sebagai kata penting (pelita→lampu minyak/lampu, lanting→rumah di atas sungai, jukung→perahu, langgar→musala, sarung boleh, magrib boleh). Kata daerah hanya untuk nama tempat atau satu sapaan berlogat yang artinya jelas dari gambar. Kalimat pendek, subjek jelas, satu kejadian per kalimat. Seram dibangun lewat indra (bunyi, gelap, dingin, napas, sesuatu yang mendekat), bukan kata puitis.
- *Twist:* harus dimengerti sekali tonton — satu kalimat sederhana yang menyebut langsung apa yang terjadi ("Yang ia peluk dari tadi… bukan adiknya."), dan gambarnya memperlihatkan hal yang sama.
- *Visual:* hanya tempat & benda yang dikenal semua orang (kamar, dapur, teras, jalan kampung, lorong rumah sakit, kasur, pintu, jendela, lampu, HP). Hindari benda/tempat khas yang tidak dikenali kebanyakan orang. Tiap gambar terbaca dalam 1 detik: ini di mana, bahayanya di mana. Yang disebut narasi = yang terlihat saat itu.
- *Hantu di puncak harus menegangkan:* setelah hening, muncul mendadak dan jelas mengancam — sosok terlalu tinggi di ambang pintu, wajah pucat tanpa mata di jendela atau di balik bahu tokoh, jari panjang di tepi kasur, mata menyala di gelap — close-up atau dorong cepat ke sosok. Bukan bayangan samar yang tak terlihat. Tetap tanpa darah/luka, tetap tidak utuh terlalu lama (≤ 1,5 dtk).
- Ken & Dimas wajib mengecek: setiap kata asing? twist paham sekali tonton? hantu menegangkan? Satu "tidak" = kembali ke naskah/produksi.
**Gerbang Pasar (penentu lulus, menggantikan Rubrik 10/10).** (a) Sebelum render: `review.md` menjajarkan bingkai 0 + kalimat 1 + 3 dtk suara dengan 3 pembanding dari tabel bedah; kalah = tidak dirender. Juga **kalimat 2 (detik 3–7)** dicek (Ken 21 Des, dasar 11/11 kurva RK bocor terbesar di detik 5–7): harus melanjutkan ancaman yang terlihat, tanpa perkenalan, nama tempat/tahun, atau kilas balik; gagal = tulis ulang sebelum suara. Fase pilot: Bos melihat pratinjau 3 dtk dulu. (b) 48 jam setelah tayang: tetap menonton ≥ 65%, IG rata-rata ditonton ≥ 50% durasi; aturan yang tidak menaikkan angka ini dihapus.

## DNA 13 DES — "SATU MALAM, SATU KASUS" (Bos 13 Des — mengalahkan semua aturan di bawah yang bertentangan)
Dokumen riset & cetak biru: https://claude.ai/artifact/WdH2y5TbUav1JFmDsKUBUw · contoh naskah emas: `contoh/kasus-01-jangan-bersiul/` · gerbang otomatis: `scripts/cek_standar.py` S1–S11 (`format_resep: "satu-kasus"`) · kolom linimasa baru: `studio-aset/cetakan-horor/README.md` §DNA 13 Des.
Dasar: YouTube "tetap menonton" 39%, skip Instagram 30–42%, komentar Instagram 0 (13 Des). Penonton pergi di detik 2–10 karena pembuka berisi latar, tiga suara, dan label "Bagian". Pemenang niche (Kelir Malam, Peta Hantu, Kacaurus, Dalang Senja) membuka dengan satu pantangan dan bahaya yang sudah terlihat.
**Cakupan (Bos 13 Des 22.53: "DNA jadi format utama di semua serial").** Semua serial baru memakai DNA ini penuh, kualitas 100/10: `satu-kasus` (fiksi berbasis pantangan), `telepon-masuk` (kiriman asli + izin, diceritakan Ratih dengan tujuh ketukan) dan `belum-terjawab` (kasus nyata bersumber, tabel klaim tetap wajib, diceritakan Ratih; Dodi paling banyak 2 baris temuan). Gerbang S1–S12 `cek_standar.py` berlaku untuk ketiganya.
**Keputusan Bos 13 Des 22.53.** Tayang 2 konten per hari; jam unggah bebas 19.30–22.00 WITA (Bos mengunggah manual); nama komunitas penonton **Warga Yang Belum Tidur** (dipakai di dalam dunia radio: sapaan Ratih, komentar tersemat, bio — tanpa ajakan frontal).

**Format.** Satu kasus = satu pantangan yang memang dipercaya orang (min. 1 sumber di `kasus.sumber_pantangan`) + satu tempat nyata di Indonesia + satu tokoh biasa (penjaga warung, ojol, santri, anak kos, nelayan, perawat jaga malam) + satu makhluk tanpa nama + satu aturan kedua yang bisa gagal. 2–3 bagian @ 70–90 dtk (120–220 kata), terbit dalam 24–48 jam. (Bos 14 Des: video panjang TIDAK lagi gabungan bagian Shorts — lihat §Ditunggu & komunitas.) ±1 dari 3 kasus berlatar Banjar/Kalimantan Selatan. Cerita fiksi: deskripsi memuat "Cerita fiksi. Semua tokoh dan kejadian rekaan." `naskah.json` wajib punya objek `kasus` {nomor, bagian, total_bagian, judul, bagian_berikut, tempat, pantangan, sumber_pantangan, makhluk, aturan_kedua, pemicu_komentar[], detail_janggal{detik, deskripsi}} dan `adegan[].dtk` [mulai, selesai], satu adegan `"twist": true`.

**Tujuh ketukan bagian 1 (±75 dtk)**
| Detik | Tugas | Aturan keras |
|---|---|---|
| 0–1,5 | Hentikan jempol | Ancaman/benda terlarang sudah di layar dan bergerak; judul 2–4 kata; 3 ketukan kentongan lalu hening; Ratih masuk ≤ 0,3 dtk; kalimat 1 = pantangan + tempat, atau keanehan + angka, ≤ 12 kata. Dilarang potret tokoh, logo, label "Bagian", kata semalam/tadi/kemarin/dulu. |
| 1,5–4 | Akibat | Kalimat 2: apa yang terjadi pada pelanggar. Masih tanpa latar. |
| 4–10 | Korban malam ini | Kala kini: siapa, di mana, pantangan sedang mendekat. Di detik 10 penonton tahu siapa, di mana, apa bahayanya. Kode kasus muncul setelah detik 3. |
| 10–25 | Aturan kedua | Pesan orang tua yang spesifik dan bisa gagal + benda simbol sebagai meteran nyawa (pelita, garam, kentongan); boleh 1 baris suara tamu berlogat daerah. |
| 25–45 | Eskalasi 1-2-3 | Ancaman mendekat tiap 4–6 dtk; detail janggal ditanam (sasaran 40–60% durasi, gerbang menerima 35–65%; terlihat ≥ 0,5 dtk; tidak pernah disebut narasi); kata belokan tiap ≤ 10 dtk. |
| 45–65 | Pelanggaran & twist | Hening 0,5 dtk lalu satu hantaman; makhluk terlihat sebagian 0,5–1 dtk; twist setelah 70% durasi mengubah arti kalimat pertama. Hantu menakutkan, tidak lucu. |
| 65–75 | Ekor ≤ 8 dtk | Kartu "BERSAMBUNG · BAGIAN 2: (judul)" atau penutup kasus; kode kentongan tanpa penjelasan; "Seratus satu koma tiga. Masih ada yang belum tidur?" + ON AIR. Tanpa ajakan apa pun. |
Bagian 2 dst. dibuka satu kalimat rekap yang sekaligus hook ("Kemarin Salma memeluk sesuatu yang bukan adiknya. Malam ini, sesuatu itu memanggil namanya dari dalam kelambu."), lalu aturan yang sama.

**Suara & efek bunyi (audit 13 Des, diukur dari PT-05 dan M2-09).** Temuan: Ratih 2,4–2,6 kata/dtk saat bicara (dipercepat 1,25), total jeda antar baris hanya 0,8–1,8 dtk per video, hantaman jatuh di tengah kalimat sehingga hanya +7–14 dB di atas detik sebelumnya, dinamika rata (LRA 3,6–4,5 LU), nada Ratih tinggi dan naik-turun lebar (median ±245 Hz, 186–340 Hz) seperti pendongeng anak, suara Upik dari "Cute Kids Storyteller", dan semua efek bunyi dibuat dari gelombang sinus/derau di kode. Hasilnya terdengar seperti drama radio anak, bukan horor. Aturan baru:
- Ratih satu-satunya narator (≥ 80% kata), 1,8–2,2 kata/dtk saat bicara, `cepat` 1,0 (maks 1,05); nada rendah, tenang, intim setengah berbisik tapi jelas — bercerita, bukan membaca. Stability narator 0,5–0,6 dan tag `[low voice]` `[slowly]` `[softly]`; hindari intonasi ceria. Suara narator diuji ulang (3 pilihan) sebelum dipakai massal — Bos yang memilih.
- Ruang hening (gerbang S12): `jeda` antar baris ≥ 0,3 dtk; `jeda_napas_maks` ≥ 0,5 supaya jeda dramatis tidak dipotong; hantaman utama SELALU sesudah hening: baris puncak `jeda` 0,6–0,8 + sfx `jeda` `sisa` ≤ 0,1, lalu `dentum` di `kata: "awal"` baris itu (uji PT-05: kontras naik dari +7–14 dB menjadi +35 dB). Jangan menaruh hantaman di tengah kalimat.
- Maks 2 suara lain × 2 baris pendek berlogat daerah; tokoh kasus `TAMU ANAK:` / `TAMU TUA:` / `TAMU PRIA:` + `nama_tamu`. Suara anak tidak boleh terdengar "ceria": berbisik/ketakutan, maks 1 baris, sampai Bos memilih suara anak baru. Dodi, Nek Ijah, Upik, Penelepon tidak masuk kasus (paling banyak sisipan studio 2 dtk di akhir).
- Latar `playlist: "satu-kasus"` = suara tempat kejadian (angin, sungai, jangkrik, kodok, ronda jauh); jangkrik/latar BERHENTI sebelum puncak (sfx `jeda`). Hujan di atap seng, detak jam, dengung lampu, desis radio hanya di penutup studio. Tanpa musik berlirik atau lagu tren.
- Efek bunyi: bunyi sintetis kode diganti paket SFX horor nyata `aset/sfx-horor/` (kentongan bambu, langkah di papan, derit, napas, bisik, angin, hantaman, drone) begitu paket tersedia; sampai itu, efek sintetis dipakai hemat dan tidak pernah sebagai kejutan utama tanpa hening sebelumnya.
**Visual.** Tiap gambar bergerak (dorong, geser, kedip lampu, kabut), tidak ada gambar diam > 2,5 dtk; tiap gambar menjawab "di mana bahayanya?" (siluet, mata, bayangan, celah pintu); satu sumber cahaya + vinyet; hangat berubah dingin saat yang gaib datang. `gaya_sub: "dna"`, `judul_awal` 0–3 dtk, label "101,3 • KASUS 01 • MARTAPURA" dengan `label_mulai: 3`, `baris[0].ancaman` diisi. Studio dan ON AIR pindah ke akhir; jam 01.13 boleh muncul sebagai telur kecil di latar kasus. Kolom `visual` diawali: *flat 2D cartoon, thick outlines, dark teal night, single warm light source, dark vignette, film grain*.
**Visual & editing (bedah 14 Des: PT-05/M2-09 = 10 dari 18 slot wajah kartun ramah, 72–74% zoom pelan sama, larut 0,3 dtk di hampir semua pergantian, ancaman terlihat 0–1 kali).** Dua dunia visual: kasus memakai `gaya_visual: "noir"` (dingin, redup, satu lampu) dan bidikan studio penutup diberi `"hangat": true`. Di dalam kasus: siluet, bayangan, wajah tokoh dari belakang/terpotong/gelap, tidak ada wajah kartun tersenyum; makhluk atau bekas kehadirannya terlihat sebagian di setiap bagian. Ritme (gerbang S13): `dorong` ≤ 50% bidikan, minimal satu `diam` yang ditahan (penonton mencari sesuatu di gelap) dan satu `tajam`/`guncang` di kejutan, potong keras (`tr` 0) ≥ 40% pergantian; larut hanya untuk lompatan waktu. Adegan kasus dibuat baru dengan awalan `kasusNN_`.
**Ditunggu & komunitas (riset 14 Des: KHW, MrBallen, Magnus Archives, Nightmare Side).** Kasus baru tayang 19.30 WITA (Bos boleh unggah lebih awal lalu memakai jadwal tayang aplikasi). Nomor "KASUS NN" di label, judul, kartu akhir; "Peta Kasus 101,3" berpindah daerah (mulai Kalimantan Selatan) supaya penonton menunggu daerahnya; Kasus 10, 25, 50 = episode tonggak (video panjang khusus yang membuka sebagian benang besar). Sapaan & penutup Ratih memakai "Warga Yang Belum Tidur" setiap video. "Kotak Surat 101,3" (formulir di bio + komentar tersemat bernada siaran) untuk kiriman asli + izin → Telepon Masuk. **Video panjang = cerita BERBEDA dari Shorts (Bos 14 Des 01.06: "supaya terlihat fresh")**: kasus atau malam siaran baru yang tidak pernah tayang sebagai Shorts (mis. "Malam Jumat 101,3" 30–40 mnt atau satu kasus panjang 8–12 mnt), bukan gabungan/versi panjang bagian Shorts; Shorts boleh menjadi cuplikan pemancing ke video panjang, bukan sebaliknya. Hanya dengan persetujuan Bos per judul (§HEMAT KUOTA) — jam tonton video panjang adalah jalan monetisasi (YPP 1 Feb 2027: 8.000 jam/365 hari). Kredit: video panjang 10 mnt ±8.000–10.000 huruf ≈ ±4.000–5.000 kredit ElevenLabs (±0,49 kredit/huruf); dengan 2 Shorts/hari (±30.000/bulan) paket 40.000 hanya cukup ±2 video panjang 10 mnt per bulan.
**Sampul & bingkai pertama (riset sampul 14 Des — https://claude.ai/artifact/DPdtJqwLxk4MpqnvhPpgVD).** Sampul lama = 10/10 potret tokoh di studio yang sama, serif krem tipis, kontras petak beranda 17–21 (pemenang niche median 27). Aturan: (1) gambar = kejanggalan dari video itu (benda yang bertingkah, jejak, siluet, angka mustahil), bukan wajah tersenyum/cemas; (2) teks 2–4 kata dua baris yang MENYATAKAN kejanggalan ("KABEL DICABUT, MASIH BERDERING"), Poppins Bold putih + satu kata amber, merek kecil "RADIO KENTONGAN · 101,3 FM", tanpa label seri/nama; (3) benda di y 200–950, teks di y 1000–1400 (petak beranda 2:3 memotong ±150 px atas/bawah, judul YouTube menutup bawah); (4) terang petak ≥ 26, kontras ≥ 24, ada putih (gerbang C3/C4/C6 `scripts/sampul.py`); (5) jujur: yang di sampul ada di video, tanpa panah/wajah ketakutan palsu, telur Paskah tidak ditunjuk; (6) `judul_awal` = teks sampul dan bidikan pertama memakai cahaya sampul (gerbang C5) — di feed geser sampul tidak pernah tampil, bingkai pertama yang bekerja; (7) judul YouTube melengkapi sampul (tidak mengulang kata), kait di ±40 huruf pertama, label seri di deskripsi; (8) benda & warna dominan berganti tiap video. Bos memasang sampul di setiap platform (YouTube Studio ikon pensil, TikTok Edit cover > Upload, Instagram Add from camera roll, Facebook lewat Business Suite).
**Susun ulang tanpa kredit (14 Des).** Video yang sudah bersuara bisa disusun ulang dengan DNA tanpa ElevenLabs: `scripts/susun_ulang.py` (urutan baris, potong kata, hening, gambar, sampul) + `cek_standar.py --suntingan`. Kredit hanya untuk kalimat baru/diubah atau narator baru. Versi baru wajib disetujui ulang Bos.
**Pemicu komentar tanpa diminta (≥ 3, dicatat di `kasus.pemicu_komentar`).** Tokoh pelanggar · keputusan yang bisa didebat · makhluk belum dinamai · detail janggal · kalimat ikonik yang mudah dikutip · logat & nama tempat · benda sehari-hari · kode kentongan di akhir (arti jumlah ketukan beda antar daerah).
**Rasa tidak mau ketinggalan.** Bagian 1 selalu berdiri sendiri; kartu akhir menyebut judul bagian berikutnya; kasus lengkap terbit sesudah bagian terakhir; benang besar (Penelepon 01.13, kursi penyiar) hanya sisipan 2 dtk di akhir sebagian kasus. Komentar tersemat tetap kalimat Ratih di dalam dunia radio.
**Ditimpa oleh DNA ini:** detik 0 wajah tokoh atau jam (§FORMAT CERITA, Rubrik no. 2, §Visual), label seri "PENDENGAR TERAKHIR · BAGIAN x", "paling banyak 3 suara", durasi 60–95 dtk & 150–260 kata, `cepat` 1,25, "lampu ON AIR di pembuka", "jeda narasi tidak pernah hening total" dan latar hujan/jam di cerita (§SUARA EMOSI, §SUASANA SUARA): sebelum hantaman latar diredam sampai ≤ 0,1. Rubrik 10/10 tetap dipakai dengan arti baru: no. 2 = ancaman terlihat sejak frame 0; no. 5 = Ratih satu-satunya narator.

## Tokoh tetap (set B "Kampung Hangat", dipilih Bos 5 Des) — gambar `studio-aset/tokoh-kentongan-alt.js` → `TOKOH_ALT.B.*`
| Kode suara | Tokoh | Peran | Ciri tetap | Rahasia (dibuka pelan di Pendengar Terakhir) |
|---|---|---|---|---|
| `RATIH:` | Kak Ratih (30) | penyiar, pembawa utama | hijab marun, headphone merah; hangat, agak jahil, serius saat cerita berat; "aku/kalian" | adiknya Laila hilang 7 th lalu setelah menelepon radio ini |
| `DODI:` | Dodi (27) | produser & operator, pembawa Belum Terjawab | laptop, kacamata kotak, hoodie abu; skeptis; "Cek dulu, baru percaya." | laptopnya menyimpan rekaman telepon yang tak tercatat |
| `NEK IJAH:` | Nek Ijah (±75) | penjual wedang jahe depan studio | kebaya cokelat, kain batik, lentera; lucu tapi bikin merinding, hafal pamali; logat Melayu-Banjar ringan | wajahnya ada di foto peresmian radio puluhan tahun lalu, tak bertambah tua |
| `UPIK:` | Upik (9) | cucu Nek Ijah | radio saku kuning, kuncir berpita merah; polos, cerewet | radio sakunya menangkap siaran yang belum disiarkan |
| `PENELEPON:` | Penelepon 01.13 | suara misterius, tak pernah terlihat | telepon putar merah; satu kalimat per episode | identitasnya benang merah Musim 1 |
Suara: `data/suara_tokoh.json` (Antari, Jonathan, Bunaya, Kak Ceria; Penelepon = suara lama + efek telepon otomatis). `scripts/suara.py` membaca awalan nama di `naskah_suara.txt`; baris tanpa awalan = Ratih.
Hantu tidak pernah jadi tokoh tetap dan hampir tidak pernah tampil utuh (siluet, sebagian tubuh, bayangan; wajah maks 1 dtk di puncak). Tanpa darah/luka/kekerasan grafis. Upik boleh takut, tidak pernah terluka.

## Tiga playlist
| Playlist | `format_resep` | Isi | Tanda episode |
|---|---|---|---|
| **Telepon Masuk** | `telepon-masuk` | cerita kiriman penonton dibacakan Ratih seperti telepon masuk, lalu diperankan | TELEPON MASUK #001 + provinsi |
| **Belum Terjawab** | `belum-terjawab` | misteri nyata di Indonesia yang belum terpecahkan; Dodi menelusuri, Ratih bertanya | BELUM TERJAWAB #01 |
| **Pendengar Terakhir** | `pendengar-terakhir` | cerita bersambung buatan sendiri tentang rahasia studio (18 bagian = Musim 1 9 + Musim 2 9, tamat di II 9/9; alur di `data/easter_egg.json`) | Pendengar Terakhir 1/9 · II 1/9 |
- **Telepon Masuk HANYA dari kiriman asli** (DM ke akun YouTube/TikTok/Instagram — Bos 5 Des: tanpa formulir; tim membalas DM untuk minta izin adaptasi & penyamaran nama, izin dicatat di kiriman.md) dengan izin adaptasi; `status.json` `izin_penelepon: true`. Tidak pernah mengarang kiriman. Sebelum ada kiriman, slotnya diisi Pendengar Terakhir. Nama & tempat yang bisa mengenali orang disamarkan.
- **Belum Terjawab** = alur fakta biasa: riset READY + tabel klaim, min 2 sumber kredibel, tanpa menuduh orang hidup, korban dihormati, tanpa foto asli korban.

## SUARA PUBLIK = SIARAN YANG SEDANG BERJALAN (Bos 5 Des) — WAJIB
Semua teks yang dibaca/didengar penonton (judul, deskripsi, caption, bio, playlist, sampul, komentar tersemat, penutup video) ditulis seolah siaran radio sedang berlangsung dan penonton **sudah** menjadi pendengarnya — mereka ikut terlibat tanpa sadar.
- DILARANG ajakan frontal: "kirim ceritamu", "tulis di komentar", "follow/subscribe/like", "tonton sampai habis", "jangan lewatkan part berikutnya".
- DILARANG menyebut strategi: easter egg, cliffhanger, petunjuk tersembunyi, seri, "perhatikan latarnya".
- Benar: "Kalau malam ini kamu masih terjaga, berarti kita ada di frekuensi yang sama." · Penutup: RATIH: "Makasih udah nelpon. Line masih kebuka." · Belum Terjawab: "Sampai sekarang, belum ada yang tahu bunyi itu datang dari mana."
- Kiriman cerita lewat DM; di teks publik disebut "telepon ke studio" (mis. "Telepon studio lewat DM.").

## DNA VIRAL HOROR (bedah 10 video viral, Bos 5 Des — `laporan/2026-12-05/bedah-10-video-horor.md`)
- **Durasi cerita 60–95 dtk** selama uji durasi 14 hari (bedah 10 Des; pemenang niche 85–177 dtk). Pendengar Terakhir & Telepon Masuk: 150–260 kata. Belum Terjawab: 100–180 kata. Batas ≤ 58 dtk channel fakta lama TIDAK berlaku.
- **Kalimat pertama = cerita sudah jalan:** waktu/tempat konkret + satu keganjilan ("Malam itu jam studio berhenti di satu lewat tiga belas."). Tanpa salam/judul. **Bedah 10 Des:** kalimat pertama harus dipahami penonton yang belum menonton bagian mana pun (jangan dibuka dengan "rekaman semalam" atau "lagi… kayak kemarin"; bagian 2 dst. dibuka dengan satu kalimat rekap yang sekaligus ganjil), diucapkan jelas dengan volume normal, dan muncul bersama gambar wajah tokoh dekat yang bereaksi, sosok, atau layar HP — bukan jam atau ruangan kosong.
- **Dekat:** sudut pandang tokoh tetap atau "aku" penelepon; benda & kebiasaan Indonesia (ronda, warung, malam Jumat, toa masjid, sarung di jemuran).
- **Unsur modern** minimal 1 tiap 2 episode: layar HP/WA/peta/ojol/rating ulasan dengan merek FIKTIF.
- **Campur rasa (diubah 10 Des):** momen hangat/lucu (Nek Ijah, Upik) tidak wajib. Kalau ada, taruh sebelum ketegangan naik atau sesudah puncak — tidak pernah di tanjakan ketegangan (±detik 15–60). Bedah PT-01–08: selingan lucu di detik ±35–45 memutus ketegangan.
- **Puncak visual:** warna berubah (merah/gelap), jam, wajah tak utuh. Hantu tetap tidak tampil utuh; sosok boleh tampil sebagian atau siluet di puncak (kartun, tanpa darah).
- **Teks layar:** besar per frasa di tengah, 1 kata kunci oranye/merah; dialog diberi nama tokoh kecil berwarna; label seri tipis di atas ("PENDENGAR TERAKHIR · BAGIAN 2"); handle kecil di pojok. **Zona aman (10 Des):** subtitle mulai y 1110 px (sudah diatur di cetakan, jangan diturunkan), maksimal 2 baris; tidak ada teks penting di 480 px terbawah (TikTok), dan Shorts/Reels menutup ±670 px terbawah.
- **Penonton jadi detektif tanpa disuruh:** detail kecil yang bisa "ditemukan" (keceplos, benda di latar) — tidak pernah ditunjuk.

## FORMAT CERITA & RUBRIK 10/10 (Bos 10 Des — mengalahkan aturan lain yang bertentangan)
Dasar: bedah performa 10 Des — YouTube "tetap menonton" 39,8–42,7% (era fakta 63–78%, median 65,7%; dorongan kedua baru datang di ±78% — pola L2 `panduan/pola-terbukti.md`), TikTok 31–131 tayangan/video. Dokumen: https://claude.ai/artifact/DHDjdCjfH9C5ZEYEGgtqsx
| Detik | Isi | Aturan |
|---|---|---|
| 0–2 | Kalimat paling ganjil, utuh, dipahami tanpa video lain, diucapkan Ratih dengan jelas | Adegan pertama: wajah tokoh dekat yang bereaksi, sosok, atau layar HP — bukan jam/ruangan kosong. Teks besar sejak frame 0 |
| 2–15 | Siapa, di mana, apa taruhannya (Pendengar Terakhir: rekap satu kalimat) | Satu tokoh utama jelas |
| 15–60 | Naik 3 tingkat; keganjilan baru tiap ±10 dtk | Tanpa selingan lucu; gambar berganti tiap 2–4 dtk |
| 60–akhir | Puncak: kebenaran terungkap atau sosok terlihat sebagian → satu kalimat menggantung | Kejutan tuntas; penutup jelas, tidak berbisik |
- Hook boleh "membuka dari tengah": kalimat 1 menyebut keganjilan terbesar kedua; keganjilan terbesar disimpan untuk puncak (jangan bocorkan puncak di kalimat 1).
- Judul = kalimat hook bahasa sehari-hari (≤ 60 huruf), TANPA "| Pendengar Terakhir x/9"; nama seri & nomor bagian di baris pertama deskripsi + playlist. Sampul: ~~wajah tokoh dekat + 2–3 kata besar~~ → diganti 14 Des: kejanggalan + 2–4 kata (§DNA · Sampul & bingkai pertama), tetap tidak membocorkan puncak.
- Tiap video punya satu detail kecil yang baru terlihat bila diulang (tidak ditunjuk) + komentar tersemat berupa kalimat Ratih di dalam dunia cerita.
- Pendengar Terakhir: tiap bagian = satu kasus dengan jawaban di akhir + satu pertanyaan baru; benang Laila & radio berjalan di latar; easter egg tanam/bayar tetap; telur A1–A5 video pembuka tidak pernah dijawab.
**RUBRIK 10/10** — wajib 10/10 sebelum `menunggu_persetujuan`. Ken menulis tabel nilai + bukti di `review.md`; Dimas menilai ulang mandiri di `qc.md`. Nilai < 10 → kembali ke tahap terkait (maks 2 putaran), lalu laporkan ke Bos.
1. **Hook suara:** baris 1 milik Ratih, ≤ 12 kata, tidak berbisik, suara mulai ≤ 0,5 dtk.
2. **Hook gambar:** adegan pertama wajah/sosok/layar HP, teks besar terbaca sejak frame 0.
3. **Berdiri sendiri:** penonton baru paham kalimat 1–2 tanpa bagian lain.
4. **Kejelasan suara:** `cek_standar.py` H9 LULUS (pembuka & penutup tidak berbisik, maks 2 bisikan ≤ 6 kata).
5. **Pencerita:** Ratih menuntun cerita; paling banyak 3 suara.
6. **Taruhan & tanjakan:** taruhan jelas sebelum detik 20; 3 tingkat ketegangan; tanpa selingan lucu di detik 15–60.
7. **Puncak tuntas:** satu jawaban/kejutan jelas sebelum kalimat penutup.
8. **Tempo gambar:** ≥ 12 pergantian gambar per menit; tiap benda yang disebut punya close-up.
9. **Teks & suara:** subtitle di zona aman (cetakan y 1110 px), kata kunci berwarna, -14 LUFS, latar tidak menutupi suara.
10. **Kemasan:** judul hook ≤ 60 huruf tanpa nomor seri yang melengkapi sampul, sampul DNA (kejanggalan + 2–4 kata, gerbang C1–C6 `scripts/sampul.py` LULUS), komentar tersemat di dalam dunia cerita.

## SUARA EMOSI (wajib, Bos 5 Des) — tag ElevenLabs di `naskah_suara.txt`
Setiap kalimat penting diberi tag emosi di depannya (tag tidak ikut terbaca/terhitung di teks layar):
| Momen | Tag | Cara |
|---|---|---|
| merinding / mendekati teror / bocoran | `[nervous]` `[scared]` + "…" | volume normal, lambat, kalimat pendek — tetap jelas |
| sisipan bisik (bukan kalimat kunci) | `[whispers]` | maks 2 baris per video, ≤ 6 kata, bukan baris pertama/terakhir |
| takut, gemetar | `[scared]` `[trembling]` `[nervous]` | napas pendek, terputus "..." |
| teriak / kaget / panik | `[shouting]` `[gasps]` | kalimat 1–4 kata, tanda seru |
| sedih / haru | `[sad]` `[sighs]` | lambat |
| lucu (Nek Ijah, Upik) | `[laughs]` `[chuckles]` `[playful]` | ringan |
| Penelepon 01.13 | `[flat]` + efek telepon otomatis (tanpa `[whispers]`: bisikan + filter telepon sulit ditangkap) | sangat lambat, kata jelas |
- Minimal 4 tag per Shorts dan 1 tag kaget/takut di puncak (dicek `cek_standar.py` H8). `[whispers]` tidak lagi wajib (diubah 10 Des).
- **KEJELASAN (Bedah 10 Des, dicek `cek_standar.py` H9):** baris pertama dan terakhir TIDAK berbisik; paling banyak 2 baris berbisik, masing-masing ≤ 6 kata; kalimat kunci (pembuka, alasan/pengungkapan, nama penting, penutup) diucapkan dengan volume normal. Bukti: transkripsi otomatis PT-01/PT-02 — kata di baris bisikan hanya 68–76% tertangkap (baris biasa 87%); penutup "Laila… titip salam" 33%.
- **Uji dengar sesudah tayang (Ken, evaluasi):** bila alat transkripsi tersedia (JustTranscribe, 2 per hari), transkripsi video publik terbaru dan cocokkan dengan `naskah_suara.txt`; kalimat kunci harus ≥ 90% tertangkap, kalau tidak aturan suara diperketat.
- Tempo: narasi biasa sedang; bagian merinding lebih lambat dengan "..." ; puncak cepat & pendek.
- Volume akhir -14 LUFS dengan kompresi ringan supaya bisikan tetap jelas di HP (LRA ≤ 6). Jeda narasi tidak pernah hening total: isi hujan/dengung lampu/jam (lihat SUASANA SUARA).

## SUASANA SUARA (Bos 5 Des malam) — wajib di semua video
Bos: desis/frekuensi radio jangan dominan; suasana harus mencekam (di bagian tegang benar-benar mencekam, lihat STANDAR MUTU no. 5 — Bos 6 Des), penonton terasa duduk **di samping** tokoh. Pakai `scripts/suasana.py` (kelas `Suasana`), jangan bikin efek latar sendiri dari nol.
- **Desis radio** hanya tipis (-46 dB relatif suara) + desis telepon HANYA saat Penelepon bicara (`s.penelepon`). Tidak ada lagi bunyi mencari frekuensi panjang.
- **Latar per playlist** (`playlist=`): Pendengar Terakhir = hujan di atap seng, detak jam dinding, dengung lampu, angin jendela, derit kayu & guntur jauh sesekali · Telepon Masuk = malam kampung penelepon: jangkrik, kodok sawah, angin, kentongan ronda jauh · Belum Terjawab = ruangan sepi, detak jam lebih jelas, drone rendah, denyut pelan.
- **Stereo, bukan mono:** tokoh diletakkan kiri/kanan (`POSISI`), latar lebar, gema ruang kecil samar — rasa "ikut duduk di studio". Penelepon di tengah, kering, lewat telepon.
- Latar 16–25 dB di bawah suara tokoh dan mengalah saat tokoh bicara; **puncak** pakai `s.puncak(t)` (latar ditarik turun, detak jantung, dentum rendah); jeda pakai `s.jeda()` — tidak pernah hening total.
- Contoh dengar: `aset/brand-rk/contoh-suasana.mp4`. Akhir: loudnorm -14 LUFS.

## STANDAR MUTU VIDEO (Bos 6 Des) — wajib, dicek Ken di review & Dimas di QC
1. **Tanpa bingkai/pinggiran hitam** di tepi mana pun: gambar penuh 1080x1920 (9:16), tidak ada bar atas/bawah/samping (`cek_mulus.py` cropdetect harus bersih).
2. **Tanpa glitch** (frame rusak, kedip warna polos, objek meloncat/hilang sekejap) dan **tanpa patah-patah**: 30 fps tetap, tanpa frame dobel/beku, gerak & transisi halus dengan easing. Efek statis/kedip lampu yang disengaja ≤ 6 frame dan hanya di momen cerita, bukan tampak seperti kerusakan.
3. **Subtitle jelas antar tokoh:** tiap baris subtitle diberi warna/label tokoh yang konsisten (Ratih, Dodi, Nek Ijah, Upik, Penelepon dibedakan), huruf tebal + garis tepi gelap, terbaca di HP, di zona aman, tidak menutupi wajah atau benda yang sedang disorot. Satu baris = satu pembicara; tidak dua tokoh dalam satu kotak.
4. **Sorot benda = shot benda itu sendiri:** setiap kali naskah menyebut/menunjukkan benda (jam dinding, buku log, telepon, radio saku, amplop, lentera…), adegan pindah ke **close-up benda itu** sampai jelas terlihat (min ±1,2 dtk), bukan sekadar disebut sementara layar menampilkan tokoh/ruangan. Kolom `visual` naskah menuliskan shot close-up-nya; Kiki menggambarnya; Ken mengecek tiap penyebutan benda punya shot-nya.
5. **Momen mencekam harus benar-benar mencekam:** begitu cerita masuk ketegangan, SFX tidak boleh lembut/lucu/"bercanda" — pakai drone rendah yang naik, dentum (impact) berat, detak jantung, derit/ketukan tanpa sumber, statis tajam, lalu hening-tipis (suasana tetap ada) tepat sebelum kejutan. Naikkan latar suasana di momen ini (hanya 8–12 dB di bawah suara tokoh, bukan 16–25 dB). Suara tokoh (tag emosi) dan **ekspresi wajah tokoh** (mata melebar, tegang, takut) harus serasi dengan SFX — cerita, suara, dan ekspresi membangun suasana bersama. Momen hangat Nek Ijah/Upik tetap boleh lembut, tapi jangan bocor ke bagian tegang.

## Aturan naskah horor (`scripts/cek_standar.py` LULUS)
1. Kalimat pendek; satu kalimat satu gambar. Kalimat pertama ≤ 12 kata dan sudah ganjil (tanpa salam).
2. Ratih bercerita (narasi orang pertama) diselingi dialog pendek; paling banyak 3 suara per video (Ratih + 2), tokoh lain cukup disebut Ratih. Narator tidak menjelaskan perasaan ("seram", "mengerikan" dilarang).
3. Teror naik minimal 3 tahap (malam 1-2-3, jauh-dekat-di dalam rumah).
4. Detail konkret Indonesia: bunyi, bau, benda (sarung di jemuran, genteng kaca, toa masjid, lampu teras).
5. Momen hangat/lucu (Nek Ijah, Upik) tidak wajib; kalau ada, hanya sebelum ketegangan naik atau sesudah puncak (lihat Campur rasa).
6. Jeda 0,6–1,2 dtk sebelum kejutan (`"jeda": true` di adegan): musik turun, suasana (hujan/dengung/desis radio) tetap terdengar — bukan hening total.
7. Kalimat terakhir ≤ 10 kata, menggantung. Pendengar Terakhir: tiap bagian **menanam ≥ 1** dan **membayar ≥ 1** easter egg lama; catat di `naskah.json` `easter_egg: {tanam, bayar}` dan di buku besar `data/easter_egg.json`. Cliffhanger dirotasi (kalimat membalik / benda yang tak seharusnya ada / suara tanpa sumber / pertanyaan / pengungkapan setengah) dan selalu menjawab 1 pertanyaan lama.
8. `naskah.json` wajib: `format_resep`, `latar` (tempat di Indonesia), `adegan[].pembicara` (ratih/dodi/nek/upik/penelepon/narator), `teks_layar` adegan 1 = tanda episode.
9. Nada kawan tetap berlaku: bahasa lisan, tanpa istilah pelajaran.

## Visual (Kiki)
Kartun 2D datar, garis tebal, proporsi semi-realistis. Palet: malam #0F2A33/#16384A, lampu natrium #E8913A, merah ON AIR #D7263D, bayangan #0A1418. Ciri tiap video: lampu ON AIR menyala di pembuka, jam 01.13 di latar, tanda episode di pojok. Adegan pertama (0–2 dtk) = wajah tokoh dekat yang bereaksi, sosok, atau layar HP; jam 01.13 cukup di latar atau sisipan (bedah 10 Des). Kolom `visual` (English) selalu diawali: *flat 2D cartoon, thick outlines, dark teal night, warm sodium-orange lamp light, single red ON AIR accent, film grain*. Logo suara: 3 ketukan kentongan + klik ON AIR (< 2 dtk). Desis radio samar di latar. Musik hanya YouTube Audio Library/berlisensi. Kit: `aset/brand-rk/`.

## Peran & skill (proses tetap sama seperti sebelumnya)
| Siapa | Skill | Hasil |
|---|---|---|
| Laras (riset) | `riset-fakta` (Belum Terjawab) · saring kiriman & latar | riset.md / kiriman.md |
| Rudi (marketing) | `seo-distribusi` + aturan SUARA PUBLIK di atas | seo.md, paket unggah |
| Putri (naskah) | `naskah-viral` §GAYA BICARA + aturan horor di atas | naskah.json, naskah_suara.txt |
| Kiki (editor) | `produksi-video` + visual di atas | final.mp4, thumbnail.png |
| Ken | `gerbang-mutu` + cek SUARA PUBLIK, buku besar easter egg, orisinalitas | cek_fakta.md, review.md |
| Dimas (QC) | audit independen + privasi kiriman + ramah iklan | qc.md |
Resep format lama Tebe (A "Kamu yang bikin", B "Katanya vs Ternyata") TIDAK dipakai lagi.

## GARIS MERAH
Naskah, cerita, tokoh, sampul 100% orisinal. Tidak menyalin/menyadur naskah atau cerita channel lain (Nadia Omara, Kelir Malam, Lorong Sebelas, dll.) dan tidak memakai potongan video mereka — yang dipelajari hanya POLA (format, durasi, cara membuka, sistem seri). Tidak mengakali Content ID. Sampul tidak menyesatkan. Setiap video "Tidak dibuat untuk anak-anak". Deskripsi Pendengar Terakhir: "Cerita fiksi. Semua tokoh dan kejadian rekaan." Telepon Masuk: "Diadaptasi dari cerita kiriman penonton dengan izin, nama disamarkan." Tidak ada video tayang tanpa status `disetujui` dari Bos.
