"""CERITA 15 'Pinjam Dulu' (Pontianak 1995): celengan ayam Rara, Kakek hitam-putih yang kedua matanya tertutup koin lama, uang di bawah bantal, dompet kosong, napas yang dipinjam.
Cacatnya punya sebab: setahun ia menghitung uang obat yang tidak pernah kembali, jadi matanya tinggal koin. Waktu menerkam koinnya jatuh dan matanya biasa. Tanpa luka, tanpa darah.
Denah KAMAR PAMAN (dulu kamar Kakek): ambalan di kiri, foto Kakek berpita di tengah (hanya sesudah ia tiada), jendela kanan atas, dipan di kanan. KAMAR RARA = papan ungu dan sandaran kayu yang sama dengan Cerita 13."""
from bantal import *
from bantal import _papan_dinding
from nanti import _abu
ZAITUN = ('#66694a', '#5d6043', '#6d7050', '#565a3f')
XK, XD = 305, 750                                               # yang berdiri di kiri, yang duduk di dipan kanan
RAK = 800                                                       # permukaan ambalan
@sprite('cl_ayam')
def _celengan():
    """celengan tanah liat bentuk ayam: badan bulat, lubang koin di punggung, dicat tangan"""
    K = Sprite(); K.lapis(P(('M', 716, 900), ('C', 790, 800, 830, 760, 868, 770), ('C', 850, 800, 862, 820, 884, 824), ('C', 856, 850, 868, 880, 880, 896), ('C', 820, 920, 770, 960, 720, 1010), ('Z',)), kertas('#a8432f', .07, .05), by=10, bl=12, tepi=.4)
    K.lapis(poli((430, 1150), (650, 1150), (676, 1200), (404, 1200)), kertas('#8f4b2e', .08, .05), by=8, bl=9); K.lapis(P(('M', 338, 930), ('C', 350, 880, 420, 868, 480, 890), ('C', 560, 920, 660, 900, 730, 872), ('C', 790, 980, 770, 1160, 560, 1172), ('C', 390, 1170, 316, 1070, 338, 930), ('Z',)), kertas('#c9824f', .07, .05), by=16, bl=18, tepi=.45, dalam=.30)
    K.lapis(P(('M', 330, 960), ('C', 318, 860, 322, 760, 380, 722), ('C', 440, 700, 490, 740, 486, 810), ('C', 484, 850, 500, 880, 540, 906), ('C', 480, 990, 380, 1010, 330, 960), ('Z',)), kertas('#cf8a56', .07, .05), by=8, bl=10, tepi=.4, dalam=.2)
    K.lapis(banyak(*[E(x, y, a, a * 1.1) for x, y, a in ((374, 712, 24), (412, 694, 28), (452, 706, 24))]), kertas('#b23a2c', .06), by=5, bl=6, tepi=.4); K.lapis(poli((332, 776), (280, 800), (334, 822)), kertas('#d9a441', .06), by=5, bl=6, tepi=.5); K.lapis(P(('M', 340, 824), ('C', 322, 850, 326, 884, 346, 886), ('C', 364, 882, 364, 850, 356, 824), ('Z',)), kertas('#b23a2c', .06), by=4, bl=5)
    K.lapis(E(396, 780, 21, 21), kertas('#efe6cf', .04), by=3, bl=4); K.datar(E(394, 782, 9, 9), kertas('#15100e'), kasar=.3)
    K.lapis(P(('M', 480, 990), ('C', 540, 940, 640, 950, 690, 990), ('C', 680, 1060, 600, 1100, 540, 1086), ('C', 500, 1076, 474, 1040, 480, 990), ('Z',)), kertas('#4f7a5a', .07, .05), by=7, bl=8, tepi=.4); K.datar(banyak(*[G(6, (520 + i * 40, 996), (530 + i * 40, 1030), (520 + i * 40, 1066)) for i in range(4)]), kertas('#e3c25c'), alpha=.85); K.datar(banyak(*[E(x, y, 9, 9) for x, y in ((372, 1040), (404, 1080), (444, 1112), (490, 1134), (700, 1060), (716, 1010), (660, 1110))]), kertas('#efe0b4'), alpha=.9)
    K.lapis(poli((566, 892), (668, 880), (670, 892), (568, 905)), kertas('#1a110d', .04), by=-2, bl=3, tepi=.5, dalam=0, kasar=.5); return dict(cl_ayam=K.jadi((540, 1200)))
