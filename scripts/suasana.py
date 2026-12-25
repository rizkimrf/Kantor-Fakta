"""Suasana suara Radio Kentongan (Bos 5 Des 2026): desis radio dikecilkan, latar mencekam per playlist,
stereo lebar supaya penonton terasa duduk di samping tokoh.

Pemakaian di mesin render:
    from scripts.suasana import Suasana
    s = Suasana(durasi, playlist="pendengar-terakhir", seed=7)   # atau telepon-masuk / belum-terjawab
    s.penelepon(t0, t1)          # desis telepon tipis HANYA saat Penelepon bicara
    s.puncak(t)                  # napas tertahan: latar turun, detak jantung, dentum rendah
    s.jeda(t0, t1)               # latar turun 70% (tidak pernah hening total)
    s.ketuk(t, n=3)              # logo kentongan
    s.suara(seg_mono, t0, siapa) # taruh suara tokoh: posisi kiri/kanan + gema ruang kecil
    stereo = s.campur()          # float32 (N, 2), puncak -1 dBFS; lalu loudnorm -14 LUFS di ffmpeg
Uji dengar: python scripts/suasana.py contoh  -> aset/brand-rk/contoh-suasana.mp4
"""
import numpy as np, scipy.signal as sg

SR = 44100

# Tingkat relatif terhadap suara tokoh (dB). Suara tokoh selalu paling depan.
PRESET = {
    # studio malam di gedung bekas kantor pos: hujan di atap seng, detak jam dinding, dengung lampu, angin di jendela
    "pendengar-terakhir": {"ruang": -30, "hujan": -27, "jam": -31, "dengung": -40, "angin": -32, "jangkrik": None, "kodok": None,
                           "drone": -33, "derit": -30, "guntur": -26, "desis_radio": -46},
    # malam kampung si penelepon: jangkrik, kodok sawah, angin, sesekali kentongan ronda jauh
    "telepon-masuk": {"ruang": -32, "hujan": None, "jam": None, "dengung": -42, "angin": -31, "jangkrik": -33, "kodok": -34,
                      "drone": -34, "derit": -31, "guntur": None, "desis_radio": -46, "ronda": -30},
    # penelusuran: ruangan sepi, detak jam lebih jelas, drone rendah menekan, denyut pelan
    # DNA 13 Des "Satu Malam, Satu Kasus": malam di tempat kejadian (kampung/sungai): angin, jangkrik, kodok, dengung rendah, ronda jauh
    "satu-kasus": {"ruang": -33, "hujan": None, "jam": None, "dengung": -42, "angin": -30, "jangkrik": -32, "kodok": -34,
                   "drone": -31, "derit": -31, "guntur": None, "desis_radio": -50, "ronda": -31},
    "belum-terjawab": {"ruang": -31, "hujan": None, "jam": -28, "dengung": -38, "angin": -34, "jangkrik": None, "kodok": None,
                       "drone": -29, "derit": None, "guntur": None, "desis_radio": -48, "denyut": -30},
}
# posisi tokoh di panggung stereo (-1 kiri .. 1 kanan) — penonton duduk di tengah, di antara mereka
POSISI = {"ratih": -0.12, "dodi": 0.30, "nek": -0.35, "upik": 0.40, "penelepon": 0.0, "narator": 0.0,
          "tamu_anak": 0.35, "tamu_tua": -0.32, "tamu_pria": 0.28, "kakek": 0.28, "buyut": -0.05, "abang": 0.05}


def db(x): return 10 ** (x / 20)


