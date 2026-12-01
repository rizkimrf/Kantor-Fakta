Status riset: READY (dengan syarat: pakai HANYA "kalimat aman" di tabel; lihat Catatan verifikasi)

# Riset T-02 — Kartu e-toll, kok bisa jalan tanpa baterai?
Pilar: Benda & kebiasaan sehari-hari (cara kerja) · Format B "Katanya vs Ternyata" · Laras, 1 Des 2026

**Skor Faktor Ternyata: 8/10** — Kejutan 2 (banyak orang kira kartu pasti ada baterai/sinyal sendiri; yang membalik: "kartunya malah dinyalakan pembaca") · Kedekatan 3 (tiap orang tempel kartu di gerbang tol/KRL/minimarket) · Bukti 1 (mekanisme dari standar & sumber teknik sekunder + regulasi BI; belum ada dokumen ISO primer yang terbuka) · Visual 2 (penampang kartu: kumparan + chip + garis medan).
pengalaman bersama: tempel kartu di gerbang, palang naik, dan tidak pernah mengisi daya kartunya. · pertanyaan pengalaman: "Kartumu pernah bengkok lalu nggak mau kebaca? Di gerbang mana?"

## Uji 5 pertanyaan
1. Anggapan umum: kartu e-toll pasti punya baterai kecil atau sinyal sendiri, makanya bisa "bicara" dengan gerbang.
2. Fakta yang membalik: kartu pasif — dayanya dipinjam sesaat dari medan magnet pembaca (jarak kira-kira ≤ 10 cm); saldonya tersimpan di chip kartu, bukan cuma di server.
3. Kenapa: lihat rantai di bawah.
4. Hubungan: itu sebabnya kartu tak pernah perlu dicas, harus ditempel dekat, dan sensitif ditekuk.
5. Kejutan kedua: di jalan tol sistem tertutup, tap masuk menaruh data gerbang asal di kartu; gerbang keluar hanya bisa membacanya dari kartu yang SAMA (beda kartu = denda 2x tarif terjauh).

## Anggapan → fakta
Anggapan: "Kartu tipis begini pasti ada baterainya." Fakta: tidak ada baterai; pembaca di gerbang memancarkan medan magnet bolak-balik, kumparan kawat tipis di dalam kartu menangkapnya (induksi) dan menyalakan chip sesaat. Chip membalas dengan mengubah-ubah beban pada medan itu (load modulation), bukan memancarkan sinyal sendiri.

## Rantai "kok bisa" (untuk penampang)
1. Pembaca (gerbang) memancarkan medan magnet bolak-balik 13,56 MHz (standar NFC/ISO 14443 jarak dekat). → K1, K2
2. Kumparan antena di kartu menangkap medan itu → arus kecil muncul (induksi) → cukup untuk menyalakan chip. → K1
3. Tapi kartu tak punya pemancar sendiri → chip menjawab dengan "mengerem-lepas" beban pada medan pembaca (load modulation). → K3
4. Tapi daya dari medan melemah cepat dengan jarak → harus ditempel, ≤ kira-kira 10 cm. → K2
5. Jadi chip hidup beberapa saat: cek kartu, kurangi saldo (yang disimpan di chip), tulis data, lalu mati lagi saat kartu dijauhkan. → K4, K5
6. Pertanyaan kedua: kumparan + sambungan ke chip itu tipis dan kaku di satu titik; ditekuk berulang bisa memutus kawat antena atau sambungan chip → kartu "mati" padahal saldo ada. → K7

