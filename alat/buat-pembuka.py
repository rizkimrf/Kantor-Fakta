"""Render video pembuka Radio Kentongan "Siaran Pertama" (9:16) dengan gerak mulut mengikuti suara.
Masukan : <folder>/naskah_suara.txt, <folder>/audio/narasi.mp3, <folder>/audio/waktu_kata.json (hasil scripts/suara.py)
Keluaran: <folder>/final.mp4, <folder>/thumbnail.png
Pemakaian: python alat/buat-pembuka.py antrean/2026-12-08_rk-00-siaran-pertama  [--cek 3.0 12.5 ...]
Butuh: playwright + chromium, ffmpeg, numpy, scipy.
"""
import base64, json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf

R = Path(__file__).resolve().parents[1]
FOLDER = Path(sys.argv[1]).resolve()
CEK = [float(x) for x in sys.argv[sys.argv.index("--cek") + 1:]] if "--cek" in sys.argv else []
FPS, SR = 30, 44100
KONF = json.loads((R / "data/suara_tokoh.json").read_text())
ALIAS = sorted(KONF["alias"].items(), key=lambda x: -len(x[0]))

# ---------- 1. baris naskah -> potongan suara ----------
baris = []
for b in (FOLDER / "naskah_suara.txt").read_text().splitlines():
    if not b.strip(): continue
    siapa, isi = KONF["bawaan"], b.strip()
    for a, kode in ALIAS:
        m = re.match(rf"\s*{re.escape(a)}\s*:\s*(.*)", b, re.I)
        if m: siapa, isi = kode, m.group(1).strip(); break
    bersih = re.sub(r"\[[^\]]*\]", "", isi).split()
    baris.append({"siapa": siapa, "kata": bersih})
kata = json.loads((FOLDER / "audio/waktu_kata.json").read_text())["kata"]
total_kata = sum(len(b["kata"]) for b in baris)
if len(kata) != total_kata:
    print(f"PERINGATAN: jumlah kata audio {len(kata)} != naskah {total_kata}; dipetakan proporsional")
i = 0
for b in baris:
    n = len(b["kata"])
    if len(kata) == total_kata:
        ws = kata[i:i + n]
    else:
        a0 = round(i * len(kata) / total_kata); a1 = max(a0 + 1, round((i + n) * len(kata) / total_kata)); ws = kata[a0:a1]
    b["src0"], b["src1"] = ws[0]["mulai"], ws[-1]["selesai"]
    b["kata_waktu"] = [(w["mulai"] - ws[0]["mulai"], w["selesai"] - ws[0]["mulai"]) for w in ws]
    i += n
# batas potong: tengah celah antar baris (supaya napas/tag tidak terpotong)
for k, b in enumerate(baris):
    lo = (baris[k - 1]["src1"] + b["src0"]) / 2 if k else max(0, b["src0"] - .15)
    b["cut0"] = max(lo, b["src0"] - .35)
    hi = (b["src1"] + baris[k + 1]["src0"]) / 2 if k + 1 < len(baris) else b["src1"] + .4
    b["cut1"] = min(hi, b["src1"] + .45)

# ---------- 2. linimasa adegan ----------
# (jeda sebelum baris, adegan, ekspresi tokoh yang bicara)
RENCANA = [
    (1.6, "lebar"), (0.35, "dodi"), (1.9, "ratih"), (0.7, "ratih"), (0.45, "penelepon"), (0.35, "ratih"),
    (1.15, "penelepon"), (3.0, "nek"), (0.25, "upik"), (0.3, "nek"), (2.6, "dodimerah"), (0.25, "dodimerah"), (1.2, "ratihmerah"),
]
assert len(RENCANA) == len(baris), (len(RENCANA), len(baris))
t = 0.0
for b, (jeda, adegan) in zip(baris, RENCANA):
    t += jeda
    b["adegan"] = adegan
    b["t0"] = t - (b["src0"] - b["cut0"])           # waktu mulai potongan di video
    b["mulai"] = t                                    # waktu kata pertama
    b["t1"] = b["t0"] + (b["cut1"] - b["cut0"])
    t = b["mulai"] + (b["src1"] - b["src0"])
