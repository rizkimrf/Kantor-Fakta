"""Kiki — SAMPUL DNA cepat (riset sampul 14 Des 2026, dokumen https://claude.ai/artifact/DPdtJqwLxk4MpqnvhPpgVD).

Merender sampul dari `linimasa.json` → "sampul" TANPA merakit suara (beberapa detik per video), lalu mengukur dan
membuat pratinjau beranda YouTube HP (petak 2:3, judul YouTube 2 baris menutup bagian bawah, lencana "Baru").

Pemakaian:
  python scripts/sampul.py antrean/<folder> [antrean/<folder2> ...]          # thumbnail.png + ukuran
  python scripts/sampul.py antrean/<folder> --beranda [--lama <png>]           # + _kerja/beranda.png (lama vs baru)
  python scripts/sampul.py antrean/<f1> antrean/<f2> ... --lembar <keluaran.png> [--lama-dari-git <commit>]

Kolom "sampul" (gaya "dna"):
  adegan, eks, hangat · teks "BARIS SATU|BARIS *DUA*" (2-4 kata; *kata* = amber; | = baris baru)
  kamera {z, x, y} · sorot [x, y, radius, kuat] = cahaya hangat di kejanggalan · y (atas blok teks, bawaan 1000)
  terang, saturasi, kontras, dingin, vinyet, bayang (awal gelap bawah) · ukuran (maks huruf), lebar (maks lebar teks)
Gerbang sampul dicetak di akhir: C1 teks 2-4 kata, C2 blok teks di zona aman y 380-1400, C3 L petak >= 26,
  C4 kontras petak >= 24, C6 putih sungguhan p95 >= 80, C5 judul_awal = teks sampul.
"""
import base64, json, re, subprocess, sys, tempfile
from pathlib import Path

import cv2
import numpy as np

R = Path(__file__).resolve().parents[1]
SINI = R / "studio-aset/cetakan-horor"


def _font(*nama):
    for n in nama:
        for d in (R / "aset/font", Path("/usr/share/fonts/truetype/google-fonts"), Path("/usr/share/fonts/truetype/dejavu")):
            if (d / n).exists():
                return d / n
    raise FileNotFoundError(nama)


def _uri(p):
    return "data:font/ttf;base64," + base64.b64encode(Path(p).read_bytes()).decode()


FONTS = (f"@font-face{{font-family:P;src:url({_uri(_font('Poppins-Bold.ttf'))})}}"
         f"@font-face{{font-family:PI;src:url({_uri(_font('Poppins-BoldItalic.ttf', 'Poppins-Bold.ttf'))});font-style:normal}}"
         f"@font-face{{font-family:L;src:url({_uri(_font('Lora-Bold.ttf', 'Lora-Variable.ttf'))})}}"
         f"@font-face{{font-family:M;src:url({_uri(_font('DejaVuSansMono-Bold.ttf'))})}}")
JS = (R / "studio-aset/tokoh-kentongan.js").read_text() + (R / "studio-aset/tokoh-kentongan-alt.js").read_text() + (R / "studio-aset/cetakan-horor/noir.js").read_text() + "\n" + (R / "studio-aset/cetakan-horor/rumah.js").read_text()  # 19 Des: adegan siluet noir upgrade


def html_sampul(L):
    n = 90
    data = {"seg": [{"a": 0, "b": 9, "n": L["sampul"].get("adegan", "lebar"), "eks": {}, "gerak": "diam", "tr": 0, "hangat": False}], "cap": [], "mulut": [{"s": None, "v": 0}] * n, "ev": {"onair": 0, "dering": [], "jamjalan": None, "jamgetar": None},
            "dur": 3, "teg": [0] * n, "statis": [0] * n, "kilat": [0] * n, "label": "", "tglcap": "", "teks": L.get("teks", {}),
            "sampul": L["sampul"], "label_mulai": 0, "judul_awal": {}, "gaya_sub": "", "gaya_visual": L.get("gaya_visual", "")}
    return (SINI / "cetakan.html").read_text().replace("/*FONTS*/", FONTS).replace("/*JS*/", JS).replace("/*DATA*/", "const D=" + json.dumps(data) + ";")


def ukur(png):
    img = cv2.imread(str(png)); img = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) * 100 / 255
    z = L[37:442]   # petak beranda 2:3 = y 150-1770 dari 1920
    return {"L_petak": round(float(z.mean()), 1), "kontras_petak": round(float(z.std()), 1), "p95": round(float(np.percentile(z, 95)), 1)}


BERANDA = """<!doctype html><html><head><meta charset=utf-8><style>{fonts}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;background:#fff;font-family:P}}
.grid{{display:grid;grid-template-columns:536px 536px;gap:8px;padding:0}} .kol{{position:relative}}
.cap{{font-family:P;font-size:30px;color:#606060;padding:14px 18px 6px;letter-spacing:.02em}}
.petak{{position:relative;width:536px;height:804px;border-radius:26px;overflow:hidden;background:#222}}
.petak img{{position:absolute;left:0;top:-74px;width:536px;height:953px}}
.gr{{position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(0,0,0,.72))}}
.jd{{position:absolute;left:22px;right:22px;bottom:24px;color:#fff;font-family:PM;font-size:31px;line-height:1.27;max-height:79px;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}}
.baru{{position:absolute;left:20px;top:22px;background:#fff;color:#0f0f0f;font-family:PM;font-size:26px;padding:6px 14px;border-radius:999px}}
.titik{{position:absolute;right:26px;top:18px;color:#fff;font-size:40px;letter-spacing:2px}}
</style></head><body>{isi}</body></html>"""


def petak(img_uri, judul, cap):
    return (f"<div class=kol><div class=cap>{cap}</div><div class=petak><img src='{img_uri}'><div class=gr></div>"
            f"<div class=baru>Baru</div><div class=titik>&#8942;</div><div class=jd>{judul}</div></div></div>")


