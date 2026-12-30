SELESAI (31 Des 2026, 04.05 WITA): bab01-bab11 terekam, satu kali per bab, tidak ada yang gagal. Total 2.577 kredit dari batas 3.000. Saldo 16262 -> 18839 dari 31322. Durasi suara mentah 7 menit 49 detik. Naskah tidak diubah. Jangan direkam lagi.
# SIAP REKAM: Tujuh Termos Hajatan, video panjang 3 (Ken, 31 Des 2026 04.xx WITA)
Izin Bos (chat 31 Des 03.57): "mulai produksi", jawaban atas permintaan merekam naskah v3 dengan batas 3.000 kredit ElevenLabs. Hanya cerita ini, satu kali.

Berurutan bab01 sampai bab11, SATU KALI per bab. Berhenti sebelum total melewati 3.000 kredit:
1. `git pull`; catat saldo awal (`/v1/user/subscription`).
2. `python scripts/suara.py laporan/2026-12-31/panjang-termos/babNN`, cek saldo, commit & push `audio/` tiap bab. `audio/narasi.mp3` sudah ada = lewati.
3. Catat pemakaian di `aset/log_kredit.csv` dan satu baris di `laporan/harian.md`; tulis SELESAI di baris pertama file ini; push.
Tidak mengubah naskah, tidak merekam cerita lain (Cerita 21-28 tetap ditahan), tidak merender, tidak menyentuh kartu Kantor. Satu bab gagal = catat di sini, lanjut bab berikutnya, jangan merekam ulang bab yang sudah jadi.
