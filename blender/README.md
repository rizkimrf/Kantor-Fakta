# Video panjang dengan Blender (Bos 14 Des 2026 23.48; gaya & alur gratis Bos 15 Des 00.31–00.34)

**Gaya:** ilustrasi lukis gelap semi-realis (bukan kartun). **Biaya: nol** — gambar dari Stable Diffusion gratis (`sd/`), render Blender di laptop.

## Gambar gratis (Stable Diffusion)
- **Colab (disarankan, GPU gratis):** buka `sd/Radio_Kentongan_Gambar.ipynb` di https://colab.research.google.com (File › Upload notebook), Runtime › T4 GPU, jalankan sel 1–4, unggah `sd_paket.zip` dari kantor, unduh `hasil.zip`, kirim ke chat Ken.
- **Laptop (tanpa NVIDIA, lambat ±1–3 mnt/gambar):** seret folder video ke `sd\buat-gambar-laptop.bat`, lalu `sd\kirim-gambar.bat`.
- Model: SDXL 1.0 + LCM-LoRA (Open RAIL++-M), IP-Adapter (Apache-2.0), rembg (MIT) — boleh untuk YouTube komersial.


**Pembagian kerja**
| Di mana | Siapa | Apa | Biaya |
|---|---|---|---|
| Cloud | Rudi + Laras → Bos | usulan judul video panjang (cerita BERBEDA dari Shorts) | token kecil |
| Cloud | Putri, Ken | naskah ±12–20 mnt + `cek_standar.py` | token sedang |
| Cloud | Kiki | suara ElevenLabs (`scripts/suara.py`), gambar lapisan `gambar/*.png`, `panjang.json`, lalu `python scripts/siapkan_paket_panjang.py antrean/<folder>` | kredit ElevenLabs ±1.000 huruf ≈ 500 kredit (15 mnt ≈ 13.000 huruf ≈ ±6.500 kredit) |
| **Laptop Bos** | Blender | merakit adegan 2,5D + merender `final_panjang.mp4` | **tanpa token Claude** |
| Cloud | Dimas | QC dari gambar uji + potongan video yang Bos kirim | token kecil |

