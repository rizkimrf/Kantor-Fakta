"""PROTOTIPE VIDEO PANJANG 30 detik — gaya ILUSTRASI LUKIS GELAP + Blender (Bos 15 Des 00.31; tanpa biaya apa pun).
Contoh format "Kentongan Titir 01.13" (Bos memilih cerita ini). Tanpa suara narasi (Bos 14 Des 23.57); suasana + efek ada.
Gambar dibuat gratis dengan Stable Diffusion (sd/buat_gambar.py dari antrean/<folder>/gambar.json) di Colab atau laptop.
Versi kartun lama: buat_prototipe_kartun.py (tidak dipakai lagi).
Pemakaian (cloud):
  python blender/prototipe/buat_prototipe.py            # butuh gambar SD di antrean/2026-12-15_prototipe-panjang/gambar/
  python blender/prototipe/buat_prototipe.py --contoh   # gambar pengganti abu-abu (uji alur saja)
  python blender/prototipe/buat_prototipe.py --sd-paket # buat sd_paket.zip untuk diunggah ke Colab
"""
import json, subprocess, sys, tempfile, zipfile
from pathlib import Path
import numpy as np, scipy.io.wavfile as wf
from PIL import Image, ImageDraw, ImageEnhance

R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "scripts"))
from panjang_umum import ekspor, tulis, subtitle_png  # noqa: E402
from suasana import Suasana, SR  # noqa: E402

F = R / "antrean/2026-12-15_prototipe-panjang"; G = F / "gambar"; OUT = F / "paket"
OUT.mkdir(parents=True, exist_ok=True); G.mkdir(exist_ok=True)
SPEC = json.loads((F / "gambar.json").read_text())
DUR = 30.0

if "--sd-paket" in sys.argv:
    with zipfile.ZipFile(F / "sd_paket.zip", "w") as z:
        z.write(F / "gambar.json", "gambar.json"); z.write(R / "sd/buat_gambar.py", "buat_gambar.py")
    print(f"[ok] {F / 'sd_paket.zip'}"); sys.exit()

if "--contoh" in sys.argv:   # gambar pengganti untuk menguji alur (bukan untuk ditonton)
    for g in SPEC["gambar"]:
        f = G / f"{g['nama']}.png"
        if f.exists(): continue
        w, h = g["ukuran"]
        if g["jenis"] == "latar":
            a = np.linspace(30, 90, h)[:, None].repeat(w, 1); im = Image.fromarray(np.dstack([a * .7, a * .85, a]).astype(np.uint8))
            ImageDraw.Draw(im).text((40, 40), g["nama"], fill=(200, 200, 200))
        else:
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = w // 2
            d.ellipse((cx - 90, 80, cx + 90, 300), fill=(180, 160, 140, 255)); d.rectangle((cx - 40, 290, cx + 40, 360), fill=(150, 130, 110, 255))
            d.rounded_rectangle((cx - 190, 350, cx + 190, h - 40), 60, fill=(90, 80, 70, 255))
        im.save(f)

kurang = [g["nama"] for g in SPEC["gambar"] if not (G / f"{g['nama']}.png").exists()]
if kurang: sys.exit(f"Gambar SD belum ada: {', '.join(kurang)}. Buat dengan sd/ (Colab/laptop), atau --contoh untuk uji alur.")


def titik_tubuh(nama):
    """Leher & pinggang otomatis dari potongan alfa: leher = baris tersempit di 10-32% tinggi badan."""
    a = np.array(Image.open(G / f"{nama}.png").convert("RGBA"))[:, :, 3] > 40
    rows = np.where(a.any(1))[0]; top, bot = rows[0], rows[-1]; tinggi = bot - top
    lebar = a.sum(1).astype(float); r0, r1 = top + int(.10 * tinggi), top + int(.32 * tinggi)
    seg = lebar[r0:r1]; seg[seg == 0] = 1e9; leher = r0 + int(np.argmin(seg))
    kol = np.where(a[top:leher].any(0))[0]; cx = (kol.mean() if len(kol) else a.shape[1] / 2) / a.shape[1]
    return {"leher": round(leher / a.shape[0], 3), "pinggang": round((top + .5 * tinggi) / a.shape[0], 3), "x": round(float(cx), 3)}


