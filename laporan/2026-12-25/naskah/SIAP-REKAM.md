# SIAP REKAM — Cerita 8 & Cerita 9 (Ken, 25 Des 04.00 WITA)
Izin Bos: Kantor Visual 25 Des 02.41 (tombol Produksi; kartunya menyebut rekam suara ±320 kredit per cerita, sekali rekam). Naskah dipertajam atas permintaan Bos 02.39. Gerbang `cek_kertas.py` 12/12, `cek_orisinal.py` bersih untuk keduanya.

Sesi 09.47, berurutan, SATU KALI per cerita, berhenti bila total melewati 750 kredit:
1. `git pull`; catat saldo (`/v1/user/subscription`).
2. `python scripts/suara.py laporan/2026-12-25/naskah/c08` → commit & push `audio/`.
3. `python scripts/suara.py laporan/2026-12-25/naskah/c09` → commit & push `audio/`.
4. Catat saldo sesudahnya di `aset/log_kredit.csv` dan satu baris di `laporan/harian.md`.
Tidak mengubah naskah, tidak merender, tidak menyentuh kartu Kantor. `audio/narasi.mp3` sudah ada = lewati. Galat `set_status` di akhir (folder tidak punya `status.json`) boleh diabaikan bila `narasi.mp3` dan `waktu_kata.json` sudah tersimpan.

| | Huruf dikirim (dengan tag) | Perkiraan kredit |
|---|---|---|
| Cerita 8 Sebentar | 662 | ±330 |
| Cerita 9 Boros | 629 | ±315 |
Cerita 10 JANGAN direkam (29–30 Des). Cerita 11 & video panjang: belum ada izin kredit.
