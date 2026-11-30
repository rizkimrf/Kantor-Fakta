"""Kiki (30 Nov 2026) — render VIDEO PANJANG 16:9 per bab, lalu gabung TANPA sendat.

Cara kerja (aman untuk 3–4 editor paralel):
  1. Setiap potongan = rentang waktu global [a, b) dari visual/video.html (satu render(T) global yang memuat semua bab).
     Potongan dirender VIDEO SAJA dengan setelan identik (render_html.setelan_panjang: crf 22, 30 fps CFR, GOP tetap 60,
     tanpa scene-cut) → visual/bab_NN.mp4 + visual/bab_NN.json (catatan mulai/frame).
  2. --gabung: periksa semua potongan ada, bersambung, jumlah frame cocok → concat demuxer -c copy (tanpa encode ulang)
     → audio UTUH dirakit sekali (narasi + musik + SFX seluruh durasi, loudnorm −14 LUFS, AAC 48 kHz) → mux → final.mp4 (faststart).

Batas potongan diambil dari window.BAB_RENDER di halaman: [{n: 0, a: 0}, {n: 1, a: 30}, ...] (detik mulai video, n = nomor potongan),
dibulatkan ke kelipatan 2 dtk (= keyframe GOP 60) supaya sambungan tidak dobel/hilang frame. Potongan terakhir berakhir di window.DURASI.
Tanpa BAB_RENDER → potongan tiap 60 dtk.

Pemakaian:
  python scripts/rakit_panjang.py antrean/<folder> --daftar                 # lihat tabel potongan + status file
  python scripts/rakit_panjang.py antrean/<folder> --bagian 3               # render potongan 3 saja → visual/bab_03.mp4
  python scripts/rakit_panjang.py antrean/<folder> --bagian 1,2 --pekerja 2 # beberapa potongan berurutan, 2 pekerja Chromium
  python scripts/rakit_panjang.py antrean/<folder> --bagian semua
  python scripts/rakit_panjang.py antrean/<folder> --gabung                 # → final.mp4 (lalu: python scripts/cek_mulus.py antrean/<folder>)
Bila satu bab berubah: render ulang bab itu saja (--bagian N), lalu --gabung lagi dan cek_mulus ulang.
"""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_html as R  # noqa: E402

ROOT = R.ROOT
FPS = 30


def info_halaman(folder: Path, html: Path, thumb=None) -> dict:
    kerja = Path(tempfile.mkdtemp(prefix="info_", dir=str(folder / "visual")))
    tmp = R.siapkan_html(html)
    try:
        return R.jalankan_pekerja({"url": tmp.as_uri(), "fps": FPS, "skala": 1, "mulai": 0, "fonts": R.FONTS, "ffmpeg": shutil.which("ffmpeg"),
                                   "info": str(kerja / "info.json"), "lebar": True, "hanyaInfo": True, "thumbnail": thumb, "potongan": [], "frame": 0}, kerja)
    finally:
        tmp.unlink(missing_ok=True); shutil.rmtree(kerja, ignore_errors=True)


def tabel_potongan(info: dict, folder: Path, html: Path):
    awalan = "" if html.stem == "video" else f"{html.stem}_"  # html lain (mis. uji.html) → uji_bab_NN.mp4, tidak menimpa bab asli
    if not info.get("durasi"):
        nar = folder / "audio/narasi.mp3"
        if not nar.exists():
            raise SystemExit("window.DURASI belum diisi dan audio/narasi.mp3 belum ada.")
        info["durasi"] = R.durasi_media(nar) + 1.5
    total = round(float(info["durasi"]) * FPS)
    bab = info.get("bab") or [{"n": i, "a": a} for i, a in enumerate(range(0, int(total / FPS), 60))]
    pot = []
    for b in sorted(bab, key=lambda x: float(x["a"])):
        f0 = round(float(b["a"]) / 2) * 2 * FPS  # kelipatan 2 dtk = awal GOP
        if pot and f0 <= pot[-1]["f0"]:
            raise SystemExit(f"BAB_RENDER: potongan {b['n']} terlalu dekat dengan sebelumnya (setelah dibulatkan ke 2 dtk)")
        if f0 >= total:
            raise SystemExit(f"BAB_RENDER: potongan {b['n']} mulai {b['a']} dtk melewati DURASI")
        pot.append({"n": int(b["n"]), "f0": f0})
    if pot[0]["f0"] != 0:
        raise SystemExit("BAB_RENDER: potongan pertama harus mulai di 0")
    for i, p in enumerate(pot):
        p["f1"] = pot[i + 1]["f0"] if i + 1 < len(pot) else total
        p["frame"] = p["f1"] - p["f0"]
        p["file"] = html.parent / f"{awalan}bab_{p['n']:02d}.mp4"
    return pot, total


