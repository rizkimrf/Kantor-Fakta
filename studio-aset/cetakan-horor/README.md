# Cetakan horor Radio Kentongan (Kiki, 6 Des 2026 — dari PT-01)
Dipakai ulang untuk SEMUA Shorts. Jangan menulis mesin baru dari nol (HEMAT KUOTA); tambah adegan/benda baru di `cetakan.html` bila cerita butuh.

Pemakaian:
```
python scripts/suara.py antrean/<folder>                       # suara 5 tokoh
python studio-aset/cetakan-horor/mesin.py antrean/<folder> --cek 2 10 30 --sampul   # bingkai uji -> _kerja/
python studio-aset/cetakan-horor/mesin.py antrean/<folder>                          # final.mp4 + thumbnail.png
python studio-aset/cetakan-horor/mesin.py antrean/<folder> --audio-saja             # ganti suara saja
python scripts/cek_mulus.py antrean/<folder>
```
Butuh: ffmpeg (dengan rubberband), numpy, scipy, playwright (Python; di cloud memakai Chromium /opt/pw-browsers).

## linimasa.json (per video) — contoh lengkap: `antrean/2026-12-10_pt-01-penelepon-0113/linimasa.json`
- `label` (tanda episode di atas), `sampul` {adegan, teks, sub}, `cepat` (percepat suara tanpa ubah nada; tempo cek_standar ≥ 2,2 kata/dtk), `jeda` antar baris, `jeda_napas_maks` (napas di dalam kalimat), `onair` (detik lampu ON AIR menyala; 0 = sejak awal).
- `baris[]` (satu per baris naskah_suara.txt): `adegan`, `eks` {tokoh: tenang|senyum|kaget|takut}, `gerak` (dorong|tarik|geser|tajam), `tegang` 0–1 (warna merah, goyang halus, lapisan suara mencekam), `kunci` (indeks kata berwarna oranye), `cepat`, `jeda`, `tr` (lama transisi; 0 = potong keras untuk kejutan), `lanjut` (tetap di adegan sebelumnya), `sisip` [{adegan, durasi}] gambar benda sebelum baris, `potong` [{kata, adegan, eks}] pindah ke close-up benda tepat saat kata itu diucapkan.
- `penutup[]` {adegan, durasi, jeda}. `sfx[]` {jenis, baris+kata | sisip | penutup, geser, g}: dering, angkat, dentum, statis, riser, detak, jarum, ketukan, bisik, kabel, guntur, kilat, jeda.

## Adegan tersedia
Studio: `lebar`, `ratih`, `dodi`, `penelepon`, `akhir` (ON AIR + jam 01.13 + tagline). Warung: `nek`, `upik`. Benda: `jam`, `telepon`, `log`, `jahe`, `radio`, `kabel`.
PT-04/05 (7 Des): `amplopmeja`, `daftarlagu`, `daftarbawah`, `daftarnama`, `putarsiar` (laptop playlist fiktif), `bangkukosong`, `sandal`, `hpcctv`; varian `nekstudio`, `upikstudio`, `ratihwarung`, `dodiwarung`. SFX baru: `lagu` (melodi radio saku sintesis, `dur`), `sorot` (penanda sorot baris pertama daftar).
PT-06 (8 Des): `palka` (pintu kayu di lantai studio), `gembok` (zoom gembok palka), `tangga` (tangga gelap + senter HP), `pojok` (lentera menyala sendiri di ruang sortir), `foto` (foto peresmian 1979, sepia, perempuan berlentera = wajah Nek Ijah), `fotowajah` (zoom wajah di foto), `fotobelakang` (daftar nama tulisan tangan, baris terakhir sobek), `lenterabawah` (lentera 1979 berlatar gudang); varian tokoh `*gudang` dipakai sebagai ruang bawah.
PT-07 (9 Des): `sobekanbuka` (sobekan log dibuka: LOG TELEPON · 10 DES 2019, '01.13 LAILA'), `kursigores` (lengan kursi penyiar, goresan tahun berjarak 7 + goresan baru '20'). Linimasa boleh punya `teks` {tglrek} → tanggal di layar laptop `rekaman`.
- 'Audio terpotong kasar' di latar sepi PT-07 ternyata dari SFX detak (serangan 4 ms) → kini 12 ms di mesin.
PT-08 (9 Des): `hpgores` (layar HP zoom goresan 1984), `fotosobek` (potongan foto 'Penyiar pertama: Wiryo' + gantungan kentongan). `kursigores`: goresan baru di baris paling atas; sfx `gores` membuatnya menulis diri 20→202→2026 (sampul langsung 2026). Mesin: kalimat pertama tampil sejak frame 0.
Catatan: atribut id tanpa kutip jangan langsung diikuti `/>` (tulis `id=x />`); `potong` di kata 0 = adegan nol detik → frame dobel, pakai `adegan` baris saja.