# momen-momen
EV = {}
EV["dering"] = baris[2]["mulai"] - 1.75
EV["angkat"] = baris[3]["mulai"] - 0.55
EV["tutup"] = baris[6]["t1"] + 0.15
EV["pintu"] = EV["tutup"] + 0.95
EV["kursi0"] = baris[9]["t1"] + 0.05
EV["onair"] = baris[10]["mulai"] - 0.5
EV["kursi1"] = EV["onair"]
EV["akhir_suara"] = baris[12]["t1"]
EV["hitam"] = EV["akhir_suara"] + 0.5
EV["ketuk"] = [EV["hitam"] + 0.45 + k * 0.42 for k in range(4)]
EV["judul"] = EV["ketuk"][-1] + 0.5
EV["gelas"] = EV["judul"] + 3.2
DUR = EV["gelas"] + 1.4
print(f"durasi {DUR:.1f} dtk", {k: (round(v,2) if not isinstance(v,list) else v) for k,v in EV.items()})

# adegan aktif per rentang waktu (nama, mulai, selesai)
_b = lambda k: baris[k]["t0"] - 0.05
_titik = [("lebar", 0), ("dodi", _b(1)), ("telepon", EV["dering"]), ("ratih", _b(2)), ("penelepon", _b(4)), ("ratih", _b(5)),
          ("penelepon", _b(6)), ("pintu", EV["tutup"] + 0.9), ("nek", _b(7)), ("upik", _b(8)), ("nek", _b(9)),
          ("kursi", EV["kursi0"]), ("dodimerah", EV["onair"]), ("ratihmerah", _b(12)), ("akhir", EV["hitam"])]
SEG = [(n, a_, _titik[i + 1][1] if i + 1 < len(_titik) else DUR + 1) for i, (n, a_) in enumerate(_titik)]

# ---------- 3. amplitudo per frame (gerak mulut) ----------
tmp = Path(tempfile.mkdtemp())
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(FOLDER / "audio/narasi.mp3"), "-ac", "1", "-ar", str(SR), str(tmp / "n.wav")], check=True)
_, suara = wf.read(tmp / "n.wav"); suara = suara.astype(np.float32) / 32768
NF = int(DUR * FPS)
mulut = [{"s": None, "v": 0} for _ in range(NF)]
for k, b in enumerate(baris):
    seg = suara[int(b["cut0"] * SR):int(b["cut1"] * SR)]
    win = SR // FPS
    rms = np.array([np.sqrt(np.mean(seg[j:j + win] ** 2) + 1e-12) for j in range(0, max(1, len(seg) - win), win)])
    ref = np.percentile(rms, 90) if len(rms) else 1
    for j, r in enumerate(rms):
        f = int(round((b["t0"]) * FPS)) + j
        if 0 <= f < NF:
            x = r / ref
            mulut[f] = {"s": b["siapa"], "v": 2 if x > .62 else 1 if x > .28 else 0, "a": float(min(1.2, x))}
# teks layar per kata
CAP = []
WARNA = {"ratih": "#E8913A", "dodi": "#8FC4E8", "nek": "#C9A24A", "upik": "#FF6B7A", "penelepon": "#D7263D"}
NAMA = {"ratih": "RATIH", "dodi": "DODI", "nek": "NEK IJAH", "upik": "UPIK", "penelepon": "PENELEPON"}
GAYA = ["bisik", "bisik", "", "", "telp", "", "telp", "", "", "", "teriak", "", "bisik"]
for k, b in enumerate(baris):
    CAP.append({"a": b["mulai"] - .05, "b": b["mulai"] + (b["src1"] - b["src0"]) + .55, "nama": NAMA[b["siapa"]], "warna": WARNA[b["siapa"]],
                "gaya": GAYA[k], "kata": b["kata"], "w": [round(b["mulai"] + x[0], 3) for x in b["kata_waktu"]]})
if baris[0]["siapa"] == "ratih": CAP[0]["nama"] = "RATIH"