def jumlah_frame(p: Path) -> int:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    return int(r.stdout.strip() or 0)


def sidik_sumber(folder: Path, html: Path) -> str:
    """Sidik HTML + semua js di visual/ (untuk menandai potongan yang sudah usang)."""
    h = hashlib.sha256()
    for f in [html, *sorted((folder / "visual").glob("*.js"))]:
        h.update(f.name.encode()); h.update(f.read_bytes())
    return h.hexdigest()[:12]


def render_bagian(folder: Path, html: Path, p: dict, pekerja: int, crf: int):
    mulai, dur = p["f0"] / FPS, p["frame"] / FPS
    print(f"== potongan {p['n']:02d}: {mulai:.2f}–{p['f1'] / FPS:.2f} dtk ({p['frame']} frame) → {p['file'].name}")
    tmp_out = p["file"].with_suffix(".tmp.mp4")
    t0 = time.time()
    cmd = [sys.executable, str(ROOT / "scripts/render_html.py"), str(folder), "--html", str(html), "--lebar", "--video-saja", "--tanpa-sampul",
           "--mulai", f"{mulai:.4f}", "--durasi", f"{dur:.4f}", "--pekerja", str(pekerja), "--crf", str(crf), "--keluar", str(tmp_out)]
    if subprocess.run(cmd).returncode != 0:
        raise SystemExit(f"Render potongan {p['n']} gagal.")
    n = jumlah_frame(tmp_out)
    if n != p["frame"]:
        raise SystemExit(f"Potongan {p['n']}: {n} frame, seharusnya {p['frame']} — tidak disimpan")
    tmp_out.replace(p["file"])
    p["file"].with_suffix(".json").write_text(json.dumps({"n": p["n"], "f0": p["f0"], "frame": p["frame"], "crf": crf, "sumber": sidik_sumber(folder, html),
                                                          "detik_render": round(time.time() - t0, 1), "waktu": time.strftime("%Y-%m-%dT%H:%M:%S")}), encoding="utf-8")