# ---------- teks layar
SUB = [  # (mulai, selesai, teks, kode) — maks 34 huruf, maks ±17 huruf/dtk, ganti tepat di potongan atau bersambung
    (0.00, 1.95, "Malam itu, kentongan pos ronda", "ratih"), (1.95, 3.40, "berbunyi sendiri.", "ratih"),
    (3.40, 6.00, "Tiga kali. Padahal posnya kosong.", "ratih"),
    (9.20, 10.10, "Selamat malam,", "ratih"), (10.10, 11.60, "Warga Yang Belum Tidur.", "ratih"),
    (11.60, 13.90, "Malam ini Pak Imansyah menelepon.", "ratih"), (13.90, 16.20, "Katanya, posnya tak pernah kosong.", "ratih"),
    (16.50, 18.90, "Tiap malam saya yang jaga, Nak.", "tamu_tua"), (18.90, 21.00, "Tapi malam itu saya demam.", "tamu_tua"),
    (21.00, 22.40, "Saya tidur di rumah.", "tamu_tua"),
    (23.60, 26.60, "Terus... siapa yang memukulnya?", "tamu_tua")]
assert all(len(t) <= 34 and len(t) / (z - a) <= 17.5 for a, z, t, _ in SUB), "subtitle terlalu panjang/cepat"
NAMA = {"tamu_tua": "Pak Imansyah"}
TX = G / "_teks"; TX.mkdir(exist_ok=True)
overlay = []
for k, (a, z, t, kode) in enumerate(SUB):
    subtitle_png(t, TX / f"sub_{k:03d}.png", NAMA.get(kode), kode); overlay.append({"file": f"../gambar/_teks/sub_{k:03d}.png", "mulai": a, "selesai": z, "y": -.385})
tulis(["KENTONGAN", "BERBUNYI", "*SENDIRI*"], TX / "judul.png", (1920, 1080), 132, y=120, x=96, rata="kiri", garis=13, jarak_baris=1.0)
overlay.insert(0, {"file": "../gambar/_teks/judul.png", "mulai": 0, "selesai": 2.7, "pudar": .3, "masuk": False})
tulis(["BAB 1"], TX / "bab_a.png", (900, 90), 40, x=30, rata="kiri", aksen=(215, 38, 61), warna=(255, 181, 71), garis=6, kotak=(4, 9, 12, 150))
tulis(["TITIR PERTAMA"], TX / "bab_b.png", (900, 120), 76, x=30, rata="kiri", garis=9, kotak=(4, 9, 12, 150))
overlay += [{"file": "../gambar/_teks/bab_a.png", "mulai": 8.9, "selesai": 11.6, "pudar": .35, "x": -.215, "y": .33},
            {"file": "../gambar/_teks/bab_b.png", "mulai": 8.9, "selesai": 11.6, "pudar": .35, "x": -.215, "y": .265}]
