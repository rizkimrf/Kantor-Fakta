"""BENDA & RUANG rumah duka (K07 dan cerita lain sejenis): ruang tengah, cermin berkain ulos, jam tangan, foto berpita hitam, bantal, tangan tua."""
from benda import *
from benda import _papan_dinding, _foto
@sprite('bg_ruang')
def _ruang():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#3a3a2c', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ['#6d6446', '#655c40', '#716849', '#5f573c'], y1=1500)
    K.lapis(poli((-20, 1236), (1100, 1226), (1100, 1262), (-20, 1270)), kertas('#4b3a28', .06, .12), by=8, bl=9); _papan_dinding(K, ['#54492f', '#4d432b', '#574c32'], y0=1262, y1=1640, by=6)
    for i in range(6): y = 1600 + i * 62; K.lapis(poli((-80, y), (1160, y - 6), (1160, y + 78), (-80, y + 84)), kertas(KAYU[i % 4], .08, .16), by=5, bl=6, ba=.5, tepi=.12, dalam=.12)
    return dict(bg_ruang=opak(K))
CR = (300, 330, 480, 1080)                                      # lubang kaca cermin: x, y, lebar, tinggi
@sprite('cermin', 'kaca')
def _cermin():
    x, y, w, h = CR; K = Sprite(); K.lapis(kotak(x - 10, y - 10, w + 20, h + 20), kertas('#26343a', .04, .02), ba=0, tepi=0, dalam=.45)
    for a, b, l in ((30, 250, 34), (110, 360, 12), (300, 470, 22)): K.datar(poli((x + a, y + 6), (x + a + l, y + 6), (x + b * .2 + a - 120 + l, y + h - 8), (x + b * .2 + a - 120, y + h - 8)), kertas('#5d7378', .04), alpha=.22)
    o = dict(kaca=K.jadi((540, 870))); K = Sprite(); lub = topeng(kotak(x, y, w, h, 14)); luar = P(('M', x - 66, y + h + 70), ('L', x - 66, y - 10), ('C', x - 60, y - 120, x + w * .3, y - 96, x + w * .5, y - 150), ('C', x + w * .7, y - 96, x + w + 60, y - 120, x + w + 66, y - 10), ('L', x + w + 66, y + h + 70), ('Z',))
    K.lapis(luar, kertas('#5a3421', .07, .15), by=16, bl=20, potong=1 - lub); K.lapis(poli((x - 96, y + h + 60), (x + w + 96, y + h + 54), (x + w + 108, y + h + 116), (x - 108, y + h + 122)), kertas('#4a2a1b', .06, .14), by=12, bl=14)
    K.datar(lambda c: (c.set_line_width(7), c.rectangle(x - 30, y - 30, w + 60, h + 60), c.stroke()), kertas('#8a5a34'), alpha=.7)
    gg = banyak(*[P(('M', x + w / 2 + s * q, y - 62 - (60 - q) * .38), ('C', x + w / 2 + s * (q + 24), y - 96 - (60 - q) * .3, x + w / 2 + s * (q + 40), y - 60, x + w / 2 + s * (q + 14), y - 50 + q * .12), ('Z',)) for q in (12, 52, 96, 140) for s in (-1, 1)]); K.datar(gg, kertas('#a3703f'), alpha=.85); K.lapis(E(x + w / 2, y - 92, 20, 20), kertas('#a8322b'), by=4, bl=5)
    o['cermin'] = K.jadi((540, 1480)); return o
