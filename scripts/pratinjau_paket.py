"""PRATINJAU CLOUD paket video panjang (Kiki & Dimas, 15 Des 2026).
Membaca paket.json yang SAMA dengan blender/bangun_video.py dan meniru perhitungannya (lapisan berjarak + paralaks,
gerak kamera, guncang, kedip/padam/kilat, hujan, noir, vinyet, tirai pudar, tokoh berakting, overlay teks, suara)
supaya Bos & Dimas bisa meninjau di HP sebelum render akhir Blender di laptop. Hasil 1280x720 (pratinjau, bukan final).
Pemakaian: python scripts/pratinjau_paket.py <folder_paket> [--cek 3 12 25]  -> <folder_paket>/pratinjau.mp4
"""
import json, math, random, subprocess, sys
from pathlib import Path
import cv2, numpy as np

PK = Path(sys.argv[1]).resolve(); P = json.loads((PK / "paket.json").read_text())
CEK = [float(x) for x in sys.argv[sys.argv.index("--cek") + 1:] if not x.startswith("--")] if "--cek" in sys.argv else []
BERSIH = "--bersih" in sys.argv   # tanpa teks/overlay: bahan sampul = bingkai 0 yang sama persis
FPS = int(P.get("fps", 30)); LB, TG = P.get("ukuran", [1920, 1080]); ASPEK = TG / LB
OW, OH = 1280, 720; KS = OW / LB                     # skala keluaran pratinjau
LENSA, SENSOR, MARGIN = 50.0, 36.0, 1.22
def fr(t): return 1 + int(round(float(t) * FPS))
DUR = float(P["durasi"]); NF = fr(DUR)
WARNA = {"noir": True, "vinyet": .45, **P.get("warna", {})}
def lebar_di(d): return d * SENSOR / LENSA

CACHE = {}
def img(rel, maks=None):
    k = (rel, maks)
    if k not in CACHE:
        a = cv2.imread(str((PK / rel).resolve()), cv2.IMREAD_UNCHANGED)
        if a is None: sys.exit(f"gambar tidak ada: {rel}")
        if a.ndim == 2: a = cv2.cvtColor(a, cv2.COLOR_GRAY2BGRA)
        if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
        if maks and max(a.shape[:2]) > maks:
            s = maks / max(a.shape[:2]); a = cv2.resize(a, (int(a.shape[1] * s), int(a.shape[0] * s)), interpolation=cv2.INTER_AREA)
        CACHE[k] = a
    return CACHE[k]

# ---------- tiru bangun_video.py: kamera, cahaya, tirai, hujan
rnd = random.Random(1013)
BID = sorted(P["bidikan"], key=lambda b: b["mulai"])
for i, b in enumerate(BID):
    b["_f0"] = fr(b["mulai"]); b["_f1"] = fr(BID[i + 1]["mulai"]) if i + 1 < len(BID) else NF + 1
    if isinstance(b.get("gambar"), str) and not b.get("lapisan"): b["lapisan"] = [{"file": b["gambar"], "jarak": 10, "isi": "penuh"}]
