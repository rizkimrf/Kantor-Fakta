KEPUTUSAN: REVISI
SHA256: f0860066faab67b2b01e719a375468577ffcd8a77622e575fe29fd6580b1b94d
SHA256 final.mp4: 285db938b2fd85edc9524d6eb3a8f4777b60d6f920dbb57ac48cd4ee1a4d02cd
KEPATUHAN: CLEAR — kebijakan dibaca 24 Des 2026. Fiksi berlabel, tanpa darah, anak tidak disakiti, label AI nyala, bukan untuk anak, 5 tagar per keterangan, tanpa ajakan. Judul, sampul, deskripsi jujur dan tidak membuka kejutan Om Toni.
Dimas, 24 Des 2026. Putaran 1 untuk gaya kertas (v6). cek_kertas 18/18 dan cek_monetisasi LULUS (saya jalankan sendiri). Yang menahan hanya 4 cacat gambar; suara, naskah, dan teks publik tidak perlu diubah.
## TEMUAN WAJIB (semua Kiki; tanpa rekam ulang suara)
1. 36,9–42,3 dan 42,4–43,5 dtk: Om Toni, masih hidup, tidak punya kaki. Ujung bajunya menggantung di atas lantai (paling jelas 37–39,9), lalu di dalam cermin. Aturan: "tidak ada badan yang terpotong melayang". Perbaikan: hapus `kaki=None` untuk 'om' di `buka()` dan `pantulan()` (n == 0) supaya celananya tergambar seperti di `malam()`; bayangannya di kain (31,1–34,5, `malam()` n == 1) juga terputus di pinggang, sekalian.
2. 66,7–68,1 dtk (gambar terakhir): empat jari di celah tirai bertanda kotak hijau dan kukunya pecah. Itu jari K06 (cat pintu hijau) yang terbawa; di K07 kuku Kakek utuh dan pucat (13,5–15; 43,6–46,4). Aturan: tiap ciri hantu harus ada artinya di cerita. Perbaikan: varian `jt0`–`jt3` (`benda.py`, `_jari_tirai`) dengan kuku utuh tanpa `#2f8a5c`, boleh bernoda lipstik merah. Jari K06 jangan diubah.
3. 48,6–51,8 dtk: Ratih berkata "Paginya", tetapi jendela kamar di kiri atas biru gelap seperti malam. Aturan: "pagi = lampu mati & jendela terang". Perbaikan: terangkan kaca jendela `bg_kamar` di `bantal()`.
4. 20,5–21,5 dtk, bidikan dekat tangan Kakek saat masih hidup: telapak menempel menyamping di atas balok lengan yang tegak dan terpotong kotak di bawahnya. Perbaikan: di `pesan()` lengan bawah mendatar searah telapak, sambungan tertutup manset.
## SUDAH BENAR
Teks layar sama dengan `naskah_suara.txt` di semua adegan. Jam berpindah sesuai cerita: Kakek, kotak kosong, Om Toni, tangan keriput, bantal, Rara. Letak cermin, foto berpita, lilin, kalender tetap. "Medan, sembilan tujuh" baru di 16,5 dtk. 4.086 bingkai diukur: tidak ada bingkai hitam, kilat, beku, atau dobel. Isi final.mp4 sama dengan master.mp4.
## CATATAN KECIL (tidak menahan)
- 36,8–39 dtk: kain bergeser sendiri sementara tangan Om Toni tergantung. Sekalian nomor 1, letakkan tangannya di tepi kain. (Kiki)
- Jadwal beda: `unggah.json` 24 Des 20.30, `status.json` 27 Des 19.30; playlist juga beda ("Rara & Nenek" / `satu-kasus`). Samakan. (Rudi)
- YouTube: 5 tagar di deskripsi + #horor di judul = 6. Buang satu bila batas 5 dihitung per unggahan. (Rudi)
- Kalender "MEDAN 1997" terbaca di latar sejak bingkai 0. Tidak diucapkan atau disorot, jadi tidak saya hitung sebagai perkenalan.
- Kalimat penutup 5,1 dtk (DNA ≤ 4) dan terkaman di 48,1 dtk (DNA ±30–40). Bukan kesalahan yang terlihat penonton.
CQS (diagnostik, BUKAN syarat lulus): akurasi 18/20 (fiksi berlabel, sumber kebiasaan lemah tetapi tidak diklaim adat) · ide 14/15 (riasan hantu ada sebabnya) · naskah & cerita 22/25 (kalimat 1 berubah arti di akhir) · visual & editing 14/20 (empat cacat di atas) · kemasan 14/15 (sampul = kalimat pertama) · teknis 5/5 (alat lulus).
## BELUM DILIHAT / DIDENGAR
Suara hanya diukur (-14,1 LUFS, puncak -0,9 dB, tanpa hening), tidak didengar: pengucapan, emosi, dan "nyendat" = UNKNOWN. Mata saya melihat 1 bingkai per detik, ±80 bingkai besar, dan 4 peralihan rapat, bukan seluruh 4.086. cek_mulus dan cek_standar tidak saya ulang.
Render ulang = hash baru = QC ulang; cukup empat adegan di atas dan sambungannya.
