# Review Ken — M2-02 "Tamu jam satu membawa radio kembar, nomor serinya sama" (10 Des 2026)
Ringkas: yang mengetuk pintu terkunci ternyata kakek berpeci di teras hujan, membawa radio saku kuning persis milik Upik. Dodi membalik kedua radio: nomor seri 790113 sama, goresan sama. Kakek mengaku bekas pegawai kantor pos ini; baju & sepatunya kering di bawah hujan deras. Radio itu, katanya, dititipkan "tahun tujuh sembilan".
- `cek_video.py` LULUS (Shorts 67,3 dtk, 16,8 MB) · `cek_mulus.py` LULUS · `cek_standar.py` LULUS (150 kata, tempo 2,23) · -14,2 LUFS, LRA 2,8 · 1080x1920 30 fps, cropdetect 2018/2018 penuh.
- Putaran perbaikan (tanpa kredit): 1) uji bingkai: jam tangan kakek tertutup subtitle → tangan & jam dinaikkan; dua radio terpotong tepi → diperkecil; sepatu kering tertutup subtitle → dinaikkan; 2) `cek_mulus` GAGAL frame dobel 10,27 dtk (adegan pintu dimulai ulang) → baris 3 `lanjut` → LULUS.
- Sampul: wajah Ratih takut + "RADIO KEMBAR · 101,3 FM" — sesuai isi, tidak membocorkan puncak (baju kering).
- Adegan dicek: kakek (peci, batik cokelat, radio kuning benang merah putus) konsisten di 5 shot ✔ · tangan + jam tangan 01.13 (II-E02) ✔ · Ratih ✔ · Upik pita merah + radio ✔ · Dodi ✔ · pelat NO. SERI 790113 kembar ✔ · gedung KANTOR POS ✔ · sepatu kering ✔. Kakek tidak seram; tanpa hantu; tanpa gelas/kursi kelima.

| Rubrik 10/10 | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih, 8 kata, tanpa bisik, mulai ±0,05 dtk. |
| 2 Hook gambar | ✓ | Frame 0 sosok kakek + teks besar → close-up radio di tangannya (1,6 dtk). |
| 3 Berdiri sendiri | ✓ | Baris 2: siapa Ratih + rekap (radio bicara pakai suaranya, pintu diketuk tiga kali). |
| 4 Kejelasan suara | ✓ | H9 LULUS, 0 bisikan. |
| 5 Pencerita | ✓ | Ratih menuntun; 3 suara (Ratih, Upik, Dodi). |
| 6 Taruhan & tanjakan | ✓ | Taruhan detik 0; radio kembar → nomor seri sama → goresan sama + bekas pegawai kantor pos → baju kering. Tanpa selingan lucu. |
| 7 Puncak tuntas | ✓ | Kejutan jelas (baju & sepatu kering di bawah hujan); penutup 5 kata jelas. |
| 8 Tempo gambar | ✓ | ±26 adegan / 67 dtk ≈ 23/mnt; benda disebut punya close-up (radio, jam tangan, pintu, nomor seri, sepatu, gedung). |
| 9 Teks & suara | ✓ | Subtitle zona cetakan y 1110, chip per tokoh, -14,2 LUFS. |
| 10 Kemasan | ✓ | Judul 54 huruf tanpa nomor seri; sampul wajah + 2 kata; komentar tersemat di dalam cerita. |
**Nilai: 10/10 → QC Dimas.**

## Revisi setelah QC Dimas (REVISI ke-1)
- 20,6–23,7 dtk: di kata "Tapi" potong ke close-up `duaradio` (radio Upik & radio tamu berdampingan). Radio kembar kini berantena, sama dengan radio Upik sejak PT-01 (perbaikan di cetakan, berlaku juga untuk M2-03).
- Saran dikerjakan: kakek dinaikkan 120 px (radio kini di atas subtitle; chip KAK RATIH masih menutupi separuh bawahnya di shot `tamu`, tetap terbaca — dicatat Dimas, tidak menghalangi); shot Ratih 2,8–8,6 dtk dipotong ke close-up radio Upik di kata "radio saku"; puncak "Tahun tujuh sembilan" dorong ke tangan + jam tangan 01.13.
- Render baru: cek_video LULUS (67,3 dtk, 17,2 MB) · cek_mulus LULUS · -14,2 LUFS · SHA256 67d53ed5…eb57. Rubrik tetap 10/10 → QC ulang Dimas.

## Susun ulang DNA tanpa kredit (14 Des 2026)
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris [10, 0, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15], `cepat` 1.04, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
18 potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "NOMOR SERINYA SAMA" (adegan `noseri`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` LULUS (tempo 1.74 kata/dtk) · `cek_mulus` LULUS · `cek_video` 76.0 dtk | 18.1 MB | audio: ada · -14.00 LUFS.
- Sampul: C1 3 kata · ok C2 y 1000-1302 · ok C3 L 33.8 · ok C4 kontras 34.4 · ok C6 p95 92.9 · ok C5 "NOMOR SERINYA|*SAMA*".
- 44 bidikan / 76 dtk ≈ 35 per menit · 44 bidikan: zoom pelan 25%, diam 1, sentak 12, potong keras 98%, gaya_visual noir.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 Ratih: "Pabrik nggak pernah membuat dua radio dengan nomor yang sama." (10 kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `noseri` bercahaya sampul + judul "NOMOR SERINYA SAMA" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap 3 suara (Ratih, Upik, Dodi). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | 35 bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, -14.00 LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
