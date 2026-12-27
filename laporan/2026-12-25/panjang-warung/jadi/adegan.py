"""TUJUH PIRING (video panjang 1, 16:9). Satu adegan = satu kalimat atau potongannya; daftar bidikan: ../bidikan.md.
Denah: meja panjang menghadap kita; pintu ke kamar belakang (tirai merah) di KANAN meja; di kamar, tirai yang sama ada di KIRI. Bangku di depan jendela warung. Bidikan tukang becak (2003) = bidikan Bapak (1998): SAMA."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from warung import *
from warung import _k, _isi_piring
A = {}                                                          # nama adegan -> fungsi
def adegan(*nama, **k0):
    def d(f):
        for n in nama: A[n] = f
        return f
    return d
# ---------------------------------------------------------------- cahaya
def malam(im, t, cam, L=(), k=1.0, terang=1.0): return cahayaL(im, t, [(*layar(cam, 960, 170), 640 * cam[0], 1.05 * k * lampu(t), HANGAT), *[(*layar(cam, x, y), r * cam[0], q, c) for x, y, r, q, c in L]], biru=.80, jenuh=.55, terang=terang)
def gelap(im, t, cam, L=(), terang=1.05, jenuh=.55): return cahayaL(im, t, [(*layar(cam, x, y), r * cam[0], q, c) for x, y, r, q, c in L], biru=1.0, jenuh=jenuh, terang=terang)
def siang(im, t, k=1.0, x=700, y=380): return cahayaL(im, t, [(x, y, 1250, .92 * k, PAGI)], biru=.85, jenuh=.80, terang=1.02)
def hidup(im, t, cam, x, y, r=620, k=1.0, c=HANGAT, biru=.72, jenuh=.72): return cahayaL(im, t, [(*layar(cam, x, y), r * cam[0], 1.05 * k * lampu(t), c)], biru=biru, jenuh=jenuh, terang=1.08)
# ---------------------------------------------------------------- meja makan
TM = (('tx', 150), ('sb', 350), ('ku', 550), ('pb', 750), ('tc', 950), ('pd', 1150))      # enam tamu; yang ketujuh Bapak
XB = 1352
def _lengan_sendok(im, cam, n, x, y, s, t, v, sg=1):
    """tangan kanan menggenggam sendok; v 0 = di piring, 1 = di mulut. Pergelangan selalu di bawah bahu supaya sikunya tidak berbalik"""
    wx, wy = campur(96, 62, v), campur(352, 178, v); r = campur(-.42, -.30, v); px, py = x + wx * s, y + (wy + 34) * s
    tempel(im, S['sd_'], dx=px - 540, dy=py - 1030, sx=1.18 * s / .41 * .62, rot=r, cam=cam); (orang_lengan(im, cam, n, (x, y), s, t, 'kanan', (wx, wy)))
def makan(im, cam, t, tamu, henti=0.0, bapak='lihat', lihat=0.0, piring=None, s=.41, lampu_=True, isi=None):
    """tamu = nama yang masih duduk; henti 1 = sendok berhenti; lihat 1 = semua menatap kita; bapak: None / 'lihat' / 'nunduk'"""
    if lampu_: tempel(im, S['wr_lampu'], rot=.014 * halus(t, .8), cam=cam)
    ada = [(n, x) for n, x in TM if n in tamu]; V = {}
    for i, (n, x) in enumerate(TM):
        if n not in tamu: continue
        ph = t * 2.5 + i * 1.9; v = (.5 - .5 * math.cos(ph)) ** 1.4 * (1 - henti); V[n] = v; td = 1 - lihat; tokohL(im, cam, n, (x, 634 + 12 * td), s, t + i * 1.7, kiri=(-92, 390), kanan=(92, 390), tanpa=('kanan',), depan=('kiri',), kaki=None, kepala=dict(lirik=(campur(0, (XB - x) * .0, lihat), 15 * td), sipit=.45 + .75 * td, m=max(0, .5 * math.sin(ph * 2)) * (v > .75), rot=.05 * math.sin(i * 2.2) * td))
    if bapak: orang(im, cam, 'bw', (XB, 634), s, t, kiri=(-92, 380), kanan=(92, 380), kaki=None, kepala=dict(lirik=(0, 0 if bapak == 'lihat' else 14), sipit=.42 if bapak == 'lihat' else 1.1, m=0, rot=.01, tutup=0, mulut='bp_murung')); tetesL(im, cam, t, XB - 4, 632, 780, 2.3, .4, .34)
    tempel(im, S['wr_meja'], cam=cam)
    for i, (n, x) in enumerate(TM):
        if n in tamu: tempel(im, S['pr_nasi'], dx=x + 6 - 540, dy=796 - 980, sx=.58, cam=cam); _lengan_sendok(im, cam, n, x, 634 + 12 * (1 - lihat), s, t + i * 1.7, V[n])
        elif isi and n in isi: tempel(im, S[isi[n]], dx=x + 6 - 540, dy=796 - 980, sx=.58, cam=cam)
    if bapak or piring: tempel(im, S[piring or 'pr_suap'], dx=XB + 6 - 540, dy=796 - 980, sx=.58, cam=cam)
    return im
def ruang(cam, k=1.0, pagi=False, tirai=0.0):
    im = kosongL('wr_latar', cam); pagi and tempel(im, S['wr_siang'], cam=cam)
    for q, sg in (('wr_tirai_a', -1), ('wr_tirai_b', 1)): tempel(im, S[q], sx=1.0 - tirai, sy=1, cam=cam)
    return im if k == 1 else cv2.convertScaleAbs(im, alpha=k)
SEMUA = tuple(n for n, _ in TM)
LB = [(XB, 560, 300, .42, FOTO), (330, 330, 420, .35, DINGIN), (650, 560, 620, .30, FOTO)]
def meja_(u, cam, L=LB, k=1.0, terang=1.0, **q): im = ruang(cam); makan(im, cam, u, q.pop('tamu', SEMUA), **q); return malam(im, u, cam, L, k, terang)
@adegan('buka')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 880, 575))); return meja_(u + 1.0, cam, terang=1.12)
@adegan('buka2')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.75, 520, 640), (1.95, 600, 640))); return meja_(u + 3.0, cam, terang=1.12)
@adegan('deret')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (2.0, 430, 620), (2.0, 930, 620))); return meja_(u + 5.2, cam, terang=1.12)
def suapan(im, u, n='tku', x=1010, isi='pb_nasi', luka=False):
    tempel(im, S[isi], dx=930 - 540, dy=760 - 1010, sx=.98); v = .5 - .5 * math.cos(u * 2.2); y = campur(400, 330, v); tempel(im, S['pb_sendok'], dx=x + 120 - 540, dy=y + 200 - 1220, sx=.86, rot=-1.95 + .10 * v, cam=CL); r_ = -1.05 + .15 * v; tangan(im, CL, n, (x + 330, y + 300), .74, rot=r_, tekuk=[.95, .95, .95, .95, .5], t=u, sebar=.4); lengan_bj(im, CL, {'tku': 'ku'}.get(n, 'ku'), (x + 330, y + 300), .74, r_)
@adegan('suap')
def _(u, T, p, M): im = kosongL('mj_dekat', jagaL((1.08 + .02 * u, 960, 540, 960, 540))); suapan(im, u); return cahayaL(im, u, [(900, 520, 760, .95, FOTO), (300, 100, 700, .35, HANGAT)], biru=.75, jenuh=.40, terang=1.08)
# ---------------------------------------------------------------- depan warung
@sprite('lr_padam')
def _padam(): K = Lebar(); K.datar(kotak(330, 330, 1280, 480), kL('#5d6f65')); K.datar(banyak(kotak(1196, 316, 268, 492), kotak(546, 358, 448, 258)), kL('#14110f', .05)); return dict(lr_padam=K.jadi((960, 540)))
def depan(cam, t, nyala=1.0, basah=False, bangku=True, papan='pn_nenek', retak=True, di_dalam=None):
    im = kosongL('lr_langit', cam); retak and tempel(im, S['lr_retak'], cam=cam); tempel(im, S['lr_nyala' if nyala else 'lr_padam'], cam=cam)
    tempel(im, S['lr_warung'], cam=cam); tempel(im, S[papan], rot=.004 * halus(t, 1.3), cam=cam)
    if bangku: tempel(im, S['bk_panjang'], cam=cam); basah and tempel(im, S['bk_basah'], cam=cam)
    return im
def _dl(cam, k=1.0): return [(*layar(cam, 770, 480), 330 * cam[0], .95 * k, HANGAT), (*layar(cam, 1330, 560), 330 * cam[0], .95 * k, HANGAT)]
def depan_malam(im, t, cam, k=1.0, L=()): return cahayaL(im, t, [*_dl(cam, k), (900, -100, 1500, .34, DINGIN), *L], biru=.95, jenuh=.62, terang=1.0)
@adegan('luar_malam')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.12, 1130, 560))); return depan_malam(depan(cam, u, basah=True), u, cam)
# ---------------------------------------------------------------- celah tirai
def celah(u, cam, m=0, lebar_=1.0, lirik=(0, 0), alis=.6, x=960, s=1.42, tutup=0.0, k=1.0, y=930):
    im = np.zeros((LH, LW, 3), np.uint8); im[:] = 14; rara(im, cam, (x, y), s, u, lirik=lirik, m=m, alis=alis, badan=False, rot=.01, tutup=tutup); g = 270 * lebar_
    tempel(im, S['td_a'], dx=-g + 3 * halus(u, .9), cam=cam); tempel(im, S['td_b'], dx=g + 3 * halus(u, .8, 2), cam=cam); return cahayaL(im, u, [(960, 600, 520, .95 * k, HANGAT), (300, 500, 700, .30, HANGAT), (1650, 500, 700, .30, DINGIN)], biru=.70, jenuh=.62, terang=1.06)
@adegan('intip', 'intip2')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 560), (1.10, 960, 600))); return celah(u, cam, M.m('tamu_anak'), .72, (campur(-26, 26, min(1, u / max(.5, T))), 8))
@adegan('sadar')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.12, 960, 620), (1.42, 960, 660))); v = eio((u - p.get('baru', .6)) / .25); return celah(u, cam, .28 * v, .72 + .06 * v, (0, 10 - 10 * v), .6 + .9 * v)
@adegan('tujuh')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (2.3, 1290, 610), (2.6, 1330, 600))); return meja_(u + 7, cam, henti=eio(u / .25), terang=1.15)
@adegan('henti')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.12, 900, 570), (1.20, 930, 580))); v = eio((u - .35) / .4); return meja_(9.0 + .15 * u, cam, henti=1, lihat=v, terang=1.12)
@adegan('tatap')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.35, 1010, 590), (1.6, 1120, 600))); return meja_(9.0 + .1 * u, cam, henti=1, lihat=1, terang=1.12)
# ---------------------------------------------------------------- wajah dekat
def latarw(cam, k=.75, pagi=False, geser=(0, 0)): return ruang(jagaL((1.5 + (cam[0] - 1) * .6, 1000 + geser[0] + (cam[1] - 960) * .5, 420 + geser[1], 960, 540)), k, pagi)
def wajah(n, siapa, xy=(960, 640), s=.92, pagi=False, k=.8, geser=(0, 0), z=(1.0, 1.1), kp=None, lat=None, sinar=None, **q):
    """bidikan dekat satu orang; kp(u, T, p, M) -> pengaturan kepala"""
    def f(u, T, p, M):
        cam, _ = bidikL(u, T, (0, (z[0], xy[0], 540), (z[1], xy[0], 520))); im = lat(cam, u) if lat else latarw(cam, k, pagi, geser); a = dict(kiri=(-120, 420), kanan=(120, 420), kaki=None); a.update({w: (v(u, T, p) if callable(v) else v) for w, v in q.items()}); g = dict(lirik=(0, 4), m=M.m(siapa) if siapa else 0); g.update(kp(u, T, p, M) if kp else {}); tokohL(im, cam, n, xy, s, u, kepala=g, **a)
        return sinar(im, u, cam) if sinar else (siang(im, u, 1.0, 860, 420) if pagi else hidup(im, u, cam, xy[0], 420, 760))
    return f
SEP = lambda im, u, cam: cahayaL(im, u, [(860, 420, 900, 1.0, (.55, .85, 1.15))], biru=.75, jenuh=.42, terang=1.1)
A['pesan'] = wajah('n', None, kanan=lambda u, T, p: (196, 150 + 9 * math.sin(u * 5)), kiri=(-120, 424), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0, 8), m=.45 * abs(math.sin(u * 7.3)) * (u < T - .4), rot=.02 * math.sin(u * 3)), sinar=SEP, geser=(-160, 0))
A['pesan2'] = wajah('n', None, xy=(960, 760), s=1.35, z=(1.0, 1.12), kp=lambda u, T, p, M: dict(lirik=(0, 6), m=.45 * abs(math.sin(u * 7.3)) * (u < T - .4), melotot=.35), sinar=SEP, geser=(-160, 0))
# ---------------------------------------------------------------- pagi: piring dan koin
def meja_pagi(im, cam, n=7, akhir='pr_suap'):
    tempel(im, S['wr_lampu_mati'], cam=cam); tempel(im, S['wr_meja'], cam=cam); xs = [x for _, x in TM][7 - n:]
    for x in xs: tempel(im, S['pr_bersih'], dx=x + 6 - 540, dy=796 - 980, sx=.58, cam=cam)
    tempel(im, S[akhir], dx=XB + 6 - 540, dy=796 - 980, sx=.58, cam=cam)
@adegan('pagi7', 'pagi6')
def _(u, T, p, M): n = 6 if p.get('n') == 6 else 7; cam, _ = bidikL(u, T, (0, (1.05, 860, 600), (1.18, 800, 640))); im = ruang(cam, 1, True); meja_pagi(im, cam, n); return siang(im, u, 1.0, *layar(cam, 420, 420))
@adegan('piring7')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 1000, 560))); im = kosongL('mj_dekat', cam); tempel(im, S['pb_bersih'], dx=60 - 540, dy=560 - 1010, sx=1.0, cam=cam); tempel(im, S['pb_suap'], dx=1030 - 540, dy=720 - 1010, sx=1.15, cam=cam); return siang(im, u, 1.0, 600, 300)
@adegan('koin7')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 940, 560), (1.12, 1020, 560))); im = kosongL('mj_dekat', cam); tempel(im, S['pb_suap'], dx=330 - 540, dy=640 - 1010, sx=1.05, cam=cam)
    for i in range(7): e = 1; tempel(im, S['pb_koin'], dx=880 + i * 128 - 540, dy=560 + 34 * math.sin(i * 2.1) - 960, sx=.86, rot=.06 * math.sin(i * 3), cam=cam)
    return siang(im, u, 1.0, 700, 300)
@adegan('tanya')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.15, 880, 540), (1.24, 890, 530))); im = ruang(cam, 1, True); tempel(im, S['wr_lampu_mati'], cam=cam); orang(im, cam, 'n', (1140, 450), .58, u, kiri=(-150, 330), kanan=(130, 390), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(-6, 14), m=0)); orang(im, cam, 'r', (640, 560), .62, u, kiri=(-100, 262), kanan=(44, 176), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(22, -8), m=M.m('tamu_anak'), alis=.7, rot=.03))
    tempel(im, S['wr_meja'], cam=cam); [tempel(im, S['pr_bersih'], dx=x - 540, dy=796 - 980, sx=.58, cam=cam) for x in [q + 6 for _, q in TM]]; tempel(im, S['pr_suap'], dx=XB + 6 - 540, dy=796 - 980, sx=.58, cam=cam); return siang(im, u, 1.0, 620, 360)
A['kucing'] = wajah('n', 'tamu_tua', pagi=True, kp=lambda u, T, p, M: dict(lirik=(campur(-14, 16, eio((u - .5) / .3)), 8), rot=.02), geser=(-200, 0))
A['bayar'] = wajah('r', 'tamu_anak', xy=(960, 660), s=1.0, pagi=True, kp=lambda u, T, p, M: dict(lirik=(18, -10), alis=1.0, rot=.05), geser=(-500, 0))
A['nenek_diam'] = wajah('n', None, pagi=True, kp=lambda u, T, p, M: dict(lirik=(18, 14), m=0, tutup=.18, rot=.03), geser=(-200, 0), z=(1.1, 1.16))
@adegan('sapu')
def _(u, T, p, M):
    im = kosongL('mj_dekat'); v = eio((u - .25) / 1.3); x = campur(330, 1190, v); tempel(im, S['kaleng'], dx=1560 - 540, dy=850 - 1096, sx=1.25)
    for i in range(7):
        x0 = 560 + i * 92; xk = max(x0, x + 170 + i * 16); j = max(0, xk - 1330); yk = 560 + 30 * math.sin(i * 2.1) + 0
        if xk < 1400: tempel(im, S['pb_koin'], dx=xk - 540, dy=yk - 40 * math.sin(min(1, j / 70) * math.pi) - 960, sx=.74, rot=.4 * v * math.sin(i))
    tangan(im, CL, 'tn', (x - 190, 760), .92, rot=1.25, tekuk=.12, sebar=.5, t=u); lengan_bj(im, CL, 'n', (x - 190, 760), .92, 1.25); return siang(im, u, 1.0, 700, 300)
@adegan('lima_kaleng')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 1080, 540))); im = kosongL('lt_kayu', cam); tempel(im, S['wr_meja'], dx=0, dy=60, cam=cam)
    for i in range(5): tempel(im, S['kaleng'], dx=330 + i * 300 - 540, dy=846 - 1096, sx=1.0, rot=(0, .01, -.012, .008, 0)[i], cam=cam)
    for i, (x, y) in enumerate(((1500, 600), (1540, 590), (1570, 604), (1526, 582))): tempel(im, S['pb_koin'], dx=x - 540, dy=y - 960, sx=.5, cam=cam)
    return siang(im, u, .95, 800, 300)
# ---------------------------------------------------------------- kamar belakang
def kamar(cam, pagi=False, tirai=1.0, luar_=None):
    im = kosongL('km_latar', cam); pagi and tempel(im, S['km_jendela_siang'], cam=cam); tempel(im, S['km_tirai'], sx=tirai, sy=1, cam=cam); tempel(im, S['km_kasur'], cam=cam); return im
def rara_kasur(im, cam, u, kepala, x=1300, sarung=True, **k):
    """Rara duduk di kasur, sarung menutupi kakinya"""
    orang(im, cam, 'r', (x, 700), .56, u, kaki=None, kepala=kepala, **{**dict(kiri=(-96, 262), kanan=(96, 262)), **k}); tempel(im, S['sr_gunduk'], dx=x - 540, dy=986 - 1130, sx=.52, cam=cam)
@adegan('kamar_pagi')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.25, 1180, 640))); im = kamar(cam, True); v = eio((u - .5) / .6); rara_kasur(im, cam, u, dict(lirik=(0, 4), m=.35 * math.sin(min(1, max(0, u - .8) / 1.1) * math.pi), tutup=1 - v, alis=.2), kanan=(campur(96, 110, v), campur(262, 210, v))); return siang(im, u, .9, *layar(cam, 1280, 330))
def atas(cam, u, tutup=1.0, bungkus=True, basah=0.0, lirik=(0, 0), senyum=False, m=0):
    """Rara di kasur dilihat dari atas"""
    im = kosongL('lt_kayu', cam); basah and tempel(im, S['genangan'], dx=470 - 540, dy=640 - 966, sx=1.1, sy=1.5, cam=cam, alpha=basah); tempel(im, S['alas'], cam=cam); tempel(im, S['bantal_atas'], cam=cam); tempel(im, S['sr_atas'], dx=1130 - 540, dy=610 - 690, sx=.92, cam=cam); rara(im, cam, (1130, 640), .82, u * .6, badan=False, tutup=tutup, lirik=lirik, senyum=senyum, m=m, rot=.05); tempel(im, S['sr_lipat'], dx=1130 - 540, dy=0, cam=cam)
    bungkus and tempel(im, S['daun_tutup'], dx=640 - 540, dy=470 - 1050, sx=.62, rot=-.12, cam=cam); return im
@sprite('alas', 'bantal_atas', 'sr_lipat')
def _alas_atas():
    o = {}; K = Lebar(); K.lapis(poli((560, -140), (1720, -140), (1730, 1200), (550, 1200)), pL(lurik(90, .10), '#a89e88', '#7d8a86'), by=18, bl=20); o['alas'] = K.jadi((1140, 540)); K = Lebar(); K.lapis(P(('M', 770, 70), ('C', 900, 40, 1360, 40, 1490, 74), ('C', 1530, 220, 1530, 430, 1490, 570), ('C', 1360, 600, 900, 600, 770, 566), ('C', 734, 430, 734, 220, 770, 70), ('Z',)), kL('#d8d0ba', .06, .05), by=16, bl=18); K.datar(banyak(G(4, (800, 110), (880, 200, 890, 400, 810, 530)), G(4, (1460, 110), (1390, 200, 1380, 400, 1450, 530))), kL('#a69d86'), alpha=.6); o['bantal_atas'] = K.jadi((1130, 320)); K = Sprite(); K.lapis(P(('M', 262, 640), ('C', 380, 610, 700, 610, 820, 640), ('C', 830, 670, 826, 700, 818, 716), ('C', 700, 690, 380, 690, 266, 716), ('Z',)), kertas('#8f4a44', .07, .1), by=9, bl=11); o['sr_lipat'] = K.jadi((540, 660)); return o
@adegan('tidur_atas')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 1080, 540), (1.06, 1100, 620))); return siang(atas(cam, u), u, .95, 700, 200)
@adegan('bungkus')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.35, 900, 420), (1.7, 760, 440))); return siang(atas(cam, u), u, .95, 500, 200)
def _uap(im, cam, u, x, y, k=1.0):
    q = np.zeros((LH // 4, LW // 4), np.float32)
    for i in range(5): v = (u * .35 + i / 5) % 1; xx, yy = layar(cam, x + 70 * math.sin(i * 2.4) + 26 * math.sin(u * 1.4 + i), y - 260 * v); cv2.circle(q, (int(xx / 4), int(yy / 4)), int((14 + 26 * v) * cam[0]), float(math.sin(v * math.pi) * .5), -1)
    q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 9), (LW, LH)); im[:] = cv2.add(im, cv2.convertScaleAbs(q, alpha=62 * k)[..., None].repeat(3, 2))
@adegan('nasi_hangat')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.12, 960, 520))); im = kosongL('alas_dekat', cam); tempel(im, S['daun_buka'], dx=960 - 540, dy=640 - 1000, sx=1.25, cam=cam); tempel(im, S['daun_nasi'], dx=960 - 540, dy=600 - 1000, sx=1.05, cam=cam); tangan(im, cam, 'tr', (380, 900), .86, rot=.62, tekuk=.25, t=u); tangan(im, cam, 'tr', (1540, 900), .86, rot=-.62, tekuk=.25, t=u + 1, cermin=-1); im = siang(im, u, 1.0, 800, 300); _uap(im, cam, u, 960, 520); return im
@sprite('alas_dekat')
def _alas_dekat(): K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), pL(lurik(150, .10), '#a89e88', '#7d8a86'), ba=0, tepi=0, dalam=0); return dict(alas_dekat=K.jadi((960, 540)))
def lat_kamar(cam, u, pagi=True, x=0): return cv2.convertScaleAbs(kamar(jagaL((1.7 + (cam[0] - 1) * .5, 1050 + x + (cam[1] - 960) * .5, 420, 960, 540)), pagi), alpha=.8)
A['rara_senyum'] = wajah('r', None, xy=(960, 640), s=.95, pagi=True, lat=lambda c, u: lat_kamar(c, u, True), kiri=(-60, 190), kanan=(60, 190), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0, 20), senyum=True, m=0, alis=.4))
# ---------------------------------------------------------------- Nenek dan pancinya
def konter(im, cam, isi=True, x=960, y=1010, s=.95, kain=0.0):
    tempel(im, S['wr_meja'], dx=0, dy=150, cam=cam); tempel(im, S['panci'], dx=x - 540, dy=y - 1190, sx=s, cam=cam); isi and tempel(im, S['panci_isi'], dx=x - 540, dy=y - 330 * s - 860, sx=s, cam=cam)
    if kain > 0: tempel(im, S['kain_tutup'], dx=x - 540, dy=y - 310 * s - 880 - 240 * (1 - eio(kain)), sx=s * 1.02, cam=cam, alpha=min(1, kain * 4))
@adegan('melayani')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 940, 520), (1.10, 960, 520))); im = ruang(jagaL((1.25, 960, 430, 960, 540)), .95, True); g = .5 + .5 * math.sin(u * 2.4); orang(im, cam, 'n', (960, 425), .70, u, kiri=(-190, 330), kanan=(campur(150, 176, g), campur(300, 250, g)), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(campur(-18, 18, eio((math.sin(u * 1.1) + .5))), 8), senyum=True, m=0)); tokohL(im, cam, 'dn', (1500, 450), .64, u, kiri=(-130, 260), kanan=(130, 400), kaki=None, kepala=dict(lirik=(-16, 6), m=0, sipit=.4)); tempel(im, S['pr_nasi'], dx=1412 - 540, dy=640 - 980, sx=.8, cam=cam)
    konter(im, cam); [tempel(im, S['pr_nasi' if i % 2 else 'pr_kosong'], dx=x - 540, dy=948 - 980, sx=.72, cam=cam) for i, x in enumerate((330, 560, 1420, 1640))]; return siang(im, u, 1.0, 760, 380)
@adegan('buku_kiri')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (2.05, 470, 360), (2.05, 470, 700))); im = kosongL('mj_dekat', cam); tempel(im, S['bk_buka'], cam=cam); return siang(im, u, 1.0, 860, 400)
A['nenek_cu'] = wajah('n', None, xy=(960, 740), s=1.3, pagi=True, kp=lambda u, T, p, M: dict(lirik=(0, 2), m=0, rot=-.02), geser=(-200, 0))
# ---------------------------------------------------------------- ambang pintu: SUSUNAN YANG SAMA untuk tukang becak dan Bapak
def ambang(cam, u, n, kp, hujan=0.0, pc=None, xy=(960, 500), s=.76, anak=False, **k):
    im = kosongL('pt_luar', cam); hujan and im.__setitem__(slice(None), cv2.convertScaleAbs(im, alpha=.42)); a = dict(kiri=(-120, 424), kanan=(120, 424), kaki='berdiri'); a.update(k)
    a_, b_ = layar(cam, PT[0], PT[1]), layar(cam, PT[0] + PT[2], PT[1] + PT[3]); hujan and hujanL(im, u, hujan, batas=(*a_, *b_)); tokohL(im, cam, n, xy, s, u, kepala=kp, **a)
    if anak: _gendong(im, cam, xy, s, u, n)
    hujan and hujanL(im, u + 5, hujan * .7, 120, 3, (*a_, *b_)); tempel(im, S['pt_dinding'], cam=cam); tempel(im, S['pt_daun'], cam=cam); return im
def _gendong(im, cam, xy, s, u, n):
    x, y = xy[0] - 22 * s, xy[1] + 250 * s; tempel(im, S['sr_bungkus'], dx=x - 540, dy=y - 980, sx=s * .92, rot=-.10, cam=cam); c = (x + 8 * s, y - 40 * s); rara(im, cam, c, s * .40, u * .6, badan=False, tutup=1.0, rot=-.16); tempel(im, S['sr_lipat'], dx=x - 540, dy=y - 26 * s - 660, sx=s * .50, rot=-.16, cam=cam)
    for sisi, tg in (('kiri', (-60, 330)), ('kanan', (70, 372))): orang_lengan(im, cam, n, xy, s, u, sisi, tg)
SORE = lambda im, u, cam: cahayaL(im, u, [(*layar(cam, 960, 420), 640, 1.05, (.66, .88, 1.08)), (300, 300, 700, .40, HANGAT)], biru=.62, jenuh=.76, terang=1.05)
MALAM98 = lambda im, u, cam: cahayaL(im, u, [(*layar(cam, 960, 430), 560, .98 * lampu(u), HANGAT), (300, 300, 700, .34, HANGAT)], biru=.80, jenuh=.62, terang=1.06)
Z_A = ((1.0, 960, 540), (1.10, 960, 510))
@adegan('becak_tanya', 'becak_angguk')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, *Z_A)); an = p.get('angguk'); q = .10 * math.sin(max(0, u - .2) * 5.2) * math.exp(-max(0, u - .2) * 1.0) if an else 0; return SORE(ambang(cam, u, 'bc', dict(lirik=(0, 8 + 60 * abs(q)), m=M.m('becak'), sipit=.7, rot=q * .4, mulut=None if an else 'bp_murung'), kanan=(40, 336) if an else (60, 330), depan=('kiri', 'kanan')), u, cam)
@adegan('bapak_tanya')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, *Z_A)); return MALAM98(ambang(cam, u, 'ba', dict(lirik=(0, 6), m=M.m('bapak'), sipit=.7, mulut='bp_murung'), .9, anak=True, tanpa=('kiri', 'kanan'), depan=()), u, cam)
@adegan('bapak_sesuap')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.45, 960, 450), (1.58, 955, 455))); b = p.get('bukan', 99); return MALAM98(ambang(cam, u, 'ba', dict(lirik=(campur(0, -6, eio((u - b) / .3)), campur(4, 16, eio((u - b) / .3))), m=M.m('bapak'), sipit=.6, alis=.6, mulut='bp_murung'), .9, anak=True, tanpa=('kiri', 'kanan'), depan=()), u, cam)
@adegan('anak_sarung')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (2.3, 945, 625), (2.7, 945, 645))); return MALAM98(ambang(cam, u, 'ba', dict(lirik=(-4, 16), m=0, sipit=.8, mulut='bp_murung'), .8, anak=True, tanpa=('kiri', 'kanan'), depan=()), u, cam)
@adegan('bapak_lihat')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.32, 960, 470), (1.50, 960, 460))); b = p.get('senyum', 9); v = eio((u - b) / .4); lk = eio((u - .3) / .4) * (1 - eio((u - b + .5) / .4)); return MALAM98(ambang(cam, u, 'ba', dict(lirik=(-22 * lk, 10 * lk), m=0, sipit=.55 + .3 * v, alis=.5 * v, rot=.02 + .05 * v * math.sin(min(1, max(0, u - b - .6) / .8) * math.pi), mulut=None if v > .5 else 'bp_murung'), .8, anak=True, tanpa=('kiri', 'kanan'), depan=()), u, cam)
@sprite('wr_mendung')
def _mendung(): K = Lebar(); K.datar(kotak(348, 182, 170, 144), kL('#111920', .05)); return dict(wr_mendung=K.jadi((960, 540)))   # malam 1998 hujan: bulan tidak kelihatan
def _nenek_habis(u, T, p, M, malam_, mulut='tamu_tua', z=((1.0, 960, 540), (1.08, 960, 520))):
    cam, _ = bidikL(u, T, (0, *z)); im = ruang(jagaL((1.3, 900, 400, 960, 540)), .9, not malam_); malam_ and tempel(im, S['wr_mendung'], cam=jagaL((1.3, 900, 400, 960, 540))); orang(im, cam, 'n', (960, 455), .74, u, kiri=(-196, 300), kanan=(196, 300), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(campur(0, 20, eio((u - .5) / .3)), 6), m=M.m(mulut))); konter(im, cam, isi=False, kain=1); return hidup(im, u, cam, 900, 380, 760) if malam_ else SORE(im, u, cam)
A['habis'] = lambda u, T, p, M: _nenek_habis(u, T, p, M, False)
A['habis98'] = lambda u, T, p, M: _nenek_habis(u, T, p, M, True)
A['habis98b'] = lambda u, T, p, M: _nenek_habis(u, T, p, M, True, z=((1.32, 960, 440), (1.40, 960, 430)))
@adegan('panci_separuh')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.14, 960, 520))); im = kosongL('mj_dekat', cam); v = keluar((u - .05) / .7); konter(im, cam, True, 960, 1190, 1.9); tempel(im, S['kain_tutup'], dx=960 - 540 - 900 * v, dy=610 - 880 - 160 * v, sx=1.9, rot=-.5 * v, cam=cam) if v < .98 else None; return hidup(im, u, cam, 960, 460, 760) if p.get('malam') else SORE(im, u, cam)
A['rara_lihat'] = wajah('r', None, xy=(1040, 690), s=.95, kp=lambda u, T, p, M: dict(lirik=(-28, campur(4, 16, eio((u - .3) / .3))), m=0, alis=.9, rot=-.03), geser=(420, 0), sinar=SORE)
@adegan('becak_jalan')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.12, 1000, 600), (1.12, 860, 600))); im = depan(cam, u, .8, True); becak(im, cam, u, 1500 - 150 * u, tangan_perut=True); return SORE(im, u, cam)
def becak(im, cam, u, x, tangan_perut=False, orang_=True, laju=1.0):
    """x = letak sadel; menghadap & berjalan ke kiri"""
    d = x - 1180; b = 3 * math.sin(u * 6.0) * laju; rd = -(x / 118.0); c2 = di(cam, (1180, 640), (x, 700), .92); tempel(im, S['bc_roda'], dx=1310 - 540, dy=812 - 960, rot=rd, cam=c2); th = -u * 3.4 * laju
    if orang_: q = 26 * math.cos(th + math.pi); tempel(im, S['bc_kaki'], dx=1176 - 544 + q * .4, dy=648 - 310 + 18 * math.sin(th + math.pi), sx=.62, rot=.10 + .16 * math.cos(th + math.pi), cam=c2)
    tempel(im, S['bc_belakang'], cam=c2)
    if orang_: orang(im, c2, 'bc', (1180, 430 + b * .5), .50, u, kaki=None, kiri=(-270, 214), kanan=(-20, 300) if tangan_perut else (-236, 236), depan=('kiri', 'kanan'), condong=-.03, kepala=dict(lirik=(-20, 8), m=0, sipit=.75, mulut='bp_murung' if tangan_perut else None)); tempel(im, S['bc_kaki'], dx=1170 - 544 + 26 * math.cos(th) * .4, dy=650 - 310 + 18 * math.sin(th), sx=.62, rot=.10 + .16 * math.cos(th), cam=c2)
    tempel(im, S['bc_depan'], cam=c2); tempel(im, S['bc_roda'], dx=700 - 540, dy=812 - 960, rot=rd, cam=c2)
@adegan('nenek_tutup')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.12, 960, 510))); im = ruang(jagaL((1.3, 900, 400, 960, 540)), .9, True); v = eio((u - .15) / .8); orang(im, cam, 'n', (960, 455), .74, u, tanpa=('kiri', 'kanan'), depan=(), kaki=None, kepala=dict(lirik=(campur(0, 10, v), campur(18, 6, eio((u - 1.2) / .4))), m=M.m('tamu_tua'), rot=.02)); konter(im, cam, True, kain=max(.02, v))
    for sisi, sg in (('kiri', -1), ('kanan', 1)): orang_lengan(im, cam, 'n', (960, 455), .74, u, sisi, (sg * 196, campur(196, 330, v)))
    return SORE(im, u, cam)
A['rara_kamera'] = wajah('r', None, xy=(960, 700), s=1.08, kp=lambda u, T, p, M: dict(lirik=(campur(-24, 0, eio((u - .7) / .4)), campur(8, 0, eio((u - .7) / .4))), m=0, alis=campur(.2, .8, eio((u - .7) / .4))), geser=(420, 0), sinar=SORE, z=(1.0, 1.16))
# ---------------------------------------------------------------- pasar, bangku basah
@adegan('pasar', 'pasar_dekat')
def _(u, T, p, M):
    dk = p.get('dekat'); cam, _ = bidikL(u, T, (0, (1.4, 960, 470), (1.54, 960, 470)) if dk else (0, (1.0, 930, 540), (1.10, 980, 540))); im = kosongL('ps_latar', cam); f = lambda k: .4 * abs(math.sin(u * 7.1 + k)) * (math.sin(u * 1.7 + k) > -.2)
    if not dk: tokohL(im, cam, 'rd2', (330, 430), .60, u, kaki=None, kepala=dict(lirik=(20, 2), m=0, sipit=.7)); tokohL(im, cam, 'ps2', (1620, 420), .62, u, kaki=None, kepala=dict(lirik=(-20, 2), m=0, sipit=.7))
    tokohL(im, cam, 'ps1', (790, 490), .74, u, kiri=(-120, 420), kanan=(150, 130), siku=(None, None), depan=('kiri', 'kanan'), kaki=None, condong=.04, kepala=dict(lirik=(22, 0), m=f(0), sipit=.6, rot=.06)); tokohL(im, cam, 'ib', (1130, 500), .74, u, kiri=(-110, 330), kanan=(110, 330), depan=('kiri', 'kanan'), kaki=None, condong=-.04, kepala=dict(lirik=(-22, 0), m=f(2), sipit=.55, alis=.6, rot=-.05)); tempel(im, S['ps_tenda'], cam=cam); return siang(im, u, 1.0, 960, 300)
@adegan('luar_siang')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.35, 820, 640))); im = depan(cam, u, 1, True); tetesL(im, cam, u, 520, 890, 1000, 1.5); tetesL(im, cam, u, 1050, 888, 1000, 1.9, .7); return siang(im, u, 1.0, 900, 200)
@adegan('bangku')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (2.0, 800, 830), (2.3, campur(800, 780, 1), 850))); im = depan(cam, u, 1, True); [tetesL(im, cam, u, x, 890, 1010, pr, f, .42) for x, pr, f in ((520, 1.5, 0), (640, 2.1, .8), (930, 1.8, .3), (1050, 1.6, 1.1))]; return siang(im, u, 1.0, 900, 200)
@adegan('tanah')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.6, 1300, 980), (1.6, 1120, 980))); im = depan(cam, u, 1, True); return siang(im, u, 1.05, 900, 200)
@adegan('bangku_basah')
def _(u, T, p, M):
    b = p.get('kering', 2.0); cam, _ = bidikL(u, T, (0, (1.9, 760, 840), (2.0, 780, 840)), (b - .1, (2.9, 780, 850), (3.3, 780, 852))); im = depan(cam, u, 1, True); [tetesL(im, cam, u, x, 890, 1010, pr, f, .42) for x, pr, f in ((520, 1.5, 0), (640, 2.1, .8), (930, 1.8, .3), (1050, 1.6, 1.1))]; return siang(im, u, 1.0, 900, 200)
@adegan('rara_duduk')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.45, 860, 700), (1.7, 800, 720))); im = depan(cam, u, 1, True); v = eio((u - .1) / .5); s = .46; tempel(im, S['tk_r'], dx=780 - 540, dy=campur(780, 846, v) - 630, sx=s, sy=s * campur(1, .62, v), cam=cam); orang(im, cam, 'r', (780, campur(560, 694, v)), s, u, kaki=None, kiri=(-110, 270), kanan=(110, 270), kepala=dict(lirik=(0, 14), m=0, alis=.4)); return siang(im, u, 1.0, 900, 200)
A['rara_ingat'] = wajah('r', None, xy=(960, 720), s=1.15, pagi=True, lat=lambda c, u: cv2.convertScaleAbs(depan(jagaL((2.0, 800, 560, 960, 540)), u, 1, False, False), alpha=.85), kp=lambda u, T, p, M: dict(lirik=(campur(0, -26, eio((u - .3) / .6)), campur(8, -14, eio((u - .3) / .6))), m=0, alis=.7, rot=-.03), z=(1.0, 1.14))
# ---------------------------------------------------------------- malam Jumat Kliwon
KML = lambda im, u, cam: cahayaL(im, u, [(*layar(cam, 1280, 330), 700 * cam[0], .72, DINGIN), (*layar(cam, 420, 600), 420 * cam[0], .55, HANGAT), (*layar(cam, 1300, 760), 460 * cam[0], .50, HANGAT)], biru=.95, jenuh=.66, terang=1.10)
@adegan('kamar_malam')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.05, 1000, 560), (1.4, 1240, 660))); im = kamar(cam); rara_kasur(im, cam, u, dict(lirik=(-22, 0), m=0, alis=.5), kiri=(-40, 190), kanan=(40, 190), depan=('kiri', 'kanan')); return KML(im, u, cam)
KMC = lambda im, u, cam: cahayaL(im, u, [(860, 460, 800, .95, (.72, .88, 1.06)), (1600, 300, 700, .5, DINGIN)], biru=.85, jenuh=.68, terang=1.1)
A['rara_rencana'] = wajah('r', None, xy=(960, 660), s=.98, lat=lambda c, u: lat_kamar(c, u, False), kanan=lambda u, T, p: (64, campur(150, 128, .5 + .5 * math.sin(u * 3))), tkanan='bulat', kiri=(-70, 200), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(campur(-20, 18, eio((u - 2.2) / .4)), -16), m=0, alis=.8 + .5 * eio((u - p.get('makan', 9)) / .3), senyum=u > p.get('makan', 9), rot=.04 * math.sin(u * 1.2)), sinar=KMC)
@sprite('bak_cuci')
def _bak():
    K = Lebar(); K.lapis(poli((560, 830), (1500, 824), (1500, 1190), (560, 1190)), kL('#5f6b66', .07, .06), by=-10, bl=16); K.lapis(poli((520, 800), (1540, 792), (1546, 846), (516, 852)), kL('#7f8b85', .07, .06), by=10, bl=12, tepi=.4); K.lapis(E(1030, 822, 330, 24), kL('#c9d8d8', .06), ba=0, dalam=.1); r = np.random.default_rng(5); K.lapis(banyak(*[E(1030 + r.uniform(-290, 290), 812 + r.uniform(-16, 8), r.uniform(12, 30), r.uniform(10, 20)) for _ in range(26)]), kL('#eef1ee', .04), by=2, bl=3, ba=.3, tepi=.5); return dict(bak_cuci=K.jadi((1030, 830)))
@adegan('danu_cuci', 'danu_dekat')
def _(u, T, p, M):
    dk = p.get('dekat'); cam, _ = bidikL(u, T, (0, (1.3, 1040, 480), (1.4, 1050, 470)) if dk else (0, (1.05, 940, 540), (1.14, 950, 540))); im = ruang(jagaL((1.35, 1050, 430, 960, 540)), .9); g = math.sin(u * 5); orang(im, cam, 'r', (610, 560), .62, u, kiri=(-100, 262), kanan=(100, 262), kaki=None, kepala=dict(lirik=(24, -8), m=0, alis=.4 - .5 * (u > 1.2), rot=.02)); tokohL(im, cam, 'dn', (1060, 450), .70, u, tanpa=('kiri', 'kanan'), depan=(), kaki=None, kepala=dict(lirik=(-20 if u % 3 < 1.9 else 0, 8), m=M.m('tamu_pria'), sipit=.3, alis=.4, rot=-.03)); tempel(im, S['pr_bersih'], dx=1040 - 540, dy=720 - 980, sx=.82, rot=-.35 + .05 * g, cam=cam)
    for sisi, tg in (('kiri', (-130, 380)), ('kanan', (96 + 14 * g, 372 + 10 * g))): orang_lengan(im, cam, 'dn', (1060, 450), .70, u, sisi, tg)
    tempel(im, S['bak_cuci'], cam=cam); return hidup(im, u, cam, 960, 360, 800)
@adegan('siapkan')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.08, 960, 560))); im = kosongL('mj_dekat', cam); v = keluar(u / .9); tempel(im, S['pb_nasi'], dx=960 - 540, dy=campur(1200, 690, v) - 1010, sx=1.12, cam=cam); [tangan(im, cam, 'tr', (960 + sg * 560, campur(1430, 920, v)), .9, rot=-sg * .72, tekuk=.22, t=u, cermin=-sg) for sg in (-1, 1)]; return hidup(im, u, cam, 900, 420, 820)
@adegan('kertas')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.05, 1000, 560), (1.45, 1160, 660))); im = kosongL('mj_dekat', cam); tempel(im, S['pb_nasi'], dx=760 - 540, dy=520 - 1010, sx=1.12, cam=cam); v = eio((u - .1) / .6); tempel(im, S['pb_kertas'], dx=1230 - 540, dy=campur(1150, 700, v) - 960, sx=.98, rot=.07, cam=cam); q = eio((u - 1.0) / .5); q < 1 and tangan(im, cam, 'tr', (1560 + 260 * q, campur(1330, 930, v) + 300 * q), .86, rot=-.6, tekuk=.3, t=u, cermin=-1); return hidup(im, u, cam, 1000, 460, 820)
@adegan('enam_tamu')
def _(u, T, p, M): b = p.get('kosong', 1.5); cam, _ = bidikL(u, T, (0, (1.10, 900, 560), (1.16, 920, 560)), (b - .1, (2.1, 1240, 640), (2.5, 1330, 650))); return meja_(u + 12, cam, bapak=None, piring='pr_suap', terang=1.12)
def balik_tirai(cam, u, rk, bapak=None, sarung_y=0.0, gelap_=1.0):
    """di belakang tirai: Rara di kiri, ruang gelap di kanannya. bapak = pengaturan kepala Bapak atau None"""
    im = cv2.convertScaleAbs(kosongL('km_latar', jagaL((1.5, 1300, 420, 960, 540))), alpha=.55)
    if bapak is not None: b = dict(bapak); tg = b.pop('tg', None); xy = b.pop('xy', (1290, 560)); orang(im, cam, 'bw', xy, .98, u, kiri=(-120, 400), kanan=(120, 420), tanpa=('kiri',) if tg else (), depan=('kanan',) if tg else ('kiri', 'kanan'), kaki=None, condong=-.05, kepala=dict(m=0, mulut='bp_murung', sipit=.35, **b)); [tetesL(im, cam, u, xy[0] + dx, xy[1] + dy, 1300, pr, f, .7) for dx, dy, pr, f in ((-14, 2, 1.9, 0), (-150, -170, 2.6, .9), (120, 20, 2.3, 1.4))]
    orang(im, cam, 'r', (640, 690), .92, u, kiri=(-60, 200), kanan=(60, 200), depan=(), kaki=None, kepala='kosong'); tempel(im, S['sr_bahu'], dx=640 - 540, dy=690 + sarung_y - 300, sx=.92, rot=.10 * (sarung_y / 120), cam=cam); rara(im, cam, (640, 681), .92, u, badan=False, **rk)
    if bapak is not None and tg: orang_lengan(im, cam, 'bw', xy, .98, u, 'kiri', tg, tkiri='bulat')
    tempel(im, S['td_a'], dx=-1010, cam=cam); return im
GT = lambda im, u, cam, k=1.0: cahayaL(im, u, [(*layar(cam, 620, 560), 460 * cam[0], .92, HANGAT), (*layar(cam, 1300, 440), 440 * cam[0], .80 * k, FOTO), (1700, 100, 700, .30, DINGIN)], biru=.85, jenuh=.52, terang=1.10)
@adegan('napas_')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.25, 780, 540), (1.05, 940, 540))); v = eio((u - 1.6) / .5); return GT(balik_tirai(cam, u, dict(lirik=(campur(-20, 28, v), 0), m=.12 * v, alis=.5 + .9 * v), None, 90), u, cam, .15)
@adegan('sebelah')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.10, 980, 520), (1.28, 1080, 500))); b = p.get('basah', 2.0); return GT(balik_tirai(cam, u, dict(lirik=(0, 2), m=.16, alis=1.4, tutup=0), dict(lirik=(-22, 4), rot=-.04), 90), u, cam)
@adegan('meja_nunduk')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.45, 640, 620), (1.55, 740, 620))); return meja_(u + 15, cam, bapak=None, piring='pr_suap', terang=1.12)
@adegan('bapak_cu')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 520), (1.16, 960, 480))); im = cv2.convertScaleAbs(kosongL('km_latar', jagaL((1.8, 1500, 420, 960, 540))), alpha=.5); orang(im, cam, 'bw', (980, 760), 1.42, u, kaki=None, condong=-.03, kepala=dict(lirik=(campur(0, -22, eio((u - .5) / .5)), 8), m=0, sipit=.4, alis=.3, mulut='bp_murung', rot=-.03)); [tetesL(im, cam, u, 980 + dx, 760 + dy, 1300, pr, f, .9) for dx, dy, pr, f in ((-10, 4, 1.7, 0), (-250, -330, 2.4, .8), (238, -300, 2.9, 1.5))]; return cahayaL(im, u, [(900, 480, 700, 1.05, FOTO), (200, 700, 600, .4, HANGAT)], biru=.80, jenuh=.42, terang=1.12)
@adegan('tarik_sarung')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.35, 860, 640), (1.45, 830, 620))); a, b = eio((u - .1) / .9), eio((u - p.get('tarik', 1.6)) / 2.2); sy = campur(120, 0, b); tg = (campur(-180, -500, a), campur(360, 262, a) + sy * .85 - 30); return GT(balik_tirai(cam, u, dict(lirik=(0, campur(2, 14, a)), m=.10, alis=1.2, tutup=0), dict(lirik=(-20, 12), rot=-.05, tg=tg, xy=(1250, 560)), sy), u, cam)
@adegan('kosong_sebelah')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.12, 900, 540), (1.18, 1000, 540))); v = eio((u - .8) / .5); return GT(balik_tirai(cam, u, dict(lirik=(campur(0, 28, v), 2), m=0, alis=1.0, rot=.03 * v), None, 0), u, cam, .22)
@adegan('lantai_basah')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 960, 560))); im = kosongL('lt_kayu', cam); [tempel(im, S['jejak'], dx=x - 540, dy=y - 980, sx=.72 * sg, sy=.72, rot=.1 * sg, cam=cam, alpha=.95) for x, y, sg in ((860, 560, 1), (1060, 600, -1))]; tempel(im, S['genangan'], dx=960 - 540, dy=790 - 966, sx=1.3, cam=cam); return cahayaL(im, u, [(900, 400, 900, .90, DINGIN), (300, 200, 600, .5, HANGAT)], biru=.9, jenuh=.55, terang=1.12)
# ---------------------------------------------------------------- hitung mundur
@adegan('papan')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 960, 560))); im = kosongL('pp_dekat', cam); n = p['n']; v = eio((u - .10) / .35); w = eio((u - .45) / .3); tempel(im, angka(n + 1), dx=90, cam=cam, alpha=1 - .88 * v); w > 0 and tempel(im, angka(n), dx=90 + 6, cam=cam, alpha=w)
    if u < .62: q = min(1, u / .5); tangan(im, cam, 'tr', (campur(860, 1500, q), 1000), 1.0, rot=-.1 + .15 * math.sin(u * 20), tekuk=.35, t=u)
    return hidup(im, u, cam, 960, 460, 860, c=PAGI, biru=.85)
def satu_tamu(n, isi='pb_nasi', kp=None):
    def f(u, T, p, M):
        cam, _ = bidikL(u, T, (0, (1.05, 960, 540), (1.18, 960, 500))); im = ruang(jagaL((1.5, 980, 430, 960, 540)), .8); xy, s = (960, 520), .92; ph = u * 2.2; v = (.5 - .5 * math.cos(ph)) ** 1.4; g = dict(lirik=(0, campur(16, 6, v)), sipit=1.0 - .3 * v, m=max(0, .4 * math.sin(ph * 2)) * (v > .8)); g.update(kp(u, T, p, M) if kp else {}); tokohL(im, cam, n, xy, s, u, kiri=(-120, 360), tanpa=('kanan',), depan=('kiri',), kaki=None, kepala=g); tempel(im, S['wr_meja'], dy=140, cam=cam); tempel(im, S[isi], dx=960 - 540, dy=955 - 1010, sx=.60, cam=cam); tempel(im, S['pb_kertas'], dx=1330 - 540, dy=948 - 960, sx=.44, rot=.05, cam=cam)
        wx, wy = campur(96, 62, v), campur(352, 178, v); tempel(im, S['pb_sendok'], dx=xy[0] + wx * s - 540, dy=xy[1] + (wy + 34) * s - 1220, sx=.46, rot=campur(-.42, -.30, v), cam=cam); orang_lengan(im, cam, n, xy, s, u, 'kanan', (wx, wy)); return cahayaL(im, u, [(*layar(cam, 960, 460), 620, .92, FOTO), (960, 60, 520, .55 * lampu(u), HANGAT)], biru=.80, jenuh=.45, terang=1.12)
    return f
A['tamu_ku'] = satu_tamu('ku'); A['tamu_sb'] = satu_tamu('sb', 'pb_kuah'); A['tamu_pb'] = satu_tamu('pb', 'pb_telur')
@sprite('pb_kuah', 'pb_telur')
def _piring_lain():
    o = {}; q = lambda f: _k(f, 2.6); K = Sprite(); K.lapis(q(P(('M', 400, 930), ('L', 680, 930), ('C', 670, 990, 620, 1006, 540, 1006), ('C', 460, 1006, 410, 990, 400, 930), ('Z',))), kertas('#d2cfc0', .05), by=24, bl=28); K.lapis(q(E(540, 930, 140, 34)), kertas('#dcd9cb', .05), by=3, bl=4, tepi=.5); K.datar(q(E(540, 932, 124, 27)), kertas('#b98a45', .06)); K.datar(q(banyak(E(500, 930, 12, 5), E(570, 938, 9, 4), E(540, 924, 7, 3))), kertas('#7f9a55')); o['pb_kuah'] = K.jadi((540, 1010))
    K = Sprite(); _isi_piring(K, 'kosong', 2.6); K.lapis(q(P(('M', 480, 958), ('C', 490, 926, 560, 922, 600, 950), ('C', 590, 974, 510, 976, 480, 958), ('Z',))), kertas('#dba646', .07), by=9, bl=11); K.datar(q(banyak(E(520, 948, 6, 3), E(556, 954, 7, 3), E(540, 942, 5, 2.6))), kertas('#8d6a2a'), alpha=.7); o['pb_telur'] = K.jadi((540, 1010)); return o
@adegan('tangan_ku')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.05, 960, 560), (1.18, 960, 540))); im = kosongL('mj_dekat', cam); [(tangan(im, cam, 'tku', (960 + sg * 330, 960), 1.12, rot=-sg * .22, tekuk=.10, t=u, cermin=-sg, sebar=.8), tempel(im, S['luka_tali'], dx=960 + sg * 330 - sg * 48 - 540, dy=700 - 960, sx=.8 * sg, sy=.8, rot=-sg * .22, cam=cam)) for sg in (-1, 1)]; return cahayaL(im, u, [(900, 480, 860, .98, FOTO), (300, 100, 600, .4, HANGAT)], biru=.75, jenuh=.42, terang=1.08)
@sprite('luka_tali')
def _luka():
    K = Sprite(); K.datar(banyak(*[G(7, (452, 900 + i * 30), (500, 916 + i * 30, 580, 890 + i * 30, 636, 906 + i * 30)) for i in range(3)]), kertas('#5b463f', .1), kasar=1.4, alpha=.8); K.datar(banyak(*[G(3, (462 + j * 22, 892 + i * 30), (474 + j * 22, 912 + i * 30)) for i in range(3) for j in range(8)]), kertas('#4a3832'), kasar=1, alpha=.6); return dict(luka_tali=K.jadi((540, 960)))
A['nuwun'] = wajah('ku', 'tamu_pria', xy=(960, 700), s=1.15, kiri=(-34, 190), kanan=(34, 190), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0, 6), sipit=.8, alis=.4, rot=.05 * math.sin(min(1, u / 1.2) * math.pi)), sinar=lambda im, u, cam: cahayaL(im, u, [(960, 420, 760, 1.0, FOTO), (300, 200, 700, .5, HANGAT)], biru=.78, jenuh=.45, terang=1.1), geser=(-200, 0))
@adegan('kasur_basah')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 1000, 540), (1.35, 720, 600))); return siang(atas(cam, u, basah=1.0), u, .92, 600, 200)
# ---------------------------------------------------------------- Nenek tahu
@adegan('marah')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.12, 960, 520), (1.26, 1000, 500))); g = 5 * math.exp(-u * 3) * math.sin(u * 60); im = ruang(cam, 1, True); tempel(im, S['wr_lampu_mati'], cam=cam); xy = (1180 + g * .3, 410); orang(im, cam, 'n', xy, .66, u, kiri=(-206, 150), kanan=(120, 400), depan=('kanan',), tanpa=('kiri',), kaki=None, kepala=dict(lirik=(-20, 8), m=M.m('tamu_tua'), melotot=.6, rot=-.03 + .02 * math.sin(u * 13))); orang(im, cam, 'r', (620, 560), .62, u, kiri=(-50, 190), kanan=(50, 190), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(24, -8), m=0, alis=1.2, rot=-.04)); tempel(im, S['wr_meja'], cam=cam); tempel(im, S['pb_kertas'], dx=xy[0] - 206 * .66 - 540 + 3 * math.sin(u * 19), dy=xy[1] + 262 * .66 - 960, sx=.36, rot=.1 + .03 * math.sin(u * 21), cam=cam); orang_lengan(im, cam, 'n', xy, .66, u, 'kiri', (-206, 150)); return siang(im, u, .95, 640, 360)
A['rara_takut'] = wajah('r', 'tamu_anak', xy=(960, 660), s=1.0, pagi=True, kiri=(-46, 176), kanan=(46, 176), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(22, -14), alis=1.2, rot=-.04), geser=(-500, 0))
A['teriak'] = wajah('n', 'tamu_tua', xy=(960, 740), s=1.32, pagi=True, kp=lambda u, T, p, M: dict(lirik=(-10, 4), melotot=.9, rot=.03 * math.sin(u * 17) * math.exp(-u * .8)), geser=(-200, 0), z=(1.0, 1.10))
A['nenek_cerita'] = wajah('n', 'tamu_tua', xy=(960, 680), s=1.05, pagi=True, k=.6, kp=lambda u, T, p, M: dict(lirik=(campur(-16, 6, eio((u - 2) / .6)), 12), tutup=.12, rot=.02), geser=(-200, 0), sinar=lambda im, u, cam: siang(im, u, .82, 760, 420))
@adegan('terakhir')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.25, 1100, 580), (1.75, 1300, 590))); return meja_(u + 20, cam, L=[(XB, 540, 340, .75, FOTO), (330, 330, 420, .3, DINGIN)], tamu=(), k=.55, terang=1.12)
A['rara_tapi'] = wajah('r', 'tamu_anak', xy=(960, 660), s=.95, pagi=True, kanan=(44, 176), kiri=(-90, 262), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(20, -10), alis=.8, rot=.02), geser=(-500, 0))
A['nenek_beku'] = wajah('n', 'tamu_tua', xy=(960, 740), s=1.32, pagi=True, k=.6, kp=lambda u, T, p, M: dict(lirik=(-6, 2), melotot=campur(.1, .75, eio(u / .5)), melek=True), geser=(-200, 0), z=(1.0, 1.18), sinar=lambda im, u, cam: siang(im, u, .85, 860, 420))
@adegan('bungkus_tangan')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.14, 960, 600))); im = cv2.convertScaleAbs(ruang(jagaL((1.6, 700, 500, 960, 540)), 1, True), alpha=.6); orang(im, cam, 'r', (960, 330), 1.5, u, kepala=dict(lirik=(0, 26), m=0), kaki=None, tanpa=('kiri', 'kanan'), depan=()); tempel(im, S['daun_tutup'], dx=960 - 540, dy=690 - 1050 + 3 * math.sin(u * 9), sx=.86, cam=cam)
    for sisi, sg in (('kiri', -1), ('kanan', 1)): orang_lengan(im, cam, 'r', (960, 330), 1.5, u, sisi, (sg * 96, 232 + 2 * math.sin(u * 9)))
    return siang(im, u, .95, 860, 420)
@adegan('jejak_kasur')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.35, 620, 640), (1.35, 1000, 700))); im = kamar(cam, True); [tempel(im, S['jejak'], dx=350 + i * 80 - 540, dy=930 + (26 if i % 2 else -8) + i * 5 - 980, sx=.34, sy=.17, rot=1.45, cam=cam, alpha=.95) for i in range(5)]; tempel(im, S['genangan'], dx=700 - 540, dy=1036 - 966, sx=.34, sy=.30, cam=cam); return siang(im, u, .82, 900, 260)
# ---------------------------------------------------------------- buku utang
@adegan('jendela_danu')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (2.3, 1280, 340), (2.6, 1280, 330))); im = kosongL('km_latar', cam); lp = im.copy(); (a, b), (c, d) = layar(cam, 1154, 214), layar(cam, 1406, 436); lp[:] = (30, 24, 18); v = keluar(u / .25); tokohL(lp, cam, 'dn', (1334, campur(470, 404, v)), .42, u, kaki=None, kiri=(-150, 40), kanan=(120, 420), depan=('kiri',), kepala=dict(lirik=(0, 6), m=M.m('tamu_pria'), sipit=.2, alis=1.0)); x0, y0, x1, y1 = [int(max(0, q)) for q in (a, b, c, d)]; im[y0:y1, x0:x1] = lp[y0:y1, x0:x1]
    K = kisi(); tempel(im, K, cam=cam); return cahayaL(im, u, [(*layar(cam, 1284, 330), 420, .95, DINGIN), (960, 1000, 800, .5, HANGAT)], biru=.9, jenuh=.62, terang=1.12)
_ks = {}
def kisi():
    if 'k' not in _ks: K = Lebar(); K.lapis(banyak(kotak(1272, 214, 14, 222), kotak(1154, 316, 252, 14)), kL('#4b3424', .07, .13), by=5, bl=6); _ks['k'] = K.jadi((1280, 325))
    return _ks['k']
@adegan('buku_tutup')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 580), (1.12, 960, 600))); im = kosongL('mj_dekat', cam); v = keluar(u / .6); tempel(im, S['bk_tutup'], dy=700 * (1 - v), rot=.05, cam=cam); w = eio((u - .9) / .5); w < 1 and tangan(im, cam, 'tdn', (1330 + 400 * w, 1000 + 700 * (1 - v)), 1.05, rot=-.75, tekuk=.25, t=u, cermin=-1); return hidup(im, u, cam, 900, 460, 860)
def buku(cam, luntur=1.0, rot=0.0): im = kosongL('mj_dekat', cam); tempel(im, S['bk_buka'], rot=rot, cam=cam); tempel(im, S['bk_luntur'], rot=rot, cam=cam, p=(960, 540)); return im
def jalur(im, y0=740, y1=915, k=.10): m = np.clip((np.arange(LH, dtype=np.float32) - y0) / (y1 - y0), 0, 1); m = 1 - (1 - k) * m * m * (3 - 2 * m); return cv2.convertScaleAbs(im.astype(np.float32) * m[:, None, None])   # bagian bawah meredup supaya teks bawah tidak menimpa tulisan tangan (temuan Dimas 26 Des)
@adegan('buku')
def _(u, T, p, M): j, b = p.get('judul', 3), p.get('baris', 4.5); cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.08, 1020, 540)), (j - .15, (2.2, 1240, 210), (2.35, 1240, 210)), (b - .1, (1.32, 1240, 600), (1.40, 1240, 640))); return jalur(hidup(buku(cam), u, cam, 1150, 420, 860))
def _potret_tamu(n, u):
    im = ruang(jagaL((1.5, 980, 430, 960, 540)), .55); tokohL(im, CL, n, (560, 640), .98, u, kaki=None, kepala=dict(lirik=(10, 4), m=0, sipit=.75)); return im
@adegan('baris')
def _(u, T, p, M):
    ks = [0, p['b'], p['c']]; i = sum(u >= k - .1 for k in ks[1:]); n = ('ku', 'sb', 'pb')[i]; y = 300 + i * 104; du = u - (ks[i] - .1 if i else 0); cam = jagaL((1.5 + .02 * du, 1050, y, 960, 540)); im = buku(cam); tempel(im, S['grs'], dy=y + 34 - 540, sx=(.62, .82, 1.0)[i] * eio((du - .15) / .7), sy=1, cam=cam); im = hidup(im, u, cam, 1330, y, 620); q = cahayaL(_potret_tamu(n, u), u, [(560, 460, 620, 1.0, FOTO)], biru=.7, jenuh=.4, terang=1.1); m = np.clip((np.arange(LW, dtype=np.float32) - 700) / 150, 0, 1)[None, :, None]; a = eio(du / .25) if i else 1; m = 1 - (1 - m) * a; m = np.repeat(m, 3, 2); m = np.repeat(m, LH, 0); return jalur(cv2.convertScaleAbs(im.astype(np.float32) * m + q.astype(np.float32) * (1 - m)))
@adegan('buku_pan')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.5, 560, 560), (1.5, 1330, 560))); return jalur(hidup(buku(cam), u, cam, cam[1], 460, 760))
@adegan('buku_putar')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 1000, 560))); v = eio((u - .3) / 1.3); im = buku(cam, rot=math.pi * (1 - v)); tangan(im, cam, 'tdn', (campur(560, 1500, v), campur(300, 1090, v)), .95, rot=campur(2.2, -.5, v), tekuk=.2, t=u, cermin=-1); return jalur(hidup(im, u, cam, 960, 460, 860))
@adegan('baris7')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.7, 1300, 860), (2.35, 1320, 930))); im = buku(cam); return hidup(im, u, cam, 1320, 900, 620)
@adegan('nenek98')
def _(u, T, p, M): b = p.get('takut', 3.0); cam, _ = bidikL(u, T, (0, (1.05, 1000, 560), (1.14, 960, 540)), (b - .1, (1.7, 800, 440), (1.85, 800, 430))); im = ruang(jagaL((1.3, 900, 400, 960, 540)), .85); tempel(im, S['kr_beras'], dx=1370 - 540, dy=1000 - 1190, sx=.98, cam=cam); orang(im, cam, 'n', (800, 455), .74, u, kiri=(-60, 230), kanan=(70, 220), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(campur(26, 0, eio((u - b) / .3)), 10), m=0, melotot=.35 * (u > b))); tempel(im, S['wr_meja'], dy=150, cam=cam); return hidup(im, u, cam, 960, 380, 820)
@adegan('tujuh_antre')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.1, 760, 600), (1.1, 1160, 600))); im = depan(cam, u, 1, False, False, retak=False); [tokohL(im, cam, n, (380 + i * 190, 560 + 8 * math.sin(i * 2)), .42, u + i, kaki='berdiri', kepala=dict(lirik=(18, 2), sipit=.8, m=0)) for i, n in enumerate(('ku', 'sb', 'pb', 'tx', 'pd', 'tc', 'bw'))]; return cahayaL(im, u, [*_dl(cam), (800, 500, 1100, .55, FOTO)], biru=.9, jenuh=.42, terang=1.05)
@adegan('tanya_danu')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.15, 940, 560), (1.25, 930, 560))); im = ruang(jagaL((1.35, 1050, 430, 960, 540)), .85); bawah = im.copy(); tokohL(im, cam, 'dn', (1180, 470), .68, u, kiri=(-150, 330), kanan=(120, 380), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(-18, 12), m=0, sipit=.45, alis=.6, mulut='dn_murung')); orang(im, cam, 'r', (700, 590), .70, u, kaki=None, kepala='kosong', depan=()); tempel(im, S['sr_bahu'], dx=700 - 540, dy=590 - 300, sx=.767, cam=cam); rara(im, cam, (700, 584), .70, u, badan=False, lirik=(22, -10), m=M.m('tamu_anak'), alis=1.0, rot=.04); yb = int(layar(cam, 0, 925)[1]); im[yb:] = bawah[yb:]; tempel(im, S['wr_meja'], dy=70, cam=cam); tempel(im, S['bk_buka'], dx=0, dy=330, sx=.30, sy=.12, cam=cam); return hidup(im, u, cam, 940, 400, 760)
# ---------------------------------------------------------------- 1998
@adegan('nenek_pintu')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.3, 620, 480), (1.75, 440, 440))); im = kosongL('km_latar', cam); orang(im, cam, 'n', (370, 420), .50, u, kaki='berdiri', kiri=(-110, 420), kanan=(110, 420), kepala=dict(lirik=(14, 8), m=0, tutup=.1)); tempel(im, S['km_tirai'], dx=-170, sx=.30, sy=1, cam=cam); tempel(im, S['km_tirai'], dx=150, sx=.22, sy=1, cam=cam); return cahayaL(im, u, [(*layar(cam, 370, 440), 420 * cam[0] * .8, .95, HANGAT), (1500, 300, 800, .35, DINGIN)], biru=.8, jenuh=.62, terang=1.06)
A['nenek_ingat'] = wajah('n', 'tamu_tua', xy=(960, 720), s=1.22, k=.55, kp=lambda u, T, p, M: dict(lirik=(-14, 12), rot=.02 * math.sin(u * 6), air=u - .2), geser=(420, 0), z=(1.0, 1.16))
def depan98(cam, u, nyala=1.0, k=1.0, **q):
    im = depan(cam, u, nyala, False, retak=False, **q); tempel(im, S['hj_genang'], cam=cam); return im
@adegan('hujan98')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.14, 1080, 560))); im = depan98(cam, u, bangku=True); x = campur(1700, 1500, eio(u / max(.1, T))); tokohL(im, cam, 'ba', (x, 640), .33, u, kaki='berdiri', ayun=.05 * math.sin(u * 6), kepala=dict(lirik=(-20, 0), m=0), tanpa=('kiri', 'kanan'), depan=()); _gendong(im, cam, (x, 640), .33, u, 'ba'); im = cahayaL(im, u, [*_dl(cam), (900, 0, 1500, .42, DINGIN)], biru=.95, jenuh=.58, terang=1.02); hujanL(im, u, 1.0); return im
@sprite('bangku_kepala')
def _kepala_miring(): K = Sprite(); K.lapis(E(540, 960, 10, 10), kertas('#000000')); return dict(bangku_kepala=K.jadi((540, 960)))
def di_bangku(im, cam, u, redup=1.0):
    """Bapak bersandar menunduk di bangku, anaknya di pangkuan tertutup sarung (dilihat dari jauh)"""
    xy, s = (780, 560), .46; h = UK['ba']['hip'] * s; tempel(im, S['tk_ba_duduk'], dx=xy[0] - NX, dy=xy[1] + h - (NY + 446), sx=s, cam=cam, p=(NX, NY + 446)); orang(im, cam, 'ba', xy, s, 0, kaki=None, tanpa=('kiri', 'kanan'), depan=(), kepala=dict(lirik=(0, 14), m=0, tutup=1.0, rot=.16, mulut='bp_murung')); _gendong(im, cam, xy, s, u, 'ba')
@adegan('bangku98')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.05, 900, 560), (1.5, 800, 660))); im = depan98(cam, u, 0, bangku=True); di_bangku(im, cam, u); [tetesL(im, cam, u, x, 274, 820, pr, f, .45) for x, pr, f in ((420, 2.0, 0), (980, 2.4, .9), (1300, 1.8, .4), (640, 2.7, 1.6))]; return cahayaL(im, u, [(960, 200, 1300, .85, (.98, .92, .84))], biru=.95, jenuh=.55, terang=1.02)
@adegan('tangan_anak')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.14, 960, 560))); im = kosongL('kain_dekat', cam); tempel(im, S['daun_tutup'], dx=1000 - 540, dy=640 - 1050, sx=.95, rot=.05, cam=cam); tangan(im, cam, 'tr', (735, 800), 1.0, rot=1.05, tekuk=.62, t=u * .3, gerak=.2); return siang(im, u, .95, 860, 300)
@sprite('kain_dekat')
def _kain_dekat():
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), pL(KOTAK(120), '#7a3330', '#33424f'), ba=0, tepi=0, dalam=0); [K.datar(G(26, (x, -100), (x + 90, 300, x - 80, 700, x + 40, 1180)), kL('#1d1416'), alpha=.30) for x in (200, 700, 1250, 1720)]; return dict(kain_dekat=K.jadi((960, 540)))
@adegan('bangku98b')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.15, 940, 580), (1.0, 960, 540))); im = depan98(cam, u, 0, bangku=True); di_bangku(im, cam, u); v = eio((u - .4) / 2.0); return cahayaL(im, u, [(960, 200, 1300, .85 - .30 * v, (.98, .92, .84))], biru=.95 - .2 * v, jenuh=.5 - .42 * v, terang=1.0)
@adegan('rara_tanya')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.12, 960, 520))); im = latarw(cam, .8, False, (-300, 0)); orang(im, cam, 'r', (960, 640), 1.0, u, kaki=None, kepala='kosong', depan=()); tempel(im, S['sr_bahu'], dx=960 - 540, dy=640 - 300, sx=1.095, cam=cam); rara(im, cam, (960, 632), 1.0, u, badan=False, lirik=(-10, -10), alis=1.2, m=M.m('tamu_anak'), air=u - .4); return hidup(im, u, cam, 960, 420, 760)
A['nenek_lihat'] = wajah('n', None, xy=(960, 720), s=1.22, k=.55, kp=lambda u, T, p, M: dict(lirik=(10, campur(2, 20, eio((u - .5) / .5))), m=0, air=u + .5), geser=(420, 0), z=(1.0, 1.14))
@adegan('sarung_rara')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.25, 960, 420), (1.35, 960, 760))); im = cv2.convertScaleAbs(ruang(jagaL((1.5, 700, 430, 960, 540))), alpha=.7); orang(im, cam, 'r', (960, 330), 1.05, u, kaki=None, kepala='kosong', depan=()); tempel(im, S['sr_bahu'], dx=960 - 540, dy=330 - 300, sx=1.15, cam=cam); rara(im, cam, (960, 322), 1.05, u, badan=False, lirik=(0, 26), alis=.9, air=u + 1); return hidup(im, u, cam, 960, 560, 700)
# ---------------------------------------------------------------- piring terakhir
@adegan('masak')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 960, 520))); im = ruang(jagaL((1.3, 900, 400, 960, 540)), .9); g = u * 2.6; orang(im, cam, 'n', (960, 455), .74, u, kiri=(-190, 320), kanan=(120 + 40 * math.cos(g), 250 + 16 * math.sin(g)), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(0, 20), m=0, tutup=.1)); konter(im, cam, True); im = hidup(im, u, cam, 960, 380, 800); _uap(im, cam, u, 960, 640, 1.2); return im
@adegan('dua_piring')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 960, 560))); im = kosongL('mj_dekat', cam); [tempel(im, S['pb_nasi'], dx=x - 540, dy=430 - 1010, sx=.90, cam=cam) for x in (520, 1400)]; q = p.get('kertas', 1.0)
    for i, x in enumerate((520, 1400)): v = eio((u - q - i * .35) / .4); v > 0 and tempel(im, S['pb_kertas'], dx=x - 540, dy=campur(1200, 760, v) - 960, sx=.82, rot=(-.04, .05)[i], cam=cam)
    return hidup(im, u, cam, 960, 460, 900)
@adegan('dua_pulang')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.3, 760, 600), (1.38, 800, 600))); im = ruang(cam); v = eio((u - .5) / 1.2); isi = {n: 'pr_bersih' for n in SEMUA}; a = im.copy(); makan(im, cam, u, ('tc', 'pd'), henti=1, lihat=1, bapak=None, piring='pr_suap', isi={'tx': 'pr_kosong'} and {}); makan(a, cam, u, (), bapak=None, piring='pr_suap', isi={'tc': 'pr_bersih', 'pd': 'pr_bersih'}); return malam(cv2.addWeighted(im, 1 - v, a, v, 0), u, cam, LB, terang=1.12)
@adegan('satu')
def _(u, T, p, M):
    pd = p.get('padam', 99); k = 1 - eio((u - pd) / .10); cam, _ = bidikL(u, T, (0, (1.2, 1160, 580), (1.5, 1300, 620))); im = ruang(cam); makan(im, cam, u, (), bapak=None, piring='pr_suap'); return cahayaL(im, u, [(*layar(cam, 960, 170), 640 * cam[0], 1.05 * k * lampu(u), HANGAT), (*layar(cam, XB, 780), 240 * cam[0], .62, FOTO), (*layar(cam, 330, 330), 420, .40, DINGIN)], biru=.80 + .55 * (1 - k), jenuh=.50, terang=1.10 + .22 * (1 - k))
@sprite('kaki_basah')
def _kaki_b():
    K = Sprite(); K.lapis(P(('M', 470, 200), ('L', 610, 200), ('L', 590, 1010), ('L', 490, 1010), ('Z',)), kertas('#393e41', .08, .06), by=12, bl=14); K.lapis(P(('M', 500, 1000), ('L', 580, 1000), ('L', 584, 1080), ('C', 584, 1120, 470, 1130, 430, 1120), ('C', 420, 1090, 490, 1080, 500, 1040), ('Z',)), kertas('#a9a8a0', .06, .03), by=8, bl=9); K.datar(banyak(*[G(3, (440 + i * 12, 1112), (446 + i * 12, 1096)) for i in range(4)]), kertas('#5b5a54'), alpha=.7); return dict(kaki_basah=K.jadi((540, 220)))
@adegan('kaki_lewat')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.06, 1000, 540))); im = kosongL('lt_kayu', jagaL((1.0, 960, 540, 960, 540))); im = cv2.convertScaleAbs(im, alpha=.75); tempel(im, S['wr_meja'], dy=-700, cam=cam); x = campur(200, 1560, u / max(.1, T)); n = int((x - 150) / 210)
    for i in range(max(0, n)): tempel(im, S['jejak'], dx=250 + i * 210 - 540, dy=(930 if i % 2 else 900) - 980, sx=.42, sy=.30, rot=1.5, cam=cam, alpha=.9)
    g = u * 3.6
    for f, dy in ((0, 0), (math.pi, 34)): sw = math.sin(g + f); tempel(im, S['kaki_basah'], dx=x + 60 * sw - 540, dy=-330 + dy - 30 * max(0, math.cos(g + f)), sx=-1.0, sy=1.15, rot=-.13 * sw, cam=cam)
    tetesL(im, cam, u, x, 300, 900, 1.1, 0, .7); return cahayaL(im, u, [(*layar(cam, x, 560), 640, .85, FOTO), (300, 100, 900, .45, DINGIN)], biru=.9, jenuh=.42, terang=1.12)
@adegan('hadang')
def _(u, T, p, M):
    b = p.get('nenek', 2.2); cam, _ = bidikL(u, T, (0, (1.15, 1180, 540), (1.25, 1240, 540)), (b - .1, (1.5, 1440, 500), (1.62, 1460, 490))); im = ruang(cam); x = campur(1010, 1130, eio(u / 1.2)); orang(im, cam, 'n', (1640, 500), .50, u, kiri=(-250, 60), kanan=(250, 60), siku=(None, None), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kaki='berdiri', kepala=dict(lirik=(-22, 0), m=0, melotot=.4)); tokohL(im, cam, 'bw', (x, 470), .54, u, kaki='berdiri', kiri=(-118, 424), kanan=(118, 424), ayun=.03 * math.sin(u * 5) * (u < 1.2), kepala=dict(lirik=(24, 4), m=0, sipit=.5, mulut='bp_murung')); [tetesL(im, cam, u, x + dx, 760, 960, pr, f, .4) for dx, pr, f in ((-30, 1.3, 0), (40, 1.7, .6))]; tempel(im, S['genangan'], dx=x - 540, dy=968 - 966, sx=.34, sy=.26, cam=cam); return cahayaL(im, u, [(*layar(cam, x, 420), 380 * cam[0], .85, FOTO), (*layar(cam, 1640, 440), 380 * cam[0], .80, HANGAT)], biru=.92, jenuh=.52, terang=1.10)
MOH = lambda im, u, cam: cahayaL(im, u, [(960, 420, 760, 1.0, HANGAT), (200, 500, 700, .6, FOTO)], biru=.8, jenuh=.62, terang=1.08)
A['nenek_mohon'] = wajah('n', 'tamu_tua', xy=(960, 660), s=1.0, k=.6, kiri=(-250, 60), kanan=(250, 60), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(-14, -4), melotot=.35, air=u - .3, rot=.03 * math.sin(u * 5)), geser=(460, 60), sinar=MOH)
FT = lambda im, u, cam: cahayaL(im, u, [(930, 440, 760, 1.05, FOTO), (1700, 500, 700, .5, HANGAT)], biru=.80, jenuh=.45, terang=1.12)
def _bw(u, T, p, M, **k): return dict(lirik=(12, 6), m=M.m('bapak'), sipit=.62, alis=.35, mulut='bp_murung', **k)
A['bapak_jawab'] = wajah('bw', 'bapak', xy=(960, 680), s=1.05, k=.55, kp=lambda u, T, p, M: _bw(u, T, p, M), geser=(-200, 0), sinar=FT)
A['bapak_jawab2'] = wajah('bw', 'bapak', xy=(960, 780), s=1.45, k=.5, kp=lambda u, T, p, M: {**_bw(u, T, p, M), 'mulut': None, 'sipit': .72}, geser=(-200, 0), sinar=FT, z=(1.0, 1.12))
@adegan('lihat_panci')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.12, 900, 560), (1.26, 860, 600))); im = ambang(cam, u, 'ba', dict(lirik=(-22, 14), m=0, sipit=.6, mulut='bp_murung'), .8, xy=(960, 440), s=.72, anak=True, tanpa=('kiri', 'kanan'), depan=()); tempel(im, S['panci'], dx=560 - 540, dy=1100 - 1190, sx=1.0, cam=cam); tempel(im, S['panci_isi'], dx=560 - 540, dy=770 - 860, sx=1.0, cam=cam); return cahayaL(im, u, [(*layar(cam, 960, 430), 520, .9, HANGAT), (*layar(cam, 560, 780), 460, .95, HANGAT)], biru=.78, jenuh=.55, terang=1.08)
A['nenek_nangis'] = wajah('n', None, xy=(960, 700), s=1.12, k=.55, kiri=(-52, 176), kanan=(52, 176), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0, 18), m=.10, tutup=.45, air=u + 1, rot=.05 + .015 * math.sin(u * 8)), geser=(460, 60), sinar=MOH)
def bapak_lutut(im, cam, u, x, kp, **k):
    """Bapak berjongkok di samping kasur: badan utuh, kaki dilipat"""
    s = .56; y = 560; h = 446 * s; tempel(im, S['jk_kaki'], dx=x - 540, dy=y + h - 960, sx=s, cam=cam); return orang(im, cam, 'bw', (x, y), s, u, kaki=None, kepala=kp, **k)
@sprite('jk_kaki')
def _jongkok():
    K = Sprite()
    for s in (-1, 1): K.lapis(P(('M', 540 + s * 20, 930), ('C', 540 + s * 120, 900, 540 + s * 250, 930, 540 + s * 262, 1010), ('C', 540 + s * 268, 1080, 540 + s * 220, 1110, 540 + s * 170, 1112), ('L', 540 + s * 70, 1106), ('C', 540 + s * 40, 1060, 540 + s * 20, 1000, 540 + s * 20, 930), ('Z',)), kertas('#434a4e', .08, .06), by=12, bl=14)
    for s in (-1, 1): K.lapis(E(540 + s * 150, 1124, 74, 24), kertas('#a9a8a0', .06), by=7, bl=8)
    return dict(jk_kaki=K.jadi((540, 960)))
@adegan('jongkok')
def _(u, T, p, M):
    b = p.get('jongkok', 1.2); cam, _ = bidikL(u, T, (0, (1.1, 1000, 560), (1.45, 1060, 660))); im = kamar(cam, tirai=.35); v = eio((u - b + .2) / .8); n = eio(u / .8); orang(im, cam, 'n', (campur(420, 250, n), 480), .50, u, kaki='berdiri', kiri=(-40, 120), kanan=(40, 120), depan=('kiri', 'kanan'), kepala=dict(lirik=(20, 8), m=0, tutup=.2, air=u)); rara_kasur(im, cam, u, dict(lirik=(-26, -4), m=0, alis=.9), x=1300)
    x = campur(640, 930, v); (bapak_lutut(im, cam, u, x, dict(lirik=(22, 6), m=0, sipit=.7, mulut='bp_murung'), kiri=(-90, 300), kanan=(150, 300), depan=('kiri', 'kanan')) if v > .5 else tokohL(im, cam, 'bw', (x, 440 + 250 * v), .56, u, kaki='berdiri', kiri=(campur(-118, -90, min(1, 2 * v)), campur(424, 300, min(1, 2 * v))), kanan=(campur(118, 150, min(1, 2 * v)), campur(424, 300, min(1, 2 * v))), depan=('kiri', 'kanan'), kepala=dict(lirik=(22, 8), m=0, sipit=.7, mulut='bp_murung'))); return cahayaL(im, u, [(*layar(cam, x, 520), 380 * cam[0], .75, FOTO), (*layar(cam, 1300, 700), 380 * cam[0], .75, HANGAT), (*layar(cam, 1280, 330), 420, .4, DINGIN)], biru=.9, jenuh=.55, terang=1.10)
@adegan('buka_daun')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 960, 560))); im = kosongL('alas_dekat', cam); v = eio((u - .3) / .7); (tempel(im, S['daun_buka'], dx=960 - 540, dy=640 - 1000, sx=1.15 * campur(.6, 1, v), sy=1.15, cam=cam), tempel(im, S['daun_nasi'], dx=960 - 540, dy=610 - 1000, sx=.95, cam=cam)); v < .98 and tempel(im, S['daun_tutup'], dx=960 - 540, dy=660 - 1050, sx=1.25 * (1 - .3 * v), sy=1.25 * (1 - v) + .02, cam=cam, alpha=1 - v ** 3); [tangan(im, cam, 'tbw', (960 + sg * campur(420, 620, v), 960), 1.05, rot=-sg * .80, tekuk=.3, t=u, cermin=-sg) for sg in (-1, 1)]; im = cahayaL(im, u, [(900, 480, 860, 1.0, FOTO), (1500, 200, 700, .55, HANGAT)], biru=.75, jenuh=.55, terang=1.08); _uap(im, cam, u, 960, 520, v); return im
A['makan_nak'] = wajah('bw', 'bapak', xy=(960, 700), s=1.15, lat=lambda c, u: cv2.convertScaleAbs(lat_kamar(c, u, False, -300), alpha=.8), kp=lambda u, T, p, M: dict(lirik=(18, 12), m=M.m('bapak'), sipit=.8, alis=.5, rot=.03), sinar=FT)
A['rara_makan'] = wajah('r', None, xy=(960, 680), s=1.05, lat=lambda c, u: lat_kamar(c, u, False), kiri=(-60, 190), kanan=(50, 150), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(campur(0, -20, eio((u - 2.6) / .5)), campur(20, -4, eio((u - 1.4) / .5))), m=.22 * abs(math.sin(u * 5)) * (u < 1.8), alis=campur(.2, 1.1, eio((u - 1.6) / .4)), air=u - 2.8), sinar=KMC)
@adegan('koin_taruh')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.05, 960, 540), (1.18, 1040, 560))); im = kosongL('mj_dekat', cam); tempel(im, S['pb_suap'], dx=380 - 540, dy=560 - 1010, sx=1.0, cam=cam); [tempel(im, S['pb_koin'], dx=800 + i * 118 - 540, dy=600 + 24 * math.sin(i * 2.1) - 960, sx=.80, cam=cam) for i in range(6)]; b = p.get('satu', 2.0); v = eio((u - b + .8) / .8); w = eio((u - b - .25) / .7); x, y = campur(2350, 1508, v), campur(-260, 600, v); tempel(im, S['pb_koin'], dx=x - 540, dy=y - 960, sx=.80, cam=cam); tangan(im, cam, 'tbw', (x + 190 + 330 * w, y - 280 - 200 * w), 1.0, rot=2.55, tekuk=[.35, .45, .8, .9, .5], t=u, sebar=.5, cermin=-1); return cahayaL(im, u, [(900, 480, 860, .98, FOTO), (300, 100, 700, .45, HANGAT)], biru=.78, jenuh=.48, terang=1.08)
A['rara_nangis'] = wajah('r', 'tamu_anak', xy=(960, 700), s=1.15, lat=lambda c, u: lat_kamar(c, u, False), kp=lambda u, T, p, M: dict(lirik=(-22, -10), alis=1.3, air=u + 1.2, rot=.03), sinar=KMC, z=(1.0, 1.12))
A['bapak_diam'] = wajah('bw', None, xy=(960, 760), s=1.35, lat=lambda c, u: cv2.convertScaleAbs(lat_kamar(c, u, False, -300), alpha=.7), kp=lambda u, T, p, M: dict(lirik=(campur(16, 0, eio((u - 3) / .8)), campur(10, 16, eio((u - 3) / .8))), m=0, sipit=campur(.5, 1.0, eio((u - 3) / 1.0)), alis=.9, air=u - 1.0, mulut='bp_murung'), sinar=FT, z=(1.0, 1.18))
@adegan('dorong')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 940, 540), (1.08, 980, 540))); im = kosongL('lt_kayu', cam); v = eio((u - .15) / 1.1); x = campur(860, 1180, v); tempel(im, S['pb_nasi'], dx=x - 540, dy=690 - 1010, sx=1.05, cam=cam); tangan(im, cam, 'tr', (x - 560, 900), .95, rot=1.10, tekuk=.15, t=u); return cahayaL(im, u, [(700, 480, 800, .95, HANGAT), (1600, 480, 700, .6, FOTO)], biru=.8, jenuh=.62, terang=1.08)
@adegan('bapak_makan')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.35, 1080, 700), (1.45, 1090, 700))); im = kamar(cam); rara_kasur(im, cam, u, dict(lirik=(-26, 0), senyum=True, m=0, alis=.8, air=u + 1), x=1310); ph = u * 3.6; v = (.5 - .5 * math.cos(ph)) ** 1.4 * (u < 3.4); x, y, s = 900, 560, .56; bapak_lutut(im, cam, u, x, dict(lirik=(0, campur(15, 4, v)), m=.35 * (v > .8), sipit=.9, alis=.5), kiri=(-60, 300), tanpa=('kanan',), depan=('kiri',)); tempel(im, S['pr_bersih'], dx=x - 540, dy=y + 330 * s - 980 + 20, sx=.66, cam=cam); [tempel(im, S[q], dx=x - 540, dy=y + 330 * s - 980 + 20, sx=.66, cam=cam, alpha=al) for q, al in (('pr_nasi', 1 - eio((u - .55) / .2)), ('pr_suap', (1 - eio((u - 2.2) / .25)) * (u > .5))) if al > .01]; wx, wy = campur(60, 40, v), campur(290, 150, v); tempel(im, S['sd_'], dx=x + wx * s - 540, dy=y + (wy + 34) * s - 1030, sx=.95, rot=-.35, cam=cam); orang_lengan(im, cam, 'bw', (x, y), s, u, 'kanan', (wx, wy)); return cahayaL(im, u, [(*layar(cam, 1100, 640), 620 * cam[0], .98, HANGAT)], biru=.85, jenuh=.60, terang=1.08)
@adegan('bangku_kering')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (2.0, 860, 800), (1.35, 860, 700))); im = depan(cam, u, .0, False); u < 1.0 and tetesL(im, cam, u, 1050, 888, 1000, 9, .3, .42); return cahayaL(im, u, [(700, 300, 1300, .95, (.70, .90, 1.10))], biru=.85, jenuh=.80, terang=1.02)
# ---------------------------------------------------------------- sekarang
@adegan('nenek_panggil')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.12, 1060, 600), (1.16, 1030, 600))); im = depan(cam, u, 1, False); orang(im, cam, 'n', (1330, 440), .42, u, kiri=(-110, 400), kanan=(150, 20), siku=(None, None), depan=('kiri', 'kanan'), tkanan='buka', kaki='berdiri', kepala=dict(lirik=(-20, 4), m=M.m('tamu_tua'))); becak(im, cam, u, campur(980, 900, keluar(u / 1.2)), laju=max(0, 1 - u / 1.2)); return siang(im, u, 1.0, 900, 200)
@adegan('becak_duduk')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.25, 900, 600), (1.36, 880, 610))); im = depan(cam, u, 1, False); xy, s = (690, 560), .46; tokohL(im, cam, 'bc', xy, s, u, kaki='duduk', kiri=(-70, 370), kanan=(70, 370), depan=('kiri', 'kanan'), kepala=dict(lirik=(20, -10), m=0, sipit=.6, alis=.5)); b = eio((u - .3) / .8); nx_ = campur(1150, 960, b); orang(im, cam, 'n', (nx_, 480), .46, u, kiri=(campur(-120, -170, b), campur(330, 250, b)), kanan=(110, 400), depan=('kanan',), tanpa=('kiri',), kaki='berdiri', kepala=dict(lirik=(-20, 10), m=M.m('tamu_tua'), senyum=True)); hx, hy = nx_ + campur(-120, -170, b) * .46, 480 + campur(330, 250, b) * .46; tempel(im, S['pr_nasi'], dx=hx - 30 - 540, dy=hy - 6 - 980 + 12, sx=.42, cam=cam); orang_lengan(im, cam, 'n', (nx_, 480), .46, u, 'kiri', (campur(-120, -170, b), campur(330, 250, b))); return siang(im, u, 1.0, 900, 200)
@adegan('ramai')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.05, 900, 560), (1.16, 960, 560))); im = ruang(cam, 1, True); tempel(im, S['wr_lampu_mati'], cam=cam); O = (('ps1', 200), ('ib', 420), ('bc', 640), ('ps2', 860), ('rd2', 1080)); [tokohL(im, cam, n, (x, 640), .41, u + i, kiri=(-92, 390), tanpa=('kanan',), depan=('kiri',), kaki=None, kepala=dict(lirik=(14 * math.sin(u + i), 6), sipit=.5, m=.35 * max(0, math.sin(u * 5 + i * 2)))) for i, (n, x) in enumerate(O)]; orang(im, cam, 'n', (1330, 470), .56, u, kiri=(-150, 300), kanan=(110, 390), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(-18, 8), senyum=True, m=0)); tempel(im, S['wr_meja'], cam=cam)
    for i, (n, x) in enumerate(O): tempel(im, S['pr_nasi'], dx=x + 6 - 540, dy=796 - 980, sx=.58, cam=cam); _lengan_sendok(im, cam, n, x, 640, .41, u + i, (.5 - .5 * math.cos(u * 2.4 + i * 1.7)) ** 1.4)
    return siang(im, u, 1.0, 700, 360)
def rara_besar(im, cam, xy, s, u, kepala, **k): h = tokohL(im, cam, 'rd', xy, s, u, kepala=kepala, **k); kx, ky = h['kepala']; tempel(im, S['pita'], dx=kx - 540, dy=ky - 1015, sx=s, rot=kepala.get('rot', 0), cam=di(cam, (540, 1015), (540, 1015), 1), p=(540, 1015))
@adegan('rara_dewasa')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.10, 960, 520))); im = ruang(jagaL((1.3, 900, 400, 960, 540)), .95, True); rara_besar(im, cam, (960, 480), .78, u, dict(lirik=(0, 4), senyum=True, m=0, sipit=.3), kiri=(-180, 300), kanan=(180, 300), depan=('kiri', 'kanan'), kaki=None); konter(im, cam, True); return siang(im, u, 1.0, 860, 380)
@adegan('papan_nama')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.9, 860, 360), (2.3, 850, 320))); im = depan(cam, u, 1, False, papan='pn_ada'); return siang(im, u, 1.0, 900, 200)
@adegan('foto_dinding')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.12, 960, 540))); im = ruang(jagaL((1.7, 700, 640, 960, 540)), .85, True); im = kosongL('lt_kayu', jagaL((1.2, 960, 540, 960, 540))); im = cv2.convertScaleAbs(im, alpha=.8); tempel(im, foto_nenek_dinding(), dx=960 - 540, dy=520 - 960, sx=1.35, cam=cam); return siang(im, u, .92, 860, 380)
@adegan('taruh')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.25, 960, 640), (1.5, 900, 680))); im = depan(cam, u, 1, False, papan='pn_ada'); v = 1.0; w = eio((u - 2.2) / 1.6); x = campur(940, 1290, w); xy = (x, 470); tg = (campur(-150, -190, v), campur(230, 330, v)) if w < .05 else (-110, 400)
    if w < .05: tokohL(im, cam, 'rd', xy, .47, u, kaki='berdiri', kanan=(110, 400), tanpa=('kiri',), depan=('kanan',), kepala=dict(lirik=(-16, 16), m=0, senyum=True)); h = (x + tg[0] * .47, xy[1] + tg[1] * .47)
    else: tokohL(im, cam, 'rd', xy, .47, u, kaki='berdiri', kiri=(campur(-190, -110, eio((w - .05) / .4)), campur(330, 400, eio((w - .05) / .4))), kanan=(110, 400), ayun=.03 * math.sin(u * 6) * (w < .98), kepala=dict(lirik=(campur(-16, 10, w), 6), m=0, senyum=True))
    px, py = (780, 836) if v >= 1 else (campur(h[0] - 24, 780, v), campur(h[1] + 8, 836, v)); tempel(im, S['pr_nasi'], dx=px - 540, dy=py - 980 + 16, sx=.46, cam=cam)
    if w < .05: orang_lengan(im, cam, 'rd', xy, .47, u, 'kiri', tg)
    tempel(im, S['pita'], dx=x - 540, dy=xy[1] - 5 - 1015, sx=.47, cam=cam, p=(540, 1015)); return depan_malam(im, u, cam, 1.0, [(*layar(cam, 860, 640), 420, .5, HANGAT)])
@adegan('dua_di_bangku')
def _(u, T, p, M):
    b = p.get('dua', 1.2); cam, _ = bidikL(u, T, (0, (1.7, 800, 760), (2.1, 790, 800))); im = depan(cam, u, .0, False, papan='pn_ada'); v = eio((u - b + .05) / .12); tempel(im, S['pr_bersih'], dx=690 - 540, dy=852 - 980, sx=.46, cam=cam); v > 0 and tempel(im, S['pr_bersih'], dx=880 - 540, dy=850 - 980, sx=.46, cam=cam, alpha=v); return cahayaL(im, u, [(700, 300, 1300, .92, (.72, .90, 1.08))], biru=.9, jenuh=.72, terang=1.02)
@adegan('dua_dekat')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (1.05, 960, 560))); im = kosongL('mj_dekat', cam); g = max(0, math.sin(u * 2.6)); [tempel(im, S['pb_kosong' if i else 'pb_bersih'], dx=x - 540, dy=640 - 1010, sx=.98, cam=cam) for i, x in enumerate((500, 1400))]; [tempel(im, S['pb_sendok'], dx=x + 250 - 540, dy=760 - 1220 - 10 * g * (i == 1), sx=.60, rot=-1.15 + .10 * g * (i == 1), cam=cam) for i, x in enumerate((500, 1400))]; return cahayaL(im, u, [(760, 380, 900, .85, (.80, .90, 1.02)), (1500, 500, 500, .35, FOTO)], biru=.9, jenuh=.58, terang=1.06)
def radio(u, T, p, M):
    isi = A['dua_dekat'](u + 2, 9, {}, M); e = eio(u / 1.4); x, y, w, h = PR_R; z = math.exp(campur(math.log(LW / w), 0, e)) * (1 + .010 * max(0, u - 1.4)); cam = (z, campur(x + w / 2, 960, e), campur(y + h / 2, 540, e), 960, 540); im = kosongL('rl_latar', cam); tr = eio((u - T + 1.7) / 1.0); a = layar(cam, x, y); M_ = np.float32([[z * w / LW, 0, a[0]], [0, z * h / LH, a[1]]]); s2 = cv2.warpAffine(isi, M_, (LW, LH), flags=cv2.INTER_AREA if z * w / LW < .7 else cv2.INTER_LINEAR); v = cv2.warpAffine(np.full((LH, LW), 255, np.uint8), M_, (LW, LH))
    o = cv2.convertScaleAbs(s2, alpha=campur(1, .92, e))
    def benda(c, putih=False):
        for nm, sg, x0 in (('rl_tirai_a', 1, x), ('rl_tirai_b', -1, x + w)): tempel(c, S[nm], sx=.10 + .92 * tr, sy=1, cam=cam)
        for nm in ('rl_bingkai', 'rl_mik', 'rl_radio'): tempel(c, S[nm], cam=cam)
    lat = im.copy(); benda(lat); lit = cahayaL(lat, u, [(*layar(cam, 960, 480), 640 * z, .95, HANGAT), (*layar(cam, 1640, 146), 260 * z, .6, (.35, .5, 1.2)), (*layar(cam, 1700, 780), 260 * z, .6 * lampu(u, 3), HANGAT)], biru=.85, jenuh=.62); hit = np.full_like(im, 255); _hitam(hit, benda); return np.where((v[..., None] > 127) & (hit > 127), o, lit)
def _hitam(v, f):
    g = f.__globals__; asli = g['tempel']
    def h(dst, sp, **k):
        if '_k' not in sp: sp['_k'] = dict(im=np.dstack([np.zeros_like(sp['im'][:, :, :3]), sp['im'][:, :, 3]]), x=sp['x'], y=sp['y'], p=sp['p'])
        asli(dst, sp['_k'], **k)
    g['tempel'] = h
    try: f(v)
    finally: g['tempel'] = asli
@sprite('rl_tirai_a', 'rl_tirai_b')
def _tiraiR():
    o = {}; x, y, w, h = PR_R
    for nm, x0, s in (('rl_tirai_a', x, 1), ('rl_tirai_b', x + w, -1)):
        K = Lebar()
        for i in range(7): a = x0 + s * i * w / 14; K.lapis(P(('M', a, y - 4), ('L', a + s * w / 14 * 1.12, y - 4), ('C', a + s * w / 14 * 1.2, y + h * .5, a + s * w / 14 * .95, y + h * .8, a + s * w / 14 * 1.1, y + h + 4), ('L', a, y + h + 4), ('Z',)), pL(parang(46), ('#6d262b', '#7d3034')[i % 2], '#9a5a42'), by=5 * s, bl=7, ba=.5, dalam=.2)
        o[nm] = K.jadi((x0, y))
    return o
A['radio'] = radio
ADEGAN = A
def sampul():
    cam = (1.0, 960, 540, 960, 540); im = ruang(jagaL((1.35, 700, 420, 960, 540)), .62)
    K = Lebar(); K.lapis(poli((1136, 452), (1204, 452), (1214, 500), (1126, 500)), kL('#5a4632', .06, .1), by=5, bl=6, tepi=.4); K.lapis(E(1170, 446, 42, 16), kL('#7a6244', .05), by=3, bl=4); K.lapis(poli((1148, 440), (1140, 392), (1154, 330), (1186, 330), (1200, 392), (1192, 440)), kL('#f0c98a', .04), by=3, bl=5, tepi=.3, alpha=1.0) if False else K.datar(poli((1148, 440), (1138, 392), (1155, 326), (1185, 326), (1202, 392), (1192, 440)), kL('#c9762c', .04)); K.datar(E(1170, 402, 13, 30), kL('#ffe49a', .02)); K.datar(E(1170, 414, 7, 14), kL('#ff7a1a', .02))
    tempel(im, K.jadi((960, 540)), cam=cam)
    orang(im, cam, 'bw', (1450, 640), 1.16, 1.3, kiri=(-120, 420), kanan=(120, 420), kaki=None, kepala=dict(lirik=(0, 2), sipit=.04, m=.0, mulut='bp_murung')); tetesL(im, cam, .8, 1450, 800, 900, 2.3, .2, .8)
    tempel(im, S['td_b'], dx=1730 - 960, cam=cam)
    m = jagaL((1.62, 760, 800, 960, 870)); tempel(im, S['wr_meja'], cam=m)
    for i in range(7):
        x = 142 + i * 266; tempel(im, S['pr_nasi' if i < 6 else 'pr_suap'], dx=x - 540, dy=925 - 980, sx=.84, cam=cam)
        if i < 4: tempel(im, S['sd_'], dx=x + 40 - 540, dy=722 + 30 * math.sin(i * 2.3) - 1030, sx=1.7, rot=-.55 + .22 * math.sin(i * 1.7), cam=cam)
    return cahayaL(im, .9, [(1440, 330, 215, .92, FOTO), (1160, 400, 230, .85, (1.2, .66, .22)), (470, 940, 640, .78, HANGAT), (400, 650, 360, .45, HANGAT), (1250, 930, 460, .5, HANGAT)], dasar=(.20, .19, .17), biru=.62, jenuh=.95, terang=1.22)
SAMPUL = dict(teks=('SIAPA', 'YANG MAKAN?'), ukuran=150, lebar=1020, x=590, y=190)
