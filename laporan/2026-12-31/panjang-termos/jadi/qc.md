PUTUSAN: REVISI
Sidik video yang diperiksa: 4ec9d0696968 (belum lulus)
KEPATUHAN: CLEAR (kebijakan diperiksa 24 Des 2026, panduan/kebijakan-monetisasi.md)

Dimas, 31 Des 2026. Video panjang "Tujuh Termos Hajatan" (16:9, 8:47), pra-konten putaran 4 (cek ulang Bos 18.54). adegan.py 46f24593c388df24, thumbnail.png 3604751c263ae456. Belum ada final.mp4.
Ditonton penuh: BELUM (tidak ada video jadi). Dilihat: 504 gambar (awal, tengah, akhir ke-158 bidikan) dan 49 bingkai rapat. Suara diukur, tidak didengar.

## WAJIB
1. **Suara: tujuh letupan 50-140 milidetik di ujung kalimat**, di 2:03,7, 2:46,9, 3:52,4, 4:28,1, 5:21,3, 5:59,5, dan 6:13,6. Itu isak atau gagap tokoh berikutnya yang ikut terpotong; yang di 2:03,7 sisa kata "Ibu-ibu" dari kalimat yang dibuang.
   Perbaikan sudah diuji sampai campuran jadi: letupannya hilang, waktu kalimat sama persis, Cerita 17-20 tidak tersentuh.
2. **Suara, 5:54,2: "Bu..." Pak Darmo adalah kata paling keras di seluruh video**, 8,6 dB di atas kalimat di sekitarnya, tepat sesudah adegan paling sunyi. Sebabnya dorongan lama +7 dB (buat_linimasa.py baris 69, (64, '0-0', 7)). Hapus dorongan itu.
3. **7:47,5 (om_duduk): tumpukan kursi merah muncul mendadak** tepat di tempat Rara berdiri satu bingkai sebelumnya, lalu ada lagi di pangkuan_om dan r_jaga. Pakai tumpuk=None di tiga adegan itu. Sudah diuji.
4. **1:18,9-1:22,6 (tulis_nama): Mbah menulis namanya di dalam tenda hajatan**, di antara dua gambar terasnya sendiri. Pakai latar teras. Sudah diuji.
5. **unggah.json (tidak mengubah sidik): komentar tersemat salah hitung.** Di 6:43 ada enam orang di meja (empat tamu, Om Bayu, Mbah), bukan lima, dan di 6:47 yang pulang hanya tiga tamu.

## SARAN
1. Kalender yang digantung Nenek di tiang (1:07) tidak ada lagi di semua bidikan sesudahnya, termasuk waktu Nenek memegang tiang itu (4:20). Terlewat oleh saya di putaran 1-3.
2. P14 untuk video panjang: batas atas +8 dB terlalu longgar; turunkan ke +6 dB.
3. Layar akhir: kartu video di tembok kanan, tombol langganan di tembok kiri, karena celah pintu terbuka di sisi kiri.

## Yang sudah lulus
Petunjuk diam-diam (0:57, 1:05, 3:37, 6:43) terlihat tanpa mengagetkan; akhir cerita terbaca (celah gelap ±1,4 dtk); tidak ada badan melayang atau kaki hilang; subtitle, teks layar, dan naskah sama persis; bab dan tempat iklan tepat. cek_gerak bersih di 15 adegan yang berubah. cek_kertas 14/14, cek_monetisasi LULUS, cek_orisinal bersih.