def celengan(im, cam, xy, s, rot=0.0, arah=1): tempel(im, S['cl_ayam'], dx=xy[0] - 540, dy=xy[1] - 1200, sx=s * arah, sy=s, rot=rot, cam=cam)
def goyang(u, w=.62, k=.09): v = (u % w) / w; return k * math.sin(v * math.tau * 4) * (1 - v) ** 1.5      # satu kali gemerincing tiap w detik
@sprite('kp_latar', 'kp_rak')
def _kamar_paman():
    o = {}; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#3e4030', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, ZAITUN, n=9, y1=1400); K.lapis(poli((-20, 1376), (1100, 1368), (1100, 1406), (-20, 1412)), kertas('#4b3727', .06, .12), by=8, bl=9)
    for i in range(6): q = 1404 + i * 96; K.lapis(poli((-80, q), (1160, q - 6), (1160, q + 112), (-80, q + 118)), kertas(KAYU[(i + 1) % 4], .08, .16), by=5, bl=6, ba=.5, tepi=.12, dalam=.12)
    o['kp_latar'] = opak(K); K = Sprite(); [K.lapis(poli((a, RAK + 22), (a + 20, RAK + 22), (a + 14, RAK + 84)), kertas('#4b3322', .07), by=5, bl=6) for a in (60, 300)]; K.lapis(kotak(-40, RAK, 420, 24), kertas('#7a5638', .08, .15), by=14, bl=15, tepi=.45); o['kp_rak'] = K.jadi((540, 960)); return o
def kamar_paman(cam, t, pagi=False, foto=True, celeng=True, gy=0.0, bantal_=True):
    im = kosong('kp_latar', cam); tempel(im, S['kn_pagi' if pagi else 'kn_malam'], sx=-1, sy=1, cam=cam); tempel(im, S['kn_kusen'], sx=-1, sy=1, cam=cam)
    if foto: q = potret('kk'); [tempel(im, z, dx=470 - 540, dy=430 - 714, sx=.50, cam=cam) for z in (q, S['pita'])]
    tempel(im, S['kp_rak'], cam=cam); celeng and celengan(im, cam, (180, RAK + 2), .52, gy); tempel(im, S['kn_dipan'], sx=-1, sy=1, cam=cam); bantal_ and bantal(im, cam, (980, 1072), .34, 0, .06); return im
def dinding_rara(cam): im = kosong('kr_dinding', cam); return im
# ---------------------------------------------------------------- Kakek hitam-putih bermata koin
@sprite('km_ki', 'km_ka', 'km_kosong', 'kk_ms', 'kk_murung')
def _mata_koin():
    o = {}
    for k, cx, a in (('km_ki', 462, -14), ('km_ka', 618, 11)):
        K = Sprite(); K.datar(E(cx, 776, 58, 54), kertas('#2a2723', .05), alpha=.55, kasar=1.2); K.lapis(E(cx, 772, 47, 47), kertas('#b39656', .08, .06), by=6, bl=6, ba=.75, tepi=.8, dalam=.25, kasar=.7); K.datar(lambda c, cx=cx: (c.set_line_width(4), c.arc(cx, 772, 37, 0, 7), c.stroke()), kertas('#6d5629'), alpha=.85, kasar=.5); K.datar(tulis('100', cx, 773, 32, putar=a), kertas('#5b471f'), kasar=.3); K.datar(banyak(E(cx + 20, 748, 8, 6), E(cx - 26, 790, 7, 9)), kertas('#54705a'), alpha=.6, kasar=1.4); o[k] = K.jadi((cx, 772))
    o['km_kosong'] = dict(im=np.zeros((4, 4, 4), np.uint8), x=538, y=770, p=(540, 772)); K = Sprite(); K.datar(G(7, (484, 948), (510, 974, 570, 974, 596, 948)), kertas('#2a2723')); o['kk_ms'] = K.jadi((540, 956)); K = Sprite(); K.datar(G(7, (500, 966), (520, 950, 560, 950, 582, 966)), kertas('#2a2723')); o['kk_murung'] = K.jadi((540, 956)); return o
_KK = ('kk_kepala', 'kk_m0', 'kk_m1', 'kk_alis', 'kk_pki', 'kk_pka', 'kk_kki', 'kk_kka', 'tb_kk', 'tk_kk', 'tk_kk_duduk', 'tl_kk', 'tt_kk_bulat', 'tt_kk_buka', 'lengan_k')
class koinmata:
    """selama blok ini Kakek memakai versi hitam-putih; koin=True: kedua matanya koin"""
    def __init__(s, koin_=True): s.koin = koin_
    def __enter__(s):
        s.lama = {k: S[k] for k in _KK}
        for k in _KK:
            j = 'abu15_' + k
            if j not in S: S[j] = _abu(s.lama[k], 1.10)
            S[k] = S[j]
        if s.koin: S.update({'kk_pki': S['km_ki'], 'kk_pka': S['km_ka'], 'kk_kki': S['km_kosong'], 'kk_kka': S['km_kosong']})
    def __exit__(s, *a): S.update(s.lama)
def kakek_h(im, cam, xy, s, t, koin_=True, kepala=None, senyum=False, **k):
    kp = dict(kepala or {}); kp.setdefault('mulut', 'kk_ms' if senyum else 'kk_murung')
    with koinmata(koin_): return orang(im, cam, 'kk', xy, s, t, kepala=kp, **k)
def koin_mata_jatuh(im, cam, dagu, s, e):
    """dua koin lepas dari mata; e = detik sejak lepas"""
    if e > 0: [tempel(im, S[k], dx=dagu[0] - 540 + (cx - 540) * (s - 1) + sg * 60 * e, dy=dagu[1] - 1015 + (772 - 1015) * (s - 1) + 90 * e + 3200 * e * e, rot=sg * 5 * e, sx=s, cam=cam) for k, cx, sg in (('km_ki', 462, -1), ('km_ka', 618, 1))]