## Tabel klaim
| ID | Klaim | Status | Sumber + bagian yang mendukung | Batasan | Kalimat aman untuk naskah |
|---|---|---|---|---|---|
| K1 | Kartu kontaktless pasif tak berbaterai; daya dari medan magnet bolak-balik pembaca 13,56 MHz lewat kumparan | VERIFIED | (a) Wikipedia "ISO/IEC 14443" https://en.wikipedia.org/wiki/ISO/IEC_14443 — daya kartu (PICC) dari medan magnet pembaca pada 13,56 MHz; (b) ST Microelectronics, "ST25 NFC guide" https://www.st.com/resource/ja/technical_note/dm00190233-st25-nfc-guide-stmicroelectronics.pdf; (c) itwissen "contactless chipcard" https://itwissen.info/en/contactless-chipcard-113292.html | Dibaca dari ringkasan hasil pencarian; halaman penuh tak bisa dibuka (jaringan sesi memblokir). Tak ada sumber yang menyebut spesifik "kartu e-toll bank X pasti pasif" → lihat K1b | "Kartu itu nggak punya baterai. Dayanya datang dari gerbang." |
| K1b | Kartu e-money Indonesia (Flazz, Brizzi, e-money Mandiri) berteknologi chip RFID jarak dekat | PARTIALLY_SUPPORTED | BCA Flazz https://www.bca.co.id/id/Individu/produk/Uang-elektronik/FLAZZ (kartu "teknologi chip RFID"); IDN Times jenis e-money https://www.idntimes.com/business/finance/jenis-jenis-e-money-yang-paling-banyak-digunakan-di-indonesia-00-9cxwx-dvn4m1/amp (Brizzi & Mandiri memakai RFID) | Jenis chip (Mifare dll.) & frekuensi tiap bank belum terverifikasi → JANGAN sebut merek chip atau "semua kartu 13,56 MHz" | "Kartu e-money kita pakai chip RFID jarak dekat." |
| K2 | Jarak kerja NFC/kartu dekat: sekitar 10 cm atau kurang | VERIFIED | Wikipedia "Near-field communication" https://en.wikipedia.org/wiki/Near-field_communication ("10 cm or less"); itwissen / Wikipedia ISO 14443 (kartu dekat hingga ±10 cm) | Itu batas standar; gerbang tol praktisnya lebih dekat | "Harus ditempel dekat — paling jauh beberapa senti." |
| K3 | Kartu menjawab dengan load modulation (mengubah beban pada medan pembaca), tidak memancar sendiri | VERIFIED | Wikipedia ISO/IEC 14443 (subcarrier 847,5 kHz, load modulation); element14 NFC https://community.element14.com/learn/learning-center/essentials/w/documents/4003/wireless-protocol-near-field-communication-nfc | Detail 847,5 kHz tidak untuk naskah | "Kartu menjawab dengan 'mengganggu' medan gerbang sedikit-sedikit — bukan memancar sendiri." |
| K4 | Saldo e-money kartu disimpan di chip (chip based), beda dengan server based | VERIFIED | Regulasi BI: PBI 20/6/PBI/2018 https://www.peraturan.go.id/files/pbi20-6-2018bt.pdf (media penyimpan: server atau chip), kini PBI 23/2021 (via Hukumonline https://www.hukumonline.com/klinik/a/dasar-hukum-uang-elektronik-lt693236a46bba3/); BRI Brizzi & BCA Flazz: kartu hilang tak bisa diblokir karena saldo di kartu (BRI https://bri.co.id/en/brizzi, BCA Flazz) | Pengecualian: e-money server based (aplikasi) | "Saldonya disimpan di chip kartu itu sendiri." |
| K5 | Di tol sistem tertutup, data gerbang masuk tertulis di kartu; gerbang keluar hanya bisa membaca kartu yang sama; beda kartu = denda 2x tarif terjauh | PARTIALLY_SUPPORTED | detik Oto https://oto.detik.com/berita/d-6180062/ingat-lewat-jalan-tol-ini-jangan-pakai-kartu-e-toll-berbeda ; Kumparan Oto https://kumparan.com/kumparanoto/pemudik-wajib-tahu-jangan-gunakan-2-e-toll-berbeda-saat-lewat-tol-trans-jawa-1xtegupaMU1 ; CNN Indonesia 12 Jun 2018 https://www.cnnindonesia.com/ekonomi/20180612125011-78-305496/lama-di-tol-jasa-marga-jamin-data-di-e-toll-tak-lenyap | Semua berita yang mengutip Jasa Marga/BPJT, bukan dokumen teknis; format data tak dijelaskan | "Di tol tertutup, kartu yang sama harus dipakai masuk dan keluar — gerbang keluar baca jejak gerbang masuk dari kartu itu." |
| K6 | Transaksi offline lalu data diunggah belakangan | UNVERIFIED | Hanya penjelasan EMV umum (kartu debit), bukan e-toll Indonesia | — | DILARANG dipakai. |
| K7 | Kartu ditekuk/patah bisa memutus antena atau sambungan chip → tak terbaca | PARTIALLY_SUPPORTED | Paten USPTO 6786419 & 7746234 (tekanan tekuk/pelintir menumpuk di titik sambungan chip-antena, antena bisa putus) https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6786419 ; Gridoto "ternyata hal ini yang bikin kartu e-toll rusak" https://www.gridoto.com/read/221026728/periksa-kartu-kamu-sob-ternyata-hal-ini-yang-bikin-kartu-e-toll-rusak (CS bank: kartu patah di sudut/gesekan membuat nomor tak terbaca) | Paten = mekanisme umum, bukan data lapangan; belum ada pernyataan resmi bank soal "kumparan putus" | "Kartu yang ditekuk bisa memutus kawat antena atau sambungan ke chip — makanya mati padahal saldo masih ada." (JANGAN: "pasti putus", persentase) |
| K8 | Transaksi tol wajib nontunai penuh mulai 31 Okt 2017 | VERIFIED | Permen PUPR 16/PRT/M/2017 (12 Sep 2017), Hukumonline https://www.hukumonline.com/berita/a/mengintip-persiapan-penerapan-kebijakan-e-toll-lt59f70ed243358/ ; Republika 11 Sep 2017 https://ekonomi.republika.co.id/berita/ow42yf/mulai-31-oktober-2017-bayar-tol-wajib-pakai-uang-elektronik ; Kontan https://keuangan.kontan.co.id/news/31-oktober-bayar-tol-wajib-pakai-uang-elektronik | Setelah itu masih disediakan 1 gerbang bisa tunai-nontunai (Setkab) | "Sejak 31 Oktober 2017, bayar tol wajib pakai uang elektronik." |
| K9 | Batas saldo kartu (Rp1 juta / Rp2 juta / Rp5 juta) | CONFLICTING | Situs edukasi BI (merujuk PBI 2009: Rp1 jt tak terdaftar/Rp5 jt terdaftar) vs BCA & BRI (Rp2 jt) | Berbeda tergantung regulasi/tahun | JANGAN dipakai. |
| K10 | Kartu e-toll "kedaluwarsa" bila lewat 1,5–2x waktu tempuh | CONFLICTING | CNN Indonesia 11 Okt 2024 https://www.cnnindonesia.com/otomotif/20241011152447-579-1154379/apa-benar-kartu-e-toll-bisa-kedaluwarsa (berlaku) vs detik Oto "Pengaturan Kedaluwarsa E-Toll Kini Nggak Berlaku" https://oto.detik.com/berita/d-7278332/pengaturan-kedaluwarsa-e-toll-kini-nggak-berlaku (periode Lebaran) | Aturan berubah-ubah/musiman | JANGAN dipakai sebagai klaim inti. |

