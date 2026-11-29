"""Audio T-07 layar HP mati pas nelpon (Kiki, 29 Nov 2026) — 100% sintesis sendiri (numpy), tanpa sampel unduhan / rekaman.
Pemakaian: python scripts/buat_sfx_telepon.py   (file yang sudah ada tidak ditimpa; benih acak tetap → hasil identik)
Keluaran:
  aset/sfx/ping.wav              "ping" halus pantulan (sinus tinggi + gema pendek) 0,35 dtk
  aset/sfx/klik_layar.wav        klik kecil layar mati/nyala (ketukan plastik pendek) 0,08 dtk
  aset/sfx/tuut.wav              nada "tuut" nyaris tutup telepon (425 Hz, generik) 0,5 dtk
  aset/sfx/tit.wav               bunyi pembaca kartu gerbang tol kartun "tit" (2 nada pendek) 0,32 dtk
  aset/sfx/ketuk_layar.wav       "tok-tok" jari mengetuk kaca layar 0,4 dtk
  aset/musik/teras-kobalt.wav    latar jenaka sore: vibrafon + bas petik + pad hangat A–F#m–D–E, melodi gubahan Kiki,
                                 1 putaran = 13,6 dtk (4 putaran ≈ 54,4 dtk; ekor dibungkus ke awal → loop mulus)
"""
import wave
from pathlib import Path
import numpy as np

SR = 48000
ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(29)
SIKLUS = 13.6
KETUK = SIKLUS / 16
A2 = 110.0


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
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s = (1 - a) * v + a * s; y[i] = s
    return y


def ping():
    n = int(.35 * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * 1760 * t) + .3 * np.sin(2 * np.pi * 3520 * t) * np.exp(-t * 30)) * np.exp(-t * 14)
    g = np.zeros(n); d = int(.07 * SR); g[d:] = y[: n - d] * .35
    return (y + g) * np.clip(t / .002, 0, 1)


def klik_layar():
    n = int(.08 * SR); t = np.arange(n) / SR
    d = rng.standard_normal(n) * np.exp(-t * 300)
    y = lowpass(d, 5000) * 2 + np.sin(2 * np.pi * 1400 * t) * np.exp(-t * 120) * .5
    return y * np.clip(t / .0005, 0, 1)


def tuut():
    n = int(.5 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 425 * t) + .25 * np.sin(2 * np.pi * 850 * t)
    return y * np.clip(t / .015, 0, 1) * np.clip((.5 - t) / .05, 0, 1)


def tit():
    n = int(.32 * SR); y = np.zeros(n)
    for a, f in ((0, 2000), (.15, 2500)):
        m = int(.12 * SR); t = np.arange(m) / SR
        s = np.sin(2 * np.pi * f * t) * np.clip(t / .004, 0, 1) * np.clip((.12 - t) / .02, 0, 1)
        b = int(a * SR); y[b:b + m] += s
    return y


def ketuk_layar():
    n = int(.4 * SR); y = np.zeros(n)
    for a, k in ((0, 1), (.17, .85)):
        m = int(.06 * SR); t = np.arange(m) / SR
        s = (np.sin(2 * np.pi * 900 * t) + .6 * np.sin(2 * np.pi * 2300 * t)) * np.exp(-t * 90) + rng.standard_normal(m) * np.exp(-t * 500) * .4
        b = int(a * SR); y[b:b + m] += s * k
    return y


def vibra(f, lama, keras=1.0):
    n = int(lama * SR); t = np.arange(n) / SR
    trem = 1 + .18 * np.sin(2 * np.pi * 5.5 * t)
    y = (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 18)) * np.exp(-t * 3.2) * trem
    return y * keras * np.clip(t / .003, 0, 1)


def pluk(f, lama, lepas=6):
    n = int(lama * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 30)
    return y * np.exp(-t * lepas) * np.clip(t / .002, 0, 1)


def latar():
    N = int(round(SIKLUS * SR)); ekor = int(2.0 * SR); y = np.zeros(N + ekor)
    AKOR = [[0, 4, 7], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2]]   # A, F#m, D, E (semitone dari A3)
    A3 = 220.0; bar = SIKLUS / 4; t = np.arange(N + ekor) / SR
    for bi, ak in enumerate(AKOR):
        a = int(bi * bar * SR); m = int((bar + 1.0) * SR); tt = t[:m]
        e = np.clip(tt / 0.6, 0, 1) * np.clip((bar + 1.0 - tt) / 1.0, 0, 1)
        for st in ak:
            f = A3 * 2 ** (st / 12)
            y[a:a + m] += .04 * e * (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 1.003 * tt))
        for kb in (0, 2, 2.75):   # bas petik
            b = int((bi * bar + kb * KETUK) * SR); p = pluk(A2 * 2 ** (ak[0] / 12), 0.7, 5) * .32
            y[b:b + len(p)] += p
    # melodi vibrafon gubahan Kiki (8 langkah per bar, None = diam) — motif "ping" memantul naik-turun
    MEL = [[12, None, 16, None, 19, 16, None, 14], [12, None, 9, 12, None, 16, 14, None],
           [9, None, 14, 12, 9, None, 7, None], [11, 14, None, 16, 14, None, 11, None]]
    for bi, baris in enumerate(MEL):
        for si, st in enumerate(baris):
            if st is None: continue
            b = int((bi * bar + si * bar / 8) * SR); p = vibra(A3 * 2 ** (st / 12), 0.9, .16)
            y[b:b + len(p)] += p
    for k in range(32):   # shaker lembut tiap setengah ketuk
        b = int((k * KETUK / 2) * SR); m = int(.05 * SR); tt = np.arange(m) / SR
        s = lowpass(rng.standard_normal(m), 7000) * np.exp(-tt * 70) * (.05 if k % 2 else .03)
        y[b:b + m] += s
    out = y[:N].copy(); out[:ekor] += y[N:N + ekor]
    return out


if __name__ == "__main__":
    sfx = ROOT / "aset/sfx"; mus = ROOT / "aset/musik"
    simpan(sfx / "ping.wav", ping(), .6)
    simpan(sfx / "klik_layar.wav", klik_layar(), .6)
    simpan(sfx / "tuut.wav", tuut(), .5)
    simpan(sfx / "tit.wav", tit(), .55)
    simpan(sfx / "ketuk_layar.wav", ketuk_layar(), .65)
    simpan(mus / "teras-kobalt.wav", latar(), .7)
