# Bedah ebook Bos vs cara kerja TEBE (Ken, 1 Des 2026)
Bahan: "Faceless YouTube Blueprint: Dari 0 ke 100 Juta Tanpa Muka" (81 hlm) + "Bonus 1: Fair Use Formula 2026" (10 hlm), dibaca penuh.
Hasil adopsi: skill `.claude/skills/dna-channel/` (+ `referensi/kemasan.md`, `referensi/kartu-dna-tebe.md`) dan 3 alat baru.

## Isi ebook singkatnya (kata-kata kita)
- **Bab 1–2:** YouTube = permainan pola, bukan kreativitas. Tiga ukuran yang saling terkait: CTR (judul+sampul) → retensi (hook+cerita) → konsistensi (jadwal). Satu putus, dorongan berhenti. Contoh corong: 12,9 jt impresi · CTR 7,2% · 929 rb views · rata-rata 7:10 dari 17 mnt (±42%) · 111 rb jam tonton.
- **Bab 3 (mirroring):** cari channel KECIL yang tiba-tiba meledak (filter popularitas + minggu/bulan ini), pelajari 5–10 video teratasnya (struktur judul, emosi sampul, 5 detik pertama), lalu pakai strukturnya untuk topik sendiri.
- **Bab 4 (judul & sampul):** sampul butuh emosi; 4 pemicu (kontras, emosi, hal aneh, pemicu penasaran); tiru komposisi bukan isi; uji sampul di tampilan beranda sebelum unggah; judul memberi konteks, sampul memberi emosi; riset judul lewat isian otomatis pencarian YouTube; checklist 6 butir.
- **Bab 5 (hook & retensi):** 5 detik pertama langsung konflik; 6 template hook; hook berlapis (0–5 dtk, 60–90 dtk, menjelang akhir); semua bagian menuju jawaban hook; tempo; "jebakan retensi" (buka pertanyaan baru sebelum menutup yang lama).
- **Bab 6 (produksi 4 jam):** naskah dari transkrip video pesaing yang ditulis ulang AI, suara AI, unduh film sumber, edit dengan template; produksi borongan mingguan (Senin naskah, Selasa suara, Rabu–Kamis edit, Jumat unggah + evaluasi).
- **Bab 7–9:** niche fakta global (target penonton luar negeri), ASMR hujan, musik lofi (rumus judul, sampul, hook, deskripsi, tag).
- **Lampiran:** prompt narasi alur film (aksi, inspiratif, misteri).
- **Bonus Fair Use:** naskah 500–700 kata (ilusi → realita → paradoks), "teknik oplosan acak" + "15-second breaker" (selipan stok tiap 15 dtk untuk memutus Content ID), mirror/color grading, template sampul paradoks, prompt SEO + "disclaimer fair use".