## Pertanyaan kedua (janji seri), pilih salah satu
- (A, paling aman, K5) "Kenapa di tol tertutup kartu masuk dan keluar harus yang sama? Ternyata gerbang keluar baca jejak gerbang masuk dari kartunya." → janji episode.
- (B) "Terus kenapa HP bisa jadi kartu tol/tap bayar?" → belum diriset; QRIS TAP BI berbasis server (BI https://www.bi.go.id/id/fungsi-utama/sistem-pembayaran/ritel/kanal-layanan/QRIS/QRIS-TAP/default.aspx) — catatan: itu server based, bukan prinsip yang sama. Perlu riset lanjutan sebelum jadi klaim.

## Sudut Indonesia
Tol nontunai wajib sejak 31 Okt 2017 (K8); tiap kartu Flazz/Brizzi/e-money Mandiri/TapCash sama-sama kartu pasif jarak dekat. Detail jarang dikutip: sebelum itu, per 20 Okt 2017 BI mencatat penetrasi nontunai tol 88% nasional (Jabodetabek 92%, luar Jawa 74%) — Kontan/Hukumonline di atas (angka pejabat, jangan dipakai sebagai angka pasti tanpa cek ulang).

## Bagian diperdebatkan / tidak pasti
- Penyebab fisik kartu tak terbaca setelah ditekuk: antena putus vs sambungan chip lepas vs chip retak — ketiganya mungkin; bank belum menjelaskan resmi. Naskah: "bisa memutus".
- Aturan kedaluwarsa e-toll berubah-ubah (K10).

## Miskonsepsi yang TIDAK boleh diklaim
- "Kartu e-toll memancarkan sinyal sendiri / ada baterai kecil" (salah).
- "Semua kartu e-money pakai chip Mifare" / "13,56 MHz semua bank" (belum terverifikasi per bank).
- "Saldo e-toll tidak pernah di server" — e-money server based (aplikasi) beda; kartu fisik chip based saja.
- "Transaksi e-toll offline dan diunggah belakangan" (K6 UNVERIFIED).
- "Kartu bengkok pasti kumparannya putus" (hanya "bisa").
- Angka batas saldo; angka kedaluwarsa e-toll.

## Bahan video panjang
Kayak "Satu Hari Bersama HP-mu" (L-A): tap bayar HP vs kartu (server based vs chip based), KRL/Transjakarta, kartu kunci hotel — satu keluarga teknologi jarak dekat. Perlu riset terpisah.

## Catatan verifikasi (jujur)
Halaman penuh Wikipedia/BI/BCA/detik tidak bisa dibuka di sesi ini (jaringan memblokir domain); verifikasi memakai ekstrak hasil pencarian. Ken/Putri: bila ada waktu, buka K1, K4, K5 langsung sebelum rilis. Mekanisme induksi sendiri konsisten di ≥3 sumber independen. "Mana sumbernya?" — K7 dan K5 yang paling rapuh, makanya pakai kata "bisa".