def gabung(folder: Path, html: Path, pot, total, info, musik_arg, musik_vol, tanpa_sfx, keluar=None):
    salah = []
    sidik = sidik_sumber(folder, html)
    for p in pot:
        if not p["file"].exists():
            salah.append(f"bab_{p['n']:02d}.mp4 belum ada"); continue
        cat = json.loads(p["file"].with_suffix(".json").read_text(encoding="utf-8")) if p["file"].with_suffix(".json").exists() else {}
        if cat.get("f0") != p["f0"] or cat.get("frame") != p["frame"]:
            salah.append(f"bab_{p['n']:02d}.mp4 dirender untuk rentang lama (f0 {cat.get('f0')}, {cat.get('frame')} frame; sekarang {p['f0']}, {p['frame']})")
        elif cat.get("sumber") != sidik:
            print(f"  ! bab_{p['n']:02d}.mp4 dirender sebelum HTML/js terakhir berubah — pastikan bab itu memang tidak terpengaruh")
    if salah:
        raise SystemExit("Belum bisa digabung:\n - " + "\n - ".join(salah) + "\nRender ulang: --bagian <n>")
    kerja = Path(tempfile.mkdtemp(prefix="gabung_", dir=str(folder / "visual")))
    try:
        daftar = kerja / "daftar.txt"
        daftar.write_text("".join(f"file '{p['file']}'\n" for p in pot), encoding="utf-8")
        vid = kerja / "video.mp4"
        R.jalan(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(daftar), "-c", "copy", "-video_track_timescale", "15360", str(vid)])
        n = jumlah_frame(vid)
        if n != total:
            raise SystemExit(f"Gabungan {n} frame, seharusnya {total} — ada frame hilang/dobel")
        D = total / FPS
        efek = None if tanpa_sfx else info.get("efek")
        if not tanpa_sfx and (folder / "visual/efek.json").exists():
            efek = json.loads((folder / "visual/efek.json").read_text(encoding="utf-8"))
        musik = R.pilih_musik(musik_arg or info.get("musik"))
        audio = R.rakit_audio(folder, kerja, D, 0.0, efek, musik, musik_vol, info.get("jeda"))  # SATU audio utuh
        out = Path(keluar).resolve() if keluar else folder / "final.mp4"
        R.jalan(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vid), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c", "copy",
                 "-t", f"{D:.4f}", "-movflags", "+faststart", str(out)])
        mb = out.stat().st_size / 1e6
        print(f"Selesai: {out} | {D:.2f} dtk | {total} frame | {mb:.1f} MB ({mb / (D / 60):.1f} MB/menit) | musik: {musik.name if musik else '-'} | efek: {len(efek or [])}")
        print("Sambungan potongan (cek 10 dtk di tiap titik): " + ", ".join(f"{p['f0'] / FPS:.0f} dtk" for p in pot[1:]))
        print(f"Lanjut: python scripts/cek_mulus.py {folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder}" + (f" {out}" if keluar else ""))
    finally:
        shutil.rmtree(kerja, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--html", default=None)
    ap.add_argument("--daftar", action="store_true")
    ap.add_argument("--bagian", default=None, help="nomor potongan: 3 | 1,2 | semua")
    ap.add_argument("--gabung", action="store_true")
    ap.add_argument("--pekerja", type=int, default=4)
    ap.add_argument("--crf", type=int, default=22)
    ap.add_argument("--musik", default=None)
    ap.add_argument("--musik-vol", type=float, default=0.14)
    ap.add_argument("--tanpa-sfx", action="store_true")
    ap.add_argument("--keluar", default=None, help="file hasil gabung (bawaan final.mp4)")
    a = ap.parse_args()
    folder = Path(a.folder).resolve()
    html = Path(a.html).resolve() if a.html else folder / "visual/video.html"
    if not html.exists():
        raise SystemExit(f"HTML tidak ditemukan: {html}")
    thumb = str(folder / "thumbnail.png") if a.gabung and not a.keluar and not (folder / "thumbnail.png").exists() else None
    info = info_halaman(folder, html, thumb)
    pot, total = tabel_potongan(info, folder, html)
    if a.daftar or not (a.bagian or a.gabung):
        print(f"Durasi {total / FPS:.2f} dtk ({total} frame), {len(pot)} potongan:")
        for p in pot:
            ada = f"ada ({jumlah_frame(p['file'])} frame)" if p["file"].exists() else "belum"
            print(f"  {p['n']:>2}: {p['f0'] / FPS:7.2f} – {p['f1'] / FPS:7.2f} dtk  {p['frame']:>5} frame  {p['file'].name}: {ada}")
    if a.bagian:
        pilih = [p["n"] for p in pot] if a.bagian == "semua" else [int(x) for x in a.bagian.split(",")]
        peta = {p["n"]: p for p in pot}
        for n in pilih:
            if n not in peta:
                raise SystemExit(f"Potongan {n} tidak ada di BAB_RENDER ({sorted(peta)})")
            render_bagian(folder, html, peta[n], a.pekerja, a.crf)
    if a.gabung:
        gabung(folder, html, pot, total, info, a.musik, a.musik_vol, a.tanpa_sfx, a.keluar)


if __name__ == "__main__":
    main()
