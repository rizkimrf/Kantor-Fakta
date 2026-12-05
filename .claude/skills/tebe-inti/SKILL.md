---
name: tebe-inti
description: ARSIP (tidak dipakai sejak 5 Des 2026, diganti kentongan-inti). Inti merek lama channel Ternyata Begitu (penonton, Tebe, gaya, gerbang mutu). Baca sekali di awal setiap tugas konten sebelum skill peran.
---

## HEMAT KUOTA (Bos 30 Nov 2026 19.33) — MENGALAHKAN aturan lain di semua file bila bertentangan
Kualitas tetap terbaik; yang dipangkas hanya kerja AI yang berulang.
1. **Video panjang maksimal 1 per minggu** (mesin `scripts/rakit_panjang.py` sudah jadi — pakai ulang, jangan dibangun ulang). Bila kuota menipis: Shorts 1/hari tetap jalan, video panjang digeser ke akhir pekan dan dilaporkan.
2. **Cetakan Shorts tetap:** Kiki memakai cetakan `studio-aset/cetakan-shorts/` (set, gerak Tebe & Nadia, chip bab, transisi, outro) dan hanya mengisi naskah, aset objek baru, dan waktu. Dilarang menulis ulang animasi/mesin dari nol. Cetakan dibuat SEKALI dari video yang sudah lulus (S-1 eskalator / cegukan); setiap perbaikan cetakan berlaku untuk semua video berikutnya. Perbaikan kemulusan maks 2 putaran per video; lewat itu → laporkan, jangan terus mengulang.
3. **Alur dipadatkan:** `lembar_tim.md` + paraf 5 orang DIHAPUS (tidak wajib lagi). Tahap `cek_seo` DIGABUNG ke `pilih`: Rudi menulis `seo.md` lengkap (kata kunci, judul, caption, arahan suara) sebelum naskah, lalu naskah langsung ke `cek_fakta` Ken (Ken sekalian mencocokkan dengan `seo.md`). Serah-terima cukup lewat `status.json` + `riwayat`. Agent lain tidak dipanggil hanya untuk "memberi masukan".
Tetap wajib: riset READY + tabel klaim, cek_standar LULUS, cek fakta Ken, cek_mulus LULUS, QC Dimas PASS, persetujuan Bos.

# Tebe Inti — 1 halaman yang wajib diingat semua orang
**Misi:** konten yang ditonton sampai habis, dibagikan, diingat. Urutan nilai: benar → jelas → menarik → mudah ditemukan.
**Penonton:** Indonesia 17–35 th, suka "wah, baru tahu". Tidak kekanakan, tidak menggurui.
**Tebe:** maskot asli (chibi, jambul "?" → "!", hoodie mustard). Pakai `studio-aset/tebe-rig.js`, jangan ubah bentuk. Sejak 28 Nov Tebe = PELAKU "kamu" yang mengerjakan/mengalami isi video, bukan pembawa acara yang menyapa.
**Gaya visual:** datar tanpa garis hitam di set, set berbeda tiap babak, kamera selalu bergerak, Tebe di DALAM adegan. Sumber tidak tampil di video.
**Suara:** Dakocan (ElevenLabs v4), ngobrol santai + canda, tidak dipercepat. Label konten AI wajib saat unggah.
**Format Shorts (Bos 28 Nov): RESEP VIRAL** `.claude/skills/naskah-viral/referensi/resep-viral.md` — format A "Kamu yang bikin" (70–120 dtk) atau B "Katanya vs Ternyata" (45–75 dtk). 1 Shorts/hari, tayang 18.30 WITA. Tanpa intro.

## Peran & skill
| Siapa | Skill | Hasil |
|---|---|---|
| Laras (riset) | `riset-fakta` | riset.md |
| Rudi (marketing) | `seo-distribusi` | seo.md, cek_seo.md, unggah.json |
| Putri (naskah) | `naskah-viral` | naskah.json, naskah_suara.txt |
| Kiki (editor) | `produksi-video` | final.mp4, thumbnail.png |
| Ken | `gerbang-mutu` | cek_fakta.md, review.md |

**DNA channel (Bos 1 Des):** `.claude/skills/dna-channel` — tiga mesin KLIK·TAHAN·PERCAYA, radar pola (Jumat), kemasan judul+sampul, peta retensi per kalimat, GARIS MERAH hak cipta. Wajib dibaca Rudi & Laras (usulan), Kiki (sampul), Ken & Dimas (gerbang); Putri cukup §4 + `referensi/kemasan.md` §Hook.

## Hemat token (wajib)
- Baca HANYA skill ini + skill peranmu. Folder `panduan/` adalah arsip rinci; buka satu file hanya bila skill menyuruh.
- Jangan membaca ulang file yang tidak berubah. Jangan menempel isi file panjang ke laporan; tulis ringkasan 1–3 baris.
- `lembar_tim.md`: tiap orang menulis maks 4 baris.

## Tidak boleh
Memakai video/film/gambar/naskah orang lain atau mengakali Content ID · sampul menyesatkan/sensual · judul menyesatkan · klaim tanpa 2 sumber · nasihat kesehatan/keuangan berbahaya · meniru karakter channel lain · status `disetujui` tanpa Bos · menampilkan kunci/token.