def _tenun(K, pot, x0, x1, y0, y1):                             # kain bertabur bunga emas + pucuk rebung (gaya songket Melayu, digambar sendiri; sengaja BUKAN ulos: ulos punya makna adat)
    L = lambda f, w_, k=.09: K.lapis(f, kertas(w_, k, k), ba=0, tepi=0, dalam=0, potong=pot); emas, emas2 = '#c39548', '#a87c38'
    L(kotak(x0, y0, x1 - x0, y1 - y0), '#6d1c27', .11)
    for y in range(int(y0) + 40, int(y1) - 250, 168): L(kotak(x0, y, x1 - x0, 84), '#5c1722', .11)
    bunga = lambda x, y, r=15: banyak(*[E(x + r * .82 * math.cos(q), y + r * .82 * math.sin(q), r, r * .44, q) for q in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4)])
    B1, B2 = [], []
    for j, y in enumerate(range(int(y0) + 82, int(y1) - 262, 84)):
        for i in range(-1, int((x1 - x0) / 84) + 2): (B1 if (i + j) % 2 else B2).append((x0 + 42 + i * 84 + (42 if j % 2 else 0), y))
    L(banyak(*[bunga(x, y) for x, y in B1]), emas); L(banyak(*[E(x, y, 9, 9) for x, y in B2]), emas2); L(banyak(*[E(x, y, 4.5, 4.5) for x, y in B1]), '#5c1722')
    yb = y1 - 250; L(banyak(kotak(x0, yb, x1 - x0, 9), kotak(x0, yb + 17, x1 - x0, 4), kotak(x0, y1 - 44, x1 - x0, 9), kotak(x0, y1 - 28, x1 - x0, 4), kotak(x0, y0 + 28, x1 - x0, 7), kotak(x0, y0 + 42, x1 - x0, 3)), emas)
    n = int((x1 - x0) / 66) + 1; seg = lambda s, h, dy: banyak(*[poli((x0 + 33 + i * 66 - 31 * s, y1 - 50 - dy), (x0 + 33 + i * 66, y1 - 50 - dy - h), (x0 + 33 + i * 66 + 31 * s, y1 - 50 - dy)) for i in range(-1, n)]); L(seg(1, 172, 0), emas); L(seg(.70, 124, 8), '#6d1c27'); L(seg(.42, 78, 14), emas2)
@sprite('ulos')
def _ulos():
    x, y, w, h = CR; x0, x1, y0, y1 = x - 78, x + w + 40, y - 62, y + h + 26; K = Sprite(); bt = P(('M', x0, y0 + 8), ('C', x0 + 120, y0 - 16, x0 + 300, y0 + 14, x1, y0 - 4), ('C', x1 + 7, y0 + 300, x1 - 9, y1 - 300, x1 + 3, y1), ('C', x1 - 150, y1 + 10, x0 + 200, y1 - 10, x0 - 4, y1 + 6), ('C', x0 + 9, y1 - 300, x0 - 8, y0 + 300, x0, y0 + 8), ('Z',))
    r = np.random.default_rng(4); K.lapis(banyak(*[G(5, (a, y1 - 6), (a + r.uniform(-5, 5), y1 + 34), (a + r.uniform(-9, 9), y1 + 66 + r.uniform(-8, 8))) for a in np.arange(x0 + 8, x1 - 4, 13)]), kertas('#cdbfa2', .1), by=5, bl=6, ba=.5); m = K.lapis(bt, kertas('#6b1f24'), by=16, bl=18, tepi=.5)
    _tenun(K, m, int(x0) - 10, int(x1) + 10, y0 - 40, y1 + 10)
    for a, l, k in ((.13, 30, .34), (.31, 44, .30), (.52, 34, .36), (.70, 46, .28), (.88, 30, .34)):   # lipatan jatuh
        cx = x0 + (x1 - x0) * a; g = np.exp(-((XX - cx - 6 * np.sin(YY / 210 + a * 9)) / l) ** 2).astype(np.float32); K._atas(np.zeros(3, np.float32), g * k * m); g2 = np.exp(-((XX - cx - l * 1.25 - 6 * np.sin(YY / 210 + a * 9)) / (l * .7)) ** 2).astype(np.float32); K._atas(np.float32([.62, .66, .72]), g2 * .12 * m)
    return dict(ulos=K.jadi((x0, y0)))
@sprite('tonjol')
def _tonjol():                                                  # bentuk wajah & tangan menekan kain dari dalam (hanya terang-gelap)
    K = Sprite(); g = lambda x, y, a, b: np.exp(-(((XX - x) / a) ** 2 + ((YY - y) / b) ** 2) * 1.6).astype(np.float32); t = np.maximum.reduce([g(540, 860, 92, 128) * .8, g(540, 880, 22, 50), g(500, 820, 60, 16) * .8, g(580, 820, 60, 16) * .8, g(540, 962, 44, 12) * .7]); d = np.maximum.reduce([g(500, 852, 34, 24), g(580, 852, 34, 24), g(540, 986, 52, 14) * .8, g(566, 890, 16, 44) * .7, g(630, 900, 26, 130) * .7])
    K._atas(np.float32([.80, .82, .86]), t * .42); K._atas(np.zeros(3, np.float32), d * .62); return dict(tonjol=K.jadi((540, 880)))
