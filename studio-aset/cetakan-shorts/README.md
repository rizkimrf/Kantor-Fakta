# Cetakan Shorts — "Tiap kalimat harus kelihatan."

Cetakan TETAP untuk semua Shorts (HEMAT KUOTA Bos 30 Nov). Diekstrak dari dua video yang lulus cek_mulus + QC:
S-1 eskalator (format A) dan B4-02 cegukan (format B, Tebe + Nadia). **Jangan menulis ulang mesin**; perbaikan dilakukan di
`cetakan.js` dan otomatis berlaku untuk video berikutnya.

| File | Isi |
|---|---|
| `video.html` | kerangka siap salin: blok TETAP + blok **ISI 0–7** (contoh: set jalan raya + palang gerbang, format B, Tebe + Nadia) |
| `cetakan.js` | modul `CS`: waktu dari `waktu_kata.json`, `tebeDi`/`nadiaDi` (+ `helm`, `ngadu`, `nadiaBicara`), kamera `dunia`, set umum `duniaJalan`, `chip`, `header` (kata kunci besar), `grup`+`subtitle` (zona aman, baris Nadia berwarna lain), `efek` kata komik, watermark, `pasang` (render + outro ikon YouTube + "Ternyata Begitu" + `#sampul`) |
| `sampul.py` | tangkap `video.html#sampul` → `thumbnail.png` |

## Cara pakai (≤ 10 langkah)
1. Pastikan `audio/narasi.mp3` + `audio/waktu_kata.json` sudah ada (`python scripts/suara.py antrean/<folder>`).
2. Salin: `cp studio-aset/cetakan-shorts/video.html antrean/<folder>/visual/video.html`.
3. Benda topik baru → `studio-aset/aset-<topik>.js` (gaya datar, tanpa tulisan/merek, fungsi murni `t`), muat di **ISI 0** SETELAH `aset-set.js` (aset-set menimpa `window.ASET`; file topik pakai `root.ASET = root.ASET || {}`). Catat di `panduan/katalog-aset.md`. Pakai ulang dulu yang ada (mis. `aset-cegukan.js`: `kartu`, `pembaca` kartu; `aset-set.js`: `mobil`, `tiangListrik`, `langit`, `bukit`).
4. **ISI 1–3**: nama musik, tema warna (beda dari 2 video terakhir), kunci waktu `kX=M(n)` / `IK('kata')`, titik potong babak `Bn=cel(n)`.
5. **ISI 4**: satu fungsi `setBn(T)` per babak → `CS.dunia(isi, kamera, warnaLatar)`; Tebe `CS.tebeDi(AT(T),x,yKaki,w,{topi})`, Nadia `CS.nadiaDi(e,x,yKaki,w,{e2,k,bicara:CS.nadiaBicara(T)})` (hanya saat kalimatnya; "yakin/katanya" → "kaget/malu" saat dibantah, pakai `CS.ngadu`). Jalan/gerbang tol: `CS.duniaJalan(T,{P,laju,belakang,depan})`. Isi `BABAK` (`dorong`/`geser`/`silang`, d 0,5).
6. **ISI 5**: `CHIP` (KATANYA/TERNYATA atau MASALAH/SOLUSI), `HDR` kata kunci besar, `GRUP` (`tekan` = kata yang disorot, `ganti` = ejaan layar), `KATA` efek komik. **ISI 6**: `window.EFEK` (4–6 SFX dari `aset/sfx/`). **ISI 7**: `sampul()`.
7. Uji cepat tiap transisi: `python scripts/render_html.py antrean/<folder> --mulai <t-1> --durasi 3 --skala 0.5` → lihat frame `visual/uji.mp4` (galat JS tercetak "! galat JavaScript").
8. Render penuh: `python scripts/render_html.py antrean/<folder>` → `final.mp4` (≤ 18 MB).
9. Sampul: `python studio-aset/cetakan-shorts/sampul.py antrean/<folder>` → `thumbnail.png` (setelah langkah 8, karena render menimpa thumbnail dengan frame 0).
10. `/usr/bin/python3 scripts/cek_mulus.py antrean/<folder>` + `/usr/bin/python3 scripts/cek_video.py antrean/<folder>` (python di `/usr/bin` yang punya numpy) → LULUS, lihat `_kerja/cek_transisi.jpg` & `cek_zona_aman.jpg`. Perbaikan kemulusan maks 2 putaran; lewat itu laporkan.

## Uji cetakan (setelah mengubah `cetakan.js`)
Buat folder scratch berisi `audio/` (salinan audio video lama) + `visual/video.html` (salinan cetakan), lalu
`render_html.py <scratch> --mulai 0.01 --durasi 10 --skala 0.5` dan `cek_mulus.py <scratch> <scratch>/visual/uji.mp4`.
Jangan commit mp4 uji. Uji 1 Des 2026 (audio eskalator, 10 dtk): render tanpa galat JS, cek_mulus LULUS, sampul OK.