## Perbandingan dengan TEBE
| # | Unsur ebook | TEBE sebelum hari ini | Status | Tindakan 1 Des |
|---|---|---|---|---|
| 1 | Keputusan dari data, bukan perasaan | Rapor 4 platform, eksperimen, pola L1–L4; tapi ide usulan masih dari selera tim/Bos | 🟡 sebagian | Kartu usulan wajib **bukti pola** (radar/rapor) — skill §2 |
| 2 | Tiga mesin CTR–retensi–konsistensi | Retensi & jadwal dipantau; CTR/impresi tidak; tidak ada diagnosa per mesin | 🟡 | Tabel diagnosa (skill §1) + `peta_retensi.py` mencoba CTR lewat API (bila ditolak → Studio) |
| 3 | Mirroring channel kecil yang meledak | Bedah 3 video viral (28 Nov) & 3 akun (29 Nov) — sekali jalan, akun besar | 🟡 | `scripts/radar_pola.py` tiap Jumat, channel < 100 rb subscriber |
| 4 | Rumus judul berslot | Sudah dari data kita ("[Benda], kok …?") | ✅ | Dicatat di kartu DNA |
| 5 | Sampul: emosi, 4 pemicu, uji di beranda | Aturan sampul 9:16 Shorts lengkap; sampul 16:9 video panjang tanpa aturan; tanpa uji di antara kompetitor | ❌ | `referensi/kemasan.md` + `scripts/uji_sampul.py` |
| 6 | Judul + sampul satu tim | Sudah (`seo-distribusi`) | ✅ | — |
| 7 | Hook 5 detik | Resep viral: frame 0 beraksi, bantah ≤ 6 dtk, kalimat 1 ≤ 12 kata (lebih ketat dari ebook) | ✅ | Template hook ditambah di kemasan.md |
| 8 | Hook berlapis & jebakan retensi | Shorts: celah ≤ 18 dtk ✅; video panjang: baru ada di brief Mal | 🟡 | Wajib di semua video panjang (skill §4) |
| 9 | Tempo | Cek tempo, anti-monoton, transisi | ✅ | — |
| 10 | Tahu di mana penonton pergi | Hanya % rata-rata; tidak tahu detik/kalimatnya | ❌ | `scripts/peta_retensi.py`: kurva retensi → 3 titik bocor → kalimatnya |
| 11 | Konsistensi jadwal | Shorts 18.30 ✅; video panjang pindah-pindah (Min → Sen → Sel) | 🟡 | Satu hari tetap — menunggu keputusan Bos |
| 12 | Template editing | Cetakan Shorts (30 Nov) | ✅ | — |
| 13 | Produksi borongan mingguan | Harian satu per satu | 🟡 | Ditunda sampai kuota stabil; jaga stok 1–2 hari |
| 14 | Suara AI | ElevenLabs, 2 suara | ✅ | — |
| 15 | Ilusi → realita → paradoks | Video panjang memakai rantai kegagalan "kamu yang bikin" | ➖ alternatif | Boleh untuk topik "sisi tersembunyi" (mis. ke mana sampah mal pergi) |
| 16 | Deskripsi & tag | Deskripsi pendek + bab; tag di paket unggah | ✅ | — |
| 17 | Fakta global/penonton luar negeri, ASMR, lofi | Bukan arah kita sekarang | ➖ | Tidak dipakai |
| 18 | Naskah dari transkrip pesaing + AI | Riset & naskah sendiri | ⛔ | Tidak diadopsi |
| 19 | Unduh film/video orang, oplosan, selipan 15 dtk, mirror untuk mengelabui Content ID | Semua aset buatan sendiri/berlisensi | ⛔ | Tidak diadopsi — garis merah skill §6 |
| 20 | Sampul "DON'T WATCH IF UNDER 18", wanita di kawasan kumuh | — | ⛔ | Tidak diadopsi |
| 21 | "Disclaimer fair use", label "No Ads" | — | ⛔ | Tidak diadopsi |

## Kesimpulan
- Sekitar separuh prinsip ebook sudah berjalan di TEBE, beberapa lebih ketat (hook, kebenaran fakta, orisinalitas).
- Lima kekurangan utama: (1) mesin KLIK video panjang belum diurus (sampul 16:9, uji sampul, CTR); (2) tidak tahu di kalimat mana penonton pergi; (3) mirroring belum rutin & belum dari channel kecil; (4) jadwal video panjang belum tetap; (5) usulan belum wajib bukti.
- Bagian berbahaya (#18–21) adalah jalan pintas yang mengancam channel: 3 teguran hak cipta dalam 90 hari = channel dihapus, konten ulang = ditolak monetisasi. "Fair use" adalah konsep hukum AS — tidak otomatis melindungi, dan YouTube tetap bisa menindak.
- Klaim ebook yang tidak bisa diverifikasi (pendapatan Rp1,1 miliar, "YouTube memberi tes setelah 20 video") tidak dipakai sebagai patokan.

## Yang dipasang 1 Des
- Skill `dna-channel` (tiga mesin, radar, kemasan, retensi berlapis, garis merah, cara pakai untuk channel baru) + kartu DNA TEBE.
- `scripts/radar_pola.py` (Jumat, sebelum usulan) · `scripts/uji_sampul.py` (video panjang & sampul baru) · `scripts/peta_retensi.py` (sesi 18.17).
- Penunjuk di `tebe-inti`, `gerbang-mutu`, `seo-distribusi`, `produksi-video`, `naskah-viral/referensi/video-panjang.md`, `bedah-video-viral`; tugas terjadwal 09.47, 18.17, dan Senin diperbarui.

## Catatan uji pertama sampul L-1 Mal (uji_sampul.py, 1 Des)
Teks "MAL KOK NGGAK GELAP?" di kiri atas ✅, pojok kanan bawah bebas teks ✅, judul & sampul saling melengkapi ✅.
Lemah: emosi Tebe (senyum melambai, bukan kaget/penasaran) dan di versi hitam-putih gedung mal menyatu dengan latar.
Saran: unggah apa adanya; bila CTR 48 jam pertama rendah, ganti sampul dengan Tebe kaget + mal separuh gelap (YouTube mengizinkan ganti sampul setelah tayang).
