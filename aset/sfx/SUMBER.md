# Sumber musik & efek suara — "Ternyata Begitu"
Semua file di `aset/sfx/` dan `aset/musik/` **disintesis sendiri** oleh Yoga (15 Nov 2026) dengan `scripts/buat_audio_aset.py`
(numpy, gelombang sinus/derau + amplop). Tidak ada sampel unduhan, tidak ada lisensi pihak ketiga → aman untuk monetisasi.
Buat ulang: `/usr/bin/python3 scripts/buat_audio_aset.py` (hasil identik, benih acak tetap).

| File | Isi | Pakai di |
|---|---|---|
| `musik/tenang-hujan.wav` | Instrumental tenang 90 BPM (Fmaj7–G7–Em7–Am7, e-piano, bas, pluk pentatonik, shaker, desir hujan tipis), loop mulus 72 dtk | musik latar; `render_html.py` memasang volume 0,14 + diredam otomatis saat narasi |
| `jingle.wav` | arpeggio naik C–E–G–C + "ding" | intro khas |
| `ding.wav` / `ding_ganda.wav` | lonceng tunggal / dua lonceng naik | penanda / outro khas |
| `whoosh.wav` | desir derau tersapu kiri→kanan | perpindahan set |
| `pop.wav` | pop pendek | teks/benda muncul |
| `boing.wav` | boing kecil | Tebe kaget/meloncat |
| `langkah.wav`, `langkah1.wav` | 4 langkah lembut / 1 langkah | Tebe berjalan |
| `tetes.wav` | "plink" tetes air | tetes hujan jatuh |
| `gelembung.wav` | gelembung naik lalu desis pecah (seperti soda) | momen tetes → kabut |
| `hujan.wav`, `gerimis.wav` | suasana hujan / gerimis, loop 19,5 dtk | latar adegan hujan |
| `musik/jenaka-ringan.wav` | 98 BPM, C–Am–F–G, marimba + bas petik + pad lembut, loop | latar video jenaka (I-009 durian) |
| `musik/belanja-ceria.wav` | 108 BPM, D–Bm–G–A, marimba + bas petik + pad lembut, loop | latar video belanja/uang (I-015) |
| `kres.wav` · `fwoosh.wav` · `alarm.wav` · `kicau.wav` | gigitan renyah · semburan api · "tiut-tiut" kecil · kicau pendek — sintesis `scripts/buat_sfx_pedas.py` (Yoga, 18 Nov 2026) | I-005 pedas |
| `gunting.wav` · `srek.wav` | gunting memotong kertas (2 klik logam + desis) · kertas dilipat — sintesis `scripts/buat_sfx_gunting.py` (Yoga, 18 Nov 2026) | I-016 Gunting Sjafruddin |
| `klik.wav` · `desis.wav` · `derit.wav` | saklar rice cooker (ketukan + getar pegas) · uap keluar dari tutup · derit kayu kapal — sintesis `scripts/buat_sfx_dapur.py` (Yoga, 21 Nov 2026) | A-02 rice cooker · B-01 sambal |
| `bip.wav` · `cap.wav` | bunyi scanner kasir generik · stempel karet "duk" — sintesis `scripts/buat_sfx_barcode.py` (Yoga, 23 Nov 2026) | A3-01 barcode kasir |
| `senandung_buka.wav` · `senandung_akhir.wav` · `kaset_klik.wav` · `tek.wav` · `dj.wav` · `musik/pagi-senandung.wav` | Senandung "hmm" bervibrato melodi 4 birama **gubahan Yoga sendiri** (nada dasar F: F A C D C / A G A F / G Bes D C A / G F G A C; dicek tidak sama dengan lagu populer/anak/daerah yang dikenal, bukan "Twinkle"), sintesis aditif + formant nasal (bukan rekaman, bukan suara AI bernyanyi → nol risiko Content ID); buka = di bawah narasi −18 dB relatif suara + naik di sela napas + tape-stop; akhir = motif sama untuk loop; latar F–Dm–Gm–C7 pad+bas+pluk+shaker, tempo dipilih agar video 56,64 dtk = 6 putaran; klik tombol play kaset, gulungan tersendat, ketukan DJ 1,3 dtk — sintesis `scripts/buat_sfx_lagu.py` (Yoga, 24 Nov 2026) | B3-09 lagu nyangkut |
| `dug.wav` · `detak.wav` · `kring.wav` · `musik/kamar-malam.wav` | "dug" tumpul kartun + per kasur · detak jantung 2 ketukan · lonceng alarm kartun kecil · ninabobo jenaka kotak musik + pad hangat F–Dm–Bb–C (melodi gubahan Yoga sendiri, 5 putaran = 53,35 dtk) — sintesis `scripts/buat_sfx_tidur.py` (Yoga, 25 Nov 2026) | B3-05 kaget pas mau tidur |
| `tokek.wav` · `receh.wav` · `musik/langit-langit.wav` | panggilan "to-KEK!" kartun 0,42 dtk (denyut glotal + formant, BUKAN rekaman tokek) · hujan koin + "BRUK" karung · latar jenaka C–Am–Dm–G marimba + bas petik + pad (melodi gubahan Yoga sendiri, 5 putaran = 50,0 dtk) — sintesis `scripts/buat_sfx_cicak.py` (Yoga, 26 Nov 2026) | B3-11 cicak |
| `tiktik.wav` · `cring.wav` · `bzzt.wav` · `popkorn.wav` · `hik.wav` · `musik/kamar-kedutan.wav` | ketukan kayu kecil "tik-tik-tik" (kedutan) · kilau koin kartun · dengung "salah" · letupan jagung acak satu-satu · cegukan kartun "hik!" (formant, BUKAN rekaman orang) · latar jenaka malam pizzicato + bas petik + pad Em–C–G–D + detak jam (melodi gubahan Kiki sendiri, 4 putaran ≈ 55,8 dtk) — sintesis `scripts/buat_sfx_kedutan.py` (Kiki, 28 Nov 2026) | B4-01 kedutan mata |
| `ping.wav` · `klik_layar.wav` · `tuut.wav` · `tit.wav` · `ketuk_layar.wav` · `musik/teras-kobalt.wav` | ping pantulan halus · klik layar mati/nyala · nada "tuut" generik · bunyi pembaca kartu "tit" kartun · jari mengetuk kaca "tok-tok" · latar jenaka sore vibrafon + bas petik + pad A–F#m–D–E + shaker (melodi gubahan Kiki sendiri, 4 putaran ≈ 54,4 dtk) — sintesis `scripts/buat_sfx_telepon.py` (Kiki, 29 Nov 2026) | T-07 layar mati pas nelpon |
| `wus.wav` · `brak.wav` · `plop.wav` · `dor.wav` · `sendok.wav` · `musik/warung-koral.wav` | udara kesedot (derau tersaring naik) · pintu kecil dibanting kartun · gelembung obrolan pecah · kagetan kartun "dor" (letup tumpul, BUKAN suara orang) · sendok logam jatuh ke meja · latar jenaka siang pluk ala ukulele + bas petik + pad Bb–Gm–Eb–F + shaker (melodi gubahan Kiki sendiri, 1 putaran 14,4 dtk) — sintesis `scripts/buat_sfx_cegukan.py` (Kiki, 29 Nov 2026) | B4-02 cegukan |
| `klak.wav` · `musik/eskalator-naik.wav` | anak tangga logam "klak" (dua ketukan logam) · latar ceria arpeggio marimba naik + bas petik + pad F–Am–Bb–C + hi-hat, 112 BPM (melodi gubahan Kiki sendiri, 8 bar = 17,14 dtk) — sintesis `scripts/buat_sfx_eskalator.py` (Kiki, 30 Nov 2026) | S-1 eskalator |
| `klang.wav` | denting logam inharmonik pendek 0,9 dtk ("magnet jatuh di meja") — sintesis numpy sendiri `scripts/buat_sfx_nyamuk.py` (Kiki, 25 Nov 2026), tanpa sampel unduhan | B3-10 nyamuk; dipakai ulang L-1 mal (bab 6 sakelar pindah) |
| `tok.wav` | sendok mengetuk mangkuk keramik dua kali "tok-tok" — sintesis numpy sendiri `scripts/buat_sfx_suara.py` (Kiki), tanpa sampel unduhan | dipakai ulang L-1 mal |
| `musik/teras-malam.wav` | latar malam: pad lembut Dm–Bb–F–C + pluk pizzicato + jangkrik halus (sintesis, bukan rekaman), 1 putaran ±9,1 dtk, loop mulus (melodi & akor gubahan Kiki sendiri, tanpa sampel unduhan) — sintesis numpy sendiri `scripts/buat_sfx_nyamuk.py` (Kiki, 25 Nov 2026); dicatat 4 Des 2026 atas temuan QC Dimas | B3-10 nyamuk; dipakai ulang T-06 sinyal penuh lemot |