# ---------- 4. audio akhir: suara + efek ----------
N = int(DUR * SR); tt = np.arange(N) / SR; rng = np.random.default_rng(13)
def bp(x, lo, hi): b_, a_ = sg.butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return sg.lfilter(b_, a_, x)
def lp(x, f): b_, a_ = sg.butter(2, f / (SR / 2)); return sg.lfilter(b_, a_, x)
def env(a, b, fi=.05, fo=.1): return np.clip((tt - a) / fi, 0, 1) * np.clip((b - tt) / fo, 0, 1)
fx = np.zeros(N); vo = np.zeros(N)
def add(buf, x, start, g=1.0):
    i0 = int(start * SR); n = min(len(x), N - i0)
    if n > 0 and i0 >= 0: buf[i0:i0 + n] += x[:n] * g
nz = rng.standard_normal(N)
# latar (hujan, jam, angin, dengung, drone) dari scripts/suasana.py — desis radio tipis saja (Bos 5 Des)
# dering telepon putar
ring = (np.sin(2 * np.pi * 900 * tt) + .6 * np.sin(2 * np.pi * 1350 * tt)) * (np.sin(2 * np.pi * 22 * tt) > 0)
d0 = EV["dering"]; fx += bp(ring, 500, 4000) * 0.07 * (env(d0, d0 + .7, .01, .03) + env(d0 + 1.0, EV["angkat"] - .05, .01, .02))
def klik(g=1.0, f=2500):
    n = int(.08 * SR); x = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 300, f) * np.exp(-x / .012) + np.sin(2 * np.pi * 180 * x) * np.exp(-x / .02)) * g
add(fx, klik(.9), EV["angkat"]); add(fx, klik(1.0), EV["tutup"])
fx += bp(nz, 400, 3500) * 0.035 * env(EV["tutup"] + .05, EV["tutup"] + .7, .02, .25)
# pintu berderit
p0 = EV["pintu"]; n = int(1.1 * SR); x = np.arange(n) / SR
f = 380 + 160 * np.sin(2 * np.pi * 1.2 * x) + 60 * np.sin(2 * np.pi * 7 * x)
creak = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * x)))
add(fx, bp(creak, 300, 2500) * np.hanning(n) * 0.09, p0)
# kursi berputar (decit pelan)
k0 = EV["kursi0"]; n = int((EV["kursi1"] - k0) * SR); x = np.arange(n) / SR
sq = np.sin(2 * np.pi * np.cumsum(900 + 200 * np.sin(2 * np.pi * .8 * x)) / SR) * (np.sin(2 * np.pi * .8 * x) > .6)
add(fx, bp(sq, 600, 3000) * 0.05 * np.hanning(n), k0)
# ON AIR menyala: klak + dentum
n = int(1.5 * SR); x = np.arange(n) / SR
add(fx, klik(1.2, 5000), EV["onair"])
add(fx, bp(rng.standard_normal(n), 100, 1200) * np.exp(-x / .1) * .35, EV["onair"] + .02)
# kentongan 4 ketukan
def tok(g=1.0):
    n = int(.6 * SR); x = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 520 * x) * np.exp(-x / .1) + .5 * np.sin(2 * np.pi * 1180 * x) * np.exp(-x / .05) + .25 * np.sin(2 * np.pi * 1870 * x) * np.exp(-x / .03))
    return (s + bp(rng.standard_normal(n), 1500, 5000) * np.exp(-x / .006) * .6) * g
for j, kt in enumerate(EV["ketuk"]): add(fx, tok(.75 if j < 3 else .6), kt)
# whoosh pindah adegan
for s_ in SEG[1:]:
    add(fx, bp(rng.standard_normal(int(.22 * SR)), 500, 6000) * np.hanning(int(.22 * SR)) * .025, s_[1] - .11)
