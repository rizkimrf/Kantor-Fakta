"""CERITA 11 'Bukan Urusan Kita' (Surabaya 1996). Dilihat dari dasar selokan: susunan 'jalan' (Bapak di bibir selokan, tangan pucat terulur dari bawah) = susunan 'balas' (Kakek es lilin di bibir selokan, tangan Bapak terulur dari bawah): SAMA, orangnya bertukar.
Denah gang: tembok kampung di belakang, pohon nangka di kanan, selokan membujur di tepi jalan depan; satu tutupnya hilang tepat di bawah pohon (dunia x 446-896).
(u detik sejak adegan mulai, T lama adegan, p penanda waktu, M konteks) -> bingkai jadi."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from nangka import *
BR = (0, 0, W, H); KAKI = 1384                                    # telapak kaki orang di jalan
def _tl(n, s): return KAKI - (676 if n == 'r' else 938 if n in ('eh', 'es') else 916 if n == 'ib' else 944) * s
def _mata(im, cam, u, k=1.0):
    """dua titik cahaya kecil di dalam lubang selokan: sudah ada sejak awal, tidak pernah disebut"""
    q = k * (1 - kedip(u, 3, 2.3)); q > .03 and [tempel(im, S['titik'], dx=SL[0] + d - 540, dy=SL[1] + 8 - 770, sx=1.1, cam=cam, alpha=q) for d in (-17, 17)]
def _malam(cam, *L): return [(*layar(cam, 214, 300), 700, .34, DINGIN), (*layar(cam, 540, 1200), 900, .62, DINGIN), *L]
# 1a. detik 0: wajah berdaun muncul dari lubang selokan, bibirnya minta tolong tanpa suara
def hitung(u, w=1.5): v = (u % w) / w; return .62 * math.sin(min(1, v / .30) * math.pi) ** 1.2 if v < .30 else .72 * math.sin(min(1, (v - .36) / .34) * math.pi) ** 1.2 if .36 < v < .70 else 0.0
def awal(u, T, p, M):
    cam = jaga((1.0 + .022 * u, 540, 960, 540, 960), BR); im = (gang_nangka(jaga((1.7, 760, 1000, 540, 900), BR), u) * .72).astype(np.uint8); s = 1.60; kakek_es(im, cam, 'eh', (540, 1180), s, u, kepala=dict(lirik=(0, 2), m=hitung(u + .32), sipit=.18, alis=1.0, rot=.012 * math.sin(u * 2)), kaki=None, kiri=(-120, 420), kanan=(120, 420)); tempel(im, S['sl_dinding'], dy=1590 - BB, cam=cam)
    return cahaya(im, u, [(540, 940, 660, .92, FOTO), (180, 420, 620, .40, DINGIN), (900, 1640, 620, .40, HANGAT)], biru=.86, jenuh=.62, terang=1.18)
# 1b. Rara menunjuk pohon, tidak ada siapa-siapa
def tanya(u, T, p, M):
    a = p['ada']; cam, _ = bidik(u, T, (0, (1.18, 500, 1010), (1.28, 520, 1010)), batas=BR); im = gang_nangka(cam, u); _mata(im, cam, u); q = eio((u + .1) / .4)
    orang(im, cam, 'bp', (190, _tl('bp', .74)), .74, u + 1, kiri=(-122, 424), kanan=(116, 424), kepala=dict(lirik=(campur(20, 10, q), 6), m=0, alis=.3, sipit=.6, rot=.02, mulut='bp_murung'))
    orang(im, cam, 'r', (440, _tl('r', .80)), .80, u, kiri=(-96, 268), kanan=(campur(150, 252, q), campur(180, 52, q) + 4 * math.sin(u * 4)), tkanan='buka', depan=('kiri', 'kanan'), condong=.03, kepala=dict(lirik=(campur(24, -18, eio((u - a - .1) / .3)), -10 * (u < a + .1)), m=M.m('tamu_anak'), alis=.9, rot=.06)); return cahaya(im, u, _malam(cam, (*layar(cam, 330, 900), 640, .96 * lampu(u), HANGAT)), biru=.92, jenuh=.68, terang=1.16)
# 2 & 11. dari dasar selokan (susunan sama)
SA = .74; YA = BB + 178                                          # telapak kaki orang di bibir selokan
K1, K2 = ((1.04, 540, 940), (1.12, 548, 925)), ((1.62, 590, 560), (1.78, 592, 555))
def _ulur(im, cam, u, n, q, cermin=1): TG.tangan(im, cam, n, (300 + 6 * math.sin(u * 3.1), campur(2350, 1690, q) + 8 * math.sin(u * 2.3)), .92, .20, .9, [.22, .16, .20, .30, .2], u, cermin=cermin, gerak=1.6)
def jalan(u, T, p, M):
    b = p['bukan']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); j = p['jalan']; g = eio((u - j) / .5); x = 600 - 8 * math.sin(u * 5) * g
    def atas(q): orang(q, cam, 'r', (300, YA - 676 * SA), SA, u, kiri=(-96, 268), kanan=(campur(98, 196, .8), 214), depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(6, 26, g), campur(26, -10, g)), m=0, alis=.7, rot=.03)); orang(q, cam, 'bp', (x, YA - 944 * SA), SA, u, kiri=(-204, 236), kanan=(120, 424), depan=('kanan', 'kiri'), kepala=dict(lirik=(campur(-6, -22, g) if n == 0 else 22, campur(14, 2, g)), m=M.m('tamu_pria'), alis=.2, sipit=.66, rot=-.02))
    im = dari_selokan(cam, u, atas); n == 0 and _ulur(im, cam, u, 'tw', eio((u - .9) / .9)); return cahaya(im, u, [(*layar(cam, 520, 620), 760 * cam[0] ** .5, 1.02 * lampu(u), HANGAT), (*layar(cam, 300, 1560), 460, .72, FOTO), (*layar(cam, 236, 250), 620, .40, DINGIN)], biru=.88, jenuh=.66, terang=1.12)
def balas(u, T, p, M):
    b = p['bukan']; cam, n = bidik(u, T, (0, *K1), (b - .10, *K2), batas=BR); g = eio((u - p['jalan']) / .5); x = 600 - 8 * math.sin(u * 2.4) * g
    def atas(q): tempel(q, S['termos'], dx=310 - 540, dy=BB + 40 - 1092, sx=.62, cam=cam); kakek_es(q, cam, 'eh', (x, YA - 938 * SA), SA, u, jaket=True, senyum=n == 1, kepala=dict(lirik=(campur(-6, -20, g) if n == 0 else 2, campur(14, 12, g)), m=M.m('kakek'), alis=.4, sipit=.30, rot=-.02), kiri=(-204, 236), kanan=(120, 420), depan=('kanan', 'kiri'))
    im = dari_selokan(cam, u, atas); n == 0 and _ulur(im, cam, u, 'tp', eio((u + .3) / .6)); return cahaya(im, u, [(*layar(cam, 560, 600), 700 * cam[0] ** .5, 1.0, FOTO), (*layar(cam, 300, 1560), 480, .80, DINGIN), (*layar(cam, 236, 250), 620, .44, DINGIN)], biru=.90, jenuh=.62, terang=1.18)
# 3. semua yang lewat
def _jalan(im, cam, n, x, s, u, k, kepala, doa=0.0, **kw):
    y = _tl(n, s) - 7 * abs(math.sin(u * k)); f = __import__('pagar').orang_ibu if n == 'ib' else orang; g = 3 * math.sin(u * k)
    h = f(im, cam, n, (x, y), s, u, kiri=(campur(-122, -78, doa), campur(420, 236, doa) + g * (1 - .7 * doa)), kanan=(campur(122, 78, doa), campur(420, 236, doa) - g * (1 - .7 * doa)), tkiri=None if doa > .5 else 'bulat', tkanan=None if doa > .5 else 'bulat', depan=('kiri', 'kanan'), kepala=kepala, ayun=.04 * math.sin(u * k), **kw)
    if doa > .5: [TG.tangan(im, cam, 'to' if n == 'om' else 'tr', h[q][:2], .36, -sg * .10, .5, [.12, .10, .12, .16, .3], u, cermin=sg, muka=True, potong=1262, gerak=.4) for q, sg in (('kiri', -1), ('kanan', 1))]      # menadahkan tangan
    return h
def semua(u, T, p, M):
    b, c = p['doa'], p['terus']; cam, n = bidik(u, T, (0, (1.12, 560, 1010), (1.20, 580, 1010)), (b - .10, (1.26, 520, 940), (1.34, 545, 930)), (c - .10, (1.06, 540, 1000), (1.12, 540, 1000)), batas=BR); im = gang_nangka(cam, u); _mata(im, cam, u)
    if n == 0: x = campur(120, 540, u / max(1, b)); _jalan(im, cam, 'pm', x, .74, u, 5.4, dict(lirik=(campur(8, 24, eio((u - .5) / .4)), 10), m=0, alis=.9, sipit=.30, rot=.03, mulut='bp_murung'))
    elif n == 1: e = (u - b) / max(.8, c - b); _jalan(im, cam, 'om', campur(650, 760, e), .78, u, 6.5, dict(lirik=(-6, 14), m=hitung(u, .8) * .6, alis=1.1, sipit=.5), 1.0); _jalan(im, cam, 'ib', campur(270, 380, e), .78, u + 1, 6.5, dict(lirik=(4, 12), m=hitung(u + .3, .7) * .6, alis=1.0, sipit=.5), 1.0)
    else: e = (u - c); _jalan(im, cam, 'om', 700 + 400 * e, .74, u, 11, dict(lirik=(24, 0), m=0, alis=1.2, sipit=.3, mulut='bp_murung')); _jalan(im, cam, 'ib', 330 + 400 * e, .74, u + 1, 11, dict(lirik=(24, 0), m=0, alis=1.2)); _jalan(im, cam, 'pm', -80 + 400 * e, .74, u + 2, 11, dict(lirik=(24, 0), m=0, alis=1.2, sipit=.3, mulut='bp_murung'))
    return cahaya(im, u, _malam(cam, (*layar(cam, 480, 980), 720, .80 * lampu(u), HANGAT)), biru=.98, jenuh=.62, terang=1.18)
# 4. "Dingin, Nak." -> menerkam
def dingin(u, T, p, M):
    lj = eio((u - T + .40) / .18); cam = (1, 540, 960, 540, 960); im = (bata((1.0, 540, 960, 540, 960)) * .62).astype(np.uint8); s = 1.86 + .10 * eio(u / T) + 1.05 * lj; gg = .012 * math.sin(u * 23) * (1 - lj)   # menggigil
    kakek_es(im, cam, 'eh', (540, 1330 + 260 * lj), s, u, kepala=dict(lirik=(0, 4), m=max(M.m('kakek'), .9 * lj), sipit=campur(.34, .02, lj), alis=1.2, rot=gg), kaki=None, kiri=(-120, 420), kanan=(120, 420)); return cahaya(im, u, [(540, 900, 800, 1.10, FOTO), (180, 300, 560, .34, DINGIN)], biru=.78, jenuh=.62, terang=1.14)
# 5. Rara mengenali suaranya; termosnya sendirian
def kenal(u, T, p, M):
    b = p['yang']; cam, n = bidik(u, T, (0, (1.62, 400, 960), (1.76, 410, 955)), (b - .10, (1.70, 330, 1170), (1.86, 330, 1190)), batas=BR); im = gang_nangka(cam, u)
    if n == 0:
        q = eio(u / .35); orang(im, cam, 'bp', (250, _tl('bp', .74)), .74, u, kiri=(-122, 424), kanan=(116, 424), kepala=dict(lirik=(24, 12), m=0, alis=1.1, sipit=.35, rot=.03, mulut='bp_murung')); orang(im, cam, 'r', (510, _tl('r', .80) - 12 * abs(math.sin(u * 7)) * (u < 2 * math.pi / 7)), .80, u, kiri=(campur(-96, -214, q), campur(268, 96, q) + 6 * math.sin(u * 9)), kanan=(120, 250), depan=('kanan', 'kiri'), kepala=dict(lirik=(-26, -12), m=M.m('tamu_anak'), alis=1.1, rot=-.06)); L = [(*layar(cam, 420, 900), 720, 1.0 * lampu(u), HANGAT)]
    else: tempel(im, S['termos'], dx=330 - 540, dy=1360 - 1092, sx=.94, rot=-.03, cam=cam); [tempel(im, S['dn_jatuh'], dx=x - 540, dy=y - 960, sx=z, sy=z * .8, rot=r, cam=cam) for x, y, z, r in ((300, 1066, .40, 1.2), (396, 1058, .32, .3), (236, 1366, .42, 2.0), (420, 1372, .38, 4.0))]; daun_jatuh(im, cam, u, 4, 6, (220, 520, 700, 1340)); L = [(*layar(cam, 330, 1220), 640, .92 * lampu(u, 2), HANGAT)]
    return cahaya(im, u, _malam(cam, *L), biru=.86, jenuh=.66 if n == 0 else .52, terang=1.14)
# 6. lubangnya
def selokan(u, T, p, M):
    b = p['tutup']; cam, n = bidik(u, T, (0, (1.35, 640, 1250), (2.05, 680, 1440)), (b - .10, (1.0, 540, 940), (1.10, 540, 900)), batas=BR)
    if n == 0: im = gang_nangka(cam, u); daun_jatuh(im, cam, u, 4, 9, (560, 820, 900, 1470)); _mata(im, cam, u); tempel(im, S['sandal'], dx=540 - 540 - 40, dy=1420 - 940, sx=.34, sy=.30, rot=.1, cam=cam); return cahaya(im, u, _malam(cam, (*layar(cam, 680, 1400), 560 * cam[0] ** .5, .80, HANGAT)), biru=.98, jenuh=.56, terang=1.16)
    v = (u - b) / max(1, T - b); pg = eio(v * 1.4); im = dari_selokan(cam, u); im[:int(max(0, layar(cam, 0, BB)[1]))] = cv2.addWeighted(cv2.convertScaleAbs(im, alpha=1.7), pg, im, 1 - pg, 0)[:int(max(0, layar(cam, 0, BB)[1]))]; _ulur(im, cam, u, 'tw', 1 - .75 * eio((v - .35) / .6)); return cahaya(im, u, [(*layar(cam, 440, 500), 820, .60 + .36 * pg, PAGI), (*layar(cam, 300, 1560), 480, .82, FOTO)], biru=1.0, jenuh=.46, terang=1.18)
# 7. Bapak menunduk; yang di belakangnya mendengar
def kira(u, T, p, M):
    h = p['hantu']; cam, _ = bidik(u, T, (0, (1.02, 540, 960), (1.12, 550, 940)), batas=BR); im = (gang_nangka(jaga((1.55, 640, 1000, 540, 960), BR), u) * .8).astype(np.uint8); v = eio((u - .5) / 1.0); lp = im.copy(); kakek_es(lp, cam, 'eh', (216, 930), .74, u, kepala=dict(lirik=(22, 4), sipit=.3, alis=.8), kiri=(-120, 420), kanan=(120, 420)); im = cv2.addWeighted(lp, .92 * v, im, 1 - .92 * v, 0)
    orang(im, cam, 'bp', (640, 1080), 1.24, u, kiri=(-122, 424), kanan=(116, 424), kepala=dict(lirik=(campur(-14, 4, eio((u - h) / .3)), 16), m=M.m('tamu_pria'), alis=1.3, sipit=.86, rot=-.05, air=u - h + .1, mulut='bp_murung')); return cahaya(im, u, [(*layar(cam, 640, 940), 640, 1.04 * lampu(u), HANGAT), (*layar(cam, 216, 760), 360, .72 * v, FOTO), (150, 300, 560, .30, DINGIN)], biru=.84, jenuh=.62, terang=1.12)
# 8. jaket Rara
def jaket(u, T, p, M):
    d = p['dipakai']; cam, n = bidik(u, T, (0, (1.10, 540, 820), (1.20, 540, 830)), (d - .10, (1.30, 540, 860), (1.42, 540, 850)), batas=BR)
    if n == 0:
        q = eio((u - .1) / .6); hy = campur(300, 330, q)
        def atas(k): orang(k, cam, 'r', (540, 640), 1.02, u, kiri=(-96, campur(180, 196, q)), kanan=(96, campur(180, 196, q)), depan=(), tanpa=('kiri', 'kanan'), condong=.0, kepala=dict(lirik=(0, 30), m=M.m('tamu_anak'), alis=.7, rot=.04))
        im = dari_selokan(cam, u, atas); jx, jy = 540, campur(900, 948, q) + 5 * math.sin(u * 2.4); tempel(im, S['jaket'], dx=jx - 540, dy=jy - 800, sx=1.0, rot=.03 * math.sin(u * 2.1), cam=cam); [orang_lengan(im, cam, 'r', (540, 640), 1.02, u, sd, ((jx + sg * 74 - 540) / 1.02, (jy + 6 - 640) / 1.02), siku=(None, None)) for sd, sg in (('kiri', -1), ('kanan', 1))]
        v = eio((u - .7) / .7); [TG.tangan(im, cam, 'tw', (540 + sg * 190, campur(2100, 1560, v)), .74, -sg * .16, .8, [.12, .10, .14, .2, .2], u, cermin=sg) for sg in (-1, 1)]; return cahaya(im, u, [(*layar(cam, 540, 640), 760, 1.06 * lampu(u), HANGAT), (*layar(cam, 540, 1420), 460, .66, FOTO)], biru=.86, jenuh=.70, terang=1.12)
    im = (bata(cam) * .74).astype(np.uint8); w = eio((u - d - .25) / .5); kakek_es(im, cam, 'eh', (540, 1060), 1.12, u, jaket=True, senyum=w > .4, daun_=1.0, kepala=dict(lirik=(2, campur(-12, -4, w)), sipit=campur(.30, .62, w), alis=.6, rot=.03), kaki=None, kiri=(-60, 210), kanan=(60, 214), depan=('kiri', 'kanan')); return cahaya(im, u, [(*layar(cam, 540, 860), 660, .92, FOTO), (*layar(cam, 540, 1240), 460, .62 * lampu(u), HANGAT)], biru=.80, jenuh=.72, terang=1.14)
# 9. motor Bapak
def _bapak_motor(im, cam, x, s, u, rot, lirik, m=0, alis=0, sipit=.6):
    """Bapak duduk di motor: pinggulnya di sadel (370,1070 lokal motor), kedua tangan di setang"""
    c = di(cam, (540, 1408), (x, KAKI + 8), s); a, b = math.cos(rot), math.sin(rot); P_ = lambda px, py: (x + s * (a * (px - 540) - b * (py - 1408)), KAKI + 8 + s * (b * (px - 540) + a * (py - 1408))); return P_
def selip(u, T, p, M):
    k, d = p['selip'], p['depan']; cam, n = bidik(u, T, (0, (1.10, 520, 1000), (1.18, 540, 1010)), (d - .08, (1.20, 470, 1230), (1.34, 480, 1270)), batas=BR); im = gang_nangka(cam, u, 1.6); s = .74
    if n == 0:
        e = max(0, u - k); x = campur(-170, 500, min(1, u / k)) + 116 * (1 - math.exp(-2.6 * e)); rot = -.30 * eio(e / .35) + .012 * math.sin(u * 9); P_ = _bapak_motor(im, cam, x, s, u, rot, 0); bx, by = P_(400, 1070); th = rot * .8; sb = .72
        hip = 446 * sb; nk = (bx + hip * math.sin(th), by - hip * math.cos(th)); hx, hy = P_(652, 914); c_, q_ = math.cos(-th), math.sin(-th); lx, ly = (hx - bx) / sb, (hy - by) / sb; loc = (c_ * lx - q_ * ly, q_ * lx + c_ * ly + 446)
        tempel(im, S['tk_bp_duduk'], dx=bx - NX, dy=by - NY - 446, sx=sb, sy=sb * .8, rot=th, cam=cam, p=(NX, NY + 446)); motor(im, cam, (x, KAKI + 8), s, putar=(x + 260) / (108 * s), rot=rot, t=u)
        orang(im, cam, 'bp', (bx, by - hip), sb, u, kaki=None, condong=th, kiri=(loc[0] - 20, loc[1] + 6), kanan=loc, depan=('kiri', 'kanan'), kepala=dict(lirik=(24, campur(2, 12, eio(e / .2))), m=.8 * eio(e / .15), alis=1.5 * eio(e / .15), sipit=campur(.55, .04, eio(e / .15)), mulut='bp_murung')); lx_, ly_ = layar(cam, *P_(900, 1010)); return silau(cahaya(im, u, _malam(cam, (lx_, ly_, 460, .52, HANGAT), (*layar(cam, x, 900), 460, .60, HANGAT)), biru=1.02, jenuh=.60, terang=1.16), *layar(cam, *P_(782, 988)), 90, .7)
    c = di(cam, (540, 1408), (330, 1420), .74); im_ = im; [tempel(im_, S['mt_roda'], dx=x_ - 540, dy=1356 - 960, sy=.44, cam=c, rot=0) for x_ in (330, 760)]; tempel(im_, S['mt_badan'], sy=.46, cam=c); r = u * 5; daun_jatuh(im, cam, u, 6, 12, (480, 860, 900, 1470)); _mata(im, cam, 9, 0); o = cahaya(im, u, _malam(cam, (*layar(cam, 640, 1390), 460, 1.0 * (1 + .10 * halus(u, 17)), HANGAT)), biru=1.0, jenuh=.54, terang=1.16); return silau(o, *layar(cam, 506, 1386), 90, .6 * (1 + .2 * halus(u, 17)))
# 10. sekarang Bapak yang di bawah
def tolong(u, T, p, M):
    a = p['ada']; cam, _ = bidik(u, T, (0, (1.04, 540, 960), (1.16, 540, 930)), batas=BR); im = (bata(cam) * .92).astype(np.uint8); q = eio((u - .05) / .3); g = 12 * math.sin(u * 7)
    orang(im, cam, 'bp', (540, 1130), 1.26, u, kiri=(-190, campur(300, 40, q) + g), kanan=(190, campur(300, 24, q) - g), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kepala=dict(lirik=(12 * math.sin(u * 2.4), -14), m=M.m('tamu_pria'), alis=1.6, sipit=.04, rot=.03 * math.sin(u * 4))); tempel(im, S['bp_daun'], cam=di(cam, (540, 1015), (540, 1117), 1.26), rot=.03 * math.sin(u * 4) + .011 * halus(u, 1.2, 4)); return cahaya(im, u, [(540, 520, 800, 1.0, DINGIN), (*layar(cam, 540, 900), 560, .56 * lampu(u), HANGAT)], biru=.88, jenuh=.62, terang=1.16)
# 12. Ratih: di bawah pohon itu masih ada yang berdiri
def radio(u, T, p, M):
    c = (1.0, 540, 960, 540, 960); isi = gang_nangka(c, u); kakek_es(isi, c, 'eh', (560, _tl('eh', .70)), .70, u, jaket=True, kepala=dict(lirik=(0, 6), sipit=.3), kiri=(-120, 420), kanan=(120, 420)); _mata(isi, c, u); isi = cahaya(isi, u, _malam(c, (560, 900, 520, .86, FOTO), (690, 1450, 420, .5, HANGAT)), biru=1.0, jenuh=.66, terang=1.22); KAM.clear(); return panggung_radio(isi, u / 1.2, u, tutup=max(0, (u - T + 1.4) / .8), redup=.92 - .30 * eio((u - T + 2.25) / .55))
ADEGAN = dict(awal=awal, tanya=tanya, jalan=jalan, semua=semua, dingin=dingin, kenal=kenal, selokan=selokan, kira=kira, jaket=jaket, selip=selip, tolong=tolong, balas=balas, radio=radio)
def sampul():
    cam = (1.0, 540, 960, 540, 960); im = (gang_nangka(jaga((1.7, 760, 1000, 540, 900), BR), .9) * .8).astype(np.uint8); kakek_es(im, cam, 'eh', (540, 1370), 1.42, .9, kepala=dict(lirik=(0, 2), m=.7, sipit=.16, alis=1.0), kaki=None, kiri=(-120, 420), kanan=(120, 420)); tempel(im, S['sl_dinding'], dy=1660 - BB, cam=cam); return cahaya(im, .9, [(540, 1120, 700, 1.0, FOTO), (180, 420, 620, .44, DINGIN), (900, 1660, 620, .44, HANGAT)], biru=.90, jenuh=.64, terang=1.20)
SAMPUL = dict(teks=('POHON ITU', 'MINTA TOLONG'), y=396)
