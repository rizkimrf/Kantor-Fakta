"""K07 v5 — Cermin Ditutup Kain (Medan 1997). (u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
from benda_duka import *
import benda_duka as D
def _tepi_jari(im, cam, u, n='tw', xy=(146, 930), s=.92, rot=1.38, tk=None, jari=(0, 1, 2, 3)): tangan(im, cam, n, xy, s, rot, .80, tk or [.42 + .22 * max(0, math.sin(u * 2.4 - i * .7)) ** 3 for i in range(4)] + [0], u, telapak=False, jari=jari)
_dalam = lambda cam, u, n='tw', xy=(146, 930), s=.92, rot=1.38: (lambda im: tangan(im, cam, n, xy, s, rot, .80, .4, u, jari=()))
MALAM = dict(biru=.66, jenuh=.60)
# 1. "kain cerminnya jangan dibuka": jari tua sudah memegang tepi kain sejak bingkai pertama
def cermin_awal(u, T, p, M):
    j, d = p['jangan'], p['dandan']; cam = kamera((0, 1.06, 500, 990), (j - .3, 1.13, 520, 1010), (d - .45, 1.20, 520, 1010), (d + .40, 1.80, 372, 850), (T, 1.98, 372, 840))(u); im = latar_jauh('bg_ruang', cam); g = eio((u - j) / .35) * (1 - eio((u - d) / .5)); k = 148 + 16 * g + 5 * math.sin(u * 1.7)
    cermin(im, cam, u, ox=-60, kain=k, isi=_dalam(cam, u), tonjol=.85 * eio((u - d + .5) / .6), tx=545, ty=800); _tepi_jari(im, cam, u, xy=(140 + (k - 148) * .8, 930))
    l = eio((u - .9) / .3) * (1 - eio((u - j + .2) / .3)) + eio((u - d + .2) / .3); rara(im, cam, (770, 1400), 1.06, u + .6, lirik=(-24 * l, -4 * l), m=M.m('tamu_anak'), rot=-.03 - .03 * l, alis=.8)
    v = keluar((u - j + .25) / .4) * (1 - eio((u - d + .1) / .4)); tangan(im, cam, 'tr', (742, 1980 - 380 * v), .92, .02, .35, [.98, 0, .98, .98, .95], u) if v > 0 else None
    return cahaya(im, u, [(*layar(cam, 640, 820), 820 * cam[0] ** .6, 1.12 * lampu(u), HANGAT), (*layar(cam, 300, 900), 330 * cam[0], .34 + .20 * eio((u - d) / .5), DINGIN)], terang=1.04, **MALAM)
# 2. baru dimakamkan tadi sore
def fotoduka(u, T, p, M):
    s = p['sore']; cam = kamera((0, 1.25, 560, 830), (T, 1.62, 520, 780))(u); im = kosong('bg_foto', cam); f = 1 - .42 * eio((u - s) / .3) * (1 - .5 * eio((u - s - .7) / .5))
    for q in ('foto_kakek', 'pita'): tempel(im, S[q], dx=-30, dy=-190, sx=1.25, rot=.006 * halus(u, .7), cam=cam)
    tempel(im, S['lilin'], dx=330, dy=70, sx=1.1, cam=cam); b = .10 * halus(u, 3.1) + .55 * eio((u - s) / .25) * (1 - eio((u - s - .6) / .5)); tempel(im, S['api'], dx=330, dy=70 - 1.1 * 28, sx=1.1 * f, sy=1.1 * (f + .08 * halus(u, 4)), rot=b, p=(540, 880), cam=cam) if 1 else None
    for i in range(5): v = (u * .11 + i * .23) % 1; tempel(im, S['kuku'], dx=300 + i * 120 - 545 + 26 * math.sin(u * 1.1 + i), dy=520 + 1050 * v - 968, sx=.9, rot=u * .7 + i, cam=cam, alpha=.8)
    return cahaya(im, u, [(*layar(cam, 860, 790), 640 * cam[0], 1.30 * f * lampu(u, 6), HANGAT), (*layar(cam, 480, 640), 520, .34, DINGIN)], biru=.72, jenuh=.56, terang=1.04)
# 3. Nenek bertanya
def nenek_tanya(u, T, p, M):
    m = p['mana']; cam = kamera((0, 1.42, 420, 830), (m, 1.52, 410, 815), (T, 1.60, 405, 810))(u); im = latar_jauh('bg_ruang', cam); [tempel(im, S[q], dx=290, dy=-330, sx=.72, cam=cam) for q in ('foto_kakek', 'pita')]; g = .010 * math.sin(u * 8.6)
    nenek(im, cam, (400, 1080), 1.12, u, lirik=(20 * eio(u / .4), 8 - 16 * eio((u - m + .1) / .4)), m=M.m('tamu_tua'), rot=.03 + g, melotot=.40); return cahaya(im, u, [(*layar(cam, 620, 760), 760, 1.15 * lampu(u), HANGAT)], terang=1.03, **MALAM)
# 4. tangan itu mencari jamnya: pergelangannya berbekas
def nyari(u, T, p, M):
    n, j, k = p['nyari'], p['jam'], p['ketemu']; cam = kamera((0, 1.16, 560, 1060), (n - .1, 1.24, 580, 1060), (j - .15, 1.45, 480, 980), (j + .55, 2.05, 372, 905), (T, 2.30, 352, 912))(u); im = latar_jauh('bg_ruang', cam); v = keluar((u - n + .1) / 1.0); kn = 156 + 5 * math.sin(u * 1.7); cermin(im, cam, u, ox=-60, kain=kn)
    X, Y = 140 + 150 * v, 930 + 12 * math.sin(u * 2.2) * v; r = 1.38 + .16 * math.sin(u * 1.7) * v; tk = [.30 + .45 * max(0, math.sin(u * 5.2 - i * .9)) * v for i in range(4)] + [.2]
    def gb(q): tangan(q, cam, 'tw', (X, Y), .92, r, .85, tk, u); tempel(q, S['bekas_jam'], dx=X - 540 - 16, dy=Y - 832 + 6, sx=.88, rot=r, cam=cam)
    di_kaca(im, cam, gb, -60, 0, kiri=1); l = eio((u - n) / .4); rara(im, cam, (790, 1400), 1.06, u + 1.0, lirik=(-22 * l, -6 * l), m=M.m('tamu_anak'), rot=.03 * math.sin(u * 2) - .04 * l, alis=.9)
    return cahaya(im, u, [(*layar(cam, 640, 820), 820 * cam[0] ** .6, 1.08 * lampu(u), HANGAT), (*layar(cam, 330, 900), 330 * cam[0], .30, DINGIN)], terang=1.05, **MALAM)
# 5. pesan Kakek; lalu kotak yang kosong
def pesan(u, T, p, M):
    a, j, r = p['pesan'], p['jam'], p['rara']; cam = kamera((0, 1.95, 262, 520), (a - .35, 1.88, 268, 540), (a + .55, 1.06, 540, 1010), (j, 1.12, 560, 1040), (r + .5, 1.30, 600, 1130), (T, 1.38, 604, 1140))(u); im = latar_jauh('bg_ruang', cam, .92); tempel(im, kalender('MEDAN', '1997'), dx=250 - 540, dy=330 - 640, sx=.80, rot=.008 * halus(u, 1), cam=cam)
    v = keluar((u - j + .35) / .7); kx = campur(-420, 350, keluar((u - a + .25) / .65)); pria(im, cam, 'kk', (kx, 1080), .98, u, lirik=(16, 10), rot=.05, sipit=.7, alis=.4); s_ = eio((u - r) / .3); rara(im, cam, (836, 1290), .84, u + .4, lirik=(-20, 6 + 6 * v), rot=-.05, alis=.5, senyum=u > r - .1)
    X, Y = campur(215, 372, v), campur(1800, 1500, v); D_ = lambda n, *a, **k: None; tempel(im, S['lengan_k'], dx=X - 540 - 24, dy=Y - 300 + 24, sx=.86, rot=.72, cam=cam); tangan(im, cam, 'tka', (X, Y), .92, .72, .75, [.45, .40, .42, .5, .15], u, gerak=.5); tempel(im, S['jam'], dx=X + 208 - 540, dy=Y - 178 - 830, sx=.84, rot=1.32 + .02 * halus(u, 1.2), cam=cam)
    return cahaya(im, u, [(*layar(cam, 560, 900), 1000 * cam[0] ** .5, 1.22 * lampu(u), HANGAT)], biru=.92, jenuh=.72, terang=1.08)
def kotak(u, T, p, M):
    n = p['tidak']; cam = kamera((0, 1.15, 540, 900), (n, 1.42, 540, 900), (T, 1.75, 540, 905))(u); im = latar_jauh('bg_ruang', cam, .7); tempel(im, S['meja'], dy=-560, cam=cam); y = int(layar(cam, 0, 1340)[1]); im[max(0, y):] = im[max(0, y - 8):y - 3].mean((0, 1)).astype(np.uint8) if 8 < y < H else im[max(0, y):]
    tempel(im, S['kotak_kosong'], dy=60, rot=.004 * halus(u, .9), cam=cam); g = 3 * math.sin(u * 8.2); tangan(im, cam, 'tn', (872, 1330 + g), .92, -.62, .8, [.35, .3, .35, .4, .1], u); tempel(im, S['lengan_n'], dx=892 - 540, dy=1360 + g - 300, sx=.88, rot=-.62, cam=cam)
    return cahaya(im, u, [(*layar(cam, 560, 860), 640 * cam[0], 1.10 * lampu(u), HANGAT)], biru=.62, jenuh=.58, terang=1.04)
# 6. "Hilang, Bu. Sumpah." — lengan bajunya turun
def toni(u, T, p, M):
    s = p['sumpah']; cam = kamera((0, 1.10, 540, 960), (s - .05, 1.16, 560, 980), (s + .55, 1.75, 700, 1120), (T, 1.86, 712, 1130))(u); im = latar_jauh('bg_ruang', cam); cermin(im, cam, u, ox=-250, kain=0); l = eio((u - s - .35) / .2); pria(im, cam, 'om', (470, 1130), 1.14, u, lirik=(18 * l - 4, 10 * l), m=M.m('tamu_pria'), rot=-.02 + .03 * math.sin(u * 2.2), sipit=.62, alis=1.0)
    v = keluar((u - .15) / .45); X, Y = 820, campur(1900, 1390, v); tangan(im, cam, 'to', (X, Y), .92, .06, .9, .05, u, gerak=.6); tempel(im, S['jam_ikat'], dx=X - 540 + 1, dy=Y + 34 - 832, sx=.96, rot=.06, cam=cam); t_ = 96 * eio((u - s) / .35); tempel(im, S['lengan_o'], dx=X - 540 - 2, dy=Y - 6 + t_ - 300, sx=.94, rot=.05, cam=cam)
    return cahaya(im, u, [(*layar(cam, 600, 900), 840, 1.16 * lampu(u), HANGAT), (*layar(cam, 822, 1424), 200 * cam[0], .55 * eio((u - s - .1) / .3), HANGAT)], terang=1.04, **MALAM)
# 7. dari DALAM cermin: bayangan Om Toni mendekat di balik kain
def _kain_dalam(cam, buka=0.0, t=0): im = np.zeros((H, W, 4), np.uint8); q = np.zeros((H, W, 3), np.uint8); k = dict(dx=-222 - 60 + buka, dy=-268 - 90, sx=1.95 * (1 - .10 * min(1, buka / 600)), sy=1.62, rot=.004 * halus(t, .8), cam=cam); tempel(q, S['ulos'], **k); a = np.zeros((H, W, 3), np.uint8); s = S['ulos']; tempel(a, dict(im=np.repeat(s['im'][:, :, 3:], 4, 2), x=s['x'], y=s['y'], p=s['p']), **k); return q, a[:, :, 0].astype(np.float32) / 255
def malam(u, T, p, M):
    d, j = p['depan'], p['jangan']; cam = kamera((0, 1.0, 540, 960), (d + .4, 1.10, 540, 950), (j, 1.16, 530, 960), (T, 1.24, 520, 965))(u); w = eio(u / (d + .3)); s = campur(.50, 1.18, w); hg = eio((u - j + .55) / .5); g = 5 * math.sin(u * 9) * hg
    def org(q):
        pria(q, cam, 'om', (campur(700, 545, w) + 14 * math.sin(u * 3.2) * (1 - w), campur(980, 1130, w)), s, u, rot=.02 * math.sin(u * 3.2) * (1 - w))
        if hg > 0: tangan(q, cam, 'to', (campur(150, 250, hg) + g, campur(1750, 1330, hg)), 1.05, .30, .95, .15, u)
    q, a = _kain_dalam(cam, 0, u); b = cv2.GaussianBlur(cv2.resize(siluet(org), (W // 3, H // 3), interpolation=cv2.INTER_AREA), (0, 0), 3.4 - 1.6 * w); b = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR); q = cv2.convertScaleAbs(q.astype(np.float32) * (1 - .86 * b)[..., None])
    x, y = layar(cam, 600, 800); return cahaya(q, u, [(x, y, 700 * cam[0], 1.32 * lampu(u, 3), HANGAT)], biru=.42, jenuh=.62, terang=1.06)
# 8. ia membukanya sedikit
def buka(u, T, p, M):
    b, j, t_ = p['buka'], p['jam'], p['tangan']; cam = kamera((0, 1.24, 520, 965), (b + .6, 1.10, 480, 980), (j - .3, 1.14, 480, 1000), (t_, 1.36, 500, 1080), (T, 1.46, 505, 1090))(u); im = latar_jauh('bg_ruang', cam); o = 520 * keluar((u - b + .1) / 1.1) + 8 * halus(u, 1.2); v = keluar((u - j + .3) / .8); l = eio((u - j) / .4)
    pria(im, cam, 'om', (440, 1130), 1.18, u + .8, lirik=(6 * halus(u, .9) + 14 * l, -4 + 18 * l), rot=.02 + .05 * l, sipit=.72 + .3 * (1 - l), alis=.9, tutup=0)
    X, Y = 560, campur(2050, 1500, v); q, a = _kain_dalam(cam, o + 150, u); im = cv2.convertScaleAbs(im.astype(np.float32) * (1 - a[..., None]) + q.astype(np.float32) * .62)
    if v > 0: r = -.10 + .22 * math.sin((u - j) * 1.9) * l; tempel(im, S['lengan_o'], dx=X - 540 - 6, dy=Y + 70 - 300, sx=1.02, rot=r, cam=cam); tangan(im, cam, 'to', (X, Y), 1.0, r, .8, [.35, .28, .3, .38, .1], u); tempel(im, S['jam_ikat'], dx=X - 540 - 34 * math.sin(r), dy=Y + 34 - 832, sx=1.06, rot=r, cam=cam)
    return cahaya(im, u, [(*layar(cam, 420, 860), 720 * cam[0], 1.22 * lampu(u, 3) * (.55 + .45 * eio((u - b) / .8)), HANGAT)], biru=.60, jenuh=.62, terang=1.06)
# 9. di cermin, tangan itu bukan tangannya
def pantulan(u, T, p, M):
    c, t_, k = p['cermin'], p['tangan'], p['keriput']; cam = kamera((0, 1.48, 700, 1390), (t_ - .15, 1.50, 690, 1360), (t_ + .75, 1.62, 560, 1010), (k - .10, 1.72, 590, 1020), (k + .45, 2.25, 640, 1050), (k + 1.10, 2.28, 632, 1040), (max(k + 1.8, T - .15), 1.72, 520, 800), (T + 1, 1.74, 516, 795))(u); im = latar_jauh('bg_ruang', cam, .9); g = eio((u - k) / .6); h = eio((u - k - 1.0) / .7)
    def dalam(q):
        if h > 0: hantu_kakek(q, cam, (650, 790), .62, u, ((-16, 6), (-8, 2)), .9, alpha=h, badan=True)
        pria(q, cam, 'om', (470, 1010), .84, u + .8, lirik=(14 - 26 * h, 14 - 8 * h), rot=.02, sipit=.8, alis=1.0 + .6 * g); q[:] = cv2.addWeighted(q, .80, np.full_like(q, (74, 62, 46)), .20, 0)
        r = .10; tangan(q, cam, 'tw', (650, 1220), .80, r, .85, [campur(.12, .62, g * (.5 + .5 * math.sin((u - k) * 3 - i * .6))) for i in range(4)] + [.1], u); tempel(q, S['jam_ikat'], dx=650 - 540 - 3, dy=1220 + 28 - 832, sx=.80, rot=r, cam=cam)
    cermin(im, cam, u, isi=dalam, kain=None); tempel(im, S['ulos'], dx=600, dy=0, sx=.42, sy=1, rot=.004 * halus(u, .8), cam=cam)
    X, Y = 850 + 60 * g, 1640 + 90 * g; tempel(im, S['lengan_o'], dx=X - 540 + 4, dy=Y + 90 - 300, sx=1.22, rot=-.12, cam=cam); tangan(im, cam, 'to', (X, Y), 1.18, -.12, .85, [.12, .10, .12, .16, .1], u, gerak=.6); tempel(im, S['jam_ikat'], dx=X - 540 + 5, dy=Y + 40 - 832, sx=1.25, rot=-.12, cam=cam)
    return cahaya(im, u, [(*layar(cam, 860, 1300), 640 * cam[0] ** .5, .92 * lampu(u, 3), HANGAT), (*layar(cam, 600, 900), 460 * cam[0], .52 + .30 * g, DINGIN)], biru=.60, jenuh=.60, terang=1.08)
# 10. paginya
def bantal(u, T, p, M):
    cam = kamera((0, 1.12, 540, 1120), (T, 1.62, 560, 1190), batas=(0, 0, W, 2300))(u); im = latar_jauh('bg_kamar', cam); ranjang(im, cam, 90); tempel(im, S['bantal'], dy=250, cam=cam); tempel(im, S['jam'], dx=26, dy=400, rot=.62, sx=1.05, cam=cam); debu(im, cam, u, 12, 4, (120, 500, 840, 900), 16, .55)
    return cahaya(im, u, [(*layar(cam, 200, 640), 1100 * cam[0] ** .5, .92, PAGI), (*layar(cam, 560, 1230), 420, .22, HANGAT)], biru=1.30, jenuh=.58)
def rapi(u, T, p, M):
    cam = kamera((0, 1.10, 540, 900), (T, 1.45, 540, 830))(u); im = latar_jauh('bg_ruang', cam); q = eio((u - T + 1.0) / .6); cermin(im, cam, u, kain=0, ayun=.35 + .9 * q, tonjol=.80 * q, tx=430, ty=800); tempel(im, S['tonjol'], dx=640 - 540, dy=-20, cam=cam, sx=.96, alpha=.74 * q); debu(im, cam, u, 12, 9, (120, 300, 840, 1100), 16, .5)
    return cahaya(im, u, [(*layar(cam, 200, 560), 1100 * cam[0] ** .5, .92, PAGI)], biru=1.30, jenuh=.58)
# 11. "Lagi nemenin Kakek dandan."
def _akhir(u, p, M, cam):
    a, n, d = p['ada'], p['nemenin'], p['dandan']; im = latar_jauh('bg_ruang', cam); v = keluar((u - n) / .6); w = keluar((u - d + .1) / .6); k = 40 + 118 * v + 5 * math.sin(u * 1.6)
    def dl(q): tangan(q, cam, 'tw', (110 + 126 * v, 800), .80, 1.40, .8, .4, u, jari=()); tangan(q, cam, 'to', (110 + 126 * w, 1090), .80, 1.36, .8, .4, u, jari=())
    cermin(im, cam, u, ox=90, kain=k, isi=dl, tonjol=.75 * v, tx=520, ty=720); _tepi_jari(im, cam, u, 'tw', (100 + 140 * v, 800), .80, 1.40) if v > .02 else None; _tepi_jari(im, cam, u + .8, 'to', (100 + 140 * w, 1090), .80, 1.36) if w > .02 else None
    nenek(im, cam, (196, 1210), .84, u, lirik=(18 - 6 * v, 8 - 14 * v), m=M.m('tamu_tua'), rot=.03 + .05 * v, melotot=.15 + .55 * v); rara(im, cam, (838, 1330), .86, u + 1.4, lirik=(-22 * (1 - eio((u - n) / .3)) - 4, -4), m=M.m('tamu_anak'), rot=-.04 + .02 * math.sin(u * 2.4), alis=.4, senyum=u > a - .1)
    tempel(im, S['meja'], dy=150, cam=cam); yb = int(layar(cam, 0, 1912)[1])
    if 8 < yb < H: im[yb:] = im[yb - 8:yb - 3].mean((0, 1)).astype(np.uint8)
    x = eio((u - a + .1) / .5); X, Y = 700, 1990 - 330 * x; tangan(im, cam, 'tr', (X, Y), .82, -.16, .8, [.3, .25, .3, .35, .1], u); tempel(im, S['jam_ikat'], dx=X - 540 + 6, dy=Y + 30 - 832, sx=.86, rot=-.16, cam=cam); return im
def _siang(im, u, cam): return cahaya(im, u, [(*layar(cam, 180, 520), 1150 * cam[0] ** .5, .78, PAGI), (*layar(cam, 560, 1150), 640, .32, HANGAT)], biru=1.26, jenuh=.60)
def akhir(u, T, p, M): a, n, d = p['ada'], p['nemenin'], p['dandan']; cam = kamera((0, 1.10, 440, 1060), (a - .2, 1.20, 420, 1060), (a + .45, 1.24, 660, 1120), (n, 1.26, 650, 1110), (n + .8, 1.05, 540, 1000), (d, 1.12, 530, 980), (T, 1.34, 480, 930), batas=(0, 0, W, 1900))(u); return _siang(_akhir(u, p, M, cam), u, cam)
def radio(u, T, p, M):
    a = p['tanya']; cam = kamera((0, 1.36, 480, 930), (a - .3, 1.62, 470, 900), (a + .6, 1.0, 540, 960), (T, 1.0, 540, 960))(u); isi = _siang(_akhir(u + 9, dict(ada=-9, nemenin=-9, dandan=-9), M, cam), u, cam); z = (u - a - .05) / 1.25; tp = (u - T + 1.80) / .8
    if z > 0: KAM.clear()
    return panggung_radio(isi, z, u, tutup=max(0, tp), intip=max(0, (u - T + 1.02) / .4), tk='tw') if z > 0 else isi
ADEGAN = dict(cermin_awal=cermin_awal, fotoduka=fotoduka, nenek_tanya=nenek_tanya, nyari=nyari, pesan=pesan, kotak=kotak, toni=toni, malam=malam, buka=buka, pantulan=pantulan, bantal=bantal, rapi=rapi, akhir=akhir, radio=radio)

def sampul():
    cam = jaga((1.10, 520, 1030, 540, 960)); im = latar_jauh('bg_ruang', cam); cermin(im, cam, .9, ox=-60, kain=176, isi=_dalam(cam, .9, xy=(150, 880), s=1.12), tonjol=.9, tx=560, ty=740)
    _tepi_jari(im, cam, .9, xy=(150, 880), s=1.12, tk=[.22, .14, .2, .3, 0]); rara(im, cam, (740, 1390), 1.10, .9, lirik=(-22, -6), m=0, rot=-.04, alis=1.0); tangan(im, cam, 'tr', (706, 1610), .95, .02, .35, [.98, 0, .98, .98, .95], .9)
    return cahaya(im, .9, [(*layar(cam, 660, 820), 900, 1.36, HANGAT), (*layar(cam, 330, 850), 420, .42, DINGIN)], biru=.70, jenuh=.72, terang=1.12, vin=.8)
SAMPUL = dict(teks=('KAKEK LAGI', 'DANDAN'), y=1440)
