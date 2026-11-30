"""Kiki & Rudi — UJI SAMPUL (skill dna-channel §3; pengganti "thumbnail detection" dari ebook, Bos 1 Des 2026).

Menaruh sampul kita di tengah sampul video lain (dari radar pola terbaru) dalam tampilan mirip beranda YouTube
di HP & laptop, plus versi kecil & hitam-putih — supaya kelihatan apakah sampul kita MENONJOL atau TENGGELAM.
Label durasi ditaruh di pojok kanan bawah seperti di YouTube: teks/objek penting yang tertutup label itu = pindahkan.
Hanya untuk dilihat tim (tidak diunggah ke mana pun).

Pemakaian: python scripts/uji_sampul.py antrean/<folder> [--sampul file.png] [--radar data/radar/<tgl>.json] [--judul "..."]
Hasil: antrean/<folder>/_kerja/uji_sampul_hp.png · uji_sampul_laptop.png · uji_sampul_kecil.png  → lihat dengan Read.
"""
import argparse, base64, html, io, json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _umum import ROOT

PERIKSA = """CEK (jawab ya/tidak di qc.md / review.md):
1. Di grid HP & laptop, mata langsung berhenti di sampul kita? (kalau mata lewat → ganti KONSEP, bukan warna saja)
2. Ada ≥ 1 pemicu: kontras warna · emosi wajah Tebe/Nadia · hal aneh · pemicu "ini apa?"
3. Teks 2–5 kata, terbaca di versi kecil, tidak tertutup label durasi (kanan bawah)
4. Versi hitam-putih masih jelas mana subjeknya (kontras terang-gelap cukup)
5. Judul + sampul bercerita hal yang sama tapi tidak mengulang kata yang sama
6. Warna dominan beda dari sampul-sampul di sekitarnya"""


def data_uri(p):
    return "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()


def durasi(folder):
    f = folder / "final.mp4"
    if f.exists():
        try:
            d = float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                     capture_output=True, text=True).stdout.strip())
            return f"{int(d) // 60}:{int(d) % 60:02d}"
        except ValueError:
            pass
    return "10:00"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--sampul")
    ap.add_argument("--radar")
    ap.add_argument("--judul")
    a = ap.parse_args()
    folder = Path(a.folder)
    sampul = Path(a.sampul) if a.sampul else folder / "thumbnail.png"
    if not sampul.exists():
        raise SystemExit(f"Sampul tidak ada: {sampul}")
    from PIL import Image, ImageOps
    im = Image.open(sampul)
    tegak = im.height > im.width
    judul = a.judul
    if not judul and (folder / "unggah.json").exists():
        judul = (json.loads((folder / "unggah.json").read_text(encoding="utf-8")).get("youtube") or {}).get("judul")
    judul = judul or folder.name
    radar = Path(a.radar) if a.radar else max((ROOT / "data" / "radar").glob("*.json"), default=None)
    lain = []
    if radar and radar.exists():
        lain = [v for v in json.loads(radar.read_text(encoding="utf-8")).get("video", [])
                if (v.get("tipe") == "shorts") == tegak and v.get("sampul")][:9]
    while len(lain) < 8:
        lain.append({"judul": "(kompetitor — jalankan scripts/radar_pola.py dulu)", "channel": "Channel lain", "views": 0, "sampul": "",
                     "durasi_dtk": 600})
    kita = {"judul": judul, "channel": "Ternyata Begitu", "views": 0, "sampul": data_uri(sampul), "kita": True}

    def kartu(v, lebar):
        dur = "" if tegak else f"<i>{durasi(folder) if v.get('kita') else str(v.get('durasi_dtk', 600) // 60) + ':' + str(v.get('durasi_dtk', 600) % 60).zfill(2)}</i>"
        tanda = " kita" if v.get("kita") else ""
        return (f"<div class='k{tanda}' style='width:{lebar}'><div class=t><img src='{html.escape(v['sampul'])}' "
                f"onerror=\"this.style.visibility='hidden'\">{dur}</div><div class=m><b>{html.escape(v['judul'][:90])}</b>"
                f"<span>{html.escape(v.get('channel', '')[:30])}</span></div></div>")

    gaya = """<style>body{margin:0;background:#0f0f0f;color:#f1f1f1;font:14px Roboto,Arial,sans-serif}
.g{display:flex;flex-wrap:wrap;gap:16px;padding:16px}.k{box-sizing:border-box}.t{position:relative;background:#272727;border-radius:12px;overflow:hidden}
.t img{display:block;width:100%%;aspect-ratio:%s;object-fit:cover}.t i{position:absolute;right:6px;bottom:6px;background:rgba(0,0,0,.8);
font:500 12px Roboto,Arial;padding:1px 4px;border-radius:4px;font-style:normal}.m{padding:8px 2px}.m b{display:-webkit-box;-webkit-line-clamp:2;
-webkit-box-orient:vertical;overflow:hidden;font-weight:500;line-height:1.35}.m span{color:#aaa;font-size:12px}</style>""" % ("9/16" if tegak else "16/9")

    hp_items = [lain[0], kita, lain[1], lain[2]] if not tegak else [lain[0], kita, lain[1], lain[2]]
    hp = gaya + "<div class=g>" + "".join(kartu(v, "calc(50% - 8px)" if tegak else "100%") for v in hp_items) + "</div>"
    lap_items = lain[:5] + [kita] + lain[5:7]
    lap = gaya + "<div class=g>" + "".join(kartu(v, "calc(16.66% - 14px)" if tegak else "calc(25% - 12px)") for v in lap_items) + "</div>"

    kecil_png = io.BytesIO()
    lebar_kecil = (94, 168) if tegak else (168, 94)
    k1 = im.convert("RGB").resize(lebar_kecil if not tegak else (lebar_kecil[0], lebar_kecil[1]))
    k2 = ImageOps.grayscale(k1).convert("RGB")
    papan = Image.new("RGB", (k1.width * 2 + 48, k1.height + 32), (15, 15, 15))
    papan.paste(k1, (16, 16)); papan.paste(k2, (k1.width + 32, 16))
    kerja = folder / "_kerja"; kerja.mkdir(exist_ok=True)
    papan.resize((papan.width * 2, papan.height * 2), Image.NEAREST).save(kerja / "uji_sampul_kecil.png")
    del kecil_png

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        for nama, isi, vw in (("hp", hp, {"width": 412, "height": 915}), ("laptop", lap, {"width": 1366, "height": 768})):
            pg = b.new_page(viewport=vw, device_scale_factor=1)
            pg.set_content("<!doctype html><meta charset=utf-8>" + isi)
            try:
                pg.wait_for_load_state("networkidle", timeout=15000)
            except Exception:
                pass
            pg.screenshot(path=str(kerja / f"uji_sampul_{nama}.png"), full_page=True)
        b.close()
    print(f"Uji sampul ({'Shorts 9:16' if tegak else 'video 16:9'}) — kompetitor dari: {radar.name if radar else 'tidak ada radar'}")
    for n in ("hp", "laptop", "kecil"):
        print(f"  {kerja / f'uji_sampul_{n}.png'}")
    print(PERIKSA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