# ---- jam tangan: tergeletak (tali terbuka) dan melingkar di pergelangan
def _muka(K, x, y, r):
    K.lapis(E(x, y, r, r), kertas('#b8944e', .05), by=7, bl=8, tepi=.6); K.lapis(E(x, y, r * .82, r * .82), kertas('#efe4c6', .04), by=2, bl=3, tepi=0, dalam=.25); K.datar(banyak(*[G(r * .06, (x + r * .66 * math.sin(a), y - r * .66 * math.cos(a)), (x + r * .75 * math.sin(a), y - r * .75 * math.cos(a))) for a in np.arange(12) * math.pi / 6]), kertas('#4a3a2c')); K.datar(banyak(G(r * .09, (x, y), (x + r * .30, y - r * .26)), G(r * .06, (x, y), (x + r * .12, y + r * .56)), E(x, y, r * .07, r * .07)), kertas('#1d1612')); K.lapis(E(x + r * 1.05, y, r * .10, r * .13), kertas('#b8944e'), by=2, bl=3)
@sprite('jam', 'jam_ikat', 'bekas_jam')
def _jam():
    K = Sprite(); K.lapis(P(('M', 500, 600), ('L', 580, 600), ('L', 576, 780), ('L', 504, 780), ('Z',)), kertas('#4a2f22', .08, .05), by=7, bl=8); K.lapis(P(('M', 504, 880), ('L', 576, 880), ('L', 570, 1130), ('C', 560, 1156, 520, 1156, 510, 1130), ('Z',)), kertas('#4a2f22', .08, .05), by=7, bl=8); K.datar(banyak(*[E(540, y, 5, 6) for y in (1000, 1030, 1060, 1090)]), kertas('#1d1612')); K.lapis(lambda c: (c.set_line_width(8), c.rectangle(498, 586, 84, 34), c.stroke()), kertas('#b8944e'), by=4, bl=4); _muka(K, 540, 830, 72); o = dict(jam=K.jadi((540, 830)))
    K = Sprite(); K.lapis(P(('M', 466, 806), ('C', 490, 822, 590, 822, 614, 806), ('L', 616, 852), ('C', 590, 868, 490, 868, 464, 852), ('Z',)), kertas('#4a2f22', .08, .05), by=7, bl=8); _muka(K, 540, 832, 54); o['jam_ikat'] = K.jadi((540, 832))
    K = Sprite(); K.datar(P(('M', 478, 800), ('C', 500, 816, 580, 816, 602, 800), ('L', 604, 856), ('C', 580, 872, 500, 872, 476, 856), ('Z',)), kertas('#66716b', .05), kasar=2.4, alpha=.30); K.datar(P(('M', 480, 807), ('C', 500, 822, 580, 822, 600, 807), ('L', 602, 848), ('C', 580, 864, 500, 864, 478, 848), ('Z',)), kertas('#d9d9c6', .05), kasar=2.4, alpha=.62); K.datar(E(540, 832, 47, 47), kertas('#d9d9c6', .05), kasar=3.0, alpha=.55); o['bekas_jam'] = K.jadi((540, 832)); return o
@sprite('kotak_jam', 'kotak_kosong')
def _kotak():
    K = Sprite(); K.lapis(kotak(330, 760, 420, 300, 18), kertas('#3b2419', .07, .13), by=16, bl=20); K.lapis(kotak(358, 786, 364, 248, 12), kertas('#7a2428', .10), by=0, ba=0, tepi=.1, dalam=.4); K.lapis(poli((318, 752), (762, 744), (742, 540), (340, 548)), kertas('#442a1d', .07, .13), by=10, bl=14); K.lapis(poli((346, 730), (734, 724), (718, 562), (362, 568)), kertas('#8a2c30', .10), by=0, ba=0, tepi=.1, dalam=.35)
    K.datar(E(540, 908, 74, 74), kertas('#561519', .08), kasar=2); K.datar(banyak(kotak(504, 800, 72, 56), kotak(504, 960, 72, 60)), kertas('#561519', .08), kasar=2); o = dict(kotak_kosong=K.jadi((540, 900))); return dict(kotak_jam=o['kotak_kosong'], **o)