def paman_dipan(im, cam, x, s, t, **k):
    h = UK['pm']['hip'] * s; tempel(im, S['kn_bp_duduk'], dx=x - NX, dy=DUDUK - NY - UK['bp']['hip'], sx=s, cam=cam); return orang(im, cam, 'pm', (x, DUDUK - h), s, t, kaki=None, **k)
def kakek_dipan(im, cam, x, s, t, hantu=False, **k): f = kakek_h if hantu else (lambda im, cam, xy, s, t, **q: orang(im, cam, 'kk', xy, s, t, **q)); return f(im, cam, (x, DUDUK - 440 * s), s, t, kaki='duduk', **k)
def paman_tidur(im, cam, t):
    g = .5 + .5 * math.sin(t * 2.4); pria(im, cam, 'pm', (858, 1048), .34, t, badan=False, rot=math.pi / 2, tutup=1.0, m=.12 + .10 * g); tempel(im, S['kn_gunduk'], dx=660 - 420, sx=-1, sy=1 + .03 * g, cam=cam)
@sprite('uang', 'dompet', *[f'np_puf{i}' for i in range(6)], 'mj_latar')
def _benda15():
    o = {}; K = Sprite()                                         # beberapa lembar uang kertas karangan sendiri, diikat karet
    for i, (d, w_) in enumerate(((14, '#7d8f6e'), (6, '#93a37c'), (0, '#a3b189'))): K.lapis(kotak(420 - d, 905 - d * .8, 240, 110, 6), kertas(w_, .06, .05), by=5, bl=6, tepi=.5)
    K.datar(banyak(lambda c: (c.set_line_width(5), c.rectangle(434, 918, 212, 84), c.stroke()), E(540, 960, 34, 30)), kertas('#586b4c'), alpha=.75); K.datar(tulis('500', 540, 961, 30), kertas('#dfe3c8'), kasar=.3); K.lapis(kotak(596, 900, 13, 122, 5), kertas('#b5442f', .05), by=3, bl=4); o['uang'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(250, 800, 580, 330, 26), kertas('#4e3322', .08, .08), by=16, bl=18, tepi=.45); K.lapis(kotak(276, 826, 528, 280, 16), kertas('#2b1d15', .06, .05), by=-5, bl=8, tepi=.2, dalam=.25)
    for y in (900, 960): K.lapis(kotak(270, y, 256, 1130 - y, 10), kertas('#6a4730', .08, .08), by=-5, bl=7, tepi=.4); K.lapis(kotak(556, y, 254, 1130 - y, 10), kertas('#6a4730', .08, .08), by=-5, bl=7, tepi=.4)
    K.datar(G(7, (540, 806), (540, 1124)), kertas('#2c1b12'), alpha=.8); K.datar(banyak(*[G(3, (262 + 22 * i, 811), (274 + 22 * i, 811)) for i in range(26)]), kertas('#a98a5c'), alpha=.8); o['dompet'] = K.jadi((540, 965))
    K = Sprite(); K.lapis(P(('M', 440, 960), ('C', 440, 910, 500, 890, 536, 916), ('C', 570, 880, 640, 906, 636, 950), ('C', 664, 980, 630, 1020, 592, 1008), ('C', 560, 1036, 500, 1030, 488, 1004), ('C', 456, 1010, 436, 990, 440, 960), ('Z',)), kertas('#a9c4d0', .05, .04), by=7, bl=8, ba=.75, tepi=.7, dalam=.35); q = K.jadi((540, 960)); o.update({f'np_puf{i}': dict(q) for i in range(6)})
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#5a3e2a', .08, .14), ba=0, tepi=0, dalam=0)
    for i in range(6): K.lapis(poli((-20, i * 330 - 20), (1100, i * 330 - 30), (1100, i * 330 + 300), (-20, i * 330 + 306)), kertas(('#74523a', '#6b4a34', '#7a573d')[i % 3], .08, .18), by=7, bl=8, ba=.55, tepi=.2, dalam=.12)
    o['mj_latar'] = opak(K); return o
def uang(im, cam, xy, s, rot=0.0): tempel(im, S['uang'], dx=xy[0] - 540, dy=xy[1] - 960, sx=s, rot=rot, cam=cam)
def napas(im, cam, t, a, b, n=5, s=.34, v=.42, naik=70, k=1.0):
    """gumpalan napas kertas berjalan dari a (mulut) ke b"""
    for i in range(n): q = (t * v + i / n) % 1; al = k * .85 * math.sin(math.pi * q) ** .6; al > .02 and tempel(im, S[f'np_puf{i}'], dx=campur(a[0], b[0], q) - 540, dy=campur(a[1], b[1], q) - naik * math.sin(math.pi * q) - 960, sx=s * (.55 + .5 * q), rot=.5 * math.sin(i * 2 + t), cam=cam, alpha=al)
with koinmata(): pass                                           # dibuat saat dimuat, supaya cek_gerak.py tidak gagal membuatnya
potret('kk')
