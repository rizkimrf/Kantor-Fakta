# Review Ken: Cerita 9 "Boros" (versi 2, 25 Des 2026)
Versi 1 terkirim sebelum diperiksa Dimas, belum dirender Bos. Naskah, suara tokoh, dan panjang video tidak berubah. Yang diubah:
1. Abang punya lengan dan memegang bohlamnya di semua adegan; di sakelar badannya utuh.
2. Kabel lampu sumur terlihat menggantung di tiang; tangan di sakelar berlengan baju lurik Kakek dan sakelarnya menempel di dinding rumah.
3. Bidikan baru saat "lampu sumurnya malah dimatikan": jari menekan, bohlam di belakangnya padam.
4. "Jangan, Kek. Boros.": sakelar baru turun sesudah Abang bicara (46,0 dtk), berbunyi klik, langsung gelap (dulu turun 3 detik lebih awal).
5. Cahaya sumur ada di dalam kaca jendela; kabel putus tidak menempel ke lampu meja; sumur tetap terlihat di malam kedua.
6. "Semua lampu": lampu ambalan ikut menyala. Kakek ketakutan tidak tersenyum. Sandal dan ember bertumpu di bibir sumur.
7. Teks "Dik... gelap." tidak menimpa bohlam putih.
Catatan iklan: korban di cerita ini anak-anak (diceritakan, tidak diperlihatkan). `panduan/kebijakan-monetisasi.md` baris 18: bisa kena iklan terbatas setelah channel dimonetisasi. Keputusan di Bos.
Dilihat mata: 1 gambar per 1,15 detik + gerakan cepat, lebar 384-480 px.

## Versi 4 (25 Des 14.0x-14.2x, sesudah REVISI ketiga Dimas; suara dan panjang tidak berubah)
- Abang kecil di sumur punya lengan dan kepalan; embernya dipegang tangan kanan; leher menyambung ke rambut (25,4-28,1).
- Sumur di jendela bertiang (8,9-15,8); empat jendela rumah menyala sebelum potongan dekat (36,5-37,1).
- Catatan untuk cerita berikutnya: sakelar jangan di bawah tombol kanan aplikasi; warna teks Ratih dan Abang dibedakan.

## Tambalan 26 Des 2026 (Ken)
- `scripts/cek_bingkai.py` menandai detik 5,38: siku Kakek berbalik arah dalam satu bingkai saat mengangkat tang. Lolos dari PASS 25 Des karena pemeriksaan waktu itu memakai gambar berjarak.
- Sebab: `_jalur` membalik arah siku saat target tangan melewati ±1200. Perbaikan: `campur(1380, 1130, v)` menjadi `campur(1160, 1130, v)` di adegan `potong`.
- Berubah nyata: bingkai 311-334 (hitungan Dimas); 306-310 dan 528-534 hanya derau halus. Laptop menggambar ulang 309-334. Pemeriksaan semua bingkai dengan pengaturan video laptop: LULUS. Suara dan sampul tidak berubah.
- Pelajaran: video uji harus memakai pengaturan mesin kertas (medium, crf 22, maxrate 8000k dari linimasa). Kompresi `ultrafast` membuat `cek_bingkai.py` menolak video yang sebenarnya benar.
