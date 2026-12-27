"""CERITA 15 'Pinjam Dulu' (Pontianak 1995). Susunan 'janji' (Paman berdiri di kiri memegang uang obat, Kakek duduk di dipan) = susunan 'balas' (Kakek berdiri di kiri menerima napas Paman, Paman duduk di dipan): SAMA, orangnya bertukar.
Denah: KAMAR PAMAN (dulu kamar Kakek) = ambalan kiri, foto Kakek berpita di tengah (tidak ada di kilas balik), jendela kanan atas, dipan kanan. KAMAR RARA = papan ungu, sandaran kayu.
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from pinjam import *
BR = (0, 0, W, H)
def _tl(n, s): return KAKI - (676 if n == 'r' else 938 if n == 'kk' else 944) * s
def _sinar(cam, *L, malam=True): return [(*layar(cam, 805, 480), 520 * cam[0] ** .5, .46 if malam else 1.0, DINGIN if malam else PAGI), *L]
def _dekap(im, cam, n, xy, s, u, kepala, bs=.44, bx=0, by=250, arah=1, hantu=False, rot=0.0, **k):
    """memegang celengan dengan dua tangan di depan badan"""
    f = (lambda *a, **q: kakek_h(*a, **q)) if hantu else (lambda im, cam, xy, s, t, **q: orang(im, cam, n, xy, s, t, **q)); f(im, cam, xy, s, u, kiri=(-96, 220), kanan=(96, 220), depan=(), tanpa=('kiri', 'kanan'), kepala=kepala, **k); q = 190 * bs / s
    celengan(im, cam, (xy[0] + bx * s, xy[1] + by * s + 150 * bs), bs, rot + .015 * math.sin(u * 1.7), arah)
    def tg(): [orang_lengan(im, cam, n, xy, s, u, sd, (bx + sg * q, by + 6), siku=(None, None)) for sd, sg in (('kiri', -1), ('kanan', 1))]
    if hantu:
        with koinmata(): tg()
    else: tg()
# 1a. detik 0: Kakek bermata koin mendengarkan celengan yang gemerincing sendiri
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = (kamar_paman(jaga((1.5, 420, 880, 540, 960), BR), u, celeng=False, foto=False) * .74).astype(np.uint8); g = goyang(u)
    kakek_h(im, cam, (540, 1190), 1.58, u, kepala=dict(m=0, alis=.8, rot=.05 + .25 * g), kaki=None, kiri=(-120, 420), kanan=(120, 420)); celengan(im, cam, (540, 2010), .98, g); return cahaya(im, u, [(540, 860, 720, .98, FOTO), (540, 1560, 560, .62, HANGAT), (140, 420, 560, .34, HANGAT)], biru=.86, jenuh=.72, terang=1.14)
# 1b. celengan di ambalan kamar Rara, tidak ada yang memegang
def bunyi(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.35, 850, 470), (2.55, 850, 466)), batas=BR); im = dinding_rara(cam); g = goyang(u + .1, .55); celengan(im, cam, (850, 562), .52, g); return cahaya(im, u, [(*layar(cam, 890, 440), 680, 1.02 * lampu(u), HANGAT), (120, 300, 620, .40, DINGIN)], biru=.95, jenuh=.72, terang=1.14)
# 1c. Rara mengadu ke Paman
XR, XP = 330, 760
def _kamar_r(cam): im = dinding_rara(cam); tempel(im, S['ka_sandaran'], cam=cam); return im
def tanya(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.34, 540, 850), (1.42, 540, 845)), batas=BR); im = _kamar_r(cam); orang(im, cam, 'pm', (XP, 830), .86, u + 1, kiri=(-122, 424), kanan=(118, 424), kaki=None, kepala=dict(lirik=(-22, 14), m=0, alis=.2, sipit=.66, rot=.02)); g = goyang(u, 1.1, .05)
    _dekap(im, cam, 'r', (XR, 960), .92, u, dict(lirik=(26, -10), m=M.m('tamu_anak'), alis=.9, rot=.05), bs=.52, by=232, rot=g, kaki=None); return cahaya(im, u, [(*layar(cam, 540, 760), 900, 1.0, PAGI), (*layar(cam, 330, 900), 460, .30, HANGAT)], biru=1.0, jenuh=.74, terang=1.10)
# 2. "Tikus itu." lalu celengannya sudah di tangan Paman
def salah(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.74, 760, 700), (1.86, 760, 692)), batas=BR); im = _kamar_r(cam); orang(im, cam, 'pm', (XP, 830), .86, u, kiri=(-122, 424), kanan=(118, 424), kaki=None, kepala=dict(lirik=(campur(-20, 20, eio((u - .7) / .3)), 6), m=M.m('tamu_pria'), alis=.1, sipit=.72, rot=-.02)); return cahaya(im, u, [(*layar(cam, 760, 690), 820, 1.02, PAGI)], biru=1.0, jenuh=.72, terang=1.10)
def ambil(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.34, 560, 850), (1.44, 590, 850)), batas=BR); im = _kamar_r(cam); q = eio((u + .1) / .5); orang(im, cam, 'r', (300, 960), .92, u, kaki=None, kiri=(-96, 268), kanan=(150 - 30 * q, 190 + 40 * q), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(28, -2), m=0, alis=1.0, rot=.05))
    _dekap(im, cam, 'pm', (XP, 830), .86, u, dict(lirik=(-10, 16), m=M.m('tamu_pria'), alis=.6, sipit=.42, rot=-.03), bs=.52, bx=campur(-60, -10, q), by=campur(270, 246, q), kaki=None); return cahaya(im, u, [(*layar(cam, 620, 800), 860, 1.0, PAGI), (*layar(cam, 760, 1000), 420, .30, HANGAT)], biru=1.0, jenuh=.74, terang=1.10)
# 3. malam: Paman tidur; tangan pucat menaruh koin satu-satu
def malam(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.04, 540, 960), (1.16, 530, 950)), batas=BR); im = kamar_paman(cam, u); paman_tidur(im, cam, u); return cahaya(im, u, _sinar(cam, (*layar(cam, 200, 720), 560, .98 * lampu(u, 2), HANGAT), (*layar(cam, 800, 1060), 520, .52, DINGIN)), biru=1.12, jenuh=.60, terang=1.18)
KN3 = ((286, 930), (540, 950), (794, 930))
def hitung(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.10, 540, 960), (1.20, 540, 965)), batas=BR); im = kosong('mj_latar', cam); w = [p['satu'], p['dua'], p['pelan']]; x, y = 540, 380
    for i, a in enumerate(w):                                    # tangan turun menaruh koin tepat di kata, lalu naik lagi
        q0 = (w[i - 1] + .12) if i else -9; g = eio((u - q0) / max(.2, a - q0)) if i else eio((u + .5) / max(.3, a + .5)); xa = KN3[i - 1][0] if i else 540; ya = KN3[i - 1][1] if i else 380
        if u >= q0: x = campur(xa, KN3[i][0], g); y = campur(ya, KN3[i][1], g) - 150 * math.sin(math.pi * g) * (1 if i else .3)
    for i, a in enumerate(w): u >= a and koin(im, cam, KN3[i], 1.55, (-.2, .15, -.08)[i])
    n = sum(u >= a for a in w); z = eio((u - w[2] - .15) / .7); y -= 260 * z
    if n < 3: koin(im, cam, (x, y), 1.55, .1)
    TG.tangan(im, cam, 'tw', (x - 6, y - 322), 1.05, math.pi, .35, [.10, .12, .22, .34, .10], u, gerak=.5); return cahaya(im, u, [(540, 900, 800, 1.06 * lampu(u, 2), HANGAT), (540, 300, 560, .52, FOTO)], biru=.92, jenuh=.66, terang=1.12)
# 4. "Kurang." -> koinnya jatuh, menerkam
def kurang(u, T, p, M):
    lj = eio((u - T + .40) / .18); lp = u - T + .46; cam = (1, 540, 960, 540, 960); im = (kamar_paman(jaga((1.6, 420, 880, 540, 960), BR), u, celeng=False, foto=False) * (.74 - .5 * lj)).astype(np.uint8); s = 1.80 + .08 * eio(u / T) + 1.10 * lj; y = 1300 + 300 * lj; m = max(M.m('kakek'), .95 * lj); tg = lp <= 0
    kakek_h(im, cam, (540, y), s, u, koin_=tg, kepala=dict(m=m, sipit=0, lirik=(0, 4), alis=.9 + .5 * lj, rot=.05 * (1 - lj)), kaki=None, kiri=(-120, 420), kanan=(120, 420)); koin_mata_jatuh(im, cam, (540, y - 10 * s), s, lp); return cahaya(im, u, [(540, 900, 820, 1.12, FOTO), (180, 300, 560, .34, HANGAT)], biru=.80, jenuh=.66, terang=1.14)
# 5. Rara mengenalinya
XH = 330
def kenal(u, T, p, M):
    k = p['kok']; cam, _ = bidik(u, T, (0, (1.24, 530, 950), (1.34, 520, 945)), batas=BR); im = kamar_paman(cam, u); paman_tidur(im, cam, u); s = .84; h = kakek_h(im, cam, (XH, _tl('kk', s)), s, u, kiri=(-116, 416), kanan=(150, 236 + 4 * math.sin(u * 2)), tkanan='buka', kepala=dict(alis=1.0, rot=.05)); hx, hy, r = h['kanan']; [koin(im, cam, (hx + 20 + d, hy + 34 + e), .36, d * .02) for d, e in ((-14, 6), (14, 2))]
    q = eio((u - k) / .5); orang(im, cam, 'r', (720, _tl('r', .94)), .94, u, kiri=(-138 - 8 * q, 96 - 12 * q + 3 * math.sin(u * 2.2)), kanan=(98, 262), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-28, campur(-12, 0, q)), m=M.m('tamu_anak'), alis=campur(1.1, .7, q), rot=-.07)); return cahaya(im, u, _sinar(cam, (*layar(cam, 720, 960), 620, 1.0 * lampu(u), HANGAT), (*layar(cam, 330, 780), 520, .92, FOTO)), biru=.88, jenuh=.68, terang=1.14)
# 6. uang obat
def obat(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.80, 330, 730), (1.96, 330, 722)), batas=BR); im = kamar_paman(cam, u); s = .84; kakek_h(im, cam, (XH, _tl('kk', s)), s, u, kiri=(-116, 416), kanan=(116, 416), kepala=dict(m=M.m('kakek'), alis=1.2, rot=.04 + .02 * math.sin(u * 1.6))); return cahaya(im, u, [(*layar(cam, 330, 680), 760, 1.02, FOTO), (900, 1540, 620, .42, HANGAT)], biru=.84, jenuh=.68, terang=1.16)
def tunjuk(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.16, 560, 990), (1.30, 640, 1010)), batas=BR); im = kamar_paman(cam, u); paman_tidur(im, cam, u); s = .84; q = eio((u + .15) / .5); h = kakek_h(im, cam, (XH, _tl('kk', s)), s, u, kiri=(-116, 416), kanan=(campur(200, 300, q), campur(280, 226, q)), tkanan=None, depan=('kiri', 'kanan'), kepala=dict(m=M.m('kakek'), alis=.9, rot=.09)); hx, hy, r = h['kanan']
    TG.tangan(im, cam, 'tw', (hx, hy), .30, r + math.pi, .3, [.0, .95, 1.0, 1.0, .8], u, potong=1266); return cahaya(im, u, _sinar(cam, (*layar(cam, 840, 1060), 560, .92 * lampu(u), HANGAT), (*layar(cam, 330, 780), 520, .86, FOTO)), biru=.92, jenuh=.62, terang=1.16)
# 7. setahun lalu: uangnya di bawah bantal
LAMA = dict(biru=.80, jenuh=.50, terang=1.14)
def lalu(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.42, 720, 950), (1.52, 740, 960)), batas=BR); im = kamar_paman(cam, u, foto=False, celeng=False); q = eio((u - .95) / .8); s = .80; tg = (campur(172, 236, q), campur(96, 318, q)); y = DUDUK - 440 * s
    kakek_dipan(im, cam, 720, s, u, kiri=(-70, 372), kanan=tg, tanpa=('kanan',), depan=('kiri',), kepala=dict(lirik=(22, 14), m=0, alis=.5, sipit=.6, rot=.07)); wx, wy, r = orang_lengan(im.copy(), cam, 'kk', (720, y), s, u, 'kanan', tg, siku=(None, None))['kanan']; uang(im, cam, (wx - 46 * s * math.sin(r) + 40, wy + 46 * s * math.cos(r)), .54, .10); bantal(im, cam, (980, 1072), .34, 0, .06); orang_lengan(im, cam, 'kk', (720, y), s, u, 'kanan', tg, siku=(None, None)); return cahaya(im, u, _sinar(cam, (*layar(cam, 760, 860), 800, 1.10 * lampu(u), HANGAT)), **LAMA)
def bawah(u, T, p, M):
    cam, _ = bidik(u, T, (0, (2.30, 850, 1060), (2.46, 846, 1058)), batas=BR); im = kamar_paman(cam, u, foto=False, celeng=False, bantal_=False); a = eio((u - .15) / .6); b = eio((u - 1.0) / .8); hx = campur(560, 706, a) - 110 * b; uang(im, cam, (850 - 110 * b, 1116 + 6 * b), .46, -.03); bantal(im, cam, (980, 1072), .34, 0, .06)
    TG.tangan(im, cam, 'tp', (hx, 1112), .34, math.pi / 2, .4, [.16 + .3 * a, .2 + .3 * a, .26 + .3 * a, .34 + .3 * a, .1], u, cermin=-1, gerak=.6); return cahaya(im, u, [(*layar(cam, 880, 1060), 820, 1.10 * lampu(u), HANGAT)], **LAMA)
# 8 & 12. janji = balas
K1, K2 = ((1.28, 540, 930), (1.34, 535, 922)), ((1.70, 380, 755), (1.80, 384, 746))
SP, SK, SD, SG = .84, .84, .80, .76                                # Paman berdiri, Kakek berdiri, Kakek duduk, Paman duduk
TGN = lambda u: (300, 132 + 7 * math.sin(u * 4))
def janji(u, T, p, M):
    b = p['minggu']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = kamar_paman(cam, u, foto=False, celeng=False); kakek_dipan(im, cam, XD, SD, u, kiri=(-150, 238), kanan=(70, 372), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-20, -6), m=0, alis=1.2, sipit=.5, rot=-.05)); y = _tl('pm', SP); tg = TGN(u)
    orang(im, cam, 'pm', (XK, y), SP, u, kiri=(-122, 424), kanan=tg, tanpa=('kanan',), depan=('kiri',), kepala=dict(lirik=(20 if n == 0 else campur(18, -22, eio((u - b - .7) / .3)), 8), m=M.m('tamu_pria'), alis=.2, sipit=.6, rot=.03)); uang(im, cam, (XK + tg[0] * SP + 66, y + tg[1] * SP - 26), .52, -.7 + .04 * math.sin(u * 5)); orang_lengan(im, cam, 'pm', (XK, y), SP, u, 'kanan', tg, siku=(None, None))
    return cahaya(im, u, _sinar(cam, (*layar(cam, 500, 900), 900, 1.12 * lampu(u), HANGAT)), **LAMA)
def balas(u, T, p, M):
    b = p['minggu']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); im = kamar_paman(cam, u, pagi=True, celeng=False); yd = DUDUK - 446 * SG; _paman_sesak(im, cam, u, 0, lirik=(-22, -12), alis=1.5, sipit=.08, rot=-.05); y = _tl('kk', SK); tg = TGN(u * .6)
    kakek_h(im, cam, (XK, y), SK, u, kiri=(-116, 416), kanan=tg, tkanan='buka', depan=('kiri', 'kanan'), senyum=True, kepala=dict(m=M.m('kakek'), alis=.3, rot=.03)); napas(im, cam, u, (XD - 74, yd - 26), (XK + tg[0] * SK + 40, y + tg[1] * SK - 20), 6, .36)
    return cahaya(im, u, _sinar(cam, (*layar(cam, 320, 780), 560 * cam[0] ** .5, .98, FOTO), (*layar(cam, 750, 900), 560 * cam[0] ** .5, .62, HANGAT), malam=False), biru=.92, jenuh=.62, terang=1.12)
def _paman_sesak(im, cam, u, m=0, x=XD, **kp): g = .5 + .5 * math.sin(u * 6); return paman_dipan(im, cam, x, SG, u, kiri=(-26, 158 + 8 * g), kanan=(128, 424), depan=('kanan', 'kiri'), kepala=dict(m=max(m, .22 * g), **kp))
# 9. Rara memberikan celengannya
def beri(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.26, 530, 960), (1.36, 520, 960)), batas=BR); q = eio((u - .1) / .6); im = kamar_paman(cam, u, celeng=False); s = .84; kakek_h(im, cam, (XH, _tl('kk', s)), s, u, kiri=(-116, 416), kanan=(campur(124, 168, q), campur(330, 244, q)), tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(alis=1.2, m=0, rot=.08))
    _dekap(im, cam, 'r', (740, _tl('r', .94)), .94, u, dict(lirik=(-28, -6), m=M.m('tamu_anak'), alis=.7, rot=-.06), bs=.48, bx=campur(-20, -110, q), by=campur(236, 190, q), condong=-.03); return cahaya(im, u, _sinar(cam, (*layar(cam, 720, 960), 640, 1.02 * lampu(u), HANGAT), (*layar(cam, 330, 780), 500, .86, FOTO)), biru=.88, jenuh=.70, terang=1.14)
# 10. paginya
def dompet(u, T, p, M):
    q = eio((u - .25) / .5); cam, _ = bidik(u, T, (0, (1.06, 540, 960), (1.16, 540, 950)), batas=BR); im = (kamar_paman(jaga((1.7, 700, 1150, 540, 960), BR), u, pagi=True, celeng=False) * .62).astype(np.uint8); g = 10 * math.sin(u * 13) * eio((u - 1.0) / .2) * (1 - eio((u - 1.9) / .3)); yy = 940 + g
    tempel(im, S['dompet'], dx=0, dy=yy - 965, sx=campur(.62, 1.22, q), sy=1.22, cam=cam); w = 580 * campur(.62, 1.22, q) / 2
    for sg in (-1, 1): TG.tangan(im, cam, 'tp', (540 + sg * (w + 12), yy + 330), .98, -sg * .16, .35, [.30, .34, .40, .5, .1], u, cermin=-sg, gerak=.5)
    return cahaya(im, u, [(540, 900, 860, 1.04, PAGI)], biru=.98, jenuh=.68, terang=1.10)
def sesak(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.50, 700, 930), (1.62, 690, 915)), batas=BR); im = kamar_paman(cam, u, pagi=True, celeng=False); _paman_sesak(im, cam, u, 0, lirik=(-14 * eio((u - .8) / .4), 6), alis=1.3, sipit=.24, rot=.02 * math.sin(u * 6)); napas(im, cam, u, (XD - 74, DUDUK - 446 * SG - 26), (400, 985), 5, .36, naik=10, k=eio(u / .4)); return cahaya(im, u, _sinar(cam, (*layar(cam, 740, 860), 760, .92, PAGI), malam=False), biru=1.05, jenuh=.62, terang=1.10)
# 11. "Kek, napas saya!"
def minta(u, T, p, M):
    cam, _ = bidik(u, T, (0, (1.36, 540, 940), (1.42, 540, 935)), batas=BR); im = kamar_paman(cam, u, pagi=True, celeng=False); lp = im.copy(); v = eio(u / .6); kakek_h(lp, cam, (XK, _tl('kk', SK)), SK, u, kiri=(-116, 416), kanan=(116, 416), kepala=dict(alis=.5, m=0, rot=.03)); im = cv2.addWeighted(lp, v, im, 1 - v, 0); g = math.sin(u * 7)
    paman_dipan(im, cam, XD, SG, u, kiri=(-236, 170 + 8 * g), kanan=(26, 160), tkiri='buka', depan=('kanan', 'kiri'), kepala=dict(lirik=(-22, -10), m=M.m('tamu_pria'), alis=1.6, sipit=.04, rot=-.04 + .015 * g)); return cahaya(im, u, _sinar(cam, (*layar(cam, 740, 860), 660, .92, PAGI), (*layar(cam, 320, 780), 480, .70 * v, FOTO), malam=False), biru=1.0, jenuh=.62, terang=1.10)
# 13. Ratih: ia masih menghitung
def radio(u, T, p, M):
    c = (1.18, 600, 930, 540, 960); isi = kamar_paman(c, u, celeng=False); s = .86; y = DUDUK - 440 * s; kakek_dipan(isi, c, 640, s, u, True, kiri=(-96, 220), kanan=(96, 220), tanpa=('kiri', 'kanan'), depan=(), kepala=dict(alis=.6, m=0, rot=.04 + .02 * math.sin(u * 1.4))); celengan(isi, c, (640, y + 250 * s + 74), .52, goyang(u, .9, .04))
    with koinmata(): [orang_lengan(isi, c, 'kk', (640, y), s, u, sd, (sg * 118, 256), siku=(None, None)) for sd, sg in (('kiri', -1), ('kanan', 1))]
    isi = cahaya(isi, u, [(*layar(c, 640, 800), 640, 1.0, FOTO), (540, 1500, 800, .74, HANGAT), (900, 440, 500, .46, DINGIN)], biru=.92, jenuh=.70, terang=1.18); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, bunyi=bunyi, tanya=tanya, salah=salah, ambil=ambil, malam=malam, hitung=hitung, kurang=kurang, kenal=kenal, obat=obat, tunjuk=tunjuk, lalu=lalu, bawah=bawah, janji=janji, beri=beri, dompet=dompet, sesak=sesak, minta=minta, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = (kamar_paman(jaga((1.5, 420, 880, 540, 960), BR), .9, celeng=False, foto=False) * .80).astype(np.uint8); kakek_h(im, cam, (540, 1420), 1.46, .9, kepala=dict(m=0, alis=.8, rot=.03), kaki=None); return cahaya(im, .9, [(540, 1120, 760, 1.02, FOTO), (140, 420, 620, .52, HANGAT), (940, 1660, 620, .46, HANGAT)], biru=.90, jenuh=.74, terang=1.16)
SAMPUL = dict(teks=('MATANYA', 'TINGGAL KOIN'), y=392)