@sprite('pita', 'lilin', 'api')
def _duka():                                                    # pita & melati memakai koordinat sprite foto_* (bingkai x 356-724, y 740-1180, poros paku 540,714)
    o = {}; K = Sprite(); K.lapis(poli((340, 852), (462, 726), (506, 758), (372, 902)), kertas('#15110f', .08), by=7, bl=8); xs = (352, 398, 446, 494, 542, 590, 638, 686, 730); K.lapis(banyak(*[E(x, 1186 + 12 * math.sin(i * 1.9), 32, 23, .5 * math.sin(i * 2.3)) for i, x in enumerate(xs)]), kertas('#ece6d2', .07), by=6, bl=7); K.lapis(banyak(*[E(x, 1186 + 12 * math.sin(i * 1.9), 9, 9) for i, x in enumerate(xs) if i % 2 == 0]), kertas('#c79a3c'), by=2, bl=3); o['pita'] = K.jadi((540, 714))
    K = Sprite(); K.lapis(poli((508, 900), (572, 900), (576, 1180), (504, 1180)), kertas('#e3d8b8', .05), by=8, bl=10); K.lapis(P(('M', 508, 902), ('C', 516, 950, 524, 940, 526, 1000), ('C', 530, 950, 548, 930, 572, 902), ('Z',)), kertas('#f0e7cb'), by=3, bl=4); K.lapis(E(540, 1184, 86, 20), kertas('#7d5a34'), by=8, bl=9); K.datar(G(5, (540, 900), (541, 876)), kertas('#1a1310')); o['lilin'] = K.jadi((540, 1180))
    K = Sprite(); K.lapis(P(('M', 540, 806), ('C', 566, 842, 566, 868, 540, 880), ('C', 514, 868, 514, 842, 540, 806), ('Z',)), kertas('#f4d489', .04), by=0, ba=0, tepi=0, dalam=0); K.datar(P(('M', 540, 838), ('C', 552, 856, 552, 868, 540, 874), ('C', 528, 868, 528, 856, 540, 838), ('Z',)), kertas('#fff6da')); o['api'] = K.jadi((540, 880)); return o
@sprite('bantal')
def _bantal():
    K = Sprite(); K.lapis(P(('M', 190, 800), ('C', 300, 750, 780, 748, 890, 800), ('C', 930, 900, 926, 1080, 896, 1180), ('C', 780, 1226, 300, 1228, 186, 1180), ('C', 152, 1080, 150, 900, 190, 800), ('Z',)), pola(kawung(70), '#c9c3b0', '#a9a48f'), by=18, bl=22); g = np.exp(-(((XX - 540) / 210) ** 2 + ((YY - 980) / 120) ** 2) * 1.5).astype(np.float32); K._atas(np.zeros(3, np.float32), g * .22 * np.minimum(1, K.A)); return dict(bantal=K.jadi((540, 980)))
from pemeran import _nm, _tangan
def tempel_ke(K, s): h, w = s['im'].shape[:2]; K.C[s['y']:s['y'] + h, s['x']:s['x'] + w] = s['im'][:, :, :3].astype(np.float32) / 255 * 1.6; K.A[s['y']:s['y'] + h, s['x']:s['x'] + w] = s['im'][:, :, 3].astype(np.float32) / 255
@sprite(*_nm('tw'))
def _t_tua():                                                   # tangan Kakek (pucat, keriput, kuku utuh)
    o = _tangan('tw', '#93a099', '#5d6863', '#d8d2bd', .98, .90, lengan=1860); K = Sprite(); tempel_ke(K, o['tw_telapak'])
    r = np.random.default_rng(6); K.datar(banyak(*[G(r.uniform(2.4, 4), (478 + r.uniform(-8, 20), y), (540, y + r.uniform(5, 13)), (604 + r.uniform(-20, 8), y + r.uniform(-4, 4))) for y in np.arange(1006, 1186, 21)]), kertas('#66716b'), alpha=.62); K.datar(banyak(*[E(500 + r.uniform(-20, 80), y, r.uniform(5, 10), r.uniform(4, 8)) for y in np.arange(1015, 1330, 46)]), kertas('#8b8168'), alpha=.5); K.datar(banyak(G(6, (500, 1190), (512, 1100), (498, 1010)), G(5, (566, 1190), (556, 1110), (574, 1020))), kertas('#84989a'), alpha=.5); o['tw_telapak'] = K.jadi((540, 1200)); return o
