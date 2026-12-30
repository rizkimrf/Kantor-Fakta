# Kenapa ceritanya tidak ditonton sampai habis (Ken, 30 Des 2026, permintaan Bos 11.47 & 11.54)
Dokumen untuk Bos: https://claude.ai/artifact/4utqE47FLkWjTqTkMrb9bB
Sumber: kurva YouTube Cerita 5-9 (data/retensi), Cerita 11, 12, Tujuh Piring (vidIQ, 30 Des, `bedah/kurva_c11_c12.json`), 9 tangkapan layar Instagram Bos (`bedah/ig_tangkapan_layar_30des.json`), TikTok TIKBA s.d. 29 Des, 27 naskah Kok Sepi?.
## Temuan
1. **Penutup Ratih.** Poin yang hilang dari awal sampai akhir adegan radio: C8 39->22, C9 32->23, C11 55->33, C12 56->29. Yang masih ada waktu kalimat balasan selesai: C11 55%, C12 56%.
2. **Detik 5-10, bantahan orang dewasa.** C8 109->78 (di C8 bukan bantahan, tapi kalimat rencana panjang Nenek), C9 99->73, C11 114->88, C12 113->96. Bertahan 5->10: C12 81%, C11 75%, C8 73%, C9 69%; video fakta lama ±85%.
3. **Ringkasan waktu** ("Malam pertama... malam kedua...") C9 73->47 dalam 7 dtk. Menghitung langsung ("Sebelas, dua belas. Yang ketiga belas, empuk") C12 96->86 dalam 8 dtk.
4. **Bagian tengah kuat:** sesudah detik 20 C11 dan C12 hampir rata; C11 di atas 70-75% video YouTube sepanjang itu.
5. **Instagram:** jumlah lewati lawan views, korelasi peringkat -0,87 (n=9). Lewati <= 22% (C8, C12, C13) = 6,9-9,7 rb; >= 26% = 2,0-3,9 rb. Rata-rata ditonton C8 57%, C12 58%, C13 51%; C14-C16 38-40%.
6. **Bosan?** Bukan penyebab utama yang terbukti: 81-91% tayangan dari tab Reels, C9 (cerita kedua bentuk ini) sudah rendah, C12 dan C13 sesudahnya tinggi. Tetapi kerangka 12 cerita (C11-C24 dan sebagian C25-28) memang sama, dan bingkai 0 C14, C15, C16 = wajah abu-abu menghadap depan. Risiko itu ditutup sekarang.
7. **Lawan pemenang** (9 naskah Kok Sepi? teratas, 0,28-2,3 jt): tidak ada penutup sesudah kejutan; kalimat terakhir = kejutan baru; bahaya menimpa anak atau ibunya, bukan cuma orang yang bersalah; tokohnya bertindak dan tindakannya memperburuk keadaan.
8. **Tujuh Piring** (97 views, sampel kecil): 97% -> 62% di detik 5-32; dari yang masih ada di menit 2.20 (40%), 80% bertahan sampai akhir (32%). Rata-rata ditonton 3 menit 23 detik.
## Batas data
Kurva menunjukkan kapan orang pergi, bukan kenapa. Kurva kanal lain tidak terbuka. Cerita per bentuk masih sedikit.
## Aturan baru: bentuk "putus" (gerbang `cek_kertas.py` P23-P26)
Kalimat 1 mustahil pada tubuh/rumah Rara; baris 2 langsung kejadian; masa lalu <= 2 baris dialog; bahaya menular ke Rara atau ada syarat; rasa aman palsu; selesai di kalimat yang kembali, potong <= 0,4 dtk; pertanyaan Ratih pindah ke komentar tersemat.
**Kerangka bergilir, tidak boleh sama dua kali berturut-turut:** (A) menular ke Rara, (B) harus ada yang gantiin, (C) hitungan mundur, (D) orang di rumah ini bukan orangnya. Bingkai 0 berbeda dari 3 cerita sebelumnya: susunan, bukan cuma wajahnya.

## Tambahan 12.xx: sembilan tangkapan layar YouTube Studio (Bos 11.58)
- Peta kehilangan per baris C11-C14 (poin, rata-rata; `bedah/kehilangan_per_baris.json`, `bedah/bedah_baris.py`): pertanyaan 15,3 · bantahan 16,0 · bukti malam 10,8 · bisikan+menerkam 1,4 · kenal 4,6 · masa lalu 10,6 · balasan 4,2 · radio 24,1. Akurasi baca gambar diuji di C11 lawan API: selisih 0-3 poin sesudah detik 10, sampai 7 poin di detik 5.
- C13: 65,8% dan 6.807 views; C14: 60,2% dan 2.370; C16 1.275 (15 jam, +5 subscriber).
- Views YouTube lawan rata-rata ditonton: korelasi peringkat 0,03 (n=9). C12 73% = 1.327 views; C9 47% = 5.236. Jangan menjanjikan views YouTube dari retensi.
- Tujuh Piring: 143 views, 39,8% (3.31), 58% di 0.30 = setara video standar; 124 dari rekomendasi. Perlu tab Jangkauan (tayangan sampul, CTR).
- Interaksi: komentar pemenang memperdebatkan siapa yang benar. Aturan baru: `kasus.debat` dan komentar tersemat berupa pilihan tentang ceritanya (P28). Bertentangan: pertanyaan pilihan di caption P1-P3 cuma 4, 0, 0 komentar.
