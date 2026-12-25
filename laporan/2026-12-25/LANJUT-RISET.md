# Lanjutan 25 Des — untuk Ken di chat (jadwal 08.59 WITA dan sesudahnya)
## Selesai di jadwal 03.35 (03.35–04.40)
- [x] Kantor Visual seamless (Bos 02.43): sudah tampil di halaman yang sama, teruji.
- [x] Riset naskah, suara & akting, pola viral, emosi (Bos 02.39): `riset-naskah-suara-emosi.md`; dokumen Bos bagian "Naskah, suara, dan emosi".
- [x] Gaya video panjang diputuskan = panggung kertas: standar, dokumen, kartu PANJANG-01/02.
- [x] Naskah Cerita 8, 9, 10 versi 4; kartu Kantor disamakan (usulan v52); gerbang 12/12, orisinal bersih.
- [x] Cerita 8 & 9: SEMUA adegan (`c08/adegan.py`, `c09/adegan.py`), `linimasa.json`, efek baru di mesin, diuji utuh dengan suara tiruan. Papan cerita dikirim ke Bos (`/home/claude/kiriman/papan-cerita-8.jpg`, `-9.jpg`).
- [x] `naskah/SIAP-REKAM.md` ada; sesi 09.47 merekam.

## Berikutnya
1. [x] **08.59 selesai 09.05:** PANJANG-01 riset fakta (21 butir READY) + kerangka 10 menit di `laporan/2026-12-25/panjang-01/riset.md`; kartu Kantor & dokumen dibetulkan. **Berikutnya untuk PANJANG-01:** naskah lengkap ±7.000 huruf dari kerangka itu (Putri), cek naskah Ken, baru tanya izin kredit suara.
2. **Sesudah suara masuk** (`git pull`, `c08/audio/narasi.mp3` ada), per cerita:
   a. `python scripts/ukur_akting.py laporan/2026-12-25/naskah/c08` → isi `"ayun"` di linimasa sesuai `saran_ayun` (Ratih paling sering perlu ±1,25; tokoh yang sudah ≥ 3,0 biarkan 1,0).
   b. `python3 studio-aset/cetakan-horor/mesin.py <folder> --suara-ke /tmp/c8.wav && python scripts/ukur_suara.py /tmp/c8.wav`; baca baris "lapisan": efek ≤ ±18 per menit, latar −13 dB atau lebih pelan, selisih tokoh ≤ 3 dB (uji suara tiruan 04.45: 18,3 & 17,6 per menit, −13,2 & −14,2 dB; `cek_kertas.py` 16/16 dan 19/19).
   c. Lembar kontak + lihat gambar per kalimat (aturan Bos 00.05: ekspresi, perubahan perasaan, logika ruang). Perhatikan: `awal` (mulut Buyut ikut gelas), `teguk` (air turun tepat di kata), `main_buyut` (kepala berputar lalu menerkam di jeda), `jangan` (bohlam padam ≤ 0,4 dtk).
   d. Render. Adegan dua cerita ini ringan (0,1–0,4 dtk per bingkai), jadi bisa dicoba di cloud (±10 menit) sebelum meminta laptop.
   e. `python3 scripts/cek_kertas.py`, `scripts/periksa_akhir.py`, sampul (`SAMPUL`/`sampul()` BELUM ditulis di kedua adegan), pratinjau ke Bos dulu ("nanti kirimkan dulu buat saya preview"), baru ke `antrean/` dan kartu Kantor.
3. PANJANG-02 dan Cerita 11: naskah lengkap (izin kredit suara ditanyakan lagi).

## Menunggu kata Bos
- Kucing "Oyen" sebagai kebiasaan lucu tetap (pemeran terkunci, jadi harus izin).
- Memendekkan Cerita 5 (78 dtk) sebagai uji · hapus permanen aset Kantor lama · bagikan folder Drive ke rizkifahrurrazi98@gmail.com · pendapat soal brand kit.