@sprite(*_nm('to'))
def _t_om(): return _tangan('to', '#a2714f', '#7b5038', '#cfa484', .84, 1.06, lengan=1700)
@sprite(*_nm('tka'))
def _t_kakek_hidup(): return _tangan('tka', '#a57a5e', '#6f4f3b', '#d0ab8c', .86, 1.0, lengan=1700)
@sprite('lengan_o', 'lengan_k')
def _lengan_ok():
    o = {}
    for n, tx, mn in (('o', pola(parang(66), '#2a2a2e', '#565049'), '#38373a'), ('k', pola(lurik(46, .3), '#6b6252', '#4b4438'), '#7d7362')): K = Sprite(); K.lapis(P(('M', 452, 316), ('C', 432, 520, 404, 760, 380, 1100), ('L', 700, 1100), ('C', 676, 760, 648, 520, 628, 316), ('Z',)), tx, by=14, bl=18, dalam=.2); K.lapis(poli((440, 282), (640, 278), (646, 334), (436, 338)), kertas(mn, .06, .05), by=6, bl=7); o['lengan_' + n] = K.jadi((540, 300))
    return o
def kalender(kota, tahun):                                      # kalender dinding untuk kota mana pun
    k = f'kalender_{kota}'
    if k not in _KL:
        K = Sprite(); K.lapis(poli((338, 610), (742, 604), (746, 1130), (334, 1136)), kertas('#ddd3b8', .05, .04), by=14, bl=16); K.lapis(poli((338, 610), (742, 604), (743, 772), (337, 778)), kertas('#8f3330', .07), by=0, ba=0, tepi=.2, dalam=.1); K.datar(tulis(kota, 540, 658, 50), kertas('#efe4c8'), kasar=.3); K.datar(tulis(tahun, 540, 724, 70), kertas('#efe4c8'), kasar=.3)
        K.datar(banyak(*[kotak(362 + i * 52, 806 + j * 62, 38, 40) for j in range(5) for i in range(7)]), kertas('#b9ad8e', .05), kasar=.8); K.datar(banyak(*[kotak(362, 806 + j * 62, 38, 40) for j in range(5)]), kertas('#a65a50'), kasar=.8); K.datar(lambda c: (c.set_line_width(7), c.arc(362 + 3 * 52 + 19, 806 + 3 * 62 + 20, 35, .3, 6.2), c.stroke()), kertas('#8a3a33')); _KL[k] = K.jadi((540, 640))
    return _KL[k]
_KL = {}

C0 = (1, 540, 960, 540, 960)
campur_w = lambda a, b, u: tuple(campur(x, y, u) for x, y in zip(a, b))
def kosong(n, cam=C0): im = np.zeros((H, W, 3), np.uint8); tempel(im, S[n], cam=cam); return im
def latar_jauh(n, cam, k=.8, batas=(0, 0, W, H)): return kosong(n, jaga((1 + (cam[0] - 1) * k, 540 + (cam[1] - 540) * k, 960 + (cam[2] - 960) * k, 540, 960), batas))
def ranjang(im, cam, dy=0):
    tempel(im, S['ranjang'], dy=dy, cam=cam); y = int(layar(cam, 0, 1872 + dy)[1])
    if y < H: im[max(0, y):] = (20, 14, 11)
