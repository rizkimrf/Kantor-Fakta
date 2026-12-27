SELESAI 28 Des 2026 01.57 WITA: Cerita 17 (46,8 dtk, 267 kredit) dan Cerita 18 (45,1 dtk, 270 kredit), total 537 dari batas 700. Jangan direkam lagi.

# SIAP REKAM: Cerita 17 dan Cerita 18 (Ken, 28 Des 2026 01.55 WITA)
Izin Bos (chat 28 Des 01.49): "produksi cerita 17-18 lagi, lalu buatkan jadi satu zip dari cerita 15", jawaban atas pertanyaan "Boleh saya rekam suara Cerita 17 dan Cerita 18 di ElevenLabs?". Hanya Cerita 17 dan 18, masing-masing satu kali, maksimal 700 kredit untuk keduanya. Cerita 19-20 BELUM boleh direkam.

1. `git pull`; catat saldo awal.
2. `python scripts/suara.py laporan/2026-12-27/naskah/c17`, satu kali; cek saldo; commit & push `audio/`.
3. Lanjut hanya bila sisa jatah cukup: `python scripts/suara.py laporan/2026-12-27/naskah/c18`, satu kali; cek saldo; commit & push `audio/`.
4. Catat pemakaian di `aset/log_kredit.csv` dan `laporan/harian.md`; tulis SELESAI di baris pertama file ini; push.

`audio/narasi.mp3` sudah ada = lewati. Gagal = catat di sini, jangan rekam ulang. Naskah tidak diubah.
