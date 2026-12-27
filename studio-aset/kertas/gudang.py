"""CERITA 16 'Cuma Bercanda' (Magelang 1997): lorong sekolah malam hari, pintu gudang berjeruji dan bergerendel, kursi rusak, lemari kelas, Pak Karto (hidup & hantu berdebu bersarang laba-laba), Mas Danu.
Cacatnya punya sebab: seminggu ia terkunci bersama kursi rusak, jadi debu dan sarang laba-laba menempel seperti pada barang gudang. Tanpa luka, tanpa darah.
Denah: pintu gudang (hijau) dan pintu lemari kelas (cokelat) SENGAJA berukuran dan berletak sama: engsel kanan, gerendel di kiri, lubang berjeruji setinggi muka."""
from nanti import *
from nanti import _abu
from benda import _papan_dinding
from warung import PR, _pr_muka, _pr_tubuh, _daf
import tokoh as _tk, tangan as TG
FOTO = (.96, .92, .86)
PR.update(kt=dict(kulit='#9a7256', gelap='#70503b', baju=('kawung', '#5d6c78', '#66767f'), kerah='#46535d', rambut='putih', kumis='', tua=True, celana='#3f474e'), kh=dict(kulit='#a8a296', gelap='#716b60', baju=('kawung', '#77736a', '#827d73'), kerah='#605c54', rambut='putih', kumis='', tua=True, celana='#55514a'))
def _muka16(n): o = _pr_muka(n); return {k: _abu(v, .92) for k, v in o.items()} if n == 'kh' else o      # hantu: hitam-putih penuh, juga kantung mata dan mulut
for _n in ('kt', 'kh'):
    UK[_n] = dict(hip=446, bahu=(112, 68), L=(204, 196), kulit=PR[_n]['kulit']); _s = str(PR[_n]); _daf(f'prm_{_n}', (lambda n=_n: _muka16(n)), [f'{_n}_{q}' for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')], _s + 'muka16'); _daf(f'prt_{_n}', (lambda n=_n: _pr_tubuh(n)), [f'tb_{_n}', f'tk_{_n}', f'tk_{_n}_duduk', f'tl_{_n}'], _s + 'tubuh'); _daf(f'prg_{_n}', (lambda n=_n: _tk._tgn(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 'tangan')
KAKI, LTG = 1500, 1410                                           # telapak kaki orang di lorong; garis lantai
PG = (470, 330, 460, 1080); LB = (578, 446, 244, 236); GR = (500, 905)      # daun pintu; lubang jeruji; gerendel
@sprite('kt_topi', 'kh_topi', 'kh_debu', 'kh_ms', 'kh_murung', 'laba')
def _karto():
    o = {}
    for k, a, b in (('kt_topi', '#34434f', '#26323b'), ('kh_topi', '#6b675e', '#4d4a43')):
        K = Sprite(); K.lapis(P(('M', 352, 650), ('C', 330, 560, 352, 470, 430, 452), ('C', 500, 432, 590, 432, 654, 454), ('C', 730, 474, 750, 560, 728, 650), ('C', 640, 616, 440, 616, 352, 650), ('Z',)), kertas(a, .07, .06), by=11, bl=12, tepi=.4); K.lapis(P(('M', 350, 652), ('C', 440, 604, 640, 604, 730, 652), ('L', 726, 616), ('C', 640, 574, 440, 574, 354, 616), ('Z',)), kertas(b, .07, .06), by=4, bl=5); K.lapis(P(('M', 376, 646), ('C', 440, 606, 640, 606, 704, 646), ('C', 690, 700, 610, 690, 540, 690), ('C', 470, 690, 390, 700, 376, 646), ('Z',)), kertas(b, .06, .06), by=9, bl=9, tepi=.5); o[k] = K.jadi((540, 1015))
    K = Sprite(); r = np.random.default_rng(16)                  # debu tebal di topi, alis, hidung, pipi; sarang dari telinga ke rahang dan bahu
    K.lapis(banyak(*[E(x + r.uniform(-8, 8), y + r.uniform(-5, 5), a, b) for x, y, a, b in ((420, 462, 44, 13), (500, 446, 58, 13), (590, 446, 56, 12), (668, 466, 38, 13), (430, 642, 40, 9), (540, 624, 60, 9), (650, 642, 38, 9), (430, 868, 26, 12), (652, 872, 26, 12))]), kertas('#d3cdbf', .16, .05), by=2, bl=4, ba=.35, tepi=.2, dalam=.1, kasar=2.6)
    K.datar(banyak(*[E(a, b, q, q) for a, b, q in zip(r.uniform(390, 690, 80), r.uniform(690, 985, 80), r.uniform(1.8, 4.4, 80)) if min(math.hypot(a - 462, b - 772), math.hypot(a - 618, b - 772)) > 54]), kertas('#dcd6c8'), alpha=.75)
    A = (722, 770); U = [(640, 992), (652, 1034), (668, 1078), (690, 1112), (716, 1128)]; L = lambda q, k: (A[0] + (q[0] - A[0]) * k, A[1] + (q[1] - A[1]) * k)
    K.datar(banyak(*[G(2.6, A, q) for q in U], *[G(2.0, L(U[i], k), (*[(a + b) / 2 + d for a, b, d in zip(L(U[i], k), L(U[i + 1], k), (0, -9))], *[(a + b) / 2 + d for a, b, d in zip(L(U[i], k), L(U[i + 1], k), (0, -9))], *L(U[i + 1], k))) for i in range(4) for k in (.24, .42, .60, .78, .95)]), kertas('#eeeae0'), alpha=.88, kasar=.4)
    A2 = (366, 640); V = [(352, 760), (386, 742), (420, 706)]; L2 = lambda q, k: (A2[0] + (q[0] - A2[0]) * k, A2[1] + (q[1] - A2[1]) * k); K.datar(banyak(*[G(2.4, A2, q) for q in V], *[G(1.9, L2(V[i], k), L2(V[i + 1], k)) for i in range(2) for k in (.4, .7, .96)]), kertas('#eeeae0'), alpha=.85, kasar=.4); o['kh_debu'] = K.jadi((540, 1015))
    K = Sprite(); K.datar(G(7, (484, 948), (510, 974, 570, 974, 596, 948)), kertas('#2a2723')); o['kh_ms'] = K.jadi((540, 956)); K = Sprite(); K.datar(G(7, (500, 966), (520, 950, 560, 950, 582, 966)), kertas('#2a2723')); o['kh_murung'] = K.jadi((540, 956))
    K = Sprite(); K.datar(G(2.6, (540, 300), (540, 640)), kertas('#eeeae0'), alpha=.8, kasar=.2); K.lapis(banyak(E(540, 660, 14, 18), E(540, 638, 9, 9)), kertas('#1d1a18'), by=3, bl=4, tepi=.4); K.datar(banyak(*[G(3.2, (540 + sg * 8, 652 + i * 6), (540 + sg * 30, 636 + i * 10), (540 + sg * 40, 656 + i * 13)) for sg in (-1, 1) for i in range(4)]), kertas('#1d1a18'), kasar=.3); o['laba'] = K.jadi((540, 300)); return o
def karto(im, cam, n, xy, s, t, kepala=None, senyum=False, laba=True, badan=True, **k):
    kp = dict(kepala or {}); kp.setdefault('mulut', ('kh_ms' if n == 'kh' else 'kt_m0') if senyum else 'kh_murung' if n == 'kh' else 'bp_murung')
    h = orang(im, cam, n, xy, s, t, kepala='kosong', **k) if badan else dict(kepala=xy); muka_karto(im, cam, n, h['kepala'], s, t, laba, **kp); return h
def muka_karto(im, cam, n, dagu, s, t, laba=True, **kp):
    pria(im, cam, n, dagu, s, t, badan=False, **kp); c = di(cam, (540, 1015), dagu, s); r = kp.get('rot', 0) + .011 * halus(t, 1.2, 4); tempel(im, S[n + '_topi'], rot=r, cam=c)
    if n == 'kh': tempel(im, S['kh_debu'], rot=r, cam=c); laba and tempel(im, S['laba'], dx=692 - 540 , dy=640 - 300, rot=.10 * math.sin(t * 1.9), sx=.9, sy=.62 + .10 * math.sin(t * .9), cam=c)
def danu(im, cam, xy, s, t, kepala=None, **k): kp = dict(kepala or {}); return orang(im, cam, 'dn', xy, s, t, kepala=kp, **k)
# ---------------------------------------------------------------- set
def _kursi(K, x, y, s, rot, c1='#6b4a31', c2='#54381f', patah=True):
    """kursi sekolah kayu, satu kakinya patah"""
    c, q = math.cos(rot), math.sin(rot); R_ = lambda a, b: (x + s * (c * a - q * b), y + s * (q * a + c * b)); B = lambda a, b, w, h: poli(R_(a, b), R_(a + w, b), R_(a + w, b + h), R_(a, b + h))
    K.lapis(banyak(B(-90, -190, 22, 200), B(68, -190, 22, 200), B(-90, 20, 22, 170), B(68, 20, 22, 88 if patah else 170)), kertas(c2, .08, .1), by=8, bl=9, tepi=.3); K.lapis(banyak(B(-90, -190, 180, 46), B(-90, -120, 180, 34)), kertas(c1, .08, .14), by=6, bl=7, tepi=.35); K.lapis(poli(R_(-104, 0), R_(104, 0), R_(116, 34), R_(-116, 34)), kertas(c1, .08, .14), by=9, bl=10, tepi=.4)
def _tembok(K, bawah='#7c5145'):
    K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4a4634', .07, .05), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, -20, 1120, 960), kertas('#b7ab89', .06, .05), ba=0, tepi=0, dalam=.1); r = np.random.default_rng(6); K.datar(banyak(*[E(r.uniform(0, W), r.uniform(0, 900), r.uniform(40, 130), r.uniform(12, 40)) for _ in range(9)]), kertas('#a59873'), kasar=3, alpha=.35)
    K.lapis(kotak(-20, 900, 1120, LTG - 890), kertas(bawah, .07, .05), by=0, bl=6, tepi=.25); K.lapis(kotak(-20, LTG - 40, 1120, 44), kertas('#4a352c', .08, .1), by=5, bl=6); K.lapis(kotak(-20, LTG, 1120, 560), kertas('#8b8574', .09, .05), by=-5, bl=10, tepi=.15)
    for y in (1448, 1520, 1640, 1820): K.datar(G(4, (-20, y), (1100, y + 3)), kertas('#57534a'), alpha=.6)
    for i in range(-5, 6): K.datar(G(4, (540 + i * 150, LTG), (540 + i * 300, 1960)), kertas('#57534a'), alpha=.55)
def _gerendel(K): x, y = GR; K.lapis(kotak(x - 14, y - 34, 112, 68, 8), kertas('#6f7472', .07, .08), by=6, bl=7, tepi=.5); K.datar(banyak(*[E(x + a, y + b, 5, 5) for a, b in ((-2, -22), (-2, 22), (86, -22), (86, 22))]), kertas('#2b2d2c')); K.lapis(banyak(kotak(x + 4, y - 24, 18, 48, 4), kotak(x + 62, y - 24, 18, 48, 4)), kertas('#8f9491', .06, .08), by=4, bl=5, tepi=.5)
def _daun(K, w1, w2, papan=True):
    x, y, w, h = PG; lub = 1 - topeng(kotak(*LB, 6), .4)
    if papan:
        for i in range(5): K.lapis(kotak(x + i * w / 5, y, w / 5 - 3, h), kertas((w1, w2)[i % 2], .08, .15), by=7, bl=8, tepi=.3, dalam=.18, potong=lub)
        for yy in (y + 60, y + 440, y + h - 170): K.lapis(kotak(x + 8, yy, w - 16, 62), kertas(w2, .08, .14), by=8, bl=9, tepi=.4, potong=lub)
    else:
        K.lapis(kotak(x, y, w, h), kertas(w1, .08, .16), by=8, bl=10, tepi=.35, dalam=.2, potong=lub); K.lapis(kotak(x + 50, y + 420, w - 100, h - 480, 8), kertas(w2, .08, .16), by=-5, bl=7, ba=.55, tepi=.3)
    a, b, c, d = LB; K.lapis(lambda q: (q.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), q.rectangle(a - 22, b - 22, c + 44, d + 44), q.rectangle(a, b, c, d), q.fill()), kertas(w2, .08, .12), by=7, bl=8, tepi=.45)
    K.lapis(banyak(*[kotak(a + c * f - 6, b - 4, 12, d + 8) for f in (.16, .5, .84)]), kertas('#4f5250', .06, .1), by=7, bl=7, tepi=.55); _gerendel(K)
@sprite('sk_latar', 'sk_nama', 'sk_papan', 'kl_latar', 'gd_isi', 'lm_isi', 'gd_daun', 'lm_daun', 'gr_batang', 'sk_kait', 'kursi_jaga', 'kursi_kt', 'lonceng', 'sk_lonceng')
def _set16():
    o = {}; x, y, w, h = PG; K = Sprite(); _tembok(K); K.lapis(kotak(x - 40, y - 40, w + 80, h + 44), kertas('#4a3b2c', .08, .14), by=14, bl=16, tepi=.45); K.datar(kotak(x, y, w, h), kertas('#0f0f10')); o['sk_latar'] = opak(K); K = Sprite(); K.lapis(kotak(596, 196, 208, 74, 5), kertas('#e6dcc0', .05, .04), by=7, bl=8, tepi=.5); K.datar(tulis('GUDANG', 700, 233, 44), kertas('#3a2a22'), kasar=.4); o['sk_nama'] = K.jadi((700, 233))
    K = Sprite(); K.lapis(kotak(-40, 330, 420, 330, 6), kertas('#6b4a31', .08, .14), by=10, bl=12); K.lapis(kotak(-20, 350, 380, 290), kertas('#a07f56', .09, .05), by=-4, bl=6)
    for i, (a, b, c, d, e) in enumerate(((20, 376, 100, 130, '#e2d8bd'), (142, 384, 88, 112, '#c9d0c4'), (250, 372, 92, 124, '#e2d8bd'), (40, 524, 120, 92, '#d8c08a'), (190, 516, 140, 100, '#e2d8bd'))): K.lapis(kotak(a, b, c, d, 3), kertas(e, .05), by=5, bl=6, tepi=.5); K.datar(banyak(*[G(4, (a + 14, b + 24 + j * 17), (a + c - 16 - (j * 23) % 30, b + 24 + j * 17)) for j in range(int((d - 36) // 17))]), kertas('#6d6555'), alpha=.6); K.lapis(E(a + c / 2, b + 6, 7, 7), kertas('#a8332a'), by=3, bl=3)
    o['sk_papan'] = K.jadi((170, 495)); K = Sprite(); _tembok(K, '#7c5145'); K.lapis(kotak(-60, 330, 430, 350, 4), kertas('#6b4a31', .08, .14), by=12, bl=14, tepi=.4); K.lapis(kotak(-40, 350, 390, 300), kertas('#2f453c', .07, .05), by=-5, bl=8); K.datar(np.maximum(tulis('7 x 8 = 56', 160, 430, 50), tulis('6 x 9 = 54', 160, 510, 50)), kertas('#dfe2d6', .2), kasar=1.0, alpha=.85); K.lapis(kotak(-60, 676, 430, 22), kertas('#7a5638', .08, .14), by=6, bl=7)
    K.lapis(kotak(x - 48, y - 76, w + 96, 60, 6), kertas('#6a4630', .08, .15), by=10, bl=12, tepi=.5); K.lapis(kotak(x - 34, y - 28, w + 68, h + 56), kertas('#573822', .08, .15), by=16, bl=18, tepi=.45); K.datar(kotak(x, y, w, h), kertas('#0f0d0c')); K.lapis(banyak(kotak(x - 30, LTG + 20, 60, 52), kotak(x + w - 30, LTG + 20, 60, 52)), kertas('#3f2817', .08), by=6, bl=8); o['kl_latar'] = opak(K)
    K = Sprite(); K.lapis(kotak(x, y, w, h), kertas('#1d2022', .07), ba=0, tepi=0, dalam=.3); K.lapis(kotak(x, y + 900, w, 180), kertas('#35332e', .08), by=-3, bl=6, ba=.4); [_kursi(K, *q, '#40352b', '#2f271f') for q in ((560, 1290, 1.0, -.25), (850, 1300, 1.05, .3), (820, 1010, .95, 2.6), (545, 1000, .9, .9), (860, 740, .8, -.5))]; pt = topeng(kotak(x, y, w, h + 4), 0); K.C = K.C * pt[..., None]; K.A = K.A * pt; o['gd_isi'] = K.jadi((700, 960))
    K = Sprite(); K.lapis(kotak(x, y, w, h), kertas('#241c16', .07), ba=0, tepi=0, dalam=.3); o['lm_isi'] = K.jadi((700, 960)); K = Sprite(); _daun(K, '#647d5e', '#567052'); o['gd_daun'] = K.jadi((x + w, 960)); K = Sprite(); _daun(K, '#8a5f3f', '#754e32', False); o['lm_daun'] = K.jadi((x + w, 960)); a, b = GR
    K = Sprite(); K.lapis(kotak(a - 74, b - 11, 158, 22, 10), kertas('#c0a864', .06, .08), by=5, bl=6, tepi=.6); K.lapis(kotak(a + 32, b - 11, 16, 50, 7), kertas('#c0a864', .06, .08), by=5, bl=6, tepi=.6); o['gr_batang'] = K.jadi((x + w, 960)); K = Sprite(); K.lapis(kotak(a - 72, b - 26, 26, 52, 5), kertas('#6f7472', .07, .08), by=5, bl=6, tepi=.5); o['sk_kait'] = K.jadi((a, b))
    K = Sprite(); _kursi(K, 540, 960, 1.35, 0, '#8a5f3c', '#6b472b', False); K.lapis(kotak(452, 716, 176, 96, 4), kertas('#ece2c8', .05), by=6, bl=7, tepi=.5); K.datar(np.maximum(tulis('PULANG', 540, 749, 29), tulis('KAMPUNG', 540, 782, 29)), kertas('#33261f'), kasar=.4); o['kursi_jaga'] = K.jadi((540, 1216)); K = Sprite(); _kursi(K, 540, 960, 1.0, .12, '#7a5638', '#5c3f26'); o['kursi_kt'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(500, 560, 80, 70, 8), kertas('#5a5e5c', .07, .08), by=7, bl=8); K.lapis(P(('M', 470, 700), ('C', 476, 610, 604, 610, 610, 700), ('C', 616, 800, 640, 860, 690, 900), ('L', 390, 900), ('C', 440, 860, 464, 800, 470, 700), ('Z',)), kertas('#a88b4c', .08, .10), by=16, bl=18, tepi=.55, dalam=.32); K.lapis(kotak(376, 890, 328, 34, 14), kertas('#8f743c', .08, .08), by=8, bl=9, tepi=.5); K.datar(banyak(G(5, (484, 720), (596, 720)), G(5, (478, 744), (602, 744))), kertas('#6b5528'), alpha=.7); K.lapis(banyak(G(12, (540, 910), (540, 960)), E(540, 978, 26, 26)), kertas('#5f5232', .06), by=6, bl=7, tepi=.5); K.lapis(G(7, (540, 990), (546, 1100, 534, 1160, 540, 1240)), kertas('#cbbd96', .08), by=5, bl=6); o['lonceng'] = K.jadi((540, 575))
    K = Sprite(); _tembok(K); K.lapis(kotak(-20, 470, 1120, 84), kertas('#5b4230', .08, .15), by=16, bl=18, tepi=.45); K.lapis(kotak(-20, 120, 1120, 40), kertas('#5b4230', .08, .15), by=9, bl=10); o['sk_lonceng'] = opak(K); return o
def ketuk(u, waktu, a=1.0): return sum(a * (w[1] if hasattr(w, '__len__') else 1) * math.exp(-11 * e) * math.sin(math.tau * 9 * e) for w in waktu for e in [u - (w[0] if hasattr(w, '__len__') else w)] if e > 0)
def lorong(cam, t, buka=0.0, kunci=1.0, dalam=None, lemari=False, gx=0.0, kursi=True, papan=True, nama=True):
    """buka 0..1 = daun pintu terayun; kunci 1 = gerendel masuk, 0 = terbuka; dalam(im) = yang ada di balik pintu; gx = getaran pintu (px)"""
    im = kosong('kl_latar' if lemari else 'sk_latar', cam); papan and not lemari and tempel(im, S['sk_papan'], cam=cam); nama and not lemari and tempel(im, S['sk_nama'], cam=cam); tempel(im, S['lm_isi' if lemari else 'gd_isi'], cam=cam)
    if dalam: lp = im.copy(); dalam(lp); x, y, w, h = PG; a, b = layar(cam, x, y), layar(cam, x + w, y + h); s = np.s_[max(0, int(a[1])):max(0, int(b[1])), max(0, int(a[0])):max(0, int(b[0]))]; im[s] = lp[s]
    sx = 1 - .84 * eio(buka); tempel(im, S['sk_kait'], cam=cam); tempel(im, S['lm_daun' if lemari else 'gd_daun'], dx=gx, sx=sx, sy=1, cam=cam); tempel(im, S['gr_batang'], dx=gx * 1.6 + 66 * (1 - kunci) * sx, dy=abs(gx) * .5, sx=sx, sy=1, cam=cam)
    kursi and not lemari and tempel(im, S['kursi_jaga'], dx=190 - 540, dy=1470 - 1216, sx=.74, cam=cam); return im
DL = (700, 700, .54)                                             # dagu & skala orang yang mengintip dari lubang
def di_lubang(n, cam, u, dx=0, dy=0, **kp):
    """fungsi dalam= : wajah di balik jeruji"""
    def f(im):
        if n == 'dn': orang(im, cam, 'dn', (DL[0] + dx, DL[1] + dy + 5), DL[2], u, kaki=None, kepala=kp)
        else: karto(im, cam, n, (DL[0] + dx, DL[1] + dy + 5), DL[2], u, kepala=kp, laba=False, kaki=None)
    return f
def samar(f, k):
    """wajah di dalam yang hanya samar terlihat di kegelapan"""
    def g(im): lp = im.copy(); f(lp); im[:] = cv2.addWeighted(lp, k, im, 1 - k, 0)
    return g
