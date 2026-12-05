# Bedah 10 video viral horor/cerita (dikirim Bos 5 Des 2026)
Sumber: Rithverse (1), Kelir Malam (2), Lorong Sebelas (2), Nadia Omara (2), Kacaurus (3). Diukur dengan ffmpeg (potongan gambar, loudness EBU R128, hening) + lembar gambar 12 frame + 4 detik pertama tiap video. Angka mentah: `data/bedah_10_video_horor.json`.
Catatan: transkrip suara tidak bisa dibuat di sesi ini (tanpa model transkripsi), jadi analisis kalimat memakai teks layar yang terbaca di gambar. Yang dipelajari hanya POLA — tidak ada naskah/cerita yang disalin.

## Angka
| Video | Durasi | Ganti gambar | Loudness | Rentang loudness (LRA) |
|---|---|---|---|---|
| Rithverse | 93 dtk | transisi halus (tak terdeteksi potongan keras) | -16,7 LUFS | 2,5 LU |
| Kelir Malam | 84 / 90 dtk | 6–8,5 potongan/menit (shot 6–9 dtk) | -14 LUFS | 5–6 LU |
| Lorong Sebelas | 175 / 177 dtk | kamera bergerak terus, adegan ganti tiap ±8–15 dtk | -16,7 LUFS | 3,8–4 LU |
| Kacaurus | 89–112 dtk | 14–17 potongan/menit (shot 3,5–4 dtk) | -14 LUFS | 3,3–3,5 LU |
| Nadia Omara | 28 / 158 dtk | 7 potongan/menit | -14 LUFS | **10 LU** (suara manusia sangat ekspresif) |
- **Durasi pemenang di niche cerita: 85–177 detik**, bukan ≤ 58 dtk. Aturan ≤ 58 dtk berasal dari data channel FAKTA lama → tidak berlaku untuk cerita.
- Tidak ada satu pun video yang benar-benar hening: jeda narasi selalu diisi suasana (hujan, dengung, musik tipis).
- Volume rata dan keras (-14 s.d. -17 LUFS, LRA kecil): bisikan tetap terdengar jelas di HP. Emosi datang dari CARA bicara, bukan dari volume yang naik-turun jauh.

## DNA yang sama di hampir semua video
1. **Kalimat pertama = cerita sudah jalan, dengan waktu/tempat konkret + satu keganjilan.** "Pulang lembur jam setengah … pas hujan deras" · "Udah ratusan kali Pak Darto pingsan, pernah sekali …" · "Desa itu sepi. Anak mudanya merantau semua." · "Penyumbat got gang gue ternyata spanduk pemilihan RT" · "Katanya, kalau orang mulai nyapa …". Tanpa salam, tanpa judul.
2. **Sudut pandang dekat:** orang pertama ("aku", "gue") atau tokoh tetap yang sudah dikenal (Pak Darto, Pak Sobri). Penonton merasa itu kejadian di sekitarnya.
3. **Benda & kebiasaan Indonesia sehari-hari:** warung tenda, lembur, ronda, RT, got, malam Jumat, Selasa Kliwon, kamboja, sarung, buku utang warung.
4. **Unsur modern yang dikenali:** layar HP dengan rating aplikasi peta 1,2 bintang dan ulasan "JANGAN MAKAN DI SINI" / "Cepat pergi sebelum jam 12!" (Rithverse). Antarmuka HP/WA/peta (merek fiktif) membuat horor terasa nyata.
5. **Teks layar besar per kata/frasa di tengah**, satu-dua kata kunci diwarnai (kuning/merah). Kelir Malam: teks kecil elegan + nama pembicara berwarna untuk dialog ("BAGAS").
6. **Label seri tipis di atas layar:** "LUNAS · BAGIAN 1" — penonton tahu ini bersambung tanpa diajak.
7. **Campuran rasa:** seram + hangat/haru (Lorong Sebelas: tokoh menangis, rumah sakit, "Lho, Nduk.") atau seram + lucu (Kacaurus). Horor murni jarang.
8. **Puncak visual:** warna berubah (layar memerah di Rithverse), jam menunjuk angka 12, wajah yang "lurus ke arahku". Hantu tidak tampil utuh, hanya siluet/sebagian.
9. **Penonton jadi detektif tanpa disuruh:** potongan ulang Nadia Omara diberi tulisan "ada yang sadar juga?? pas dimenit ini keceplos?" — komentar meledak karena penonton menemukan detail sendiri. Ini mesin easter egg kita.
10. **Tokoh tetap & dunia tetap** (Lorong Sebelas, Kacaurus, Rithverse) → penonton kembali untuk tokohnya.
11. Tanpa ajakan subscribe/komen di dalam video. Watermark handle + ikon platform kecil di pojok.

## Yang kurang di DNA kita → diperbaiki (5 Des)
| Celah | Perbaikan |
|---|---|
| Batas 100–130 kata / ≤ 58 dtk mematikan cerita | Format horor: **150–260 kata, 70–120 dtk** (Pendengar Terakhir & Telepon Masuk); Belum Terjawab boleh 100–180 kata. Uji banding durasi tetap dicatat Rudi. |
| "Jeda = musik mati total" | Jeda narasi diisi suasana (hujan, dengung lampu, desis radio). Hening digital dilarang. |
| Suara belum diatur emosinya | **SUARA EMOSI** wajib: tag ElevenLabs per kalimat ([whispers], [shouting], [scared], [trembling], [laughs], [sighs], …) + aturan tempo. Dicek otomatis. |
| Kalimat pertama belum diatur | Kalimat pertama wajib berisi waktu/tempat konkret + satu keganjilan. |
| Belum ada unsur modern | Tiap 2 episode minimal 1 unsur modern (layar HP/WA/peta/ojol, merek fiktif). |
| Teks layar belum diatur | Teks besar per frasa di tengah, 1 kata kunci berwarna oranye/merah; dialog diberi nama tokoh kecil berwarna. Label seri tipis di atas: "PENDENGAR TERAKHIR · BAGIAN 1". |
| Rasa terlalu "seram saja" | Tiap episode wajib 1 momen hangat atau lucu (Nek Ijah/Upik). |
| Volume | Mix akhir -14 LUFS, kompresi ringan supaya bisikan tetap jelas; LRA target ≤ 6. |
