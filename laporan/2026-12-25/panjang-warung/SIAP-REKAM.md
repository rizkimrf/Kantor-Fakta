**SELESAI 25 Des 23.51 WITA. JANGAN DIREKAM LAGI.** Cerita 10 = 275 kredit, Tujuh Piring 11 bab = 2.448 kredit, suara mentah 7:29.

# SIAP REKAM: Tujuh Piring, video panjang 1 (Ken, 25 Des 14.57 WITA)
Izin Bos (chat 25 Des 14.44): "pastikan dulu semua sudah aman dan sesuai DNA viral baru kita rekam suara nya", jawaban atas permintaan sekali rekam, maksimal 2.500 kredit ElevenLabs. Pemeriksaannya di bawah, lulus. Izin jalan malam ini ditegaskan Bos (chat 25 Des 23.36). 

**URUTAN MALAM INI:** (A) Cerita 10 lebih dulu: `python scripts/suara.py laporan/2026-12-25/naskah/c10`, satu kali, maksimal 450 kredit, langsung commit & push (izin: kartu CERITA-10 25 Des 02.41, dimajukan Bos di chat 25 Des 23.36; catatan 'jangan direkam sebelum 29 Des' tidak berlaku lagi). (B) lalu Tujuh Piring bab01-bab11 di bawah, batas 2.500 kredit dihitung terpisah dari Cerita 10.

Perintah, berurutan bab01 sampai bab11, SATU KALI per bab. Berhenti bila pemakaian total melewati 2.500 kredit:
1. `git pull`; catat saldo awal (`/v1/user/subscription`).
2. `python scripts/suara.py laporan/2026-12-25/panjang-warung/babNN` → commit & push `audio/` tiap bab. `audio/narasi.mp3` sudah ada = lewati. Sesudah tiap bab cek saldo.
3. Catat saldo akhir di `aset/log_kredit.csv` dan satu baris di `laporan/harian.md`; push.
Tidak mengubah naskah, tidak merekam cerita lain, tidak merender, tidak menyentuh kartu Kantor. Satu bab gagal = catat di sini, lanjut ke bab berikutnya, jangan merekam ulang bab yang sudah jadi.

## Pemeriksaan DNA sebelum rekam
| Syarat | Naskah v3 |
|---|---|
| Kejadian di detik 0, tanpa salam atau pengenalan | ya |
| Ada hitungan | tujuh piring, berkurang sampai satu |
| Panjang 8-12 menit | ±9:37 (perkiraan) |
| Lonjakan besar pertama 30-40% dan satu lagi 75-95% | 3:35 (37%), 7:10 (75%), 7:50 (82%), 9:20 (97%) |
| Hening lalu hantaman minimal 3 | 3:35, 5:20, 7:25 (yang ketiga ditambahkan) |
| Satu benda rumah minimal 12 kali | piring 13 kali |
| Kebenaran di 65-75%, pelakunya orang dekat | 6:15-7:10, Nenek dan kata "habis" |
| Bisik paling banyak 1% kata | 0,8% |
| Kata yang dicari diucapkan di 5 menit pertama | cerita horor, hantu, penglaris, malam Jumat Kliwon |
| Keaslian | bersih terhadap 4.290 teks |
| Ramah iklan (cek_monetisasi M4, M5, M7c) | lulus; butir lain menunggu berkas unggahan |
| Suara mudah dibedakan | tukang becak dipindah dari suara Nenek ke suara pria; Bapak dan tukang becak punya setelan sendiri |