class Suasana:
    def __init__(self, durasi, playlist="pendengar-terakhir", seed=7, ubah=None):
        self.N = int(durasi * SR); self.t = np.arange(self.N) / SR
        self.p = {**PRESET[playlist], **(ubah or {})}; self.r = np.random.default_rng(seed)
        self.latar = np.zeros((self.N, 2)); self.fx = np.zeros((self.N, 2)); self.vo = np.zeros((self.N, 2))
        self.redam = np.ones(self.N)
        self._bangun_latar()

    # ---------- alat dasar ----------
    def _nz(self, n=None): return self.r.standard_normal(n or self.N)
    def _bp(self, x, lo, hi, o=2): b, a = sg.butter(o, [lo / (SR / 2), hi / (SR / 2)], "band"); return sg.lfilter(b, a, x, axis=0)
    def _lp(self, x, f, o=2): b, a = sg.butter(o, f / (SR / 2)); return sg.lfilter(b, a, x, axis=0)
    def _norm(self, x): return x / (np.sqrt(np.mean(x ** 2)) + 1e-12)  # RMS = 1 -> level dB = level relatif
    def _stereo(self, gen, lebar=1.0):
        L, R = gen(), gen(); m = (L + R) / 2
        return np.stack([m + (L - m) * lebar, m + (R - m) * lebar], 1)
    def _taruh(self, buf, x, t0, pan=0.0, g=1.0):
        i = int(t0 * SR); n = min(len(x), self.N - i)
        if n <= 0 or i < 0: return
        x = x[:n] * g
        if x.ndim == 1: x = np.stack([x * np.sqrt((1 - pan) / 2) * 1.414, x * np.sqrt((1 + pan) / 2) * 1.414], 1)
        buf[i:i + n] += x

    # ---------- lapisan latar ----------
    def _bangun_latar(self):
        p, t, N = self.p, self.t, self.N
        if p.get("ruang") is not None:      # nada ruang: udara kamar, rendah & hangat
            self.latar += self._norm(self._stereo(lambda: self._lp(self._nz(), 220), .7)) * db(p["ruang"])
        if p.get("hujan") is not None:      # hujan di atap seng: desir lebar + tetesan acak
            desir = self._stereo(lambda: self._bp(self._nz(), 900, 6000), 1.0)
            gel = 0.75 + 0.25 * np.sin(2 * np.pi * .07 * t + 1)
            tetes = np.zeros((N, 2))
            for _ in range(int(N / SR * 9)):
                i = self.r.integers(0, N - 2000); f = self.r.uniform(2500, 6000); n = 900; x = np.arange(n) / SR
                d = np.sin(2 * np.pi * f * x) * np.exp(-x / .004); pan = self.r.uniform(-1, 1)
                tetes[i:i + n, 0] += d * (1 - pan) / 2; tetes[i:i + n, 1] += d * (1 + pan) / 2
            self.latar += (self._norm(desir) * gel[:, None] + self._norm(tetes) * .5) * db(p["hujan"])
        if p.get("jam") is not None:        # detak jam dinding, sedikit di kiri
            n = int(.03 * SR); x = np.arange(n) / SR
            tik = self._bp(self._nz(n), 2000, 7000) * np.exp(-x / .004) + np.sin(2 * np.pi * 1900 * x) * np.exp(-x / .006) * .4
            tok = self._bp(self._nz(n), 900, 3000) * np.exp(-x / .006)
            for k in range(int(N / SR)):
                self._taruh(self.latar, (tik if k % 2 == 0 else tok) * 6 * db(p["jam"]), k + .05, pan=-.45)
        if p.get("dengung") is not None:    # dengung lampu neon
            h = sum(np.sin(2 * np.pi * f * t) / (j + 1) for j, f in enumerate([100, 200, 300]))
            self.latar += self._norm(np.stack([h, h * .9], 1)) * db(p["dengung"])
        if p.get("angin") is not None:      # angin di celah jendela, naik turun pelan
            gel = np.clip(0.4 + 0.6 * np.sin(2 * np.pi * .05 * t) * np.sin(2 * np.pi * .13 * t + 2), 0.1, 1)
            ang = self._stereo(lambda: self._bp(self._nz(), 250, 900), .9)
            self.latar += self._norm(ang) * gel[:, None] * db(p["angin"])
        if p.get("jangkrik") is not None:   # jangkrik: dua ekor, kiri jauh & kanan
            for pan, f, tempo in ((-.6, 4400, 27), (.5, 4800, 31)):
                c = np.sin(2 * np.pi * f * t) * (np.sin(2 * np.pi * tempo * t) > .35) * (np.sin(2 * np.pi * .9 * t + pan * 3) > -.1)
                self._taruh(self.latar, self._norm(c) * db(p["jangkrik"]), 0, pan=pan)
        if p.get("kodok") is not None:      # kodok sawah: dengkur pendek berulang
            for _ in range(int(N / SR * 1.2)):
                n = int(.18 * SR); x = np.arange(n) / SR; f = self.r.uniform(380, 520)
                k = np.sin(2 * np.pi * f * x) * (np.sin(2 * np.pi * 38 * x) > 0) * np.hanning(n)
                self._taruh(self.latar, k * 3 * db(p["kodok"]), self.r.uniform(0, N / SR - .2), pan=self.r.uniform(-.8, .8))
        if p.get("drone") is not None:      # drone rendah yang menekan (tidak terdengar sebagai musik)
            d = (np.sin(2 * np.pi * 49 * t) + .6 * np.sin(2 * np.pi * 73.4 * t + 1) + .25 * np.sin(2 * np.pi * 98.2 * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * .11 * t))
            self.latar += self._norm(np.stack([d, np.roll(d, 400)], 1)) * db(p["drone"])
        if p.get("denyut") is not None:     # denyut pelan 52 bpm
            for k in np.arange(.5, N / SR, 60 / 52): self.puncak_detak(k, db(p["denyut"]) * 1.0, ganda=False)
        if p.get("desis_radio") is not None:  # desis radio: tipis sekali, hanya rasa "siaran"
            self.latar += self._norm(self._stereo(lambda: self._bp(self._nz(), 2500, 8000), .3)) * db(p["desis_radio"])
        # kejadian acak jarang: derit kayu, guntur jauh, kentongan ronda
        dur = N / SR
        if p.get("derit") is not None:
            for k in np.arange(6, dur - 2, self.r.uniform(11, 16)): self.derit(k + self.r.uniform(-2, 2), db(p["derit"]))
        if p.get("guntur") is not None:
            for k in np.arange(9, dur - 4, 19): self.guntur(k + self.r.uniform(-3, 3), db(p["guntur"]))
        if p.get("ronda") is not None:
            for k in np.arange(12, dur - 3, 22):
                for j in range(3): self.ketuk(k + j * .45, g=db(p["ronda"]), jauh=True)

    # ---------- kejadian ----------
    def derit(self, t0, g):
        """Derit kayu realistis (Bos 15 Des: derit lama bernada 'ooeeneet' terdengar konyol): gesekan stick-slip berbutir
        22-52 kali/dtk, disaring 220-1100 Hz, tanpa nada siul/vibrato."""
        n = int(.75 * SR); x = np.arange(n) / SR
        laju = 22 + 30 * np.sin(np.pi * x / .75); fase = np.cumsum(laju) / SR
        pulsa = (np.diff(np.floor(fase), prepend=0) > 0) * (.6 + .4 * self.r.random(n))
        exc = np.convolve(pulsa, np.exp(-np.arange(int(.004 * SR)) / (.0012 * SR)), "same") + .04 * self._nz(n)
        c = self._bp(exc, 220, 1100)
        self._taruh(self.fx, self._norm(c) * np.hanning(n) * g, t0, pan=self.r.uniform(-.8, .8))

    def langkah(self, t0, n=4, jarak=.52, g=.35, pan=.3):
        """Langkah kaki di lantai papan: dentum rendah pendek + gesek, serangan 12 ms."""
        for j in range(n):
            m = int(.22 * SR); x = np.arange(m) / SR; ser = np.clip(x / .012, 0, 1)
            s = (self._lp(self._nz(m), 380) * np.exp(-x / .04) + .6 * np.sin(2 * np.pi * 85 * x) * np.exp(-x / .055)) * ser
            self._taruh(self.fx, self._norm(s) * g * (.85 + .3 * self.r.random()), t0 + j * jarak, pan=pan)

    def guntur(self, t0, g):
        n = int(3.5 * SR); x = np.arange(n) / SR
        gm = self._stereo(lambda: self._lp(self._nz(n), 160), .8) * (np.exp(-x / 1.2) * (1 - np.exp(-x / .15)))[:, None]
        self._taruh(self.fx, self._norm(gm) * g * 1.6, t0)

    def ketuk(self, t0, n=1, g=.5, jauh=False):
        for j in range(n):
            m = int(.6 * SR); x = np.arange(m) / SR
            s = np.sin(2 * np.pi * 520 * x) * np.exp(-x / .1) + .5 * np.sin(2 * np.pi * 1180 * x) * np.exp(-x / .05) + .25 * np.sin(2 * np.pi * 1870 * x) * np.exp(-x / .03)
            s = s + self._bp(self._nz(m), 1500, 5000) * np.exp(-x / .006) * .6
            s = s * np.clip(x / .012, 0, 1)   # 15 Des: serangan 12 ms
            if jauh: s = self._lp(s, 1500) * .8
            self._taruh(self.fx, s * g, t0 + j * .42, pan=-.5 if jauh else 0)

    def puncak_detak(self, t0, g=.35, ganda=True):
        for dt in ((0, .23) if ganda else (0,)):
            n = int(.25 * SR); x = np.arange(n) / SR
            d = np.sin(2 * np.pi * 52 * x) * np.exp(-x / .07) * np.clip(x / .025, 0, 1)
            self._taruh(self.fx, d * g * (1 if dt == 0 else .7), t0 + dt)

    def puncak(self, t0, detak=4):
        """Latar ditarik turun 1,5 dtk, detak jantung, dentum rendah di t0."""
        self.jeda(t0 - 1.5, t0 + .4, sisa=.35)
        for k in range(detak): self.puncak_detak(t0 - 1.4 + k * .75, .5)
        n = int(1.6 * SR); x = np.arange(n) / SR
        self._taruh(self.fx, np.sin(2 * np.pi * (50 - 18 * x) * x) * np.exp(-x / .5) * np.clip(x / .012, 0, 1) * .6, t0)

    def jeda(self, t0, t1, sisa=.3):
        e = np.clip((self.t - t0) / .25, 0, 1) * np.clip((t1 - self.t) / .25, 0, 1)
        self.redam = np.minimum(self.redam, 1 - (1 - sisa) * e)

    def penelepon(self, t0, t1):
        e = np.clip((self.t - t0) / .1, 0, 1) * np.clip((t1 - self.t) / .1, 0, 1)
        self.fx += self._norm(self._bp(self._nz(), 400, 3200))[:, None] * e[:, None] * db(-36)

    def suara(self, seg, t0, siapa="ratih", gema=True):
        """Suara tokoh (mono) diletakkan di panggung stereo + gema ruang kecil yang samar."""
        seg = np.asarray(seg, dtype=np.float64)
        if gema and siapa != "penelepon":
            n = int(.35 * SR); x = np.arange(n) / SR; ir = self.r.standard_normal(n) * np.exp(-x / .07)
            ir[0] = 0; wet = sg.fftconvolve(seg, ir)[:len(seg)]; wet *= .06 * np.std(seg) / (np.std(wet) + 1e-12)
            seg = seg + wet
        self._taruh(self.vo, seg, t0, pan=POSISI.get(siapa, 0))

    def campur(self, mengalah=.5):
        """Latar mengalah saat tokoh bicara (-6 dB), efek tetap utuh. Hasil float32 stereo, puncak -1 dBFS."""
        rms_vo = np.sqrt(np.convolve((self.vo ** 2).mean(1), np.ones(4410) / 4410, "same"))
        ref = np.std(self.vo[np.abs(self.vo).max(1) > 1e-3]) if np.any(np.abs(self.vo) > 1e-3) else 1.0
        duck = 1 - mengalah * np.clip(rms_vo / (ref + 1e-12), 0, 1)
        ref = ref if ref > 0 else .1
        if self.vo.dtype == np.float32:                    # video panjang: dihitung di tempat, tanpa larik tambahan (memori laptop)
            del rms_vo; self.latar *= (self.redam * duck).astype(np.float32)[:, None]; del duck; self.latar += self.fx; self.latar *= np.float32(ref); self.latar += self.vo; q = self.latar
            self.skala = .89 / (max(float(q.max()), -float(q.min())) + 1e-9); q *= np.float32(self.skala); return q
        mix = self.vo + (self.latar * (self.redam * duck)[:, None] + self.fx) * ref
        self.skala = .89 / (np.max(np.abs(mix)) + 1e-9)   # dipakai mesin.py --suara-ke untuk memisah suara tokoh dan latar
        return (mix / (np.max(np.abs(mix)) + 1e-9) * .89).astype(np.float32)


