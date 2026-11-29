"""Audio B4-02 cegukan (Kiki, 29 Nov 2026) — 100% sintesis sendiri (numpy), tanpa sampel unduhan / rekaman.
Pemakaian: python scripts/buat_sfx_cegukan.py   (file yang sudah ada tidak ditimpa; benih acak tetap → hasil identik)
Keluaran:
  aset/sfx/wus.wav               udara kesedot masuk (derau tersaring naik, 0,55 dtk)
  aset/sfx/brak.wav              pintu kecil dibanting kartun (dentum kayu + getar engsel, 0,45 dtk)
  aset/sfx/plop.wav              gelembung obrolan pecah (resonan turun, 0,12 dtk)
  aset/sfx/dor.wav               kagetan kartun (letup tumpul + ekor "pyar", BUKAN suara orang, 0,5 dtk)
  aset/sfx/sendok.wav            sendok logam jatuh ke meja (2 pantulan logam, 0,7 dtk)
  aset/musik/warung-koral.wav    latar jenaka siang: pluk ala ukulele + bas petik + pad hangat Bb–Gm–Eb–F + shaker,
                                 melodi gubahan Kiki, 1 putaran = 14,4 dtk (ekor dibungkus ke awal → loop mulus)
"""
import wave
from pathlib import Path
import numpy as np

SR = 48000
ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(29)
SIKLUS = 14.4
KETUK = SIKLUS / 16
BB2 = 116.54


def simpan(path, x, puncak=None):
    if path.exists():
        print("lewati (sudah ada):", path.name); return
    x = np.asarray(x, float)
    if x.ndim == 1: x = np.stack([x, x], 1)
    if puncak is not None: x = x / (np.max(np.abs(x)) or 1) * puncak
    x = np.clip(x, -0.99, 0.99)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
    print("dibuat:", path.name, f"{len(x) / SR:.2f} dtk")


def lowpass(x, fc):
    fc = np.broadcast_to(np.asarray(fc, float), x.shape)
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x):
        a = np.exp(-2 * np.pi * fc[i] / SR); s = (1 - a) * v + a * s; y[i] = s
    return y


def resonator(x, f, bw):
    r = np.exp(-np.pi * bw / SR); y = np.zeros_like(x); y1 = y2 = 0.0; g = 1 - r
    f = np.broadcast_to(np.asarray(f, float), x.shape)
    for i, v in enumerate(x):
        c = 2 * r * np.cos(2 * np.pi * f[i] / SR)
        y0 = g * v + c * y1 - r * r * y2; y[i] = y0; y2 = y1; y1 = y0
    return y


def wus():
    n = int(.55 * SR); t = np.arange(n) / SR
    d = rng.standard_normal(n)
    fc = np.interp(t, [0, .35, .55], [500, 2600, 1800])
    y = lowpass(d, fc) - lowpass(d, fc * .35)
    e = np.clip(t / .25, 0, 1) ** 1.5 * np.clip((.55 - t) / .12, 0, 1)
    return y * e


def brak():
    n = int(.45 * SR); t = np.arange(n) / SR
    dentum = np.sin(2 * np.pi * np.interp(t, [0, .2], [150, 85]) * t) * np.exp(-t * 18)
    kayu = resonator(rng.standard_normal(n) * np.exp(-t * 60), 620, 120) * 5 + resonator(rng.standard_normal(n) * np.exp(-t * 80), 1450, 200) * 3
    getar = np.sin(2 * np.pi * 38 * t) * np.sin(2 * np.pi * 900 * t) * np.exp(-t * 14) * .08
    return (dentum + kayu + getar) * np.clip(t / .0015, 0, 1)


def plop():
    n = int(.12 * SR); t = np.arange(n) / SR
    f = np.interp(t, [0, .12], [1300, 520])
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 32)
    return y * np.clip(t / .002, 0, 1)


def dor():
    n = int(.5 * SR); t = np.arange(n) / SR
    letup = rng.standard_normal(n) * np.exp(-t * 45)
    letup = lowpass(letup, 1800) * 2.2 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 16)
    pyar = resonator(rng.standard_normal(n), np.interp(t, [0, .5], [3000, 4200]), 900) * np.exp(-t * 7) * .5
    return (letup + pyar) * np.clip(t / .001, 0, 1)