tulis(["RADIO KENTONGAN · 101,3"], TX / "merek.png", (520, 60), 24, garis=5, warna=(237, 230, 214))
im = Image.open(TX / "merek.png"); im.putalpha(im.split()[3].point(lambda v: v * 140 // 255)); im.save(TX / "merek.png")
overlay.append({"file": "../gambar/_teks/merek.png", "mulai": 3.4, "selesai": 26.6, "x": .385, "y": .445})
if not (TX / "endscreen.png").exists() or not (TX / "logo_kartu.png").exists():
    import base64, io
    lg = Image.open(R / "aset/brand-rk/logo-ikon-1000.png").convert("RGBA").resize((300, 300)); bb = io.BytesIO(); lg.save(bb, "PNG")
    logo = "data:image/png;base64," + base64.b64encode(bb.getvalue()).decode()
    ekspor([("endscreen.png", "SET_PANJANG.endscreen()", 1920, 1080, ""), ("logo_kartu.png", f"SET_PANJANG.logo_kartu('{logo}')", 1920, 1080, "")], TX)
overlay.append({"file": "../gambar/_teks/endscreen.png", "mulai": 26.8, "selesai": DUR, "pudar": .4, "keluar": False})

# ---------- bidikan
L = lambda f, d, **kw: {"file": f"../gambar/{f}.png", "jarak": d, **kw}
def tokoh(nama, d, **kw):
    bon = {**titik_tubuh(nama), **kw.pop("boneka", {})}
    return {"file": f"../gambar/{nama}.png", "jarak": d, "isi": "asli", "boneka": bon, **kw}
bidikan = [
    {"mulai": 0.0, "kamera": "dorong", "kuat": .9, "hujan": .7, "kabut": .7, "sinar": {"x": 0, "y": .1, "jarak": 11, "kuat": 700},
     "ancaman": "sosok sangat tinggi berambut panjang menutup wajah di ujung gang, kepala miring",
     "lapisan": [L("latar_gang", 12, isi="penuh"), tokoh("hantu", 9.5, tinggi=.46, x=.02, y=-.07, boneka={"toleh": [{"mulai": .8, "sudut": -9, "durasi": 2.4}], "napas": 0})]},
    {"mulai": 3.4, "kamera": "guncang", "kuat": .5, "kilat": [4.1], "kabut": .3, "hujan": .4,
     "lapisan": [L("pos_dalam", 12, isi="penuh"), L("kentongan", 6, isi="asli", tinggi=.95, x=0, y=.06, ayun={"mulai": 3.45, "derajat": 5, "poros": [.5, 0]})]},
    {"mulai": 6.0, "kamera": "napas", "transisi": "pudar", "hangat": True, "genggam": 0, "lapisan": [L("_teks/logo_kartu", 10, isi="penuh")]},
    {"mulai": 8.6, "kamera": "geser_kanan", "kuat": .45, "transisi": "pudar", "hangat": True,
     "lapisan": [L("studio", 12, isi="penuh"), tokoh("ratih", 6.5, tinggi=1.0, x=-.06, y=-.1, boneka={"toleh": [{"mulai": 11.0, "sudut": 4, "durasi": 1.6}]})]},
    {"mulai": 13.9, "kamera": "dorong", "kuat": .6, "hangat": True,
     "lapisan": [L("studio", 12, isi="penuh"), tokoh("ratih_cemas", 5.5, tinggi=1.15, x=.04, y=-.12, boneka={"toleh": [{"mulai": 15.0, "sudut": -5, "durasi": 1.2}]})]},
    {"mulai": 16.2, "kamera": "dorong", "kuat": .6, "hujan": .55, "kabut": .35, "lampu": "kedip", "sinar": {"x": .12, "y": .3, "jarak": 12, "kuat": 500},
     "lapisan": [L("teras", 12, isi="penuh"),
                 tokoh("iman", 7, tinggi=.95, x=.12, y=-.06, jalan={"mulai": 16.2, "selesai": 18.2, "dari": .55, "ke": .12},
                       boneka={"toleh": [{"mulai": 20.2, "sudut": -8, "durasi": 1.8}]})]},
    {"mulai": 22.4, "kamera": "tarik", "kuat": .35, "terang": .6, "hujan": .4, "kabut": .3,
     "lapisan": [L("teras", 12, isi="penuh"), tokoh("iman_takut", 5, tinggi=1.15, x=0, y=-.05, boneka={"napas": .014})]},
    {"mulai": 23.6, "kamera": "guncang", "kuat": 1.0, "kilat": [23.62], "padam": 25.6, "terang": .9, "hujan": .3,
     "lapisan": [L("jendela", 12, isi="penuh")]},
    {"mulai": 26.6, "kamera": "napas", "hangat": True, "terang": .5, "genggam": .4, "lapisan": [L("studio", 12, isi="penuh")]},
]
for k, b in enumerate(bidikan): b["selesai"] = bidikan[k + 1]["mulai"] if k + 1 < len(bidikan) else DUR
paket = {"judul": "Prototipe video panjang 30 dtk — ilustrasi lukis gelap (tanpa narasi)", "fps": 30, "ukuran": [1920, 1080], "durasi": DUR,
         "audio": [{"file": "campuran.mp3"}], "warna": {"noir": True, "vinyet": .5, "saturasi": .75, "terang": 1.0}, "butir": .06, "genggam": .025,
         "subtitle_bakar": False, "overlay": overlay, "bidikan": bidikan}
(OUT / "paket.json").write_text(json.dumps(paket, ensure_ascii=False, indent=1), encoding="utf-8")
srt = lambda t: f"00:00:{int(t):02d},{int(round((t % 1) * 1000)):03d}"
(OUT / "subtitle.srt").write_text("\n".join(f"{k + 1}\n{srt(a)} --> {srt(z)}\n{(NAMA.get(kode) + ': ') if kode in NAMA else ''}{t}\n"
                                            for k, (a, z, t, kode) in enumerate(SUB)), encoding="utf-8")

# ---------- audio: suasana + efek, ditakar di bawah calon suara narasi; tanpa bunyi konyol (Bos 15 Des 00.28)
s = Suasana(DUR, playlist="satu-kasus", seed=11)
s.ketuk(3.45, n=3, g=.45)                # kentongan berbunyi sendiri
s.guntur(4.1, .15)
s.ketuk(6.35, n=3, g=.3, jauh=True)      # logo suara kentongan
s.langkah(16.3, n=4, jarak=.5, g=.25)    # langkah di papan teras (ikut gerak jalan)
s.jeda(22.3, 23.6, sisa=.2)              # hening 1,3 dtk (latar tinggal 20%)...
s.puncak(23.6, detak=0)                  # ...lalu satu hantaman
s.jeda(26.4, 30.0, sisa=.35)
mix = (s.latar * s.redam[:, None] + s.fx) * .1
n = int(1.2 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]
mix = (mix / (np.abs(mix).max() + 1e-9) * .89).astype(np.float32)
tmp = Path(tempfile.mkdtemp()); wf.write(tmp / "c.wav", SR, mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "c.wav"), "-af", "loudnorm=I=-18:TP=-1.5", "-ar", "48000", "-b:a", "192k",
                str(OUT / "campuran.mp3")], check=True)

