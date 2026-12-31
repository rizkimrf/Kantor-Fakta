"""TUJUH TERMOS HAJATAN (video panjang 3, 16:9). Satu adegan = satu kalimat atau potongannya; urutannya di ../buat_linimasa.py.
Denah: terpal belakang tenda di belakang meja prasmanan; di baliknya pagar kecil dan rumah Mbah Karsih. Celah terpal: Mbah hidup (malam pertama), Om Bayu, Mbah hantu (malam ketujuh) = SATU susunan. Sejak malam keempat Rara tanpa pita."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'studio-aset/kertas'))
from tenda import *
A = {}; SAAT = [0.0]
def reg(nama, f, pita=True):
    def g(u, T, p, M): tanpa_pita(not pita); SAAT[0] = M.f / 60; return f(u, T, p, M)
    A[nama] = g
def adegan(*nama, pita=True):
    def d(f):
        for n in nama: reg(n, f, pita)
        return f
    return d
G2 = lambda u, a, l=.4: eio((u - a) / l)
ZZ = lambda z0, z1, x=960, y=540, dx=0, dy=0: (0, (z0, x, y), (z1, x + dx, y + dy))
# ---------------------------------------------------------------- cahaya
def PG(im, u, cam=CL, k=1.0, x=760, y=360): return cahayaL(im, u, [(x, y, 1300, .95 * k, PAGI)], biru=.85, jenuh=.80, terang=1.04)
def ML(im, u, cam=CL, k=1.0, L=()): return cahayaL(im, u, [(*layar(cam, 640, 170), 600 * cam[0], .92 * k * lampu(u), HANGAT), (*layar(cam, 1290, 170), 600 * cam[0], .92 * k * lampu(u, 2), HANGAT), *[(*layar(cam, a, b), r * cam[0], q, c) for a, b, r, q, c in L]], biru=.95, jenuh=.62, terang=1.06)
def GL(im, u, cam=CL, L=(), terang=1.08, jenuh=.55): return cahayaL(im, u, [(*layar(cam, a, b), r * cam[0], q, c) for a, b, r, q, c in L] + [(960, 100, 1300, .30, DINGIN)], biru=1.0, jenuh=jenuh, terang=terang)
def DK(im, u, cam=CL, x=960, y=460, r=780, k=1.0, c=HANGAT, biru=.78, jenuh=.70): return cahayaL(im, u, [(*layar(cam, x, y), r * cam[0], 1.03 * k * lampu(u), c)], biru=biru, jenuh=jenuh, terang=1.08)
FT = lambda im, u, cam=CL: cahayaL(im, u, [(*layar(cam, 960, 460), 700, .98, FOTO), (200, 200, 700, .28, DINGIN)], biru=.85, jenuh=.42, terang=1.08)
KN = lambda im, u, cam=CL: cahayaL(im, u, [(960, 420, 1000, 1.0, (.66, .90, 1.12))], biru=.80, jenuh=.62, terang=1.06)             # kenangan malam pertama
# ---------------------------------------------------------------- tenda
def dalam(cam, u, k=1.0, lampu_=True, drap=True, latar_='tj_latar', tumpuk=430, sound=True, bayang=None, lampu_x=(-320, 330), kal=True):
    """tumpuk = letak tumpukan kursi (None = tidak ada); sound = menara pengeras suara di kanan; bayang(im) digambar di terpal, di belakang semua benda; kal = kalender di tiang kiri sejak Nenek menggantungnya (1:07), tidak ada di kilas balik malam pertama"""
    im = kosongL(latar_, cam); bayang and bayang(im); tumpuk is not None and tempel(im, S['tj_tumpuk'], dx=tumpuk - 430, cam=cam); sound and tempel(im, S['tj_sound'], cam=cam); tempel(im, S['tj_bambu'], cam=cam); drap and (tempel(im, S['tj_bendera'], rot=.004 * halus(u, .7, 5), cam=cam), tempel(im, S['tj_drap'], cam=cam))
    if kal and (70.2 < SAAT[0] < 279.9 or SAAT[0] > 326.7): tempel(im, S['kl_kecil'], dx=300 - 540, dy=300 - 860, sx=.80, cam=cam)
    for i, x in enumerate(lampu_x): tempel(im, S['wr_lampu' if lampu_ else 'wr_lampu_mati'], dx=x, dy=20, rot=.012 * halus(u, .8, i), cam=cam)
    return im if k == 1 else cv2.convertScaleAbs(im, alpha=k)
def letak(n, x0=960, g=205): return [x0 + (i - (n - 1) / 2) * g for i in range(n)]
def meja(im, cam, n=0, u=0, x0=960, g=205, s=.42, hilang=(), pita_=None, y=806):
    tempel(im, S['tj_meja'], cam=cam); [tempel(im, S[q], cam=cam) for q in ('mj_piring', 'mj_tudung')]
    for i, x in enumerate(letak(n, x0, g)):
        if i not in hilang: tempel(im, S['tm'], dx=x - 540, dy=y - 1300, sx=s, cam=cam)
def lat(k=.72, z=1.5, x=960, y=420, siang_=True): return lambda cam, u: dalam(jagaL((z + (cam[0] - 1) * .5, x + (cam[1] - 960) * .4, y, 960, 540)), u, k, not siang_)
LT = lambda z=1.3, k=.62: lambda cam, u: cv2.convertScaleAbs(kosongL('tr_latar', jagaL((z + (cam[0] - 1) * .5, 900, 480, 960, 540))), alpha=k)
LW_ = lambda cam, u: cv2.convertScaleAbs(kosongL('wt_latar', jagaL((1.2 + (cam[0] - 1) * .5, 960, 480, 960, 540))), alpha=.85)
def tokoh_(im, cam, n, xy, s, u, **k): return (mbah if n in ('mk', 'mh') else tokohL)(im, cam, n, xy, s, u, **k)
def wajah(n, siapa, xy=(960, 650), s=.95, lt=None, sinar=PG, kp=None, z=(1.0, 1.10), depan_=None, geser=0.0, **q):
    """bidikan dekat satu orang; siapa = nama suara untuk mulut; geser = menggeser waktu kedipan"""
    lt = lt or lat()
    def f(u, T, p, M):
        cam, _ = bidikL(u, T, ZZ(z[0], z[1], 960, 540, 0, -14)); im = lt(cam, u); a = dict(kiri=(-120, 420), kanan=(120, 420), kaki=None); a.update({w: (v(u, T, p) if callable(v) else v) for w, v in q.items()}); g = dict(lirik=(0, 4), m=M.m(siapa) if siapa else 0); g.update(kp(u, T, p, M) if kp else {}); tokoh_(im, cam, n, xy, s, u + geser, kepala=g, **a); depan_ and depan_(im, cam, u, T, p); return sinar(im, u, cam)
    return f
# ---------------------------------------------------------------- bab 1: satu jadi dua, jadi tiga
def dekat_termos(im, cam, x=960, y=1085, s=1.36, k='tm', **q): tempel(im, S[k], dx=x - 540, dy=y - 1300, sx=s, cam=cam, **q)
def alas_meja(cam, k=1.0):                                      # taplak dekat: meja prasmanan diperbesar, terpal di belakang
    im = dalam(jagaL((1.34 + (cam[0] - 1) * .4, 960, 380, 960, 540)), 0, .60 * k, False); tempel(im, S['tj_meja'], dy=120, sx=1.35, sy=1.35, cam=cam); return im
@adegan('termos1', 'termos_dingin')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); im = alas_meja(cam); dekat_termos(im, cam, y=1010, s=1.22); im = DK(im, u, cam, 900, 420, 860, c=PAGI, biru=.85, jenuh=.8); p.get('dingin') or uap(im, cam, u, 960, 100, .9, 1.2); return im
@adegan('termos_nama')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); im = alas_meja(cam); tempel(im, S['tmB_nama'], dx=960 - 540, dy=540 - 960, sx=1.12, cam=cam); return DK(im, u, cam, 900, 420, 860, c=PAGI, biru=.85, jenuh=.8)
@adegan('termos_tutup')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 960, 540, 60, -30)); im = alas_meja(cam); tempel(im, S['tmB_tutup'], dx=940 - 540, dy=600 - 960, sx=1.10, cam=cam); im = DK(im, u, cam, 900, 420, 860, c=PAGI, biru=.85, jenuh=.8); return im
@adegan('dua_termos')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.18, 1.28, 960, 610)); im = dalam(cam, u, 1, False); orang(im, cam, 'r', (960, 566), .60, u, kiri=(-96, 262), kanan=(96, 262), kaki=None, kepala=dict(lirik=(campur(-24, 24, G2(u, .5, .3)) * (1 - G2(u, T - .7, .3)), campur(14, -6, G2(u, T - .7, .3))), m=M.m('tamu_anak'), alis=.9)); meja(im, cam, 2, u, 960, 440); return PG(im, u, cam)
A['n_teh'] = wajah('n', 'tamu_tua', kp=lambda u, T, p, M: dict(lirik=(campur(-14, 14, G2(u, .5)), 10)))
reg('n_teh', A['n_teh'])
@adegan('gembok')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.12, 960, 600)); return PG(kosongL('gembokB', cam), u, cam, .95)
def om_(m=True, **k): d = dict(sipit=.5); d.update(k); return lambda u, T, p, M: dict(d, m=M.m('tamu_pria') if m else 0)
reg('om_kunci', wajah('om', 'tamu_pria', lt=lat(.72, 1.5, 1100), kp=lambda u, T, p, M: dict(lirik=(-18, 4), sipit=.6, alis=.3), kanan=(150, 150), depan=('kanan', 'kiri')))
@adegan('kunci_saku')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); im = lat(.6)(cam, u); orang(im, cam, 'n', (960, 180), 1.35, u, kiri=(-120, 420), tanpa=('kanan',), depan=('kiri',), kaki='berdiri', kepala=dict(lirik=(0, 16))); v = keluar(u / .5); kx, ky = 1090, campur(860, 660, v); tempel(im, S['kn_'], dx=kx - 540, dy=ky - 760 + 40, sx=.62, rot=.12 * math.sin(u * 5) * math.exp(-u), cam=cam); orang_lengan(im, cam, 'n', (960, 180), 1.35, u, 'kanan', ((kx - 960) / 1.35, (ky - 180) / 1.35 - 10)); return PG(im, u, cam)
@adegan('dua_tutup')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.08)); im = alas_meja(cam)
    for x in (470, 1450): tempel(im, S['tmB_tutup'], dx=x - 540, dy=640 - 960, sx=.92, cam=cam)
    return DK(im, u, cam, 960, 420, 900, c=PAGI, biru=.85, jenuh=.8)
@adegan('uap_dua')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.35, 1.5, 960, 680)); im = dalam(cam, u, 1, False); meja(im, cam, 2, u, 960, 300); im = PG(im, u, cam); [uap(im, cam, u + i, x, 480, 1.0, .5) for i, x in enumerate(letak(2, 960, 300))]; return im
@adegan('tenda_malam')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 960, 540, 0, 40)); im = dalam(cam, u); meja(im, cam, p.get('n', 2), u); im = ML(im, u, cam); return im
def getuk(u, ks, a=.20): return max([0] + [math.exp(-((u - k) / a) ** 2) if u < k else math.exp(-(u - k) / (a * .8)) for k in ks])
def benjol(im, x, y, k, r=260):
    """terpal terdorong dari baliknya: gembung halus + bayangan kepalan"""
    if k < .02: return im
    x0, y0, x1, y1 = [int(q) for q in (max(0, x - r), max(0, y - r), min(LW, x + r), min(LH, y + r))]; X_, Y_ = np.meshgrid(np.arange(x0, x1, dtype=np.float32), np.arange(y0, y1, dtype=np.float32)); d = np.hypot(X_ - x, Y_ - y) / r; w = np.clip(1 - d, 0, 1) ** 2 * k; d2 = im[y0:y1, x0:x1]; o = cv2.remap(im, X_ - (X_ - x) * w * .42, Y_ - (Y_ - y) * w * .42, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); sh = 1 + .55 * w * np.clip((-(X_ - x) - (Y_ - y)) / r * 2.2, -1, 1) - .26 * k * np.exp(-((d - .30) / .10) ** 2) * ((X_ - x) + (Y_ - y) > 0); d2[:] = np.clip(o * sh[..., None], 0, 255).astype(np.uint8); return im
@adegan('terpal_ketuk')
def _(u, T, p, M):
    ks = [p.get(q, d) for q, d in (('a', .35), ('b', .85), ('c', 1.35))]; e = getuk(u, ks); cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); cam = (cam[0], cam[1] + 5 * e * math.sin(u * 60), cam[2], 960, 540); im = kosongL('tj_dekat', cam); im = GL(im, u, cam, [(960, 560, 760, .85, HANGAT), (300, 200, 600, .4, HANGAT)], jenuh=.62); return benjol(im, *layar(cam, 1010, 600), e * p.get('kuat', 1.0), 300)
def siluet(im, cam, u, x=1030, s=1.0, k=.55, y=520, m=0):
    """bayangan orang tua di balik terpal"""
    t = np.zeros((LH, LW, 3), np.uint8); mbah(t, cam, 'mk', (x + 8 * math.sin(u * .9), y), s, u, kaki=None, kiri=(-150, 170), kanan=(120, 420), depan=(), kepala=dict(m=m)); g = np.zeros((LH, LW, 3), np.uint8); c = (t.max(2) > 8).astype(np.float32); c = cv2.GaussianBlur(c, (0, 0), 9); im[:] = (im * (1 - k * c[..., None])).astype(np.uint8)
@adegan('siluet')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.12, 960, 520)); im = kosongL('tj_dekat', cam); siluet(im, cam, u, 960, .92, .62 * G2(u, 0, .5), 650, M.m('buyut')); return GL(im, u, cam, [(960, 480, 760, .95, (.8, .92, 1.0)), (300, 200, 600, .3, HANGAT)], jenuh=.6)
@adegan('rara_tarik')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.22, 1.32, 930, 560)); im = dalam(cam, u); tokohL(im, cam, 'om', (1120, 448), .66, u, kiri=(-110, 420), kanan=(120, 400), kaki=None, kepala=dict(lirik=(16, 10), m=0, sipit=.7)); orang(im, cam, 'r', (790, 575), .60, u, kiri=(-96, 262), kanan=(150, 150), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(26, -14), m=M.m('tamu_anak'), alis=.8)); meja(im, cam, 0, u); return ML(im, u, cam)
def putar_knob(cam, u, a0, a1, t0=.1, l=.7, tg='to', kuat=1.0, tangan_=True):
    im = kosongL('tj_dekat', jagaL((1.05, 960, 540, 960, 540))); g = 1 + .020 * kuat * abs(math.sin(u * 13)); tempel(im, S['tj_speaker'], cam=cam); r = campur(a0, a1, G2(u, t0, l)); tempel(im, S['tj_knob'], rot=r, cam=cam); [cv2.circle(im, tuple(int(q) for q in layar(cam, 1470, y)), int(rr * g * cam[0]), (46, 44, 43), 3, cv2.LINE_AA) for y, rr in ((730, 150), (300, 88))]
    if tangan_: q = 1 - G2(u, t0 + l + .25, .5); q > .01 and tangan(im, cam, tg, (campur(900, 720, q), campur(1500, 940, q)), .92, rot=-.10 + r * .18, tekuk=[.55, .6, .7, .8, .45], t=u)
    return im
@adegan('speaker')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 900, 560)); im = ML(putar_knob(cam, u, -.6, 1.7), u, CL, 1.0, [(700, 600, 700, .5, HANGAT)]); ks = [p[q] for q in 'abc' if q in p]
    return benjol(im, *layar(cam, 620, 190), getuk(u, ks) * .8, 230) if ks else im
@adegan('speaker_mati')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 1200, 560, 160)); im = putar_knob(cam, u, 1.7, 1.7, kuat=1 - G2(u, .5, .1), tangan_=False); return GL(im, u, cam, [(1400, 620, 620, .8, HANGAT)])
@adegan('speaker_sendiri', 'speaker_kecil')
def _(u, T, p, M): k = p.get('kecil'); cam, _ = bidikL(u, T, ZZ(1.12, 1.30, 760, 600)); im = putar_knob(cam, u, 2.0 if k else -1.6, -1.6 if k else 2.0, .15, .9, kuat=1, tangan_=False); return GL(im, u, cam, [(700, 600, 560, 1.0, HANGAT)])
@adegan('om_knob')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.2, 1.3, 1050, 520)); im = dalam(cam, u); tokohL(im, cam, 'om', (1060, 440), .74, u, kiri=(-110, 420), kanan=(230, 330), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(campur(20, -18, G2(u, .4)), 8), m=M.m('tamu_pria'), sipit=.75)); tempel(im, S['tj_speaker'], dx=760, dy=260, sx=.5, cam=cam); meja(im, cam, 0, u); return ML(im, u, cam)
@adegan('barisan', pita=True)
def _(u, T, p, M):
    n = p['n']; b = p.get('tambah'); cam, _ = bidikL(u, T, ZZ(1.10, 1.26, 960, 640, p.get('dx', 0))); im = dalam(cam, u, 1, False); g = min(230, 1300 / n); im2 = im.copy() if b is not None else None; meja(im, cam, n, u, 960, g)
    if b is not None: v = G2(u, b, .12); meja(im2, cam, n, u, 960, g, hilang=(n - 1,)); im = cv2.addWeighted(im2, 1 - v, im, v, 0)
    im = PG(im, u, cam); [uap(im, cam, u + i, x, 480, .7, .42) for i, x in enumerate(letak(n, 960, g)) if i == n - 1 and not p.get('dingin')]; return im
reg('n_mana', wajah('n', 'tamu_tua', kp=lambda u, T, p, M: dict(lirik=(18, 2), melotot=.2, rot=-.02)))
reg('om_bus', wajah('om', 'tamu_pria', lt=lat(.72, 1.5, 1100), kp=lambda u, T, p, M: dict(lirik=(campur(-18, 20, G2(u, .5, .25)), 6), sipit=.75, rot=.02)))
# ---------------------------------------------------------------- bab 2: hajatan dan Mbah Karsih
@adegan('undangan')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 560)); im = alas_meja(cam); v = keluar(u / .5); tempel(im, S['un_'], dy=500 * (1 - v), rot=-.03, cam=cam); return DK(im, u, cam, 900, 420, 860, c=PAGI, biru=.85, jenuh=.8)
def luar(cam, u, malam=False): im = kosongL('lt_malam' if malam else 'lt_langit', cam); [tempel(im, S[q], cam=cam) for q in ('lt_rumah', 'lt_tenda')]; return im
def luar_malam_(im, u, cam, k=1.0):
    return cahayaL(im, u, [(*layar(cam, 1200, 640), 520 * cam[0], .95 * k, HANGAT), (*layar(cam, 400, 560), 260 * cam[0], .6 * k, HANGAT), (960, -50, 1500, .34, DINGIN)], biru=1.0, jenuh=.6, terang=1.02)
@adegan('luar_tenda')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.35, 760, 560), (1.35, 1420, 520))); return PG(luar(cam, u), u, cam)
@adegan('luar_malam')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 540)); im = luar(cam, u, True); tempel(im, S['lt_tutup'], cam=cam); return luar_malam_(im, u, cam)
@adegan('luar_pagi')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.14, 1.0, 960, 560)); return PG(luar(cam, u), u, cam, .95, 1500, 200)
def lat_bayang(x, y, s, a, b, k=.50, x0=1100):
    """latar bidikan dekat + bayangan Mbah di balik terpal (titik dunia x, y), muncul detik a..b; tidak pernah disebut naskah"""
    def f(cam, u): c = jagaL((1.5 + (cam[0] - 1) * .5, x0 + (cam[1] - 960) * .4, 420, 960, 540)); q = G2(u, a, .6) * (1 - G2(u, b, .5)); return dalam(c, u, .72, False, bayang=(lambda im: siluet(im, c, u, x, s, k * q, y)) if q > .02 else None)
    return f
reg('om_bangga', wajah('om', 'tamu_pria', lt=lat_bayang(760, 500, .60, 1.5, 3.4, .42), kiri=(-196, 230), kanan=(196, 230), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0, 2), sipit=.7, alis=.5, rot=.03 * math.sin(u * 2))))
reg('rara_kamera', wajah('r', None, xy=(960, 700), s=1.08, kp=lambda u, T, p, M: dict(lirik=(campur(-24, 0, G2(u, .8)), campur(8, 0, G2(u, .8))), alis=campur(.2, .8, G2(u, .8))), z=(1.0, 1.16)))
@adegan('gantung_kal')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.35, 1.5, 460, 420)); im = dalam(cam, u, 1, False, tumpuk=None); tempel(im, S['kl_kecil'], dx=300 - 540, dy=300 - 860, sx=.80, rot=.03 * math.sin(u * 4) * math.exp(-u), cam=cam); orang(im, cam, 'n', (600, 440), .66, u, kiri=(-360, campur(-60, -96, G2(u, .1))), kanan=(120, 420), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(-22, -12))); meja(im, cam, 0, u); return PG(im, u, cam, 1, 600, 360)
@adegan('kalender')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 540)); im = kalender(cam, u, p['n'], p.get('coret')); return (ML if p.get('malam') else PG)(im, u, cam)
def teras(cam, u, kursi=True, k=1.0):
    im = kosongL('tr_latar', cam); tempel(im, S['tr_pot'], dx=560 - 540, dy=930 - 1200, sx=.55, cam=cam); kursi and tempel(im, S['tr_kursi'], cam=cam); return im if k == 1 else cv2.convertScaleAbs(im, alpha=k)
@adegan('mbah_teras')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.16, 960, 540, -80, 20)); im = teras(cam, u, False); g = .5 + .5 * math.sin(u * 2.4); tempel(im, S['tr_pot'], dx=560 - 540, dy=930 - 1200, sx=.55, cam=cam); mbah(im, cam, 'mh', (860, 430), .60, u, kaki='berdiri', kiri=(-190, campur(230, 250, g)), kanan=(110, 400), depan=('kiri', 'kanan'), kepala=dict(lirik=(-16, 14), senyum=True)); return PG(im, u, cam, 1, 600, 300)
@adegan('tulis_nama')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.06)); im = LT(1.3, .80)(cam, u); tempel(im, S['tmB_nama'], dx=900 - 540, dy=540 - 960, sx=1.05, cam=cam); v = min(1, u / max(.5, T - .3)); x = campur(640, 1190, v); y = 545 + 60 * math.sin(v * 22); tempel(im, S['kuas'], dx=x - 540, dy=y - 964, sx=1.1, rot=.42, cam=cam); tangan(im, cam, 'tmh', (x + 262, y + 120), .86, rot=-.62, tekuk=[.42, .50, .8, .9, .30], t=u); return DK(im, u, cam, 900, 420, 860, c=PAGI, biru=.85, jenuh=.8)
reg('mbah_lupa', wajah('mh', None, xy=(960, 690), s=1.02, lt=LT(), kp=lambda u, T, p, M: dict(lirik=(campur(-16, 14, G2(u, .3)), -8), senyum=True, rot=.05 * math.sin(u * 2.4))))
@adegan('permen_tangan')
def _(u, T, p, M):
    b, c = p.get('b', 2.2), p.get('c', 3.0); cam, _ = bidikL(u, T, ZZ(1.0, 1.12)); im = cv2.convertScaleAbs(LT(1.6)(cam, u), alpha=.8); [tangan(im, cam, 'tmh', (960 + sg * 250, 1010), 1.05, rot=-sg * .34, tekuk=.16, t=u, cermin=-sg, muka=True, sebar=.6) for sg in (-1, 1)]
    for x, q in ((760, b), (1160, c)): v = keluar((u - q) / .35); u > q and tempel(im, S['permen'], dx=x - 540, dy=campur(560, 742, v) - 960, sx=.82, rot=.3 * (1 - v) + .1, cam=cam)
    return PG(im, u, cam)
@adegan('mbah_tiup')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 520)); im = LT()(cam, u); g = .5 + .5 * math.sin(u * 3); mbah(im, cam, 'mh', (960, 560), 1.0, u, kiri=(-64, 176), kanan=(64, 176), depan=(), kaki='berdiri', kepala=dict(lirik=(0, 20), m=.10 + .10 * g, sipit=1.0, rot=.02)); tempel(im, S['ck_teh'], dx=960 - 540, dy=800 - 1200, sx=.44, cam=cam); [orang_lengan(im, cam, 'mh', (960, 560), 1.0, u, q, (sg * 100, 200)) for q, sg in (('kiri', -1), ('kanan', 1))]; im = PG(im, u, cam); uap(im, cam, u, 960 + 60 * g, 640, .9, .7); return im
@adegan('rara_minum')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 540)); im = LT()(cam, u); orang(im, cam, 'r', (960, 640), 1.0, u, tanpa=('kiri', 'kanan'), depan=(), kaki=None, kepala=dict(lirik=(0, 22), senyum=True, alis=.5)); tempel(im, S['ck_teh'], dx=960 - 540, dy=900 - 1200, sx=.44, cam=cam); [orang_lengan(im, cam, 'r', (960, 640), 1.0, u, q, (sg * 100, 210)) for q, sg in (('kiri', -1), ('kanan', 1))]; im = PG(im, u, cam); uap(im, cam, u, 960, 740, .7, .6); return im
reg('r_pulang', wajah('r', 'tamu_anak', xy=(960, 660), s=.98, kiri=(-60, 200), kanan=(60, 200), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(20, -12), alis=.8)))
reg('n_siapa', wajah('n', 'tamu_tua', xy=(960, 720), s=1.2, kp=lambda u, T, p, M: dict(lirik=(-10, 14), melotot=.25), z=(1.0, 1.10)))
@adegan('tiga_nama')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, (0, (1.25, 620, 560), (1.25, 1300, 560))); im = alas_meja(cam); [tempel(im, S['tmB_nama'], dx=x - 540, dy=560 - 960, sx=.80, cam=cam) for x in (330, 960, 1590)]; return DK(im, u, CL, 960, 420, 1000, c=PAGI, biru=.85, jenuh=.8)
# ---------------------------------------------------------------- bab 3: Pak Darmo
@adegan('darmo_kerja')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.12, 1.24, 1330, 540)); im = dalam(cam, u, 1, False); g = math.sin(u * 5); tokohL(im, cam, 'dm', (1450, 440), .68, u, kiri=(-90, 400), kanan=(180, 40 + 12 * g), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(campur(20, -20, G2(u, 1.6)), campur(-10, 10, G2(u, 1.6))), sipit=.6)); x = campur(860, 1120, keluar(u / 1.4)); orang(im, cam, 'r', (x, 572), .60, u, kiri=(-96, 262), kanan=(96, 262), kaki=None, kepala=dict(lirik=(24, -12), alis=.4)); meja(im, cam, 0, u); return PG(im, u, cam)
DMK = lambda **k: lambda u, T, p, M: dict(dict(lirik=(-14, 10), sipit=.6), **{a: (b(u) if callable(b) else b) for a, b in k.items()})
reg('dm_bukan', wajah('dm', 'kakek', lt=lat(.72, 1.5, 1200), kiri=(-150, 200), depan=('kiri', 'kanan'), kp=DMK(rot=lambda u: .06 * math.sin(u * 6) * math.exp(-u))))
def belakang(cam, u, meja_=0, buka=0.0, dalam_=None, k=1.0, siang_=False):
    im = kosongL('bl_siang' if siang_ else 'bl_latar', cam); dalam_ and dalam_(im); tempel(im, S['bl_pagar'], sx=1 - .86 * buka, sy=1, cam=cam); tempel(im, S['bl_tembok'], cam=cam); meja_ and tempel(im, S['bl_meja'], cam=cam); return im if k == 1 else cv2.convertScaleAbs(im, alpha=k)
@adegan('tumpukan')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 960, 560, 0, 60)); return PG(belakang(cam, u, 1, siang_=True), u, cam, .92)
@adegan('pagar_kecil')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.4, 1.75, 960, 690, 0, 10)); return PG(belakang(cam, u, 0 if p.get('bersih') else 1, siang_=True), u, cam, .92) if not p.get('malam') else GL(belakang(cam, u, 0), u, cam, [(960, 700, 420, 1.1, (.86, 1.0, 1.10))])
reg('r_siapa', wajah('r', 'tamu_anak', xy=(960, 660), s=.98, kp=lambda u, T, p, M: dict(lirik=(24, -14), alis=.7, rot=.03)))
reg('dm_wah', wajah('dm', 'kakek', lt=lat(.72, 1.5, 1200), kanan=(236, -240), depan=('kanan', 'kiri'), kp=DMK(alis=.8, lirik=(10, -6)), z=(1.0, 1.05)))
@adegan('om_jauh')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.35, 960, 540, 250, -20)); im = dalam(cam, u, 1, False); tokohL(im, cam, 'om', (1340, 445), .60, u, kiri=(-100, 420), kanan=(150, 330), kaki=None, kepala=dict(lirik=(campur(-24, 22, G2(u, 1.2, .25)), 6), sipit=.75)); tokohL(im, cam, 'dm', (670, 440), .70, u, kaki=None, kepala=dict(lirik=(22, 4), m=M.m('kakek'), sipit=.7)); meja(im, cam, 3, u, 1000, 165); return PG(im, u, cam)
@adegan('darmo_pulang')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.1, 1.18, 1000, 580)); im = luar(cam, u); x = campur(1010, 1500, min(1, u / max(1, T))); tokohL(im, cam, 'dm', (x, 560), .34, u, kaki='berdiri', ayun=.05 * math.sin(u * 6), kepala=dict(lirik=(20, 6), sipit=.8)); return cahayaL(im, u, [(*layar(cam, 1000, 600), 460, .75, HANGAT), (1600, 200, 1100, .55, (.55, .80, 1.15))], biru=.95, jenuh=.68, terang=1.02)
@adegan('tenda_kosong')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.45, 960, 540, 0, 130)); im = dalam(cam, u); meja(im, cam, 3, u); return ML(im, u, cam, .9)
# ---------------------------------------------------------------- bab 4: kolong meja dan sobekan
@sprite('kg_atas', 'kg_tikar')
def _kolong_():
    o = {}; K = Lebar(); K.lapis(poli((-180, -120), (2100, -120), (2100, 170), (-180, 176)), kL('#6b4b30', .08, .15), by=14, bl=26, ba=.8); K.lapis(poli((-180, 160), (2100, 154), (2100, 214), (-180, 222)), kL('#4b3421', .08, .14), by=12, bl=18); [K.lapis(poli((x, 200), (x + 74, 200), (x + 66, 1000), (x + 8, 1000)), kL('#7a5836', .08, .13), by=16, bl=18) for x in (250, 1590)]
    for sg, x in ((-1, -180), (1, 2100)): K.lapis(P(('M', x, 150), ('L', x - sg * 290, 150), ('C', x - sg * 330, 400, x - sg * 240, 700, x - sg * 300, 1190), ('L', x, 1190), ('Z',)), pL(parang(58), '#6b2a2c', '#a5684a'), by=14, bl=18)
    o['kg_atas'] = K.jadi((960, 180)); K = Lebar(); K.lapis(poli((-180, 850), (2100, 844), (2100, 1190), (-180, 1190)), kL('#7a6240', .09, .09), by=-10, bl=16, ba=.6, tepi=.2, dalam=0); K.datar(banyak(*[G(3, (-180, 880 + i * 46), (2100, 876 + i * 46)) for i in range(7)], *[G(3, (960 + i * 90, 850), (960 + i * 170, 1190)) for i in range(-12, 13)]), kL('#4a3920'), alpha=.5); o['kg_tikar'] = K.jadi((960, 860)); return o
def kolong(cam, u, kp, x=900, y=560, s=.72, ketuk=0.0, tepat=None, **k):
    im = kosongL('tj_dekat', cam); tempel(im, S['kg_tikar'], cam=cam); a = dict(kiri=(-60, 230), kanan=(60, 230), depan=('kiri', 'kanan')); a.update(k); h = UK['r']['hip'] * s; tempel(im, S['tk_r_polos'], dx=x - 540, dy=y + h - (NY + 330), sx=s * 1.12, sy=s * .50, cam=cam, p=(540, NY + 330)); orang(im, cam, 'r', (x, y), s, u, kaki=None, kepala=kp, **a); return im
def kolong_akhir(im, u, cam, L=()): tempel(im, S['kg_atas'], cam=cam); return GL(im, u, cam, [(900, 560, 520, .92, (.72, .90, 1.10)), *L], jenuh=.6, terang=1.12)
@adegan('kolong_meja', 'kolong_dekat')
def _(u, T, p, M): d = p.get('dekat'); cam, _ = bidikL(u, T, ZZ(1.3, 1.45, 900, 520) if d else ZZ(1.0, 1.10, 960, 540)); return kolong_akhir(kolong(cam, u, dict(lirik=(campur(-22, 22, G2(u, .8, .3)), 6), alis=.6)), u, cam)
@adegan('sandal_')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 900, 600)); im = kosongL('kg_tikar', cam); im[:] = 0; im = cv2.convertScaleAbs(kosongL('lt_kayu', cam), alpha=.8); tempel(im, S['sandal_ikat'], cam=cam); return GL(im, u, cam, [(900, 720, 640, 1.0, (.70, .90, 1.12))], jenuh=.66, terang=1.1)
@adegan('kolong_ketuk')
def _(u, T, p, M):
    ks = [p.get(q, d) for q, d in (('a', .2), ('b', .6), ('c', 1.0))]; e = getuk(u, ks, .14); cam, _ = bidikL(u, T, ZZ(1.1, 1.3, 960, 520, 60, -10)); v = G2(u, ks[2] + .3); im = kolong(cam, u, dict(lirik=(campur(0, 26, v), campur(4, -8, v)), alis=.6 + .7 * v, m=.10 * v)); im = kolong_akhir(im, u, cam, [(1220, 420, 260, .35, FOTO)]); return benjol(im, *layar(cam, 1230, 420), e, 210)
@adegan('kolong_cu')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.55, 1.8, 980, 480)); im = kosongL('tj_dekat', cam); siluet(im, cam, u, 1300, .58, .60, 600, M.m('buyut')); b = kolong(cam, u, dict(lirik=(campur(10, 28, G2(u, .3)), -4), alis=1.3, m=.08), 860); t = np.zeros((LH, LW, 3), np.uint8); t[:] = 0; im2 = im.copy(); tempel(im2, S['kg_tikar'], cam=cam); x, y, s = 860, 560, .72; orang(im2, cam, 'r', (x, y), s, u, kaki=None, kiri=(-60, 230), kanan=(60, 230), depan=('kiri', 'kanan'), kepala=dict(lirik=(campur(10, 28, G2(u, .3)), -4), alis=1.3, m=.08)); return kolong_akhir(im2, u, cam, [(1290, 420, 300, .45, FOTO)])
@adegan('sobekan')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.0, 960, 540), (2.6, 960, 540))); im = kosongL('tj_dekat', cam); tempel(im, S['tj_lubang'], cam=cam); return GL(im, u, cam, [(960, 540, 560, .95, (.74, .92, 1.10))], jenuh=.62, terang=1.1)
@adegan('rara_intip', pita=True)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.3, 1.6, 1060, 480)); v = G2(u, .1, .6); im = kosongL('tj_dekat', cam); tempel(im, S['kg_tikar'], cam=cam); tempel(im, S['tj_lubang'], dx=1200 - 960, dy=430 - 540, cam=cam); x = campur(860, 960, v); orang(im, cam, 'r', (x, 560), .72, u, kaki=None, condong=.10 * v, kiri=(-60, 230), kanan=(campur(176, 190, v), campur(62, 40, v)), depan=('kiri', 'kanan'), kepala=dict(lirik=(30, -8), alis=1.0, rot=.10 * v)); return kolong_akhir(im, u, cam, [(1200, 430, 200, .4, FOTO)])
def lewat_lubang(im, cam, z=1.0, u=0): c = (z, 960, 540, *layar(cam, 960, 540)[:2]); tempel(im, S['tj_dekat2'], cam=c); return im
def cahaya_lubang(im, u, r=520, k=1.0): return cahayaL(im, u, [(960, 520, r, 1.05 * k, FOTO), (200, 200, 600, .30, DINGIN), (1700, 900, 600, .28, DINGIN)], biru=.80, jenuh=.40, terang=1.12)
@adegan('lubang_mata')
def _(u, T, p, M):
    b = p.get('mata', 1.4); cam, _ = bidikL(u, T, ZZ(1.0, 1.12)); g = 0 if u < b else 7 * math.exp(-(u - b) * 5) * math.sin(u * 70); im = np.zeros((LH, LW, 3), np.uint8); im[:] = 9; v = keluar((u - b) / .14)
    if u >= b: s = 2.7; ky = campur(160, 0, v); kd = .55 + 1.3 * kedip(u - b + .4, 0, 2.2, .24); buyut(im, (cam[0], 960, 540, 960 + g, 540), (960 + 78 * s, 540 + 239 * s + ky), s, u, lirik=(0, 0), sipit=kd, rupa_='bz')
    return cahaya_lubang(lewat_lubang(im, cam, 1.25 * cam[0]), u, 470, .35 + .65 * v)
def halaman_mbah(cam, u, kp, xy=(960, 520), s=.86, **k): im = cv2.convertScaleAbs(kosongL('bl_latar', jagaL((1.3, 960, 420, 960, 540))), alpha=.7); mbah(im, cam, 'mk', xy, s, u, kaki='berdiri', kepala=kp, **k); return im
@adegan('mbah_hantu')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 520)); im = halaman_mbah(cam, u, dict(lirik=(0, 2), sipit=.45), kiri=(-56, 250), kanan=(56, 250), depan=('kiri', 'kanan')); return cahaya_lubang(lewat_lubang(im, cam, 1.75), u, 620)
@adegan('mbah_hantu_cu', 'mbah_bicara')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.35, 1.55, 960, 430)); im = halaman_mbah(cam, u, dict(lirik=(campur(-10, 6, G2(u, 1.0)), 4), sipit=.5, m=M.m('buyut'), rot=.03 * math.sin(u * 1.1))); return cahaya_lubang(lewat_lubang(im, (1, 960, 540, 960, 540), 1.85), u, 640)
@adegan('pagar_tutup')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.2, 1.35, 960, 640)); return GL(belakang(cam, u, 1), u, cam, [(960, 640, 560, .85, FOTO)], jenuh=.42)
def rara_dari_luar(u, T, M, kp, pita_dorong=None):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.08, 960, 520)); im = kosongL('tj_gelap', CL); im = cv2.convertScaleAbs(im, alpha=.6); rara(im, cam, (960, 760), 1.12, u, badan=True, **kp); return cahayaL(lewat_lubang(im, CL, 1.75), u, [(960, 520, 560, 1.0, HANGAT), (200, 200, 700, .42, DINGIN), (1700, 900, 700, .36, DINGIN)], biru=.95, jenuh=.6, terang=1.10)
@adegan('rara_lubang')
def _(u, T, p, M): return rara_dari_luar(u, T, M, dict(lirik=(0, -6), alis=1.0, m=M.m('tamu_anak')))
@adegan('rara_lubang2')
def _(u, T, p, M): return rara_dari_luar(u, T, M, dict(lirik=(4, -4), alis=.7, m=M.m('tamu_anak'), rot=.03))
@adegan('lepas_pita', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.35, 1.5, 920, 470)); v = G2(u, .15, .55); x, y, s = 880, 580, .84; im = kosongL('tj_dekat', cam); tempel(im, S['kg_tikar'], cam=cam); orang(im, cam, 'r', (x, y), s, u, kaki=None, kiri=(-60, 230), tanpa=('kanan',), depan=('kiri',), kepala=dict(lirik=(campur(10, 26, v), campur(-20, 6, v)), alis=.6, m=M.m('tamu_anak'))); hx, hy = campur(x + 150 * s, x + 190 * s, v), campur(y - 300 * s, y + 60 * s, v); tempel(im, S['tj_pita'], dx=hx - 540, dy=hy - 960, sx=.36, rot=.3 * v, cam=cam); orang_lengan(im, cam, 'r', (x, y), s, u, 'kanan', ((hx - x) / s, (hy - y) / s + 14)); return kolong_akhir(im, u, cam)
@adegan('pita_tangan', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); im = kosongL('tj_dekat', cam); tangan(im, cam, 'tr', (960, 1130), 1.35, rot=.04, tekuk=.12, t=u, muka=True, sebar=.6); tempel(im, S['tj_pita'], dx=960 - 540, dy=640 - 960 + 4 * math.sin(u * 2), sx=1.05, rot=-.05, cam=cam); return GL(im, u, cam, [(960, 600, 640, 1.0, (.70, .90, 1.12))], jenuh=.68, terang=1.12)
PL = lambda im, u: cahayaL(im, u, [(900, 560, 720, 1.05, (.84, .96, 1.04))], biru=.85, jenuh=.78, terang=1.10)
def lubang_pita(u, T, a, b, jari=0.0, tarik=False):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.08)); im = np.zeros((LH, LW, 3), np.uint8); im[:] = 10; v = eio(u / max(.4, T - .2)); c = CL
    if jari: tangan(im, c, 'tmk', (campur(1130, 1180, v), campur(900, 960, v)), .84, rot=-.55, tekuk=[.55, .6, .75, .85, .45], t=u, gerak=.4)
    lewat_lubang(im, cam, 1.25 * cam[0], u); return im, cam, v
@adegan('pita_dorong', pita=False)
def _(u, T, p, M):
    im, cam, v = lubang_pita(u, T, 0, 1); x, y = campur(620, 900, v), campur(860, 590, v); tempel(im, S['tj_pita'], dx=x - 540, dy=y - 960, sx=.62, rot=-.5 + .5 * v, cam=cam); tangan(im, cam, 'tr', (x - 200, y + 420), .98, rot=.42, tekuk=[.45, .55, .7, .8, .35], t=u); return PL(im, u)
@adegan('pita_tarik', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.08)); im = np.zeros((LH, LW, 3), np.uint8); im[:] = 10; v = eio((u - .3) / max(.4, T - .5)); x, y = campur(900, 1130, v), campur(600, 640, v); tempel(im, S['tj_pita'], dx=x - 540, dy=y - 960, sx=campur(.62, .5, v), rot=.6 * v, cam=cam); tangan(im, cam, 'tmk', (x + 215, y + 250), .74, rot=-.72, tekuk=[.45, .5, .7, .8, .35], t=u, gerak=.4); lewat_lubang(im, cam, 1.5 * cam[0], u); return PL(im, u)
@adegan('jari_sentuh', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.16)); im = np.zeros((LH, LW, 3), np.uint8); im[:] = 10; v = keluar(u / .8); tangan(im, cam, 'tmk', (1200, 850), .92, rot=-.95, tekuk=[.10, .45, .7, .8, .5], t=u, gerak=.3); lewat_lubang(im, cam, 1.32 * cam[0], u); tangan(im, cam, 'tr', (campur(560, 640, v), campur(830, 790, v)), .95, rot=.98, tekuk=[.08, .55, .7, .8, .5], t=u); return PL(im, u)
reg('rara_dingin', wajah('r', None, xy=(960, 680), s=1.05, lt=lambda cam, u: kosongL('tj_dekat', cam), sinar=lambda im, u, cam: GL(im, u, cam, [(960, 480, 620, 1.0, (.74, .92, 1.10))], jenuh=.55, terang=1.12), kiri=(-40, 190), kanan=(40, 190), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0, campur(20, 0, G2(u, .4))), alis=1.3, m=.06)), pita=False)
# ---------------------------------------------------------------- bab 5: permen dan wartel
@adegan('tutup_isi', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 960, 560)); im = alas_meja(cam); k = p['isi']; tempel(im, S['ck_' + k], dx=960 - 540, dy=960 - 1200, sx=1.32, cam=cam); im = DK(im, u, cam, 900, 460, 860, c=PAGI, biru=.85, jenuh=.8); k == 'teh' and uap(im, cam, u, 960, 480, 1, 1.0); return im
reg('r_permen', wajah('r', 'tamu_anak', xy=(960, 660), s=.98, kp=lambda u, T, p, M: dict(lirik=(0, 14), alis=.4)), pita=False)
@adegan('permen_nenek', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.25, 1.36, 960, 540)); im = dalam(cam, u, 1, False); v = G2(u, .1, .5); orang(im, cam, 'n', (1150, 440), .68, u, kiri=(campur(-110, -160, v), campur(420, 330, v)), kanan=(120, 420), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(-20, 14), melotot=.2 * v)); hx, hy = campur(980, 1010, v), campur(690, 664, v); orang(im, cam, 'r', (790, 570), .62, u, kiri=(-96, 262), kanan=((hx - 40 - 790) / .62, (hy - 570) / .62), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(26, -12), m=M.m('tamu_anak'))); tempel(im, S['permen'], dx=hx - 540, dy=hy - 960, sx=.30, cam=cam); meja(im, cam, 0, u); return PG(im, u, cam)
reg('om_mimpi', wajah('om', 'tamu_pria', lt=lat(.72, 1.5, 1100), kanan=(180, 170), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(-16, 10), sipit=.95, rot=-.03, alis=.2)), pita=False)
reg('r_pita', wajah('r', 'tamu_anak', xy=(960, 680), s=1.05, kanan=(246, -150), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(22, -12), alis=1.1), z=(1.0, 1.14)), pita=False)
reg('om_diam', wajah('om', None, xy=(960, 700), s=1.12, lt=lat(.62, 1.5, 1100), kp=lambda u, T, p, M: dict(lirik=(campur(-18, 0, G2(u, .5)), campur(0, 14, G2(u, .5))), sipit=.8, mulut='bp_murung')), pita=False)
@sprite('kursi_deret')
def _kursi_d():
    K = Lebar()
    for j, (y, s) in enumerate(((640, .62), (760, .82), (920, 1.08))):
        n = 9 - j
        for i in range(n): x = 960 + (i - (n - 1) / 2) * 260 * s; K.lapis(kotak(x - 80 * s, y - 190 * s, 160 * s, 120 * s, 14), kL('#a13a34', .06, .05), by=8, bl=9); K.lapis(kotak(x - 88 * s, y - 40 * s, 176 * s, 34 * s, 8), kL('#8c302b', .06), by=7, bl=8); K.lapis(banyak(*[G(11 * s, (x + q * s, y - 80 * s), (x + q * 1.05 * s, y + 100 * s)) for q in (-74, 74)]), kL('#4e5356', .06), by=5, bl=6)
    return dict(kursi_deret=K.jadi((960, 780)))
@adegan('kursi_kosong', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 960, 520)); im = dalam(cam, u, 1, False, tumpuk=None, bayang=lambda q: siluet(q, cam, u, 800, .56, .50 * G2(u, .30, .5), 480)); tempel(im, S['kursi_deret'], cam=cam); return PG(im, u, cam, .92)
def wartel_(cam, u, kn, kr, pegang=True):
    im = kosongL('wt_latar', cam); orang(im, cam, 'n', (980, 440), .74, u, tanpa=('kiri',), kanan=(110, 420), depan=('kanan',), kaki='berdiri', kepala=kn); orang(im, cam, 'r', (560, 590), .68, u, kaki='berdiri', kiri=(-96, 262), kanan=(120, 230), depan=('kiri', 'kanan'), kepala=kr); tempel(im, S['wt_gagang'], dx=838 - 540, dy=390 - 960, sx=.52, rot=.10, cam=cam); orang_lengan(im, cam, 'n', (980, 440), .74, u, 'kiri', (-176, 30)); tempel(im, S['wt_meja'], cam=cam); tempel(im, S['wt_telepon'], dx=1330 - 540, dy=912 - 1260, sx=.62, cam=cam); return im
@adegan('wartel', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.12, 960, 540)); im = wartel_(cam, u, dict(lirik=(-6, 10)), dict(lirik=(24, -14))); tempel(im, S['wt_kaca'], cam=cam); return PG(im, u, cam, 1, 1000, 300)
@adegan('angka_telepon', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.08, 960, 560)); im = kosongL('lt_kayu', cam); tempel(im, S['wt_telepon'], dx=960 - 540, dy=1060 - 1260, sx=1.6, cam=cam); i = int(u / .34); q = abs(math.sin(u / .34 * math.pi)); x, y = 760 + (i * 7 % 3) * 147, 735 + (i * 5 % 4) * 86; tangan(im, cam, 'tn', (x + 120, y + 270 + 24 * q), .80, rot=-.36, tekuk=[.0, .75, .85, .9, .6], t=u); return PG(im, u, cam)
def n_tel(siapa, kp, s=1.0, xy=(960, 660), z=(1.0, 1.12), goyang=0.0, dua=False):
    def f(u, T, p, M):
        cam, _ = bidikL(u, T, ZZ(z[0], z[1], 960, 540, 0, -10)); im = LW_(cam, u); g = goyang * math.sin(u * 31); k = dict(m=M.m(siapa) if siapa else 0); k.update(kp(u, T, p, M)); orang(im, cam, 'n', xy, s, u, tanpa=('kiri', 'kanan'), depan=(), kaki=None, kepala=k); tempel(im, S['wt_gagang'], dx=xy[0] - 196 * s - 540 + g, dy=xy[1] - 80 * s - 960, sx=.72 * s, rot=.10 + g * .004, cam=cam); orang_lengan(im, cam, 'n', xy, s, u, 'kiri', (-182 + g, 10)); dua and orang_lengan(im, cam, 'n', xy, s, u, 'kanan', (-120 + g, 110)); return PG(im, u, cam, .98)
    return f
reg('n_halo', n_tel('tamu_tua', lambda u, T, p, M: dict(lirik=(8, 6), senyum=u < .8)), pita=False)
reg('n_sunyi', n_tel(None, lambda u, T, p, M: dict(lirik=(campur(8, 0, G2(u, .6)), campur(6, 0, G2(u, .6))), melotot=.55 * G2(u, .6, .8), melek=u > .6), z=(1.0, 1.20)), pita=False)
@adegan('r_menengok', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.35, 1.45, 640, 600)); return PG(wartel_(cam, u, dict(lirik=(0, 4), melotot=.5, melek=True), dict(lirik=(26, -18), alis=1.0)), u, cam, 1, 1000, 300)
reg('n_nggak', n_tel('tamu_tua', lambda u, T, p, M: dict(lirik=(0, 4), melotot=.6, melek=True, rot=.012 * math.sin(u * 23)), s=1.25, xy=(960, 740), goyang=2.0), pita=False)
@adegan('gagang', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.12)); im = LW_(cam, u); g = 7 * math.sin(u * 27) + 4 * math.sin(u * 41); tempel(im, S['wt_gagang'], dx=960 - 540 + g, dy=470 - 960, sx=1.5, rot=1.45 + .012 * g, cam=cam); [tangan(im, cam, 'tn', (960 + sg * 270 + g, 800), 1.02, rot=-sg * .10, tekuk=[.62, .64, .66, .7, .4], t=u, cermin=-sg) for sg in (-1, 1)]; return PG(im, u, cam)
reg('r_masih', wajah('r', 'tamu_anak', xy=(960, 660), s=1.0, lt=LW_, kp=lambda u, T, p, M: dict(lirik=(24, -14), alis=1.2, rot=.02)), pita=False)
# ---------------------------------------------------------------- bab 6-7: obat dan malam pertama
reg('r_obat', wajah('r', 'tamu_anak', xy=(960, 660), s=.98, kiri=(-60, 200), kanan=(60, 200), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(0 if u < 1.0 else 20, 18 if u < 1.0 else -10), alis=.9)), pita=False)
@adegan('nenek_tiang', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.35, 1.5, 480, 480)); im = dalam(cam, u, 1, False, tumpuk=None); v = keluar(u / .5); orang(im, cam, 'n', (500, 445 + 12 * v), .68, u, condong=-.05 * v, kiri=(campur(-120, -270, v), campur(420, 120, v)), kanan=(-20, 200), depan=('kiri', 'kanan'), kaki=None, kepala=dict(lirik=(-4, 10), melotot=.5, melek=True)); meja(im, cam, 5, u, 1150, 190); return PG(im, u, cam, .95)
@adegan('mbah_obat', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.15, 1.25, 960, 520)); im = LT(1.3, .55)(cam, u); v = G2(u, .5, .9); mbah(im, cam, 'mh', (960, 470), .92, u, kiri=(-60, 330), tanpa=('kanan',), depan=('kiri',), kaki='berdiri', kepala=dict(lirik=(0, 16), sipit=.8)); hx, hy = campur(1080, 990, v), campur(760, 620, v); tempel(im, S['ck_air'], dx=hx - 540, dy=hy - 1200 + 40, sx=.32, cam=cam); orang_lengan(im, cam, 'mh', (960, 470), .92, u, 'kanan', ((hx + 40 - 960) / .92, (hy - 470) / .92)); tempel(im, S['tm_buka'], dx=660 - 540, dy=1080 - 1300, sx=.66, cam=cam); return DK(im, u, cam, 960, 420, 620, .95)
reg('n_bus', wajah('n', 'tamu_tua', xy=(960, 740), s=1.28, kp=lambda u, T, p, M: dict(lirik=(14, 2), melotot=.6, melek=True), z=(1.0, 1.12)), pita=False)
@adegan('om_lirik', pita=False)
def _(u, T, p, M):
    a, b = p.get('a', 1.8), p.get('b', 2.6); lk = (-24, -8) if u < a else (4, 18) if u < b else (campur(24, 0, G2(u, b + 1.2)), campur(-6, 16, G2(u, b + 1.2))); return wajah('om', None, xy=(960, 700), s=1.14, lt=lat(.62, 1.5, 1100), kp=lambda *q: dict(lirik=lk, sipit=.55, mulut='bp_murung'), z=(1.0, 1.12))(u, T, p, M)
reg('om_mengaku', wajah('om', 'tamu_pria', xy=(960, 720), s=1.2, lt=lat(.5, 1.6, 1100), kp=lambda u, T, p, M: dict(lirik=(0, 16), sipit=.95, alis=.6, rot=.04, mulut='bp_murung'), sinar=lambda im, u, cam: PG(im, u, cam, .85), z=(1.0, 1.16)), pita=False)
# SATU susunan untuk tiga orang di celah terpal
def celah(u, T, n, kp, g=300, bg='tj_gelap', sinar=KN, depan_=None, geser=0.0, **k):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 520)); im = kosongL(bg, jagaL((1.2, 960, 460, 960, 540))) if isinstance(bg, str) else bg(cam, u); im = cv2.convertScaleAbs(im, alpha=.6); a = dict(kiri=(-120, 420), kanan=(120, 420), kaki='berdiri'); a.update(k); n and tokoh_(im, cam, n, (960, 600), 1.0, u, kepala=kp, **a); depan_ and depan_(im, cam)
    for q, sg in (('tj_ta', -1), ('tj_tb', 1)): tempel(im, S[q], dx=sg * g + 3 * halus(u, .9, sg), cam=cam)
    return sinar(im, u, cam)
def _peluk(im, cam, u, xy=(960, 600), s=1.0, n='mh', maju=0.0): tempel(im, S['tm'], dx=xy[0] - 540 + 6 * s, dy=xy[1] + campur(470, 430, maju) * s - 1300, sx=campur(.40, .50, maju) * s, cam=cam); [orang_lengan(im, cam, n, xy, s, u, q, (sg * campur(74, 96, maju), 330 if q == 'kiri' else 366)) for q, sg in (('kiri', -1), ('kanan', 1))]
@adegan('mbah_celah', 'mbah_peluk')
def _(u, T, p, M): g = .5 + .5 * math.sin(u * 5.2); return celah(u, T, 'mh', dict(lirik=(0, -2), sipit=.7, m=M.m('buyut') or .10 * g * bool(p.get('sesak')), rot=.02), 330, 'bl_latar', KN, lambda im, cam: _peluk(im, cam, u), tanpa=('kiri', 'kanan'), depan=())
@adegan('mbah_sodor')
def _(u, T, p, M): v = G2(u, .2, .7); return celah(u, T, 'mh', dict(lirik=(0, 6), sipit=.6, m=M.m('buyut'), senyum=True), 330, 'bl_latar', KN, lambda im, cam: _peluk(im, cam, u, maju=v), tanpa=('kiri', 'kanan'), depan=())
@adegan('ambil')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.06)); im = kosongL('tj_gelap', CL); im = cv2.convertScaleAbs(im, alpha=.7); v = eio(u / .8); x = campur(960, 700, v); [tangan(im, cam, 'tmh', (1190 + sg * 60 + 60 * v, 1040), .85, rot=-.25 + .1 * sg, tekuk=.35 - .2 * v, t=u, cermin=sg) for sg in (-1, 1)]; dekat_termos(im, cam, x, 1010, 1.05); tangan(im, cam, 'to', (x - 330, 1010), .98, rot=.62, tekuk=.55, t=u); return KN(im, u, cam)
@adegan('meja_diam')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.2, 1.35, 960, 620)); return KN(belakang(cam, u, 1), u, cam)
@adegan('om_celah')
def _(u, T, p, M): return celah(u, T, 'om', dict(lirik=(0, 8), sipit=.65, m=M.m('tamu_pria')), 330, lambda cam, u: dalam(jagaL((1.5, 960, 420, 960, 540)), u), KN)
@adegan('tutup_terpal')
def _(u, T, p, M): v = eio(u / .8); return celah(u, T, 'mh', dict(lirik=(0, -2), sipit=.7), campur(330, -14, v), 'bl_latar', KN, lambda im, cam: None, kiri=(-60, 300), kanan=(60, 300), depan=('kiri', 'kanan'))
reg('r_dengar', wajah('r', 'tamu_anak', xy=(960, 690), s=1.08, kp=lambda u, T, p, M: dict(lirik=(20, -12), alis=1.3, air=u + .3, rot=.02 * math.sin(u * 9)), z=(1.0, 1.12)), pita=False)
# ---------------------------------------------------------------- bab 8: di balik pagar
SN = lambda x=960, y=620, r=430, k=1.15: lambda im, u, cam: GL(im, u, cam, [(x, y, r, k, (.84, 1.0, 1.12))], jenuh=.6, terang=1.12)
@adegan('tarik_meja', pita=False)
def _(u, T, p, M):
    b = p.get('darmo', 2.0); cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 560)); im = belakang(cam, u, 0); x = -120 * (u % 1.1 / 1.1) - 40 * int(u / 1.1); tempel(im, S['bl_meja'], dx=x, rot=.01 * math.sin(u * 9), cam=cam); orang(im, cam, 'n', (430 + x * .5, 430), .62, u, kiri=(-120, 380), kanan=(170, 300), depan=('kiri', 'kanan'), condong=-.10, kaki='berdiri', kepala=dict(lirik=(18, 12), melotot=.3)); v = keluar((u - b) / .5); u > b and tokohL(im, cam, 'dm', (campur(2100, 1560, v) + x * .4, 420), .62, u, kiri=(-190, 320), kanan=(100, 400), depan=('kiri', 'kanan'), condong=-.06, kaki='berdiri', kepala=dict(lirik=(-18, 14), sipit=.6)); return SN(960, 620, 620)(im, u, cam)
@adegan('rara_senter', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.2, 1.32, 960, 540)); im = cv2.convertScaleAbs(lat(.45, 1.5, 960, 420, False)(cam, u), alpha=.8); xy, s = (960, 600), .92; orang(im, cam, 'r', xy, s, u, kiri=(-96, 262), tanpa=('kanan',), depan=('kiri',), kaki=None, kepala=dict(lirik=(-10, 4), alis=1.0)); hx, hy = 1060, 790 + 5 * math.sin(u * 11); tempel(im, S['senterB'], dx=hx - 540, dy=hy - 900 + 10, sx=.62, rot=-.35, cam=cam); orang_lengan(im, cam, 'r', xy, s, u, 'kanan', ((hx - 960) / s + 6, (hy - 600) / s)); return cahayaL(im, u, [(*layar(cam, 1010, 640), 360, 1.1, (.84, 1.0, 1.12)), (960, 200, 900, .35, DINGIN)], biru=1.0, jenuh=.6, terang=1.12)
@adegan('buka_pagar', pita=False)
def _(u, T, p, M):
    v = keluar((u - .1) / .5); cam, _ = bidikL(u, T, ZZ(1.35, 1.5, 960, 560)); im = belakang(cam, u, 0, v, lambda im: None); orang(im, cam, 'r', (960, 640), .62, u + 1.6, kiri=(-150, 120), kanan=(150, 120), depan=('kiri', 'kanan'), kaki='berdiri', kepala=dict(lirik=(0, 0), alis=1.2, m=M.m('tamu_anak'))); return SN(960, 600, 520)(im, u, cam)
def duduk_mbah(im, cam, u, xy=(960, 440), s=.62, termos=True, kp=None, pita_=True):
    tempel(im, S['tr_kursi'], cam=cam); h = 430 * s; tempel(im, S['tk_mh'], dx=xy[0] - 540, dy=xy[1] + h - (NY + 430), sx=s * 1.05, sy=s * .60, cam=cam, p=(540, NY + 430)); mbah(im, cam, 'mh', xy, s, 0, tanpa=('kiri', 'kanan'), depan=(), kaki=None, kepala=dict(lirik=(0, 14), sipit=1.95, rot=.06, **(kp or {})))
    if termos: tempel(im, S['tm'], dx=xy[0] - 540 + 4, dy=xy[1] + 505 * s - 1300, sx=.52 * s, cam=cam); pita_ and tempel(im, S['tj_pita'], dx=xy[0] + 118 * s - 540, dy=xy[1] + 330 * s - 960, sx=.24 * s, cam=cam)
    [orang_lengan(im, cam, 'mh', xy, s, 0, q, (sg * 92, 372)) for q, sg in (('kiri', -1), ('kanan', 1))]; tempel(im, S['tr_tangan'], cam=cam)
@adegan('teras_mbah', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.16, 960, 560)); im = teras(cam, u, False); duduk_mbah(im, cam, u, pita_=False); return SN(960, 560, 560)(im, u, cam)
@adegan('teras_dekat', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.6, 1.8, 960, 470)); im = teras(cam, u, False); duduk_mbah(im, cam, u, pita_=False); return SN(960, 480, 460)(im, u, cam)
@adegan('tangan_dua', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); im = kosongL('tj_kain', cam); tangan(im, cam, 'tmh', (1230, 860), 1.05, rot=-1.15, tekuk=.28, t=0, gerak=0); v = keluar(u / .7); tangan(im, cam, 'tn', (campur(300, 560, v), campur(980, 760, v)), 1.08, rot=1.22, tekuk=.42, t=u); return SN(960, 640, 640)(im, u, cam)
@adegan('tutup_mata', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.1, 1.2, 960, 520)); im = LT(1.3, .5)(cam, u); orang(im, cam, 'n', (1190, 430), .92, u, tanpa=('kiri', 'kanan'), depan=(), kaki='berdiri', kepala=dict(lirik=(-14, 18), tutup=.15, air=u)); xy, s = (840, 640), .92; orang(im, cam, 'r', xy, s, u, kaki=None, kepala=dict(lirik=(-6, 0), alis=1.2, m=.08, tutup=G2(u, .05, .25))); v = keluar((u - .15) / .45); orang_lengan(im, cam, 'n', (1190, 430), .92, u, 'kanan', (120, 420)); orang_lengan(im, cam, 'n', (1190, 430), .92, u, 'kiri', (campur(-350, -362, v), campur(48, 34, v)), tkiri='buka'); return SN(960, 560, 640)(im, u, cam)
@adegan('darmo_kal', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.12, 1.22, 900, 500)); im = kosongL('tr_latar', cam); tempel(im, S['kl_sobek'], dx=720 - 540, dy=430 - 960, sx=.42, cam=cam); tokohL(im, cam, 'dm', (1130, 500), .84, u, kiri=(-330, 60), kanan=(120, 420), depan=('kiri', 'kanan'), kaki='berdiri', kepala=dict(lirik=(campur(-22, 0, G2(u, 1.4)), 6), m=M.m('kakek'), sipit=.55, alis=.7)); return SN(900, 480, 560)(im, u, cam)
@adegan('kal_sobek', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.18, 960, 560)); im = kosongL('tr_latar', jagaL((1.3, 760, 480, 960, 540))); im = cv2.convertScaleAbs(im, alpha=.8); tempel(im, S['kl_sobek'], dx=960 - 540, dy=545 - 960, sx=1.22, cam=cam); return SN(960, 540, 560)(im, u, cam)
reg('r_bukan', wajah('r', 'tamu_anak', geser=1.2, xy=(960, 700), s=1.12, lt=LT(1.3, .5), sinar=SN(960, 520, 560, .80), kp=lambda u, T, p, M: dict(lirik=(18, -12), alis=1.4, air=u + .5, rot=.04 * math.sin(u * 7) * (u < 1.0)), z=(1.0, 1.14)), pita=False)
@adegan('barisan_malam', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.05, 1.18, 960, 620)); im = dalam(cam, u); meja(im, cam, p.get('n', 5), u, 960, 230); return ML(im, u, cam, .92)
@adegan('pangkuan', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(2.3, 2.5, 960, 620)); im = teras(cam, u, False); duduk_mbah(im, cam, u, pita_=False); return SN(960, 620, 360)(im, u, cam)
@adegan('pita_gagang', pita=False)
def _(u, T, p, M):
    b = p.get('pita', 1.2); cam, _ = bidikL(u, T, (0, (1.0, 860, 540), (1.04, 900, 540)), (max(.05, b - .1), (1.40, 1330, 560), (1.62, 1390, 560))); im = cv2.convertScaleAbs(kosongL('tj_gelap', CL), alpha=1.0); tempel(im, S['tmB_nama'], dx=860 - 540, dy=560 - 960, sx=1.15, cam=cam); tempel(im, S['tj_pita'], dx=1452 - 540, dy=505 - 960, sx=.72, rot=.10 + .02 * math.sin(u * 1.4), cam=cam); return cahayaL(im, u, [(*layar(cam, 1250, 540), 700, 1.12, (.80, .98, 1.12))], biru=.85, jenuh=.78, terang=1.1)
reg('n_maaf', wajah('n', 'tamu_tua', xy=(960, 730), s=1.25, lt=LT(1.3, .5), sinar=SN(960, 500, 560, .80), kp=lambda u, T, p, M: dict(lirik=(-4, 16), air=u + .6, tutup=.10, rot=.02 * math.sin(u * 5)), z=(1.0, 1.12)), pita=False)
@adegan('tuang', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.06)); im = kosongL('lt_kayu', cam); v = G2(u, .1, .7); tempel(im, S['ck_kosong'], dx=1080 - 540, dy=1000 - 1200, sx=.92, cam=cam); tempel(im, S['ck_teh'], dx=1080 - 540, dy=1000 - 1200, sx=.92, cam=cam, alpha=G2(u, .9, 1.0)); r = campur(.75, 1.12, v); tempel(im, S['tm_tuang'], dx=600 - 540, dy=900 - 1300, sx=.95, rot=r, cam=cam, p=(540, 1000)); tx, ty = 600 + math.sin(r) * 285 * .95, 600 - math.cos(r) * 285 * .95
    if v > .9: a, b = layar(cam, tx, ty), layar(cam, 1040, 700); cv2.line(im, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (18, 50, 92), int(16 * cam[0]), cv2.LINE_AA)
    tangan(im, cam, 'tr', (360, 900), .92, rot=.72, tekuk=.5, t=u); im = SN(960, 600, 680)(im, u, cam); uap(im, cam, u, 1080, 640, .9, .8); return im
@adegan('rara_tiup', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.05, 1.14, 960, 560)); im = LT(1.3, .5)(cam, u); xy, s = (960, 620), 1.0; orang(im, cam, 'r', xy, s, u, tanpa=('kiri', 'kanan'), depan=(), kaki=None, kepala=dict(lirik=(0, 24), m=.16, alis=.7, air=u + 1)); tempel(im, S['ck_teh'], dx=960 - 540, dy=890 - 1200, sx=.44, cam=cam); [orang_lengan(im, cam, 'r', xy, s, u, q, (sg * 100, 215)) for q, sg in (('kiri', -1), ('kanan', 1))]; im = SN(960, 560, 560, .80)(im, u, cam); uap(im, cam, u, 990, 730, .8, .6); return im
@adegan('taruh_teh', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.2, 1.28, 880, 680)); im = teras(cam, u, False); duduk_mbah(im, cam, u); v = keluar(u / .7); tempel(im, S['ck_teh'], dx=700 - 540, dy=campur(900, 960, v) - 1200, sx=.24, cam=cam); im = SN(900, 640, 520)(im, u, cam); uap(im, cam, u, 700, 860, .8, .4); return im
reg('r_gantian', wajah('r', 'tamu_anak', xy=(960, 690), s=1.06, lt=LT(1.3, .5), sinar=SN(960, 520, 560, .80), kp=lambda u, T, p, M: dict(lirik=(-14, 10), alis=.8, air=u + 1.2), z=(1.0, 1.10)), pita=False)
# ---------------------------------------------------------------- bab 9-10: malam ketujuh
reg('n_undur', wajah('n', 'tamu_tua', xy=(960, 720), s=1.18, kp=lambda u, T, p, M: dict(lirik=(16, 2), tutup=.05), z=(1.0, 1.08)), pita=False)
reg('om_sebar', wajah('om', 'tamu_pria', lt=lat(.72, 1.5, 1100), kanan=(190, 160), depan=('kiri', 'kanan'), kp=lambda u, T, p, M: dict(lirik=(-14, 8), sipit=.9, rot=-.03), s=1.05, xy=(960, 690)), pita=False)
def melati(im, cam, xy, s): tempel(im, S['melati'], dx=xy[0] - 540, dy=xy[1] + 8 * s - 300, sx=s * .92, cam=cam)
@adegan('pesta', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 520)); im = dalam(cam, u, tumpuk=None, lampu_x=(-470, 165), kal=False); mbah(im, cam, 'mk', (800, 418), .52, u, kaki='berdiri', kiri=(-70, 330), kanan=(70, 330), depan=(), kepala=dict(lirik=(0, 4), sipit=.5, m=0))
    for i, (n, x) in enumerate((('ps1', 330), ('ib', 620), ('ps2', 1300), ('rd2', 1620))): tokohL(im, cam, n, (x, 450), .60, u + i, kaki=None, kiri=(-90, 400), kanan=(90, 400), kepala=dict(lirik=((14, -14)[i > 1], 8), sipit=.6, m=0))
    tokohL(im, cam, 'om', (960, 440), .66, u, kaki=None, kiri=(-120, 420), kanan=(120, 420), kepala=dict(lirik=(0, 4), sipit=.45, m=0)); melati(im, cam, (960, 440), .66); meja(im, cam, 0, u); return ML(im, u, cam, 1.08)
@adegan('tamu_pulang', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.12, 1.16, 1000, 580)); im = luar(cam, u, True); w = u / max(1, T)
    for i, (n, x0, d) in enumerate((('ps1', 1040, 620), ('ib', 960, 560), ('ps2', 980, -620))): x = x0 + d * eio(max(0, w * 1.2 - i * .12)); tokohL(im, cam, n, (x, 556), .34, u + i, kaki='berdiri', ayun=.05 * math.sin(u * 7 + i), kepala=dict(lirik=(18 if d > 0 else -18, 6), sipit=.7, m=0))
    return luar_malam_(im, u, cam, 1.05)
def om_malam(im, cam, u, xy, s, kp, **k): tokohL(im, cam, 'om', xy, s, u, kepala=kp, **k); melati(im, cam, xy, s)
@adegan('om_kursi', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.08, 1.2, 1000, 560)); im = terbuka(cam, u); g = .5 + .5 * math.sin(u * 2.2); om_malam(im, cam, u, (1010, 400), .66, dict(lirik=(-12, 14), sipit=.85), kiri=(-150, campur(330, 300, g)), kanan=(110, 400), depan=('kiri', 'kanan'), kaki='berdiri', condong=-.05); tempel(im, S['kursi_deret'], dy=170, cam=cam); return ML(im, u, cam, .92)
def terbuka(cam, u, v=0.0):
    """malam ketujuh: sisi belakang tenda terbuka ke pagar kecil yang sudah dibuka; v = terpal belakang turun 0..1"""
    im = belakang(cam, u, 0, 1.0, k=.55); h = int(LH * v)
    if h > 0: t = kosongL('tj_latar', cam); im[:h] = t[:h]; y0 = max(0, h - 16); v < 1 and im.__setitem__(slice(y0, h), cv2.convertScaleAbs(im[y0:h], alpha=1.5)); y1 = min(LH, h + 60); y1 > h and im.__setitem__(slice(h, y1), (im[h:y1] * np.linspace(.35, 1, y1 - h)[:, None, None]).astype(np.uint8))
    [tempel(im, S[q], cam=cam) for q in ('tj_sound', 'tj_bambu', 'tj_bendera', 'tj_drap')]; tempel(im, S['kl_kecil'], dx=300 - 540, dy=300 - 860, sx=.80, cam=cam); [tempel(im, S['wr_lampu'], dx=x, dy=20, rot=.012 * halus(u, .8, i), cam=cam) for i, x in enumerate((-320, 330))]; return im
def tirai_turun(im, cam, v, x0, x1):
    """selembar terpal jatuh dari atas menutup kolom x0..x1"""
    if v <= 0: return
    w = x1 - x0; tempel(im, S['tj_ta'], dx=x1 - 960, dy=-1250 * (1 - v), sx=1, cam=cam) if x0 < 0 else tempel(im, S['tj_tb'], dx=x0 - 960, dy=-1250 * (1 - v), cam=cam)
@adegan('terpal_turun', pita=False)
def _(u, T, p, M):
    b, c, d = p.get('b', 2.6), p.get('c', 3.6), p.get('d', 4.6); at = lambda q: 0 if u < q else min(1, 1 - (1 - min(1, (u - q) / .22)) ** 2); cam, _ = bidikL(u, T, ZZ(1.0, 1.12, 960, 520)); im = terbuka(cam, u, 0 if u < .5 else min(1, ((u - .5) / .45) ** 2)); v0 = 0; t = kosongL('tj_dekat', cam); y = int(LH * v0); lk = 0 if u < .4 else -26 if u < b + .5 and u >= b else 26 if u < c + .5 and u >= c else 0; om_malam(im, cam, u, (960, 440), .70, dict(mulut=None if u < b else 'bp_murung', lirik=(lk, -6 if u > .3 else 10), sipit=.5 if u < b else .15, alis=0 if u < b else 1.0, m=0 if u < c else .12), kaki='berdiri'); tirai_turun(im, cam, at(b), -200, 560); tirai_turun(im, cam, at(c), 1360, 2100); im = ML(im, u, cam, campur(.95, .5, at(c))); v = at(d)
    if v > 0: t = GL(t, u, cam, [(960, 480, 620, .55, HANGAT)]); h = int(LH * v); im[:h] = t[LH - h:]
    return im
def om_kurung(cam, u, kp, xy=(960, 560), s=.92, k=1.0, **q): im = kosongL('tj_dekat', jagaL((1.1, 960, 540, 960, 540))); om_malam(im, cam, u, xy, s, kp, **{'kaki': 'berdiri', **q}); return GL(im, u, cam, [(960, 460, 620, .95 * k * lampu(u), HANGAT)], jenuh=.6, terang=1.1)
@adegan('om_dorong', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.12, 960, 540)); g = abs(math.sin(u * 4.2)); im = om_kurung(cam, u + 1.1, dict(lirik=(0, -4), sipit=.35, alis=.8, m=.14, mulut='bp_murung'), kiri=(-180, 90 - 14 * g), kanan=(180, 90 - 14 * g), tkiri='buka', tkanan='buka', depan=('kiri', 'kanan')); return im
@adegan('dorong_dekat', pita=False)
def _(u, T, p, M):
    g = .5 + .5 * math.sin(u * 5); cam, _ = bidikL(u, T, ZZ(1.0, 1.08)); im = kosongL('tj_dekat', cam); im = GL(im, u, cam, [(960, 560, 640, .95, HANGAT)], jenuh=.62, terang=1.1); t = kosongL('tj_dekat', cam); [tangan(t, cam, 'to', (960 + sg * 330, 1080 - 26 * g), 1.2, rot=-sg * .10, tekuk=.10 + .1 * g, t=u, cermin=-sg) for sg in (-1, 1)]; return GL(t, u, cam, [(960, 560, 640, 1.0, HANGAT)], jenuh=.62, terang=1.1)
reg('om_teriak', lambda u, T, p, M: om_kurung(bidikL(u, T, ZZ(1.15, 1.35, 960, 420))[0], u + 1.1, dict(lirik=(0, -6), sipit=.05, alis=1.3, mulut='bp_murung', m=M.m('tamu_pria'), rot=.03 * math.sin(u * 15)), (960, 580), 1.02, kiri=(-180, 90), kanan=(180, 90), depan=('kiri', 'kanan')), pita=False)
@adegan('rara_tidur', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.1, 1.22, 1180, 600)); im = kosongL('km_latar', cam); tempel(im, S['km_tirai'], cam=cam); tempel(im, S['km_kasur'], cam=cam); orang(im, cam, 'r', (1300, 700), .56, u, kaki=None, kiri=(-96, 262), kanan=(96, 262), kepala=dict(lirik=(-24, -4), alis=.4)); tempel(im, S['sr_gunduk'], dx=1300 - 540, dy=986 - 1130, sx=.52, cam=cam); return cahayaL(im, u, [(*layar(cam, 1280, 330), 700 * cam[0], .72, DINGIN), (*layar(cam, 420, 600), 420, .45, HANGAT), (*layar(cam, 1300, 760), 460, .5, HANGAT)], biru=.95, jenuh=.62, terang=1.10)
reg('om_napas', lambda u, T, p, M: om_kurung(bidikL(u, T, ZZ(1.2, 1.45, 960, 430))[0], u + 1.1, dict(lirik=(0, 8), sipit=.2, alis=1.4, m=max(M.m('tamu_pria'), .10), rot=.02 * math.sin(u * 9)), (960, 600 + 6 * math.sin(u * 6)), 1.06, .75, kiri=(-30, 170), kanan=(120, 420), depan=('kanan', 'kiri')), pita=False)
@adegan('celah_buka', 'mbah_balik', 'celah_tutup', pita=False)
def _(u, T, p, M): k = p.get('mode', 0); g = campur(-14, 330, eio((u - .1) / .9)) if k == 0 else 330 if k == 1 else campur(330, -14, eio((u - .2) / max(.8, T - 1.0))); return celah(u, T, 'mk', dict(lirik=(0, 6), sipit=.55, m=M.m('buyut')), g, 'bl_latar', FT, kiri=(-70, 300), kanan=(70, 300), depan=('kiri', 'kanan'))
@adegan('subuh_tenda', pita=False)
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.05, 1.16, 1000, 560)); im = dalam(cam, u, 1, False, tumpuk=None); x = campur(420, 640, eio(u / max(1, T))); orang(im, cam, 'r', (x, 560), .56, u, kaki='berdiri', ayun=.04 * math.sin(u * 5), kiri=(-96, 262), kanan=(96, 262), kepala=dict(lirik=(26, 6), alis=1.0)); om_duduk_(im, cam, u, (1220, 520), .60, None, True); return PG(im, u, cam, .9)
def om_duduk_(im, cam, u, xy, s, kp=None, termos=False):
    tempel(im, S['tr_kursi'], dx=(xy[0] - 960), dy=xy[1] - 440 + 10, sx=.94, cam=cam); h = 446 * s; tempel(im, S['tk_om'], dx=xy[0] - 540, dy=xy[1] + h - (NY + 446), sx=s * 1.08, sy=s * .62, cam=cam, p=(540, NY + 446)); k = dict(lirik=(0, 16), sipit=.95, mulut='bp_murung', rot=.05); k.update(kp or {}); tokohL(im, cam, 'om', xy, s, u, kaki=None, tanpa=('kiri', 'kanan'), depan=(), kepala=k); melati(im, cam, xy, s)
    if termos: tempel(im, S['tm'], dx=xy[0] - 540 + 4, dy=xy[1] + 520 * s - 1300, sx=.52 * s, cam=cam)
    [orang_lengan(im, cam, 'om', xy, s, u, q, (sg * 92, 385)) for q, sg in (('kiri', -1), ('kanan', 1))]
@adegan('om_duduk', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.35, 1.5, 960, 500)); im = dalam(cam, u, 1, False, tumpuk=None); om_duduk_(im, cam, u, (960, 500), .72, dict(m=.20 * abs(math.sin(u * 5)) if p.get('bisu') else 0, lirik=(0, 4) if p.get('bisu') else (0, 16)), True); return PG(im, u, cam, .92)
@adegan('pangkuan_om', pita=False)
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.9, 2.1, 960, 700)); im = dalam(cam, u, 1, False, tumpuk=None); om_duduk_(im, cam, u, (960, 500), .72, None, True); im = PG(im, u, cam, .95); uap(im, cam, u, 960, 590, .9, .3); return im
reg('r_jaga', wajah('r', 'tamu_anak', xy=(960, 690), s=1.06, lt=lambda cam, u: dalam(jagaL((1.5 + (cam[0] - 1) * .5, 960 + (cam[1] - 960) * .4, 420, 960, 540)), u, .72, False, tumpuk=None), kp=lambda u, T, p, M: dict(lirik=(0, 2), alis=.5), z=(1.0, 1.14)), pita=False)
# ---------------------------------------------------------------- bab 11: kota, sekarang
KT = lambda im, u, cam, k=1.0: cahayaL(im, u, [(960, 200, 1300, .92 * k, (.86, .94, 1.0))], biru=.95, jenuh=.72, terang=1.04)
def gang(cam, u, daun=0.0, orang_=None):
    im = kosongL('kt_gang', cam); orang_ and orang_(im); tempel(im, S['kt_daun'], sx=1 - .84 * daun, sy=1, cam=cam); return im
@adegan('rd_rumah')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.55, 1.75, 830, 480)); im = gang(cam, u, 1.0, lambda im: rara_besar(im, cam, (850, 440), .46, u, dict(lirik=(0, 2), senyum=True, sipit=.3), kaki='berdiri')); return KT(im, u, cam)
@adegan('gang_kota')
def _(u, T, p, M): cam, _ = bidikL(u, T, (0, (1.3, 500, 560), (1.3, 1420, 560))); return KT(gang(cam, u), u, cam)
@adegan('buka_pintu')
def _(u, T, p, M):
    v = eio((u - .3) / .7); cam, _ = bidikL(u, T, ZZ(1.28, 1.36, 850, 545)); im = gang(cam, u, v, lambda im: v > .02 and rara_besar(im, cam, (850, 440), .46, u, dict(lirik=(0, 20 * G2(u, 1.2)), sipit=.2, alis=.8 * G2(u, 1.2)), kaki='berdiri')); tempel(im, S['tm_lain'], dx=990 - 540, dy=880 - 1300, sx=.24, cam=cam); im = cahayaL(im, u, [(*layar(cam, 900, 640), 520, .92, HANGAT), (960, 0, 1400, .45, DINGIN)], biru=1.0, jenuh=.7, terang=1.06); uap(im, cam, u, 990, 690, .8, .3); return im
def lantai_kota(cam): im = kosongL('kt_gang', (3.0 * cam[0], 830, 700, 960, 540)); return cv2.convertScaleAbs(im, alpha=.8)
@adegan('termos_kota')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.10)); im = lantai_kota(cam); tempel(im, S['tmB_tutup'], dx=940 - 540, dy=600 - 960, sx=1.10, cam=cam); return cahayaL(im, u, [(900, 420, 860, 1.0, (.80, .94, 1.06))], biru=.95, jenuh=.78, terang=1.06)
@adegan('uap_kota')
def _(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.08)); im = lantai_kota(cam); tempel(im, S['tm_lain'], dx=960 - 540, dy=1040 - 1300, sx=1.2, rot=0, cam=cam); im = cahayaL(im, u, [(900, 420, 860, 1.0, (.80, .94, 1.06))], biru=.95, jenuh=.78, terang=1.06); uap(im, cam, u, 960, 150, .9, 1.1); return im
@adegan('nama_lain', 'rumah_belakang')
def _(u, T, p, M): b = p.get('bawah'); cam, _ = bidikL(u, T, ZZ(1.55, 1.85, 930, 700) if b else ZZ(1.62, 1.78, 930, 430)); im = lantai_kota(CL); tempel(im, S['tmB_lain' if b else 'tmB_lain0'], dx=930 - 540, dy=540 - 960, sx=1.12, cam=cam); return cahayaL(im, u, [(900, 480, 820, 1.02, (.80, .94, 1.06))], biru=.92, jenuh=.8, terang=1.06)
reg('rd_bingung', lambda u, T, p, M: _rd(u, T, p, M))
def _rd(u, T, p, M): cam, _ = bidikL(u, T, ZZ(1.0, 1.14, 960, 520)); im = cv2.convertScaleAbs(kosongL('kt_gang', jagaL((1.7, 1200, 470, 960, 540))), alpha=.75); rara_besar(im, cam, (960, 680), 1.08, u, dict(lirik=(0, campur(18, 0, G2(u, 1.0))), sipit=.25, alis=1.0), kaki=None, kiri=(-120, 420), kanan=(120, 420)); return KT(im, u, cam, 1.02)
@adegan('rd_lari')
def _(u, T, p, M):
    cam, _ = bidikL(u, T, ZZ(1.2, 1.2, 700, 580, 420)); im = kosongL('kt_gang', cam); x = campur(300, 1300, u / max(.8, T)); b = 10 * abs(math.sin(u * 10)); g = math.sin(u * 10); rara_besar(im, cam, (x, 470 - b), .48, u, dict(lirik=(20, 0), sipit=.15, alis=1.0, m=.14), kaki='berdiri', ayun=.12 * g, condong=.10, kiri=(-150 + 70 * g, 250), kanan=(150 + 70 * g, 250), depan=('kiri', 'kanan')); return KT(im, u, cam)
@adegan('ketuk_pagar')
def _(u, T, p, M):
    ks = [p.get(q, d) for q, d in (('a', .5), ('b', 1.0), ('c', 1.5))]; e = getuk(u, ks, .10); cam, _ = bidikL(u, T, ZZ(1.0, 1.10, 960, 560)); im = kosongL('kt_belakang', cam); tempel(im, S['kt_pagar'], dx=4 * e * math.sin(u * 80), cam=cam); q = 1 - G2(u, ks[2] + .35, .5); q > .01 and tangan(im, cam, 'trd', (1180 + 500 * (1 - q) + 60 * (1 - e), campur(1500, 1010, q) + 30 * (1 - e)), 1.05, rot=-.30, tekuk=[.92, .92, .92, .92, .5], t=u); return KT(im, u, cam, .92)
@adegan('pagar_diam')
def _(u, T, p, M):
    ks = [p[q] for q in 'abc' if q in p]; e = getuk(u, ks, .10) if ks else 0; v = keluar((u - ks[2] - .62) / .9) if ks and u > ks[2] + .62 else 0; cam, _ = bidikL(u, T, ZZ(1.0, 1.22, 960, 600)); im = kosongL('kt_belakang', cam)
    tempel(im, S['kt_pagar'], dx=5 * e * math.sin(u * 80) + 340 * (1 - .84) * v * 0, sx=1 - .16 * v, sy=1 + .015 * v, cam=cam, p=(1300, 660)); return KT(im, u, cam, .86)
@adegan('radio')
def _(u, T, p, M): return siaran(A['pagar_diam'](6 + u * .2, 9, {}, M), u, T)
# adegan yang dipakai lagi sesudah malam keempat (tidak ada Rara di dalamnya)
A['barisan_np'], A['speaker_np'] = A['barisan'], A['speaker']
ADEGAN = A
def sampul():
    tanpa_pita(False); cam = CL; im = np.zeros((LH, LW, 3), np.uint8); im[:] = 9; bg = cv2.convertScaleAbs(kosongL('bl_latar', jagaL((1.3, 960, 420, 960, 540))), alpha=.45); im[:] = bg; c = (1.0, 960, 540, 1440, 500); s = 1.02; mbah(im, c, 'mk', (960, 660), s, 1.3, kaki=None, kepala=dict(lirik=(0, 0), sipit=.18)); t = im.copy(); tempel(im, S['tj_dekat2'], cam=(1.62, 960, 540, 1440, 470))
    m = (1.0, 960, 540, 960, 560); tempel(im, S['tj_meja'], dy=130, sx=1.25, sy=1.25, cam=m); [tempel(im, S['tm'], dx=x - 540, dy=1010 - 1300, sx=.56) for x in (150, 420, 690)]
    return cahayaL(im, .9, [(1440, 460, 430, 1.10, FOTO), (420, 820, 640, .95, HANGAT), (400, 300, 600, .55, DINGIN)], dasar=(.24, .21, .17), biru=.9, jenuh=.86, terang=1.18)
SAMPUL = dict(teks=('TEHNYA', 'MASIH PANAS'), ukuran=150, lebar=1000, x=560, y=170)