KAM = {}; TIRAI = {1: 0.0}; HUJAN = []; KILAT = {1: 0.0}
for i, b in enumerate(BID):
    f0, f1 = b["_f0"], b["_f1"]; X = i * 400.0; kuat = float(b.get("kuat", 1.0)); k = b.get("kamera", "napas"); n = f1 - f0
    awal, akhir = [X, 0, 0], [X, 0, 0]
    if k == "dorong": akhir[2] = -1.1 * kuat
    elif k == "tarik": awal[2] = -1.1 * kuat
    elif k == "napas": akhir[2] = -.3 * kuat
    elif k in ("geser_kiri", "geser_kanan", "geser"):
        s = (.55 if k != "geser_kiri" else -.55) * kuat; awal[0] -= s / 2; akhir[0] += s / 2
    elif k == "naik": awal[1] -= .3 * kuat; akhir[1] += .3 * kuat
    elif k == "guncang": akhir[2] = -.4 * kuat
    KAM[f0] = tuple(awal)
    if k == "guncang":
        for s in range(2, min(n - 1, int(FPS * 2.2)), 2):
            u = s / max(n - 1, 1); a = .09 * kuat * math.exp(-s / (FPS * .7))
            KAM[f0 + s] = (awal[0] + (1 if (s // 2) % 2 else -1) * a * rnd.uniform(.6, 1), awal[1] + (1 if (s // 4) % 2 else -1) * a * rnd.uniform(.4, .7), awal[2] + (akhir[2] - awal[2]) * u)
    KAM[max(f0, f1 - 1)] = tuple(akhir)
    dasar = float(b.get("terang", 1.0)) * (.72 if b.get("lampu") == "redup" else 1.0); C = {f0: dasar, max(f0, f1 - 1): dasar}
    if b.get("lampu") == "kedip":
        f = f0 + int(FPS * rnd.uniform(.6, 1.4))
        while f < f1 - 22:
            C.update({f - 1: dasar, f + 4: dasar * .55, f + 8: dasar * .8, f + 12: dasar * .5, f + 20: dasar}); f += int(FPS * rnd.uniform(2.4, 4.5))
    if b.get("padam") is not None:
        fp = fr(b["padam"]); C.update({fp: dasar, fp + int(FPS * .4): dasar * .25, max(fp + int(FPS * .4), f1 - 1): dasar * .25})
    for t in b.get("kilat", []):
        fk = fr(t); C.update({fk - 1: dasar, fk: dasar * 1.25, fk + 9: dasar}); KILAT.update({fk - 1: 0.0, fk: .55, fk + 2: .3, fk + 9: 0.0})
    b["_c"] = sorted(C.items())
    if b.get("transisi") == "pudar":
        h = int(FPS * .35)
        TIRAI.update({max(1, f0 - h): 0.0, f0: .88, f0 + h: 0.0} if f0 > 1 else {1: .88, 1 + 2 * h: 0.0})
    HUJAN.append((f0, float(b.get("hujan", 0))))
if P.get("pudar_akhir"): TIRAI.update({max(1, NF - FPS): 0.0, NF: 1.0})
KK = sorted(KAM.items()); TK = sorted(TIRAI.items()); KL = sorted(KILAT.items())
def interp(keys, f): return float(np.interp(f, [k for k, _ in keys], [v for _, v in keys]))
def kamera(f): return tuple(float(np.interp(f, [k for k, _ in KK], [v[j] for _, v in KK])) for j in range(3))

# lapisan dunia per bidikan: (z, cx, cy, w, h, fungsi_gambar(f))
for i, b in enumerate(BID):
    X = i * 400.0; lap = []
    for j, L in enumerate(b["lapisan"]):
        d = float(L.get("jarak", 10 - 2 * j)); W = lebar_di(d); H = W * ASPEK
        if "sprite" in L:
            S = L["sprite"]; jad = sorted([fr(t), k] for t, k in S["jadwal"]); kd = S["keadaan"]
            c = img(next(iter(kd.values())), 1500); ia = c.shape[0] / c.shape[1]; h = H * float(L.get("tinggi", .8)); w = h / ia
            def pilih(f, jad=jad, kd=kd):
                k = jad[0][1]
                for ff, kk in jad:
                    if ff <= f: k = kk
                    else: break
                return img(kd.get(k, next(iter(kd.values()))), 1500)
            lap.append((d - j * 1e-3, X + W * float(L.get("x", 0)), H * float(L.get("y", 0)), w, h, pilih, None))
        else:
            a = img(L["file"], 2400); ia = a.shape[0] / a.shape[1]
            if L.get("isi", "penuh" if j == 0 else "asli") == "penuh": w = max(W * MARGIN, H * MARGIN / ia); h = w * ia
            else: h = H * float(L.get("tinggi", .8)); w = h / ia
            ay = None
            if L.get("ayun"):
                A = L["ayun"]; fa = fr(A["mulai"]); px, py = A.get("poros", [.5, 0]); deg = A.get("derajat", 3)
                def ay(f, fa=fa, deg=deg):
                    u = (f - fa) / FPS
                    return 0.0 if u < 0 or u > 2.6 else deg * math.exp(-u / .9) * math.sin(2 * math.pi * 1.6 * u)
                ay = (ay, px, py)
            lap.append((d - j * 1e-3, X + W * float(L.get("x", 0)), H * float(L.get("y", 0)), w, h, lambda f, a=a: a, ay))
    b["_lap"] = sorted(lap, key=lambda x: -x[0])

def tempel(dst, src, M, alfa_kali=1.0):
    """src BGRA ditempel ke dst BGR (float32 0..1) dengan matriks afin M (2x3)."""
    war = cv2.warpAffine(src, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = war[:, :, 3:4].astype(np.float32) * (alfa_kali / 255.0)
    if not a.any(): return
    np.multiply(dst, 1 - a, out=dst); dst += war[:, :, :3].astype(np.float32) / 255.0 * a

# hujan & vinyet
rr = random.Random(7); hj = np.zeros((512, 256, 4), np.uint8)
for _ in range(260):
    x0, y0, pj, al = rr.randrange(256), rr.randrange(512), rr.randrange(18, 46), rr.uniform(.18, .45)
    for s in range(pj): hj[(y0 + s) % 512, x0] = (242, 217, 204, int(255 * al * (1 - s / pj)))
yy, xx = np.mgrid[0:OH, 0:OW]
VIN = np.clip((np.hypot((xx / OW - .5) * 1.25, yy / OH - .5) - .32) * 2.2, 0, 1)[:, :, None].astype(np.float32) * float(WARNA.get("vinyet", .45))
HJ = np.tile(hj, (2, 4, 1)); HJ = cv2.resize(HJ, (OW, int(OW * HJ.shape[0] / HJ.shape[1])))

OV = []
for o in P.get("overlay", []):
    a = img(o["file"]); sk = float(o.get("skala", a.shape[1] / LB)); w = sk * OW; s = w / a.shape[1]
    cx = OW / 2 + float(o.get("x", 0)) * OW; cy = OH / 2 - float(o.get("y", 0)) * OH
    OV.append((fr(o["mulai"]), fr(o["selesai"]), int(FPS * float(o.get("pudar", 0))), o.get("masuk") is not False, o.get("keluar") is not False, a,
               np.float32([[s, 0, cx - a.shape[1] * s / 2], [0, s, cy - a.shape[0] * s / 2]])))

def gambar(f):
    b = next(x for x in BID if x["_f0"] <= f < x["_f1"]) if f < NF + 1 else BID[-1]
    cx, cy, cz = kamera(f); can = np.zeros((OH, OW, 3), np.float32)
    for z, lx, ly, w, h, gb, ay in b["_lap"]:
        dist = cz + z; ppu = OW / lebar_di(dist); a = gb(f)
        s = w * ppu / a.shape[1]; sx = OW / 2 + (lx - cx) * ppu; sy = OH / 2 - (ly - cy) * ppu
        M = np.float32([[s, 0, sx - w * ppu / 2], [0, s, sy - h * ppu / 2]])
        if ay and ay[0](f):
            px, py = sx - w * ppu / 2 + ay[1] * w * ppu, sy - h * ppu / 2 + ay[2] * h * ppu
            R = cv2.getRotationMatrix2D((px, py), ay[0](f), 1.0); M = (np.vstack([R, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
        tempel(can, a, M)
    if WARNA.get("noir") and not b.get("hangat"):
        hsv = cv2.cvtColor(can, cv2.COLOR_BGR2HSV); hsv[:, :, 1] *= float(WARNA.get("saturasi", .6)); hsv[:, :, 2] *= float(WARNA.get("terang", .93))
        can = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR) * np.float32(tuple(WARNA.get("dingin", (.86, .92, 1.0)))[::-1])
    can *= interp(b["_c"], f)
    kh = [v for ff, v in HUJAN if ff <= f]; kh = kh[-1] if kh else 0
    if kh > 0:
        off = (HJ.shape[0] // 2) - 1 - int((f / FPS) * 2.6 / 1.6 * HJ.shape[0] / 2.2) % (HJ.shape[0] // 2)   # 15 Des: hujan TURUN
        band = HJ[off:off + OH] if off + OH <= HJ.shape[0] else np.vstack([HJ[off:], HJ[:OH - (HJ.shape[0] - off)]])
        a = band[:, :, 3:4].astype(np.float32) / 255 * kh; can = can * (1 - a) + band[:, :, :3].astype(np.float32) / 255 * a
    can *= (1 - VIN); t = interp(TK, f); can *= (1 - t)
    k = interp(KL, f)
    if k > 0: can = can * (1 - k) + k
    if BERSIH: return (np.clip(can, 0, 1) * 255).astype(np.uint8)
    for a0, z0, pd, masuk, keluar, a, M in OV:
        if a0 <= f < z0:
            k = 1.0 if not pd else min(1, (f - a0) / pd if masuk else 1, (z0 - f) / pd if keluar else 1)
            tempel(can, a, M, max(0.0, k))
    return (np.clip(can, 0, 1) * 255).astype(np.uint8)

if CEK:
    for t in CEK: cv2.imwrite(str(PK / (f"bersih_{t:05.1f}.png" if BERSIH else f"pratinjau_{t:05.1f}.jpg")), gambar(fr(t)), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("[ok] bingkai uji"); sys.exit()
aud = next((PK / a["file"] for a in P.get("audio", []) if (PK / a["file"]).exists()), None)
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-"]
cmd += (["-i", str(aud), "-c:a", "aac", "-b:a", "160k", "-shortest"] if aud else []) + ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", str(PK / "pratinjau.mp4")]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(1, NF + 1):
    pr.stdin.write(gambar(f).tobytes())
    if f % 150 == 0: print(f"  {f}/{NF}", flush=True)
pr.stdin.close(); pr.wait(); print(f"[ok] {PK / 'pratinjau.mp4'}")
