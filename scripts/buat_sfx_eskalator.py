"""Audio S-1 eskalator (Kiki, 30 Nov 2026) — 100% sintesis sendiri (numpy), tanpa sampel unduhan / rekaman.
Pemakaian: python scripts/buat_sfx_eskalator.py   (file yang sudah ada tidak ditimpa; benih acak tetap → hasil identik)
Keluaran:
  aset/sfx/klak.wav               anak tangga logam keluar dari sisir "klak" (dua ketukan logam pendek, 0,3 dtk)
  aset/musik/eskalator-naik.wav   latar ceria "naik": arpeggio marimba naik + bas petik + pad F–Am–Bb–C + hi-hat lembut,
                                  melodi gubahan Kiki, 112 BPM, 8 bar = 17,14 dtk (ekor dibungkus ke awal → loop mulus)
"""
import numpy as np
from buat_sfx_cegukan import simpan, pluk, logam, SR, ROOT

rng = np.random.default_rng(30)
BPM = 112; KETUK = 60 / BPM; BAR = 4 * KETUK; SIKLUS = 8 * BAR
F3 = 174.61


def marimba(f, lama=.5):
    n = int(lama * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + .35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 40) + .12 * np.sin(2 * np.pi * 10 * f * t) * np.exp(-t * 80)
    return y * np.clip(t / .002, 0, 1)


def latar():
    N = int(round(SIKLUS * SR)); ekor = int(2.0 * SR); y = np.zeros(N + ekor); t = np.arange(N + ekor) / SR
    AKOR = [[0, 4, 7], [4, 7, 11], [5, 9, 12], [7, 11, 14]] * 2   # F, Am, Bb, C (semiton dari F3)
    for bi, ak in enumerate(AKOR):
        a = int(bi * BAR * SR); m = int((BAR + .8) * SR); tt = t[:m]
        e = np.clip(tt / .5, 0, 1) * np.clip((BAR + .8 - tt) / .8, 0, 1)
        for st in ak:
            f = F3 * 2 ** (st / 12)
            y[a:a + m] += .03 * e * (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * f * 1.004 * tt))
        for kb in (0, 1.5, 2, 3):   # bas petik
            b = int((bi * BAR + kb * KETUK) * SR); p = pluk(F3 / 2 * 2 ** (ak[0] / 12), .45, .3, 7) * .3
            y[b:b + len(p)] += p
        for k in range(8):   # arpeggio naik (seperti anak tangga): 1-3-5-8 berulang
            st = (ak + [ak[0] + 12])[k % 4]
            b = int((bi * BAR + k * KETUK / 2) * SR); p = marimba(F3 * 2 * 2 ** (st / 12), .35) * (.07 if k % 2 else .09)
            y[b:b + len(p)] += p
    # melodi gubahan Kiki: frasa naik "tangga" lalu turun memutar (8 langkah per bar, None = diam)
    MEL = [[12, None, 14, 16, 17, None, 16, None], [16, None, 14, 12, 11, None, None, None],
           [12, 14, 16, None, 17, 19, 21, None], [19, None, 17, None, 16, 14, None, None],
           [12, None, 14, 16, 17, None, 19, None], [21, None, 19, 16, 19, None, None, None],
           [17, 16, 14, None, 12, 14, 16, None], [14, None, 12, None, 11, None, 12, None]]
    for bi, baris in enumerate(MEL):
        for si, st in enumerate(baris):
            if st is None: continue
            b = int((bi * BAR + si * BAR / 8) * SR); p = marimba(F3 * 2 * 2 ** (st / 12), .5) * .16
            y[b:b + len(p)] += p
    for k in range(int(SIKLUS / (KETUK / 2))):   # hi-hat lembut
        b = int(k * KETUK / 2 * SR); n = int(.05 * SR); tt = np.arange(n) / SR
        s = rng.standard_normal(n) * np.exp(-tt * 70) * (.03 if k % 2 else .018)
        y[b:b + n] += s - np.concatenate([[0], s[:-1]]) * .95
    out = y[:N].copy(); out[:ekor] += y[N:N + ekor]
    return out


def klak():
    n = int(.3 * SR); y = np.zeros(n)
    for a, f, k in ((0, 2300, 1.0), (.07, 1800, .7)):
        p = logam(f, .2, k); b = int(a * SR); y[b:b + len(p)] += p[: n - b]
    return y


if __name__ == "__main__":
    simpan(ROOT / "aset/sfx/klak.wav", klak(), .55)
    simpan(ROOT / "aset/musik/eskalator-naik.wav", latar(), .7)