# suara tokoh di panggung stereo + latar per playlist
sys.path.insert(0, str(R)); from scripts.suasana import Suasana
PLAYLIST = json.loads((FOLDER / "status.json").read_text()).get("playlist", "pendengar-terakhir")
sua = Suasana(DUR, PLAYLIST, seed=11)
for b in baris:
    seg = suara[int(b["cut0"] * SR):int(b["cut1"] * SR)].astype(np.float64)
    fade = min(len(seg) // 4, int(.03 * SR))
    if fade: seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    sua.suara(seg, b["t0"], b["siapa"])
    if b["siapa"] == "penelepon": sua.penelepon(b["t0"] - .15, b["t1"] + .1)
sua.vo += np.stack([fx, fx], 1)                      # efek kejadian (dering, pintu, kursi, ON AIR, kentongan)
sua.puncak(EV["onair"])                              # latar ditarik turun + detak jantung sebelum ON AIR menyala
sua.jeda(baris[12]["t0"] - 1.1, baris[12]["t1"], sisa=.45)
sua.jeda(DUR - 1.3, DUR + 2, sisa=0.2)
mix = sua.campur()
wf.write(tmp / "mix.wav", SR, (mix * 32767).astype(np.int16))
if "--audio-saja" in sys.argv:   # pakai gambar final.mp4 yang sudah ada, ganti suaranya saja
    lama = FOLDER / "final.mp4"; baru = tmp / "final.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(lama), "-i", str(tmp / "mix.wav"), "-map", "0:v", "-map", "1:a",
                    "-af", "acompressor=threshold=-20dB:ratio=3:attack=10:release=200,loudnorm=I=-14:TP=-1.5:LRA=7",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(baru)], check=True)
    import shutil; shutil.move(str(baru), str(lama)); print("suara diganti:", lama); sys.exit()

# ---------- 5. halaman animasi ----------
JS = (R / "studio-aset/tokoh-kentongan.js").read_text() + (R / "studio-aset/tokoh-kentongan-alt.js").read_text()
F = lambda n: "data:font/ttf;base64," + base64.b64encode(Path(n).read_bytes()).decode()
GF = "/usr/share/fonts/truetype/google-fonts/"
FONTS = f"""@font-face{{font-family:P;src:url({F(GF+'Poppins-Bold.ttf')})}}@font-face{{font-family:PI;src:url({F(GF+'Poppins-BoldItalic.ttf')})}}
@font-face{{font-family:L;src:url({F(GF+'Lora-Variable.ttf')})}}@font-face{{font-family:M;src:url({F('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')})}}"""
DATA = json.dumps({"seg": SEG, "cap": CAP, "mulut": mulut, "ev": EV, "dur": DUR, "baris": [{"s": b["siapa"], "t0": b["t0"], "t1": b["t1"]} for b in baris]})
HTML = (R / "alat/pembuka.html").read_text().replace("/*FONTS*/", FONTS).replace("/*JS*/", JS).replace("/*DATA*/", "const D=" + DATA + ";")
(tmp / "p.html").write_text(HTML)
from playwright.sync_api import sync_playwright
fr = tmp / "f"; fr.mkdir()
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
    err = []; pg.on("pageerror", lambda e: err.append(str(e)))
    pg.goto("file://" + str(tmp / "p.html")); pg.wait_for_timeout(400)
    if CEK:
        out = FOLDER / "cek"; out.mkdir(exist_ok=True)
        for c in CEK:
            pg.evaluate(f"render({c})"); pg.screenshot(path=str(out / f"cek_{c:05.2f}.jpg"), type="jpeg", quality=85)
        print("error halaman:", err); br.close(); sys.exit()
    for f in range(NF):
        pg.evaluate(f"render({f / FPS})"); pg.screenshot(path=str(fr / f"f{f:05d}.jpg"), type="jpeg", quality=90)
    pg.evaluate(f"render({EV['onair'] + 1.2}, 'sampul')"); pg.screenshot(path=str(FOLDER / "thumbnail.png"))
    print("error halaman:", err); br.close()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fr / "f%05d.jpg"), "-i", str(tmp / "mix.wav"),
                "-af", "acompressor=threshold=-20dB:ratio=3:attack=10:release=200,loudnorm=I=-14:TP=-1.5:LRA=7",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                "-shortest", "-movflags", "+faststart", str(FOLDER / "final.mp4")], check=True)
print("selesai:", FOLDER / "final.mp4")
