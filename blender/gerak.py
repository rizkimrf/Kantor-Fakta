"""RUMUS GERAK BERSAMA video panjang (Ken & Kiki, 15 Des 2026) — dipakai blender/bangun_video.py (Blender, laptop) DAN
scripts/pratinjau_paket.py (cloud), supaya pratinjau dan hasil Blender bergerak persis sama. Tanpa bpy, tanpa numpy.

Semua waktu dalam frame (frame 1 = detik 0). Satuan posisi kamera = satuan dunia Blender; posisi lapisan = pecahan layar.
Prinsip anti-glitch (QC 15 Des): tidak ada gerak bolak-balik yang berhenti mendadak, kilat rata seluruh layar,
kedip lampu seperti nyala lentera (meredup halus), kamera genggam = jumlah gelombang pelan (tidak pernah patah).
"""
import math, random

LENSA, SENSOR, MARGIN = 50.0, 36.0, 1.22


def lebar_di(d): return d * SENSOR / LENSA


def mulus(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def interp(keys, f):
    """keys: [(frame, nilai)] urut; linear di antara, tetap di luar."""
    if not keys: return 0.0
    if f <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if a <= f <= b: return va + (vb - va) * ((f - a) / (b - a) if b > a else 1)
    return keys[-1][1]


class Rencana:
    def __init__(self, P):
        self.P = P; self.FPS = int(P.get("fps", 30)); W, H = P.get("ukuran", [1920, 1080]); self.ASPEK = H / W
        self.NF = self.fr(float(P["durasi"]) if P.get("durasi") else max(b["selesai"] for b in P["bidikan"]))
        self.WARNA = {"noir": True, "vinyet": .45, **P.get("warna", {})}
        self.GENGGAM = float(P.get("genggam", .025))
        rnd = random.Random(1013)
        self.BID = sorted(P["bidikan"], key=lambda b: b["mulai"])
        for i, b in enumerate(self.BID):
            b["_f0"] = self.fr(b["mulai"]); b["_f1"] = self.fr(self.BID[i + 1]["mulai"]) if i + 1 < len(self.BID) else self.NF + 1
            if isinstance(b.get("gambar"), str) and not b.get("lapisan"): b["lapisan"] = [{"file": b["gambar"], "jarak": 10, "isi": "penuh"}]
        self.TIRAI = {1: 0.0}; self.KILAT = {1: 0.0}; self.HUJAN = []; self.KABUT = []
        for i, b in enumerate(self.BID):
            f0, f1 = b["_f0"], b["_f1"]; X = i * 400.0; kuat = float(b.get("kuat", 1.0)); k = b.get("kamera", "napas"); n = f1 - f0
            awal, akhir = [X, 0.0, 0.0], [X, 0.0, 0.0]
            if k == "dorong": akhir[2] = -1.1 * kuat
            elif k == "tarik": awal[2] = -1.1 * kuat
            elif k == "napas": akhir[2] = -.3 * kuat
            elif k in ("geser_kiri", "geser_kanan", "geser"):
                s = (.55 if k != "geser_kiri" else -.55) * kuat; awal[0] -= s / 2; akhir[0] += s / 2
            elif k == "naik": awal[1] -= .3 * kuat; akhir[1] += .3 * kuat
            elif k == "guncang": akhir[2] = -.4 * kuat
            b["_awal"], b["_akhir"] = awal, akhir
            g = []                                   # guncang: sentakan bergantian arah yang meluruh, sampel tiap 2 frame
            if k == "guncang":
                for s in range(2, min(n - 1, int(self.FPS * 2.2)), 2):
                    a = .09 * kuat * math.exp(-s / (self.FPS * .7))
                    g.append((s, (1 if (s // 2) % 2 else -1) * a * rnd.uniform(.6, 1), (1 if (s // 4) % 2 else -1) * a * rnd.uniform(.4, .7)))
            b["_g"] = [(0, 0.0, 0.0)] + g + ([(g[-1][0] + 6, 0.0, 0.0)] if g else [])
            dasar = float(b.get("terang", 1.0)) * (.72 if b.get("lampu") == "redup" else 1.0); C = {f0: dasar, max(f0, f1 - 1): dasar}
            if b.get("lampu") == "kedip":            # nyala lentera: meredup halus, bukan kedip patah
                f = f0 + int(self.FPS * rnd.uniform(.6, 1.4))
                while f < f1 - 22:
                    C.update({f - 1: dasar, f + 4: dasar * .55, f + 8: dasar * .8, f + 12: dasar * .5, f + 20: dasar}); f += int(self.FPS * rnd.uniform(2.4, 4.5))
            if b.get("padam") is not None:
                fp = self.fr(b["padam"]); C.update({fp: dasar, fp + int(self.FPS * .4): dasar * .25, max(fp + int(self.FPS * .4), f1 - 1): dasar * .25})
            for t in b.get("kilat", []):
                fk = self.fr(t); C.update({fk - 1: dasar, fk: dasar * 1.25, fk + 9: dasar})
                self.KILAT.update({fk - 1: 0.0, fk: .55, fk + 2: .3, fk + 9: 0.0})
            b["_c"] = sorted(C.items())
            if b.get("transisi") == "pudar":
                h = int(self.FPS * .35)
                self.TIRAI.update({max(1, f0 - h): 0.0, f0: .88, f0 + h: 0.0} if f0 > 1 else {1: .88, 1 + 2 * h: 0.0})
            self.HUJAN.append((f0, float(b.get("hujan", 0)))); self.KABUT.append((f0, float(b.get("kabut", 0))))
        if P.get("pudar_akhir"): self.TIRAI.update({max(1, self.NF - self.FPS): 0.0, self.NF: 1.0})
        self.TK = sorted(self.TIRAI.items()); self.KL = sorted(self.KILAT.items())

    def fr(self, t): return 1 + int(round(float(t) * self.FPS))

    def bidikan_ke(self, f):
        for i, b in enumerate(self.BID):
            if b["_f0"] <= f < b["_f1"]: return i
        return len(self.BID) - 1

    def kamera(self, f):
        i = self.bidikan_ke(f); b = self.BID[i]; f0, f1 = b["_f0"], b["_f1"]
        u = (f - f0) / max(1, f1 - 1 - f0); a, z = b["_awal"], b["_akhir"]
        x, y, zz = (a[j] + (z[j] - a[j]) * min(1.0, u) for j in range(3))
        s = f - f0; g = b["_g"]
        for (s0, x0, y0), (s1, x1, y1) in zip(g, g[1:]):
            if s0 <= s <= s1: w = (s - s0) / (s1 - s0); x += x0 + (x1 - x0) * w; y += y0 + (y1 - y0) * w; break
        t = (f - 1) / self.FPS; A = self.GENGGAM * float(b.get("genggam", 1.0))
        x += A * (.6 * math.sin(2 * math.pi * .21 * t + 1.3) + .4 * math.sin(2 * math.pi * .47 * t + .2))
        y += .7 * A * (.6 * math.sin(2 * math.pi * .17 * t + .4) + .4 * math.sin(2 * math.pi * .39 * t + 2.1))
        return x, y, zz

    def cahaya(self, i, f): return interp(self.BID[i]["_c"], f)
    def kilat(self, f): return interp(self.KL, f)
    def tirai(self, f): return interp(self.TK, f)
    def tangga(self, daftar, f):
        v = 0.0
        for ff, x in daftar:
            if ff <= f: v = x
        return v
    def hujan(self, f): return self.tangga(self.HUJAN, f)
    def kabut(self, f): return self.tangga(self.KABUT, f)

    def ayun(self, A, u):
        """Benda tergantung dipukul 3x (0, .42, .84 dtk): tiap pukulan sentakan satu arah lalu meluruh — tanpa bolak-balik."""
        k = sum(math.exp(-(u - q) / .35) * (1 - math.exp(-(u - q) / .04)) for q in (0, .42, .84) if u >= q)
        return float(A.get("derajat", 3)) * min(1.0, k) * max(0.0, 1 - u / 2.6)

    def fokus(self, i):
        """(jarak fokus, f-stop) bidikan i: lapisan bertanda fokus/tokoh/boneka, kalau tidak ada = latar tajam."""
        b = self.BID[i]
        if "fokus" in b: return float(b["fokus"]), float(b.get("fstop", 2.2))
        for j, L in enumerate(b["lapisan"]):
            if L.get("boneka") or L.get("sprite") or L.get("tokoh"): return float(L.get("jarak", 6)), float(b.get("fstop", 2.2))
        return 10.0, 11.0

    def gerak_lapisan(self, L, f):
        """Gerak satu lapisan: dx, dy (pecahan layar), putar (derajat, poros di kaki), kepala (derajat), napas (skala dada)."""
        t = (f - 1) / self.FPS; dx = dy = putar = kepala = napas = 0.0
        J = L.get("jalan")
        if J:   # berjalan: 2 langkah/dtk, badan naik-turun & condong bergantian, berhenti mulus
            a, z = float(J["mulai"]), float(J["selesai"]); u = (t - a) / max(.01, z - a)
            dx = (J["dari"] + (J["ke"] - J["dari"]) * mulus(u)) - float(L.get("x", 0))
            if 0 <= u <= 1:
                ph = (t - a) * 2.0; amp = min(1.0, (t - a) / .3, (z - t) / .3)
                dy = .010 * abs(math.sin(math.pi * ph)) * amp; putar = 1.4 * math.sin(math.pi * ph) * amp
        if L.get("boneka") or L.get("goyang"):
            sd = sum(map(ord, str(L.get("file", "x")))) % 7
            putar += .45 * math.sin(2 * math.pi * t / 4.7 + sd)
        B = L.get("boneka")
        if B:
            kepala = .9 * math.sin(2 * math.pi * t / 5.3 + .7)
            for e in B.get("toleh", []):   # {mulai, sudut, durasi}: kepala miring/menoleh lalu kembali, mulus
                a = float(e["mulai"]); d = float(e.get("durasi", 1.5)); w = min(mulus((t - a) / .35), mulus((a + d - t) / .35))
                if a <= t <= a + d: kepala += float(e["sudut"]) * w
            napas = float(B.get("napas", .006)) * (1 - math.cos(2 * math.pi * t / 3.6)) / 2
        return dx, dy, putar, kepala, napas
