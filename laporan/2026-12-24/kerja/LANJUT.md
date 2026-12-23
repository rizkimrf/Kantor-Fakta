# Lanjutan 05.00 WITA, 24 Des 2026 (perintah Bos 02.07: limit menipis, sambung jam 05.00)
**Tujuan:** K04–K07 versi 2 (0 kredit ElevenLabs) selesai dirender, lulus QC, masuk Kantor Visual untuk disetujui Bos. K04 dijadwalkan 19.30 malam ini.
**Keadaan 02.10:** ronde QC-1 = REVISI untuk keempatnya; semua perbaikan sudah ada di mesin (`noir.js`, `mesin.py`, `cetakan.html`) dan di folder ini. Yang tersisa hanya render ulang + pemeriksaan:
- k04: render terakhir memuat semua perbaikan (cek `/tmp/ev/uji/k04/ok.txt` & `.mulus.txt`).
- k06b, k05b, k07b: WAJIB dirender ulang sekali lagi (perbaikan sesudah render sebelumnya: cahaya kolong & warna kulit K06; getar puncak & teks kaki K05; hantaman & lambaian K07).
**Langkah (hemat):**
1. Bila `/tmp/ev` hilang: `mkdir -p /tmp/ev/uji`, salin `alat/*` ke `/tmp/ev/`, salin k04 k05b k06b k07b ke `/tmp/ev/uji/`.
2. Untuk tiap folder yang belum jadi: `bash /tmp/ev/final.sh /tmp/ev/uji/<k>` (±5,5 menit, satu per satu, latar belakang).
3. Lihat lembar `<k>.aud_*.jpg` sekali. `python3 scripts/sampul.py /tmp/ev/uji/<k>`. `python3 /tmp/ev/pasang.py <KODE> /tmp/ev/uji/<k> antrean/<folder>` (tambah `--uji` dulu bila ragu).
4. Satu agen `qc` baru, dibatasi: ±30 pemakaian alat untuk 4 video; bandingkan dengan daftar temuan ronde 1 di `antrean/*/qc.md`.
5. Unggah 4 final.mp4 + thumbnail.png ke Kantor Visual, tulis id-nya ke status.json, `kv.py`, `db_write_files`; tandai dua `unggah_manual` K04 (facebook, instagram) `diproses: true`; commit & push.
6. Laporan singkat ke Bos: minta persetujuan K04 (lalu K05–K07) dan izin suara untuk K08–K10.