## Standar Bos 6 Des yang sudah tertanam
Kamera 60 px lebih besar dari layar (tanpa bingkai hitam saat zoom/goyang) · goyang frekuensi rendah & transisi 0,3 dtk ber-easing (tidak patah) · statis = pola tetap digeser, amplop ≥ 8 frame · subtitle satu kotak per tokoh, chip & garis warna tokoh, huruf bergaris tepi · lapisan tegang (drone + cluster disonan + noise) ≈ -11 dB di bawah suara, latar naik saat tegang, dentum/riser/detak/bisik.

- Tawa/tarikan napas sebelum kata pertama sebuah baris (mis. `[chuckles]`) ikut terpotong bila stempel kata pertama setelahnya; geser `mulai` kata pertama ke awal tarikan napas (bukan ke awal tawa yang menyentak) supaya cek_mulus tidak membaca "audio terpotong kasar".
M2-02/M2-03 (10 Des): `tamu` (kakek berpeci di teras hujan memegang radio kuning; `kakekSVG()`), `tamutangan` (tangan kakek + radio + jam tangan 01.13), `duaradio` / `duaradionyala` (dua radio UPIK & TAMU; versi nyala berpendar), `noseri` (pelat NO. SERI 790113 kembar, angka memerah), `tamukaki` (sepatu kering di teras basah) / `tamukaki2` (teras tanpa jejak kaki), `lapak` (laptop toko daring fiktif LAPAK LOAK, penjual 'laila'), `lapakfoto` (foto iklan di meja siaran + stempel 10 12 2019), `bangkuteh` (bangku teras kosong + satu gelas teh + jam tangan), `jamtangan` (jam tangan 01.13 di bangku basah). Fungsi `radioKecil(x,y,s,{gantungan,putus,nyala})` untuk radio kuning ukuran bebas.
M2-04 (11 Des): `logbaru` (buku log baru '12 DES 2026', '01.13 Bu Ina' + alamat; sfx `garis` = pena menggaris bawah 2x, animasi garis dimulai saat sfx), `upikbahu` (Upik tidur miring di bahu Nek Ijah, warung hujan, kalender warung 'DES 2026 · 14 SENIN' = II-E04), `radioupik` (radio kuning menyala + gantungan, latar warung), `jam12` (jam 01.12, jarum detik jalan; `jam()` kini punya parameter menit), `hpwa` (HP panggilan suara masuk, aplikasi fiktif KABARIN, ikut sfx `dering`), `hpbicara` (HP speaker di meja, timer jalan, gelombang dari suara + telepon merah diam), `sungai` (rumah lanting + klotok lewat, tanpa orang; sfx `klotok`), `filerek` (file radio_upik.wav 12-12-2026, jam laptop 'Sab 12 Des'), `radiomati` (radio kembar padam). Baris `efek: "rekaman"` dipakai untuk suara dari radio.
M2-05 (11 Des): `rajut` (tangan Nek Ijah merajut tali merah), `gantunganku` (gantungan kentongan berayun), `laptopfoto` / `laptoptangan` (foto 1979 diperbesar di laptop; tangan Upik menempelkan gantungan ke layar), `duagantungan` (gantungan foto 1979 vs milik Upik; lingkaran oranye bergiliran: benang, retak, ukiran), `foto79` (foto peresmian 1979 + bayangan anak berkuncir memegang radio di kaca jendela = II-E05, tidak ditunjuk), `upikdekat` (zoom wajah Upik di studio). Fungsi `kentonganKecil(x,y,s,{sepia,tali})`. Tokoh Upik (`tokoh-kentongan-alt.js`): radio kini bergantungan kentongan benang merah (kanon).
- Trik: sfx `gores` dengan `g: 0` di baris 0 membuat `kursigores` langsung tampil '2026' tanpa bunyi.
- cek_mulus membaca celah mentah `audio/waktu_kata.json` (> 1,2 dtk gagal) walau mesin sudah merapatkan antarbaris: padatkan celah di narasi.mp3 (ffmpeg atrim di tengah celah) + geser waktu kata, lalu `--audio-saja` — tanpa kredit baru.
M2-05 revisi QC (11 Des): `tamubelakang` (kakek berpeci dari belakang, siluet di teras hujan, tangan kosong), `ratihupik` (Ratih + Upik berdampingan di studio). Varian tokoh `upikx` = Upik tanpa radio di tangan (pakai `data-s=upikx`, `eks: {upikx: ...}`; tidak pernah bergerak mulut). Klon `foto*` memakai `#fotoset_<akhiran>`; geser isi foto ke bawah bila judul foto bertumpuk dengan label seri.