if __name__ == "__main__":
    import sys, subprocess, json, re, tempfile
    from pathlib import Path
    import scipy.io.wavfile as wf
    R = Path(__file__).resolve().parents[1]
    F = R / "antrean/2026-12-08_rk-00-siaran-pertama"
    kata = json.loads((F / "audio/waktu_kata.json").read_text())["kata"]
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(F / "audio/narasi.mp3"), "-ac", "1", "-ar", str(SR), str(tmp / "n.wav")], check=True)
    _, a = wf.read(tmp / "n.wav"); a = a.astype(np.float64) / 32768
    def potong(i0, i1): return a[int((kata[i0]["mulai"] - .1) * SR):int((kata[i1]["selesai"] + .3) * SR)]
    # potongan contoh (indeks kata): Ratih pembuka, Penelepon, Nek+Upik, Dodi puncak, Ratih akhir
    CONTOH = [
        ("pendengar-terakhir", "PENDENGAR TERAKHIR", [(0, 14, "ratih"), (46, 53, "nek"), (54, 58, "upik")]),
        ("telepon-masuk", "TELEPON MASUK", [(29, 31, "ratih"), (32, 35, "penelepon"), (36, 41, "ratih"), (42, 45, "penelepon")]),
        ("belum-terjawab", "BELUM TERJAWAB", [(73, 78, "dodi"), (79, 84, "ratih")]),
    ]
    bagian = []
    for k, (pl, nama, potongan) in enumerate(CONTOH):
        s = Suasana(16, pl, seed=k + 3); t = 1.2
        for i0, i1, siapa in potongan:
            seg = potong(i0, i1)
            if i0 == 79: t += 0.2
            if siapa == "penelepon": s.penelepon(t - .1, t + len(seg) / SR + .1)
            if i0 == 79: s.puncak(t - .1)
            s.suara(seg, t, siapa); t += len(seg) / SR + (1.3 if i0 != 73 else 2.4)
        s.ketuk(14.3, n=3, g=.45)
        mix = s.campur(); f = tmp / f"b{k}.wav"; wf.write(f, SR, (mix * 32767).astype(np.int16))
        # kartu judul polos untuk HP
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x0F2A33:s=1080x1920:d=16", "-i", str(f),
                        "-vf", f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf:text='{nama}':fontcolor=0xE8913A:fontsize=72:x=(w-tw)/2:y=820,"
                               f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf:text='contoh suasana {k+1}/3':fontcolor=0xEDE6D6:fontsize=40:x=(w-tw)/2:y=940",
                        "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-shortest", str(tmp / f"v{k}.mkv")], check=True)
        bagian.append(tmp / f"v{k}.mkv")
    (tmp / "u.txt").write_text("".join(f"file '{b}'\n" for b in bagian))
    out = R / "aset/brand-rk/contoh-suasana.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "u.txt"), "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print("contoh:", out)