# ---------- sampul 16:9 = bingkai 0 video (tanpa teks) + teks yang sama dengan judul pembuka (janji sampul ditepati)
subprocess.run([sys.executable, str(R / "scripts/pratinjau_paket.py"), str(OUT), "--cek", "0", "--bersih"], check=True, capture_output=True)
c = Image.open(OUT / "bersih_000.0.png").convert("RGB")
c = ImageEnhance.Brightness(c).enhance(1.25); c = ImageEnhance.Contrast(c).enhance(1.1)
gel = Image.linear_gradient("L").rotate(90).resize((1280, 720)).point(lambda v: int(v * .7))
c = Image.composite(Image.new("RGB", (1280, 720)), c, gel).convert("RGBA")
c.alpha_composite(tulis(["KENTONGAN", "BERBUNYI", "*SENDIRI*"], tmp / "t.png", (1280, 720), 88, y=80, x=64, rata="kiri", garis=10, jarak_baris=1.0))
tulis(["RADIO KENTONGAN · 101,3 FM"], tmp / "m.png", (700, 50), 24, x=0, rata="kiri", garis=5, warna=(230, 230, 230))
c.alpha_composite(Image.open(tmp / "m.png"), (64, 630)); c.convert("RGB").save(OUT / "sampul.jpg", quality=93)
(OUT / "bersih_000.0.png").unlink()
print(f"[ok] prototipe: {OUT}")
