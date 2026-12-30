SELESAI (30 Des 2026, 12.15 WITA): Cerita 19 terpakai 205 kredit, Cerita 20 terpakai 208 kredit, total 413 dari batas 700. Saldo 15849 -> 16262 dari 31322. Masing-masing direkam satu kali, naskah tidak diubah.

# SIAP REKAM: Cerita 19 dan Cerita 20 (Ken, 30 Des 2026 12.15 WITA)
Izin Bos (chat 30 Des 12.09): "kalo sudah sesuai baru kerjakan suara nya dan buat zip cerita nya agar saya render", jawaban atas pertanyaan rekam Cerita 19 dan 20 (perkiraan 500 kredit). Hanya Cerita 19 dan 20, masing-masing satu kali, maksimal 700 kredit untuk keduanya. Cerita 21-28 dan video panjang BELUM boleh direkam.

1. `git pull`; catat saldo awal.
2. `python scripts/suara.py laporan/2026-12-27/naskah/c19`, satu kali; cek saldo; commit & push `audio/`.
3. Lanjut hanya bila sisa jatah cukup: `python scripts/suara.py laporan/2026-12-27/naskah/c20`, satu kali; cek saldo; commit & push `audio/`.
4. Catat pemakaian di `aset/log_kredit.csv` dan `laporan/harian.md`; tulis SELESAI di baris pertama file ini; push.

`audio/narasi.mp3` sudah ada = lewati. Gagal = catat di sini, jangan rekam ulang. Naskah tidak diubah.
