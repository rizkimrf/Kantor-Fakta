"""PRATINJAU CLOUD paket video panjang (Kiki & Dimas, 15 Des 2026 — v2).
Membaca paket.json yang SAMA dengan blender/bangun_video.py dan memakai rumus gerak yang SAMA (blender/gerak.py):
lapisan berjarak + paralaks, kamera (jalur, guncang, genggam), kedip lentera/padam/kilat rata, hujan turun, noir, vinyet,
tirai pudar, kabut + sinar lampu (perkiraan), fokus kamera (perkiraan), butir film, tokoh lukisan hidup (jalan, goyang,
kepala miring, napas), benda berayun, overlay teks, suara. Hasil 1280x720 untuk ditinjau Bos & Dimas sebelum render Blender.
Pemakaian: python scripts/pratinjau_paket.py <folder_paket> [--cek 3 12 25] [--bersih]  -> <folder_paket>/pratinjau.mp4
"""
import json, math, subprocess, sys
from pathlib import Path
import cv2, numpy as np

R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "blender"))
from gerak import Rencana, lebar_di, MARGIN, LENSA, SENSOR  # noqa: E402

PK = Path(sys.argv[1]).resolve(); P = json.loads((PK / "paket.json").read_text())
CEK = [float(x) for x in sys.argv[sys.argv.index("--cek") + 1:] if not x.startswith("--")] if "--cek" in sys.argv else []
BERSIH = "--bersih" in sys.argv   # tanpa teks/overlay: bahan sampul = bingkai 0 yang sama persis
RC = Rencana(P); FPS, NF, ASPEK = RC.FPS, RC.NF, RC.ASPEK; WARNA = RC.WARNA; BID = RC.BID
LB = P.get("ukuran", [1920, 1080])[0]; OW, OH = 1280, 720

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