def di_kaca(im, cam, gambar, ox=0, oy=0, kiri=0):
    """gambar(im) hanya tampak di dalam kaca cermin (kiri = boleh keluar ke kanan mulai tepi kaca kiri)"""
    x, y, w, h = CR; b = im.copy(); gambar(im); x0, y0 = layar(cam, x + ox, y + oy); x1, y1 = layar(cam, x + ox + (w if not kiri else 2000), y + oy + h); x0, x1 = (int(min(W, max(0, q))) for q in (x0, x1)); y0, y1 = (int(min(H, max(0, q))) for q in (y0, y1)); b[y0:y1, x0:x1] = im[y0:y1, x0:x1]; im[:] = b
def cermin(im, cam, t=0, ox=0, oy=0, isi=None, kain=0.0, sx=1.0, ayun=1.0, tonjol=0.0, tx=500, ty=790, ts=1.0):
    """cermin + kain ulos. kain = geser kain ke kanan (px; None = tanpa kain); isi(im) = yang tampak di kaca; tonjol = wajah menekan kain dari dalam"""
    tempel(im, S['kaca'], dx=ox, dy=oy, cam=cam)
    if isi: di_kaca(im, cam, isi, ox, oy)
    tempel(im, S['cermin'], dx=ox, dy=oy, cam=cam)
    if kain is None: return
    n = 1 + .006 * ayun * math.sin(t * 1.3); tempel(im, S['ulos'], dx=ox + kain, dy=oy, rot=.0035 * ayun * halus(t, .9), sx=sx * n, sy=1, cam=cam)
    if tonjol > 0: tempel(im, S['tonjol'], dx=ox + tx - 540 + 5 * halus(t, .8), dy=oy + ty - 880 + 6 * halus(t, .6, 2), sx=ts, cam=cam, alpha=tonjol)
def siluet(gambar):
    """topeng 0..1 dari apa pun yang digambar gambar(im)"""
    a, b = np.zeros((H, W, 3), np.uint8), np.full((H, W, 3), 255, np.uint8); gambar(a); gambar(b); return 1 - np.clip(b.astype(np.float32) - a, 0, 255).mean(2) / 255

# ---------------------------------------------------------------- hantu Kakek TANPA sobekan (cerita yang tidak punya foto sobek) & meja kayu
@sprite('gk_utuh')
def _gk_utuh(): c0 = (1, 540, 960, 540, 960); return dict(gk_utuh=gabung([(S['kk_kepala'], dict(cam=c0)), (S['kk_alis'], dict(cam=c0, dy=-6)), (S['kk_m0'], dict(cam=c0))], (540, 1015), rona('#b9c6c2', .16, 1.02)))
def hantu_utuh(im, cam, xy, s=1.0, t=0, lirik=((-8, 8), (8, 0)), rot=0.0, alpha=1.0):
    """wajah Kakek pucat, utuh, mata tidak searah"""
    c = di(cam, (540, 1015), xy, s); r = rot + .025 * halus(t, .7); tempel(im, S['gk_utuh'], rot=r, p=(540, 1015), cam=c, alpha=alpha)
    for cx, lk in ((462, lirik[0]), (618, lirik[1])): a, b = math.cos(r), math.sin(r); ox, oy = 540 + a * (cx - 540) - b * (772 - 1015) - cx, 1015 + b * (cx - 540) + a * (772 - 1015) - 772; tempel(im, S['kk_pki' if cx < 540 else 'kk_pka'], dx=ox + lk[0], dy=oy + lk[1], cam=c, alpha=alpha)
@sprite('meja_kayu')
def _meja_kayu():
    """permukaan meja kayu dari dekat; tepi jauh di y=700"""
    K = Sprite(); K.lapis(kotak(-60, 700, 1200, 1300), kertas('#4a3020', .08, .14), by=-10, bl=16, tepi=.3, dalam=.1)
    for i in range(6): y = 706 + i * 104 + i * i * 10; K.lapis(poli((-70, y), (1150, y - 6), (1150, y + 100 + i * 20), (-70, y + 106 + i * 20)), kertas(('#6a4630', '#5f3e2a', '#704b34')[i % 3], .08, .18), by=4, bl=5, ba=.4, tepi=.12, dalam=.1)
    return dict(meja_kayu=K.jadi((540, 700)))