def png_uri(p):
    return "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()


def main(argv):
    folders = [Path(a) for a in argv if not a.startswith("--") and (Path(a) / "linimasa.json").exists()]
    beranda = "--beranda" in argv
    lama_git = argv[argv.index("--lama-dari-git") + 1] if "--lama-dari-git" in argv else None
    lembar = Path(argv[argv.index("--lembar") + 1]) if "--lembar" in argv else None
    from playwright.sync_api import sync_playwright
    import glob
    exe = sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome"))
    tmp = Path(tempfile.mkdtemp())
    pm = _font("Poppins-Medium.ttf", "Poppins-Bold.ttf")
    fonts_b = FONTS + f"@font-face{{font-family:PM;src:url({_uri(pm)})}}"
    pasangan = []
    gagal_total = 0
    with sync_playwright() as p:
        br = p.chromium.launch(**({"executable_path": exe[-1]} if exe else {}))
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for f in folders:
            L = json.loads((f / "linimasa.json").read_text())
            S = L.get("sampul") or {}
            if S.get("gaya") != "dna":
                print(f"{f.name}: sampul belum gaya dna — dilewati"); continue
            err = []
            pg.on("pageerror", lambda e: err.append(str(e)))
            (tmp / "s.html").write_text(html_sampul(L))
            pg.goto("file://" + str(tmp / "s.html")); pg.wait_for_timeout(300)
            pg.evaluate("render(1,'sampul')")
            box = pg.evaluate("(()=>{const b=document.getElementById('sdna');if(!b)return null;const r=b.getBoundingClientRect();return [r.top,r.bottom,r.left,r.right]})()")
            pg.screenshot(path=str(f / "thumbnail.png"))
            m = ukur(f / "thumbnail.png")
            kata = re.findall(r"[\w'’-]+", re.sub(r"[|*]", " ", S.get("teks", "")))
            cek = [("C1 teks sampul 2-4 kata", 2 <= len(kata) <= 4, f"{len(kata)} kata"),
                   ("C2 teks di zona aman beranda (y 380-1400)", bool(box) and box[0] >= 380 and box[1] <= 1400, f"y {box[0]:.0f}-{box[1]:.0f}" if box else "-"),
                   # ambang dari 16 sampul pesaing yang diklik, diukur di potongan beranda 2:3 (median kontras 26,2 · putih p95 83,9 · terang Q1 26,4)
                   ("C3 terang petak >= 26", m["L_petak"] >= 26, f"L {m['L_petak']}"),
                   ("C4 kontras petak >= 24", m["kontras_petak"] >= 24, f"kontras {m['kontras_petak']}"),
                   ("C6 ada putih sungguhan (p95 >= 80)", m["p95"] >= 80, f"p95 {m['p95']}")]
            ja = (L.get("judul_awal") or {}).get("teks")
            if ja is not None:
                cek.append(("C5 judul pembuka video = teks sampul (janji ditepati di detik 0)", re.sub(r"\W", "", ja).lower() == re.sub(r"\W", "", S.get("teks", "")).lower(), f"\"{ja}\""))
            gagal = [c for c in cek if not c[1]]; gagal_total += len(gagal)
            print(f"{f.name}: {'LULUS' if not gagal else 'GAGAL'} · " + " · ".join(f"{'ok' if ok else 'X'} {k.split(' ')[0]} {b}" for k, ok, b in cek) + (f" · error halaman {err}" if err else ""))
            st = json.loads((f / "status.json").read_text()) if (f / "status.json").exists() else {}
            judul = (L.get("judul_beranda") or st.get("judul") or f.name).split(" | ")[0]
            lama = None
            if lama_git:
                rel = (f / "thumbnail.png").resolve().relative_to(R)
                b = subprocess.run(["git", "-C", str(R), "show", f"{lama_git}:{rel}"], capture_output=True).stdout
                if b:
                    lama = tmp / f"lama_{f.name}.png"; lama.write_bytes(b)
            judul_lama = judul
            if lama_git:
                sj = subprocess.run(["git", "-C", str(R), "show", f"{lama_git}:{(f / 'status.json').resolve().relative_to(R)}"], capture_output=True).stdout
                if sj:
                    judul_lama = json.loads(sj).get("judul", judul).split(" | ")[0]
            pasangan.append((f, lama, judul_lama, judul))
        if beranda or lembar:
            isi = ""
            for f, lama, jl, jb in pasangan:
                kiri = petak(png_uri(lama), jl, "SEBELUM") if lama else "<div></div>"
                isi += f"<div class=grid>{kiri}{petak(png_uri(f / 'thumbnail.png'), jb, 'SESUDAH')}</div>"
                if beranda and not lembar:
                    (f / "_kerja").mkdir(exist_ok=True)
                    (tmp / "b.html").write_text(BERANDA.format(fonts=fonts_b, isi=f"<div class=grid>{kiri}{petak(png_uri(f / 'thumbnail.png'), jb, 'SESUDAH')}</div>"))
                    pg.set_viewport_size({"width": 1080, "height": 900}); pg.goto("file://" + str(tmp / "b.html")); pg.wait_for_timeout(200)
                    pg.screenshot(path=str(f / "_kerja/beranda.png"), full_page=True)
                    isi = ""
            if lembar and isi:
                (tmp / "b.html").write_text(BERANDA.format(fonts=fonts_b, isi=isi))
                pg.set_viewport_size({"width": 1080, "height": 900}); pg.goto("file://" + str(tmp / "b.html")); pg.wait_for_timeout(300)
                pg.screenshot(path=str(lembar), full_page=True); print("lembar:", lembar)
        br.close()
    return 1 if gagal_total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