def logam(f, lama, keras):
    n = int(lama * SR); t = np.arange(n) / SR
    y = sum(k * np.sin(2 * np.pi * f * r * t) * np.exp(-t * (9 + r * 3)) for r, k in ((1, 1), (2.76, .55), (5.4, .3), (8.9, .15)))
    return y * keras * np.clip(t / .0008, 0, 1)


def sendok():
    y = np.zeros(int(.7 * SR))
    for w, k in ((0, 1), (.16, .55), (.27, .3)):
        a = int(w * SR); s = logam(1850 + 80 * k, .42, k); y[a:a + len(s)] += s[: len(y) - a]
    return y


def pluk(f, lama, terang=1.0, lepas=7):
    n = int(lama * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) + .4 * terang * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 25) + .18 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 40)
    return y * np.exp(-t * lepas) * np.clip(t / .003, 0, 1)


def latar():
    N = int(round(SIKLUS * SR)); ekor = int(2.0 * SR); y = np.zeros(N + ekor)
    AKOR = [[0, 4, 7], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2]]   # Bb, Gm, Eb, F (semitone dari Bb2)
    bar = SIKLUS / 4; t = np.arange(N + ekor) / SR
    for bi, ak in enumerate(AKOR):
        a = int(bi * bar * SR); m = int((bar + 1.0) * SR); tt = t[:m]
        e = np.clip(tt / 0.6, 0, 1) * np.clip((bar + 1.0 - tt) / 1.0, 0, 1)
        for st in ak:
            f = BB2 * 2 * 2 ** (st / 12)
            y[a:a + m] += .035 * e * (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 1.005 * tt))
        for kb in (0, 2, 2.5):   # bas petik
            b = int((bi * bar + kb * KETUK) * SR); p = pluk(BB2 / 2 * 2 ** (ak[0] / 12) * (2 if ak[0] < -4 else 1), 0.55, .3, 6) * .34
            y[b:b + len(p)] += p
        for k in range(8):   # strum ukulele (akor dipetik bergulir) di ketuk 2 & 4 per setengah bar
            if k % 2 == 0: continue
            b0 = bi * bar + k * bar / 8
            for j, st in enumerate(sorted(ak)):
                b = int((b0 + j * .012) * SR); p = pluk(BB2 * 4 * 2 ** (st / 12), .25, .6, 16) * .06
                y[b:b + len(p)] += p
    # melodi pluk gubahan Kiki (8 langkah per bar, None = diam) — motif "hik" naik pendek lalu turun santai
    MEL = [[12, None, 16, 14, 12, None, 7, 9], [10, None, 9, 7, 9, None, None, 4],
           [7, 9, None, 10, 12, None, 10, 7], [9, None, 12, 14, 12, 9, None, None]]
    for bi, baris in enumerate(MEL):
        for si, st in enumerate(baris):
            if st is None: continue
            b = int((bi * bar + si * bar / 8) * SR); p = pluk(BB2 * 2 * 2 ** (st / 12), 0.4, .9, 11) * .19
            y[b:b + len(p)] += p
    for k in range(32):   # shaker halus tiap setengah ketuk
        b = int((k * KETUK / 2) * SR); n = int(.06 * SR); tt = np.arange(n) / SR
        s = rng.standard_normal(n) * np.exp(-tt * 60) * (.035 if k % 2 else .02)
        y[b:b + n] += s - np.concatenate([[0], s[:-1]]) * .9
    out = y[:N].copy(); out[:ekor] += y[N:N + ekor]
    return out


if __name__ == "__main__":
    sfx = ROOT / "aset/sfx"; mus = ROOT / "aset/musik"
    simpan(sfx / "wus.wav", wus(), .6)
    simpan(sfx / "brak.wav", brak(), .75)
    simpan(sfx / "plop.wav", plop(), .6)
    simpan(sfx / "dor.wav", dor(), .7)
    simpan(sfx / "sendok.wav", sendok(), .6)
    simpan(mus / "warung-koral.wav", latar(), .7)