GRID = {}
def boneka(a, B, kepala, napas):
    """Tiru shader boneka Blender: kepala miring di poros leher + dada mengembang."""
    if abs(kepala) < 1e-3 and abs(napas) < 1e-5: return a
    h, w = a.shape[:2]; k = (id(a), w, h)
    if k not in GRID:
        yy_, xx_ = np.mgrid[0:h, 0:w].astype(np.float32); GRID[k] = (xx_ / w, 1 - yy_ / h)
    u, v = GRID[k]; vn, vp, px, asp = 1 - float(B.get("leher", .2)), 1 - float(B.get("pinggang", .5)), float(B.get("x", .5)), w / h
    wh = np.clip((v - (vn - .035)) / .07, 0, 1); wh = wh * wh * (3 - 2 * wh)
    ang = -math.radians(kepala) * wh; c, s = np.cos(ang), np.sin(ang)
    du, dv = (u - px) * asp, v - vn
    u1 = (du * c - dv * s) / asp + px; v1 = du * s + dv * c + vn
    wb = np.clip((v1 - vp) / max(.05, vn - vp), 0, 1); v2 = (v1 - vp) / (1 + napas * wb) + vp
    return cv2.remap(a, (u1 * w).astype(np.float32), ((1 - v2) * h).astype(np.float32), cv2.INTER_LINEAR,
                     borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

def ayun_fn(A):
    fa = RC.fr(A["mulai"])
    return lambda f: RC.ayun(A, (f - fa) / FPS) if 0 <= f - fa < int(FPS * 2.6) else 0.0

for i, b in enumerate(BID):
    X = i * 400.0; lap = []
    for j, L in enumerate(b["lapisan"]):
        d = float(L.get("jarak", 10 - 2 * j)); W = lebar_di(d); H = W * ASPEK
        if "sprite" in L:   # tokoh kartun lama (sprite) tetap didukung
            S = L["sprite"]; jad = sorted([RC.fr(t), k] for t, k in S["jadwal"]); kd = S["keadaan"]
            c = img(next(iter(kd.values())), 1500); ia = c.shape[0] / c.shape[1]; h = H * float(L.get("tinggi", .8)); w = h / ia
            def pilih(f, jad=jad, kd=kd):
                k = jad[0][1]
                for ff, kk in jad:
                    if ff <= f: k = kk
                    else: break
                return img(kd.get(k, next(iter(kd.values()))), 1500)
            lap.append(dict(z=d - j * 1e-3, x=X + W * float(L.get("x", 0)), y=H * float(L.get("y", 0)), w=w, h=h, W=W, H=H, gb=pilih, L=L, ay=None))
        else:
            a = img(L["file"], 1600 if L.get("boneka") else 2400); ia = a.shape[0] / a.shape[1]
            if L.get("isi", "penuh" if j == 0 else "asli") == "penuh": w = max(W * MARGIN, H * MARGIN / ia); h = w * ia
            else: h = H * float(L.get("tinggi", .8)); w = h / ia
            lap.append(dict(z=d - j * 1e-3, x=X + W * float(L.get("x", 0)), y=H * float(L.get("y", 0)), w=w, h=h, W=W, H=H,
                            gb=(lambda f, a=a: a), L=L, ay=ayun_fn(L["ayun"]) if L.get("ayun") else None))
    b["_lap"] = sorted(lap, key=lambda x: -x["z"]); b["_fokus"] = RC.fokus(i)

def tempel(dst, src, M, alfa_kali=1.0, blur=0.0):
    war = cv2.warpAffine(src, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    if blur >= 1: k = int(blur) * 2 + 1; war = cv2.GaussianBlur(war, (k, k), 0)
    a = war[:, :, 3:4].astype(np.float32) * (alfa_kali / 255.0)
    if not a.any(): return
    np.multiply(dst, 1 - a, out=dst); dst += war[:, :, :3].astype(np.float32) / 255.0 * a

def coc_px(dist, fokus, fst):
    """Jari-jari kabur (px keluaran) lensa 50 mm pada jarak dist bila fokus di 'fokus'."""
    f = LENSA / 1000; c = (f * f / (fst * max(.1, fokus - f))) * abs(dist - fokus) / max(.1, dist)
    return c * 1000 / SENSOR * OW / 2

rr = np.random.default_rng(7); hj = np.zeros((512, 256, 4), np.uint8)
for _ in range(260):
    x0, y0, pj, al = rr.integers(256), rr.integers(512), rr.integers(18, 46), rr.uniform(.18, .45)
    for s in range(pj): hj[(y0 + s) % 512, x0] = (242, 217, 204, int(255 * al * (1 - s / pj)))
yy, xx = np.mgrid[0:OH, 0:OW]
VIN = np.clip((np.hypot((xx / OW - .5) * 1.25, yy / OH - .5) - .32) * 2.2, 0, 1)[:, :, None].astype(np.float32) * float(WARNA.get("vinyet", .45))
HJ = np.tile(hj, (3, 4, 1)); HJ = cv2.resize(HJ, (OW, int(OW * HJ.shape[0] / HJ.shape[1]))); HJ_PER = HJ.shape[0] // 3   # satu periode tekstur
KABUT_W = np.float32((.70, .62, .55))   # BGR kebiruan
BUTIR = float(P.get("butir", .06))

OV = []
for o in P.get("overlay", []):
    a = img(o["file"]); sk = float(o.get("skala", a.shape[1] / LB)); w = sk * OW; s = w / a.shape[1]
    cx = OW / 2 + float(o.get("x", 0)) * OW; cy = OH / 2 - float(o.get("y", 0)) * OH
    OV.append((RC.fr(o["mulai"]), RC.fr(o["selesai"]), int(FPS * float(o.get("pudar", 0))), o.get("masuk") is not False, o.get("keluar") is not False, a,
               np.float32([[s, 0, cx - a.shape[1] * s / 2], [0, s, cy - a.shape[0] * s / 2]])))

def gambar(f):
    i = RC.bidikan_ke(f); b = BID[i]
    cx, cy, cz = RC.kamera(f); can = np.zeros((OH, OW, 3), np.float32); kb = RC.kabut(f); fok, fst = b["_fokus"]
    for Lp in b["_lap"]:
        dist = cz + Lp["z"]; ppu = OW / lebar_di(dist); L = Lp["L"]; a = Lp["gb"](f)
        dx, dy, putar, kepala, napas = RC.gerak_lapisan(L, f)
        if L.get("boneka"): a = boneka(a, L["boneka"], kepala, napas)
        w, h = Lp["w"], Lp["h"]; s = w * ppu / a.shape[1]
        sx = OW / 2 + (Lp["x"] + dx * Lp["W"] - cx) * ppu; sy = OH / 2 - (Lp["y"] + dy * Lp["H"] - cy) * ppu
        M = np.float32([[s, 0, sx - w * ppu / 2], [0, s, sy - h * ppu / 2]])
        rot, piv = 0.0, None
        if Lp["ay"]:
            rot = Lp["ay"](f); px, py = L["ayun"].get("poros", [.5, 0]); piv = (sx - w * ppu / 2 + px * w * ppu, sy - h * ppu / 2 + py * h * ppu)
        elif putar: rot = putar; piv = (sx, sy + h * ppu / 2)     # poros di kaki
        if rot and piv:
            Rm = cv2.getRotationMatrix2D(piv, rot, 1.0); M = (np.vstack([Rm, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2].astype(np.float32)
        tempel(can, a, M, blur=coc_px(dist, fok, fst))
        if kb > 0:   # kabut: makin jauh makin tertutup warna kabut
            fog = (1 - math.exp(-.035 * kb * max(0, dist) * 1.6)) * .55
            can[:] = can * (1 - fog) + KABUT_W * fog * .35
    if WARNA.get("noir") and not b.get("hangat"):
        hsv = cv2.cvtColor(can, cv2.COLOR_BGR2HSV); hsv[:, :, 1] *= float(WARNA.get("saturasi", .6)); hsv[:, :, 2] *= float(WARNA.get("terang", .93))
        can = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR) * np.float32(tuple(WARNA.get("dingin", (.86, .92, 1.0)))[::-1])
    can *= RC.cahaya(i, f)
    sn = b.get("sinar")
    if sn and kb > 0:   # sinar lampu di kabut (perkiraan): kerucut cahaya hangat ke bawah
        d = float(sn.get("jarak", 10)); ppu = OW / lebar_di(cz + d)
        lx = OW / 2 + (i * 400.0 + lebar_di(d) * float(sn.get("x", 0)) - cx) * ppu; ly = OH / 2 - (lebar_di(d) * ASPEK * float(sn.get("y", .3)) - cy) * ppu
        dyv = np.clip((yy - ly) / OH, 0, 1); lebar = 40 + dyv * OH * .55
        kerucut = np.clip(1 - np.abs(xx - lx) / lebar, 0, 1) * (yy > ly) * np.exp(-dyv * 1.4)
        glow = np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * 60 ** 2))
        can += (kerucut * .22 + glow * .35)[:, :, None].astype(np.float32) * np.float32((.42, .72, 1.0)) * kb * RC.cahaya(i, f)
    kh = RC.hujan(f)
    if kh > 0:
        off = HJ_PER - 1 - int((f / FPS) * 2.6 / 1.6 * HJ_PER) % HJ_PER   # hujan TURUN (2,6 periode UV/dtk dibagi skala 1,6)
        band = HJ[off:off + OH]
        a = band[:, :, 3:4].astype(np.float32) / 255 * kh; can = can * (1 - a) + band[:, :, :3].astype(np.float32) / 255 * a
    can *= (1 - VIN); can *= (1 - RC.tirai(f))
    k = RC.kilat(f)
    if k > 0: can = can * (1 - k) + k
    if BUTIR > 0:
        g = np.random.default_rng(f).normal(0, 1, (OH // 2, OW // 2)).astype(np.float32)
        can += cv2.resize(g, (OW, OH), interpolation=cv2.INTER_NEAREST)[:, :, None] * (BUTIR * .12)
    if BERSIH: return (np.clip(can, 0, 1) * 255).astype(np.uint8)
    for a0, z0, pd, masuk, keluar, a, M in OV:
        if a0 <= f < z0:
            k = 1.0 if not pd else min(1, (f - a0) / pd if masuk else 1, (z0 - f) / pd if keluar else 1)
            tempel(can, a, M, max(0.0, k))
    return (np.clip(can, 0, 1) * 255).astype(np.uint8)

if CEK:
    for t in CEK: cv2.imwrite(str(PK / (f"bersih_{t:05.1f}.png" if BERSIH else f"pratinjau_{t:05.1f}.jpg")), gambar(RC.fr(t)), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("[ok] bingkai uji"); sys.exit()
aud = next((PK / a["file"] for a in P.get("audio", []) if (PK / a["file"]).exists()), None)
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-"]
cmd += (["-i", str(aud), "-c:a", "aac", "-b:a", "160k", "-shortest"] if aud else []) + ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", str(PK / "pratinjau.mp4")]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for f in range(1, NF + 1):
    pr.stdin.write(gambar(f).tobytes())
    if f % 150 == 0: print(f"  {f}/{NF}", flush=True)
pr.stdin.close(); pr.wait(); print(f"[ok] {PK / 'pratinjau.mp4'}")