## Sekali saja di laptop
1. Pasang Blender 4.2 LTS atau lebih baru: buka Terminal → `winget install BlenderFoundation.Blender`
   (atau unduh di https://www.blender.org/download/lts/).
2. Ambil kantor terbaru: di folder kantor jalankan `git pull` (atau unduh ZIP repo dari GitHub).
3. Klik dua kali **`blender\uji-blender.bat`**. Hasilnya `blender\_uji\final_panjang.mp4` (12 detik). Isinya harus tampak: hujan, rumah, sosok, kedip lampu, kilat, subtitle, suara ketukan.
   Bila ada tulisan `[peringatan]` atau error, kirim tangkapan layar jendela hitamnya ke Ken. Tanpa itu, Ken tidak tahu versi Blender Bos bermasalah di mana.

## Setiap video panjang
1. `git pull` → folder `antrean\<tanggal>_<kode>\paket\` sudah berisi `paket.json`, `campuran.mp3`, `subtitle.srt`, `sampul.jpg`.
2. Seret folder `paket` itu ke **`blender\render-panjang.bat`**.
   - Langkah 1 membuat 3 gambar uji (`cek_*.png`). Kalau ada yang aneh, tutup jendela (Ctrl+C) lalu kabari Ken.
   - Langkah 2 merender penuh. Perkiraan waktu: laptop biasa ±0,1–0,4 detik per frame, jadi 15 menit video (27.000 frame) ≈ 45 menit–3 jam. Laptop jangan sleep.
3. Unggah `final_panjang.mp4`, pasang `sampul.jpg` sebagai thumbnail, dan unggah `subtitle.srt` di YouTube Studio › Subtitel.

RAM kecil atau render terputus? Render per bagian lewat Terminal di folder `blender`:
`"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" -b -P bangun_video.py -- "<folder paket>" --dari 0 --sampai 450`
lalu `--dari 450 --sampai 900`, dan seterusnya. Gabungkan dengan ffmpeg concat.
Ingin mengubah manual (geser lapisan, warna): tambahkan `--simpan`, lalu buka `proyek.blend` di Blender.

## Format `panjang.json` (ditulis Kiki di folder antrean, di cloud)
```json
{
 "judul": "…", "playlist": "satu-kasus", "fps": 30, "penutup": 4,
 "warna": {"noir": true, "vinyet": 0.45},
 "subtitle_bakar": true,
 "nama_tamu": {"tamu_tua": "Kakek Sanip"},
 "bab": [{"baris": 0, "teks": "MALAM PERTAMA"}],
 "bidikan": [
  {"baris": 0, "kamera": "dorong", "hujan": 0.7, "transisi": "pudar",
   "lapisan": [{"file": "gambar/teras_latar.png", "jarak": 12},
               {"file": "gambar/kakek.png", "jarak": 5, "tinggi": 0.75, "x": 0.2, "y": -0.1},
               {"file": "gambar/tiang_depan.png", "jarak": 3, "tinggi": 1.2, "x": -0.42}]},
  {"baris": 4, "kata": 3, "kamera": "guncang", "gambar": "gambar/jendela.png", "lampu": "kedip"},
  {"baris": 9, "kamera": "geser_kanan", "gambar": "gambar/sungai.png", "padam": {"baris": 10, "kata": 2}},
  {"baris": 30, "kamera": "tarik", "gambar": "gambar/studio.png", "hangat": true}
 ],
 "efek": [{"jenis": "ketuk", "baris": 0, "n": 3, "geser": -1.5},
          {"jenis": "puncak", "baris": 4, "kata": 3},
          {"jenis": "jeda", "baris": 8, "dur": 0.8, "geser": -0.8},
          {"jenis": "guntur", "baris": 12}, {"jenis": "derit", "baris": 15}],
 "sampul": {"gambar": "gambar/teras_latar.png", "teks": "KAKEK ITU|*KEMBALI*"}
}
```
- **bidikan** mulai tepat di kata `{baris, kata}` (potong keras DNA) dan berakhir saat bidikan berikutnya mulai.
- **kamera**: `dorong` · `tarik` · `geser_kiri` · `geser_kanan` · `naik` · `guncang` (sentakan meluruh) · `diam` · `napas` (bawaan, dorong sangat pelan). `kuat` = besarnya gerak (bawaan 1).
- **lapisan**: `jarak` = jauh dari kamera (latar 10–14, tokoh 4–6, benda depan 2–3). Makin dekat, makin besar paralaksnya. Lapisan pertama `isi: "penuh"` (menutup layar). Lapisan lain ukuran `tinggi` (bagian dari tinggi layar) dengan posisi `x`/`y` (−0,5…0,5). PNG transparan untuk tokoh/benda.
- **cahaya**: `lampu` `kedip`/`redup`, `padam` (detik atau `{baris,kata}`), `terang`, `kilat` (atau efek `guntur` → kilat otomatis), `hujan` 0–1, `hangat: true` = warna asli (tanpa noir).
- **transisi**: `potong` (bawaan) atau `pudar` (celup hitam 0,35 dtk). Akhir video otomatis pudar ke hitam.
- **efek** suara (dicampur di cloud): `puncak`, `jeda`, `guntur`, `ketuk`, `derit`.
- Gambar 16:9 lebar 1920 px cukup; pakai ulang gambar antar-bidikan (hemat RAM laptop).

## Tokoh berakting, teks layar, pratinjau (15 Des)
- Lapisan tokoh di `panjang.json`: `{"tokoh": "ratih", "ekspresi": [[0, "tenang"], [{"baris": 6, "kata": 2}, "takut"]], "jarak": 7, "tinggi": 1.55, "x": 0, "y": -0.33}`.
  Kode tokoh: ratih, dodi, nek, upik, tamu_tua, tamu_pria, tamu_anak. Ekspresi: tenang, senyum, takut, kaget. Gerak bibir otomatis dari suara asli, kedip & napas otomatis.
- `judul_awal`: "BARIS|BARIS *AMBER*" (sama persis dengan teks sampul, tampil penuh sejak bingkai 0). `bab`: [{"baris": n, "teks": "BAB 2|JUDUL BAB"}]. Subtitle & end screen 20 dtk dibuat otomatis sebagai gambar (huruf persis di semua versi Blender).
- QC sebelum Bos render: `python scripts/pratinjau_paket.py antrean/<folder>/paket` → `pratinjau.mp4` 720p (tiruan cepat mesin Blender) + `cek_mulus.py`.
- Standar & rubrik viral: `panduan/standar-video-panjang.md`. Prototipe 30 dtk: `blender/prototipe/buat_prototipe.py`.

## Gerbang mutu (tetap wajib)
Naskah `cek_standar.py` LULUS → cek naskah Ken → paket → Bos render → Dimas QC (gambar uji + video) → Bos setujui → unggah.
Video panjang maks 1 per minggu, ceritanya beda dari Shorts (Bos 14 Des 01.06).
