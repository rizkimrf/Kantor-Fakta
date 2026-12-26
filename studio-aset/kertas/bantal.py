"""CERITA 13 'Cuma Masuk Angin' (Malang 1994): bantal yang basah tiap pagi, Nenek hitam-putih dengan noda air mata seperti foto lama yang kena air, koin kerokan.
Cacatnya punya sebab: ia menangis seminggu sampai bantalnya penuh, jadi wajahnya meluntur ke bawah seperti noda air di kertas foto. Tanpa luka, tanpa darah.
Denah: KAMAR NENEK = dipan di kiri, jendela di atas dipan, ambalan (balsem, koin) di kanan, foto Nenek berpita di antara keduanya. KAMAR RARA = sandaran kayu, bantal, ambalan weker di kanan atas; sebagian dilihat dari atas."""
from nanti import *
from nanti import _abu, _NN
from tangga import _lukis
from gim import weker
from benda import _papan_dinding
from tokoh import _sandal
FOTO = (.96, .92, .86)
KAKI = 1500                                                     # telapak kaki orang di kamar Nenek
DUDUK = 1130                                                    # permukaan kasur tempat duduk
DIND = ('#6e5a62', '#66535b', '#74606a', '#5f4d56')
# ---------------------------------------------------------------- wajah yang luntur
def _luntur(cx, y0, y1, a, b, benih):
    """satu noda air: lebar di bawah mata, melebar dan bergelombang sampai rahang"""
    r = np.random.default_rng(benih); n = 9; ys = np.linspace(y0, y1, n); w = np.linspace(a, b, n) * r.uniform(.82, 1.18, n); w[-1] *= .55; g = r.uniform(-6, 6, n); return [(cx - w[i] + g[i], ys[i]) for i in range(n)] + [(cx + g[-1], y1 + 16)] + [(cx + w[i] + g[i], ys[i]) for i in range(n - 1, -1, -1)]
def _garis_tutup(q, lw): return lambda c: (c.set_line_width(lw), c.set_line_join(cairo.LINE_JOIN_ROUND), c.move_to(*q[0]), [c.line_to(*v) for v in q[1:]], c.close_path(), c.stroke())
def _noda_muka(sp):
    """noda air mata di wajah Nenek (poros dagu 334,930): bagian dalam lebih gelap, tepinya bergaris seperti air yang mengering di kertas"""
    A = [_luntur(258, 742, 886, 26, 40, 3), _luntur(416, 742, 892, 26, 40, 8)]; D = [[(334 + (x - 334) * k + dx, 742 + (y - 742) * k) for x, y in q] for q in A for k, dx in ((.80, 0),)]
    sp = _lukis(sp, banyak(*[poli(*q) for q in A]), '#4a453e', .34, 2.0); sp = _lukis(sp, banyak(*[poli(*q) for q in D]), '#2f2b27', .26, 2.0); sp = _lukis(sp, banyak(*[_garis_tutup(q, 4.4) for q in A]), '#332e29', .74, 2.0); sp = _lukis(sp, banyak(*[_garis_tutup(q, 2.4) for q in D]), '#332e29', .5, 2.0)
    r = np.random.default_rng(12); K = [(cx + (a + r.uniform(-5, 5)) * math.cos(t), cy + (b + r.uniform(-4, 4)) * math.sin(t)) for cx, cy, a, b in ((398, 616, 44, 24),) for t in np.linspace(0, math.tau, 14, endpoint=False)]; sp = _lukis(sp, poli(*K), '#4a453e', .22, 1.6); sp = _lukis(sp, _garis_tutup(K, 3), '#332e29', .5, 1.6)
    T = Sprite()                                                 # tetesan di rahang: kertasnya ikut meleleh
    for x, y, l, w in ((236, 858, 34, 13), (270, 892, 50, 15), (404, 892, 56, 15), (440, 854, 32, 12)): T.lapis(P(('M', x - w, y - 34), ('L', x + w, y - 34), ('C', x + w * .9, y + l * .5, x + w * 1.1, y + l * .8, x, y + l), ('C', x - w * 1.1, y + l * .8, x - w * .9, y + l * .5, x - w, y - 34), ('Z',)), kertas('#a49e92', .06, .03), by=5, bl=7, ba=.5, dalam=.25)
    return gabung([(_abu(T.jadi((334, 930))), dict(cam=C0)), (sp, dict(cam=C0))], (334, 930))
class basah:
    """selama blok ini Nenek memakai versi hitam-putih bernoda air mata"""
    def __enter__(s):
        s.lama = {k: S[k] for k in _NN}
        for k in _NN:
            j = 'basah_' + k
            if j not in S: q = _abu(s.lama[k], 1.06); S[j] = _noda_muka(q) if k == 'n_kepala' else q
            S[k] = S[j]
    def __exit__(s, *a): S.update(s.lama)
def nenek_b(im, cam, xy, s, t, kepala=None, **k):
    with basah(): return orang(im, cam, 'n', xy, s, t, kepala=kepala, **k)
def muka_b(im, cam, xy, s, t, kuat=1.0, **k):
    """hanya wajahnya, menyatu dengan kain bantal"""
    lp = im.copy()
    with basah(): nenek(lp, cam, xy, s, t, badan=False, **k)
    im[:] = cv2.addWeighted(lp, kuat, im, 1 - kuat, 0)
# ---------------------------------------------------------------- bantal, guling, seprai, selimut
BTL = P(('M', 96, 690), ('C', 220, 628, 860, 624, 984, 690), ('C', 1024, 840, 1022, 1080, 988, 1238), ('C', 860, 1300, 220, 1304, 92, 1238), ('C', 58, 1080, 56, 840, 96, 690), ('Z',))
@sprite('bt_bantal', 'bt_noda', 'bt_noda2', 'bt_guling')
def _bantal13():
    o = {}; K = Sprite(); K.lapis(BTL, pola(kawung(86), '#cfc7b0', '#a9a38c'), by=20, bl=24, tepi=.45, dalam=.22); m = np.minimum(1, K.A)
    K.datar(lambda c: (c.set_line_width(5), c.move_to(128, 722), c.curve_to(240, 666, 840, 662, 952, 722), c.curve_to(988, 850, 986, 1070, 956, 1208), c.curve_to(840, 1264, 240, 1268, 124, 1208), c.curve_to(94, 1070, 92, 850, 128, 722), c.stroke()), kertas('#8d8670'), alpha=.55)
    for x0, y0, x1, y1 in ((110, 700, 220, 800), (970, 700, 862, 800), (106, 1230, 222, 1130), (974, 1230, 860, 1130)): K.datar(G(6, (x0, y0), ((x0 + x1) / 2 + 14, (y0 + y1) / 2 - 10), (x1, y1)), kertas('#857e69'), alpha=.6)
    o['bt_bantal'] = K.jadi((540, 965))
    def noda(cx, cy, a, b, benih):                               # basah: kain lebih gelap, tepinya bergaris bekas mengering
        r = np.random.default_rng(benih); n = 30; f = 1 + np.convolve(np.tile(r.uniform(-.16, .16, n), 3), [.25, .5, .25], 'same')[n:2 * n]; Q = lambda k: [(cx + a * k * f[i] * math.cos(math.tau * i / n), cy + b * k * f[i] * math.sin(math.tau * i / n)) for i in range(n)]
        N = Sprite(); N.datar(poli(*Q(1.0)), kertas('#55504a', .05), kasar=2.4, alpha=.50); N.datar(poli(*Q(.86)), kertas('#39363a', .05), kasar=2.4, alpha=.34); N.datar(banyak(_garis_tutup(Q(1.0), 7), _garis_tutup(Q(1.10), 3.4)), kertas('#5e5038', .08), kasar=2.4, alpha=.62); return N.jadi((cx, cy))
    o['bt_noda'] = noda(540, 965, 250, 270, 5); o['bt_noda2'] = noda(540, 965, 400, 276, 9)
    K = Sprite(); K.lapis(kotak(150, 850, 780, 230, 104), pola(lurik(44, .34, 0), '#b9a98d', '#8c6f58'), by=18, bl=20, tepi=.45, dalam=.28)
    for x in (150, 930): K.lapis(E(x + (16 if x < 540 else -16), 965, 34, 92), kertas('#8c6f58', .08), by=5, bl=7, ba=.5); K.datar(banyak(*[G(4, (x + (16 if x < 540 else -16), 965), (x + (16 if x < 540 else -16) + 28 * math.cos(q), 965 + 78 * math.sin(q))) for q in np.arange(8) * math.pi / 4]), kertas('#54402f'), alpha=.7)
    o['bt_guling'] = K.jadi((540, 965)); return o
@sprite('ka_latar', 'ka_selimut', 'ka_sandaran')
def _kasur_atas():
    """kasur Rara dari atas: sandaran kayu di tepi atas, seprai berlipat"""
    o = {}; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), pola(lurik(60, .30, 0), '#7f8a8c', '#69757a'), ba=0, tepi=0, dalam=0)
    for a in ((-20, 700, 240, 760, 420, 1000), (1100, 620, 880, 800, 760, 1050), (100, 1500, 300, 1300, 420, 1180), (980, 1560, 800, 1340, 700, 1200), (540, 1800, 520, 1500, 560, 1250)): K.datar(G(13, (a[0], a[1]), (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#4a565b'), kasar=2, alpha=.30); K.datar(G(5, (a[0], a[1] - 12), (a[2], a[3] - 12, a[2], a[3] - 12, a[4], a[5] - 10)), kertas('#a7b0ae'), kasar=2, alpha=.4)
    K.lapis(kotak(-30, -30, W + 60, 236), kertas('#5c3f2b', .08, .16), by=22, bl=24, ba=.8, tepi=.5); K.lapis(kotak(-30, 120, W + 60, 26), kertas('#7a5639', .08, .16), by=6, bl=7, ba=.5); o['ka_latar'] = opak(K)
    K = Sprite(); K.lapis(P(('M', -60, 1230), ('C', 200, 1196, 420, 1226, 560, 1212), ('C', 760, 1194, 920, 1222, 1140, 1204), ('L', 1140, 2060), ('L', -60, 2060), ('Z',)), pola(megamendung(190), '#7a4a4a', '#a97a66'), by=-16, bl=22, ba=.6, tepi=.4, dalam=.16)
    K.lapis(P(('M', -60, 1230), ('C', 200, 1196, 420, 1226, 560, 1212), ('C', 760, 1194, 920, 1222, 1140, 1204), ('L', 1140, 1318), ('C', 920, 1336, 760, 1308, 560, 1326), ('C', 420, 1340, 200, 1310, -60, 1344), ('Z',)), kertas('#c8b999', .06, .05), by=10, bl=12, ba=.55, tepi=.45)
    for x, d in ((170, 40), (430, -30), (660, 26), (900, -44)): K.datar(G(9, (x, 1360), (x + d, 1560, x - d, 1720, x + d, 1940)), kertas('#462829'), kasar=2, alpha=.36)
    o['ka_selimut'] = K.jadi((540, 1230))
    K = Sprite(); K.lapis(P(('M', -60, 700), ('C', 200, 610, 880, 606, 1140, 700), ('L', 1140, 1420), ('L', -60, 1420), ('Z',)), kertas('#5c3f2b', .08, .16), by=16, bl=20, ba=.7, tepi=.5); K.datar(G(8, (-60, 744), (200, 656, 880, 652, 1140, 744)), kertas('#3b2719'), alpha=.6)
    for x in (150, 345, 540, 735, 930): K.lapis(kotak(x - 74, 770, 148, 640, 10), kertas(('#6b4a32', '#64452e')[(x // 195) % 2], .08, .16), by=-4, bl=7, ba=.5, tepi=.2)
    o['ka_sandaran'] = K.jadi((540, 1420)); return o
def bantal(im, cam, xy, s, noda=1, rot=0.0, lebar=False):
    tempel(im, S['bt_bantal'], dx=xy[0] - 540, dy=xy[1] - 965, sx=s, rot=rot, cam=cam); noda and tempel(im, S['bt_noda2' if lebar else 'bt_noda'], dx=xy[0] - 540, dy=xy[1] - 965, sx=s, rot=rot, cam=cam, alpha=noda)
def kasur(cam, isi=1.0): return kosong('ka_latar', cam)
# ---------------------------------------------------------------- kamar Rara dari depan
@sprite('kr_dinding')
def _kr():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4a3d44', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, DIND, n=9, y1=1960)
    K.lapis(kotak(720, 560, 420, 26), kertas('#6b4a32', .08, .15), by=14, bl=15, tepi=.45); [K.lapis(poli((x, 584), (x + 20, 584), (x + 14, 650)), kertas('#4b3322', .07), by=5, bl=6) for x in (770, 980)]; return dict(kr_dinding=opak(K))
def kamar_rara(cam, t, jam=2.0): im = kosong('kr_dinding', cam); weker(im, cam, (900, 478), .56, jam, t); tempel(im, S['ka_sandaran'], cam=cam); return im
def selimut(im, cam, dy=0): tempel(im, S['ka_selimut'], dy=dy, cam=cam)
# ---------------------------------------------------------------- kamar Nenek
JN = (110, 300, 330, 400)                                       # lubang jendela
@sprite('kn_latar', 'kn_malam', 'kn_pagi', 'kn_kusen', 'kn_dipan', 'kn_jemur')
def _kamar_nenek():
    o = {}; x, y, w, h = JN; K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#4a3d44', .07, .05), ba=0, tepi=0, dalam=0); _papan_dinding(K, DIND, n=9, y1=1400); K.lapis(poli((-20, 1376), (1100, 1368), (1100, 1406), (-20, 1412)), kertas('#4b3727', .06, .12), by=8, bl=9)
    for i in range(6): q = 1404 + i * 96; K.lapis(poli((-80, q), (1160, q - 6), (1160, q + 112), (-80, q + 118)), kertas(KAYU[i % 4], .08, .16), by=5, bl=6, ba=.5, tepi=.12, dalam=.12)
    K.lapis(kotak(700, 800, 420, 24), kertas('#6b4a32', .08, .15), by=14, bl=15, tepi=.45); [K.lapis(poli((a, 822), (a + 20, 822), (a + 14, 884)), kertas('#4b3322', .07), by=5, bl=6) for a in (740, 990)]
    K.lapis(kotak(912, 706, 86, 94, 12), kertas('#4f7a54', .06, .05), by=9, bl=10, tepi=.5); K.lapis(kotak(906, 688, 98, 30, 7), kertas('#b9a25c', .06, .06), by=4, bl=5); K.lapis(kotak(918, 734, 74, 40, 3), kertas('#e6dcc0', .05), by=2, bl=3, ba=.5); K.datar(tulis('BALSEM', 955, 754, 19), kertas('#2b2019'), kasar=.2)
    o['kn_latar'] = opak(K); lg = P(('M', x, y), ('L', x + w, y), ('L', x + w, y + h), ('L', x, y + h), ('Z',))
    K = Sprite(); K.lapis(lg, kertas('#28384c', .05), ba=0, tepi=0, dalam=.2); K.lapis(E(x + 58, y + 78, 38, 38), kertas('#e3dabb', .05), by=0, ba=0, tepi=.2, dalam=.1); r = np.random.default_rng(6); K.datar(banyak(*[E(x + r.uniform(12, w - 12), y + r.uniform(12, h * .55), q, q) for q in r.uniform(1.6, 3.6, 26)]), kertas('#dfe0d0'), kasar=.2, alpha=.85); K.lapis(poli((x, y + 318), (x + 90, y + 286), (x + 200, y + 324), (x + w, y + 296), (x + w, y + h), (x, y + h)), kertas('#172029', .06), by=4, bl=7, ba=.4); o['kn_malam'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(lg, kertas('#d9dcc6', .05), ba=0, tepi=0, dalam=.15); K.lapis(poli((x, y + 318), (x + 90, y + 286), (x + 200, y + 324), (x + w, y + 296), (x + w, y + h), (x, y + h)), kertas('#93a184', .07), by=4, bl=7, ba=.3); o['kn_pagi'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(banyak(G(5, (x - 4, y + 176), (x + 110, y + 196, x + 220, y + 196, x + w + 4, y + 172))), kertas('#b9b19c'), by=3, bl=4, ba=.4); K.lapis(P(('M', x + 86, y + 186), ('C', x + 130, y + 192, x + 200, y + 192, x + 244, y + 184), ('C', x + 256, y + 230, x + 254, y + 270, x + 246, y + 304), ('C', x + 200, y + 316, x + 130, y + 316, x + 84, y + 306), ('C', x + 74, y + 270, x + 74, y + 230, x + 86, y + 186), ('Z',)), pola(kawung(34), '#cfc7b0', '#a9a38c'), by=8, bl=9, tepi=.4); K.datar(E(x + 165, y + 250, 46, 38), kertas('#55504a'), kasar=2, alpha=.45); K.lapis(banyak(*[kotak(x + a, y + 172, 10, 34, 3) for a in (102, 218)]), kertas('#8a5a34', .06), by=3, bl=3); o['kn_jemur'] = K.jadi((540, 960))
    K = Sprite(); g = lambda d, e: (lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - d, y - d, w + 2 * d, h + 2 * d), c.rectangle(x + e, y + e, w - 2 * e, h - 2 * e), c.fill())); K.lapis(g(32, -2), kertas('#59402c', .08, .14), by=12, bl=14, ba=.65); K.lapis(kotak(x + w / 2 - 8, y, 16, h), kertas('#59402c', .08, .1), by=5, bl=6, ba=.5); K.lapis(poli((x - 48, y + h + 22), (x + w + 48, y + h + 18), (x + w + 54, y + h + 54), (x - 54, y + h + 58)), kertas('#6a4d35', .08, .14), by=12, bl=13); o['kn_kusen'] = K.jadi((540, 960))
    K = Sprite(); K.lapis(kotak(-60, 1180, 640, 250), kertas('#17110f', .05), by=0, ba=0, tepi=0, dalam=.1)     # kolong
    for a in (20, 560): K.lapis(poli((a, 1180), (a + 62, 1180), (a + 56, 1462), (a + 6, 1462)), kertas('#4b2f20', .07, .12), by=9, bl=11)
    K.lapis(kotak(-60, 1186, 700, 54), kertas('#5d3b28', .07, .15), by=14, bl=16, ba=.7); hem = [('L', 634 - i * 47, 1196 + (16 if i % 2 else -4)) for i in range(0, 16)]; K.lapis(P(('M', -60, 1112), ('C', 120, 1096, 300, 1116, 440, 1106), ('C', 540, 1100, 610, 1106, 634, 1124), *hem, ('Z',)), pola(lurik(46, .32, 0), '#a7a48f', '#7d8573'), by=10, bl=12, tepi=.4)
    K.lapis(poli((612, 1010), (668, 1010), (662, 1466), (618, 1466)), kertas('#6b4630', .07, .14), by=12, bl=13, tepi=.4); K.lapis(E(640, 1004, 34, 30), kertas('#7d5438', .07, .1), by=6, bl=7); o['kn_dipan'] = K.jadi((540, 1440)); return o
@sprite('kn_koin', 'kn_kucur', 'kn_gunduk')
def _koin():
    o = {}; K = Sprite(); K.lapis(E(540, 960, 60, 60), kertas('#b8a06a', .07, .05), by=7, bl=8, tepi=.7, dalam=.2); K.datar(lambda c: (c.set_line_width(5), c.arc(540, 960, 47, 0, 7), c.stroke()), kertas('#7a653a'), alpha=.8); K.datar(tulis('100', 540, 962, 40), kertas('#6b562f'), kasar=.3); o['kn_koin'] = K.jadi((540, 960))
    r = np.random.default_rng(4); K = Sprite(); f = []
    for i in range(13): x = 70 + i * 40 + r.uniform(-9, 9); w = r.uniform(9, 21); l = r.uniform(170, 262); f.append(P(('M', x - w, 1112), ('L', x + w, 1112), ('C', x + w * .5, 1112 + l * .4, x + w * .5, 1112 + l * .7, x + w * .8, 1112 + l * .9), ('C', x + w * .8, 1124 + l, x - w * .8, 1124 + l, x - w * .8, 1112 + l * .9), ('C', x - w * .5, 1112 + l * .7, x - w * .5, 1112 + l * .4, x - w, 1112), ('Z',)))
    K.datar(banyak(kotak(50, 1104, 540, 44, 18), *f), kertas('#39444a', .05), kasar=1.6, alpha=.62); K.datar(banyak(*[G(3, (80 + i * 80, 1122), (84 + i * 80, 1200), (80 + i * 80, 1260)) for i in range(7)]), kertas('#cfdcdc'), kasar=1.2, alpha=.5); o['kn_kucur'] = K.jadi((320, 1108))
    K = Sprite(); K.lapis(P(('M', 204, 1128), ('C', 214, 1010, 270, 972, 350, 980), ('C', 450, 992, 540, 1010, 606, 1040), ('C', 626, 1070, 626, 1110, 618, 1134), ('C', 480, 1146, 330, 1138, 204, 1128), ('Z',)), pola(megamendung(96), '#7a4a4a', '#a97a66'), by=12, bl=14, tepi=.4); K.datar(banyak(G(6, (330, 990), (320, 1060), (340, 1130)), G(6, (470, 1004), (480, 1070), (466, 1136))), kertas('#462829'), kasar=1.6, alpha=.4); o['kn_gunduk'] = K.jadi((420, 1130)); return o
def kucur(im, cam, q):
    """air mengalir turun dari kasur: 0..1"""
    q > .01 and tempel(im, S['kn_kucur'], sx=1, sy=max(.04, q), cam=cam, alpha=min(1, 3 * q))
def koin(im, cam, xy, s, rot=0.0): tempel(im, S['kn_koin'], dx=xy[0] - 540, dy=xy[1] - 960, sx=s, rot=rot, cam=cam)
def kamar_nenek(cam, t, pagi=False, foto=True, jemur=False, bantal_=True, air_=0.0, koin_=True):
    im = kosong('kn_latar', cam); tempel(im, S['kn_pagi' if pagi else 'kn_malam'], cam=cam); jemur and tempel(im, S['kn_jemur'], dy=2 * math.sin(t * 1.3), cam=cam); tempel(im, S['kn_kusen'], cam=cam)
    if foto: q = potret('n'); tempel(im, q, dx=590 - 540, dy=420 - 714, sx=.50, cam=cam); tempel(im, S['pita'], dx=590 - 540, dy=420 - 714, sx=.50, cam=cam)
    koin_ and koin(im, cam, (800, 772), .46); tempel(im, S['kn_dipan'], cam=cam); bantal_ and bantal(im, cam, (92, 1072), .34, .9 if air_ > 0 else 0, -.06, True); kucur(im, cam, air_); return im
def nenek_duduk(im, cam, x, s, t, hantu=False, **k):
    f = nenek_b if hantu else (lambda im, cam, xy, s, t, **q: orang(im, cam, 'n', xy, s, t, **q)); return f(im, cam, (x, DUDUK - 430 * s), s, t, kaki='duduk', **k)
@sprite('kn_bp_duduk')
def _bp_duduk13():
    """celana Bapak saat duduk di tepi dipan: paha maju dan membuka melewati tepi baju, lipatan lutut, betis pendek menggantung"""
    K = Sprite(); h = UK['bp']['hip']; _sandal(K, (-104, 104), h + 372, UK['bp']['kulit'])
    for s in (-1, 1): K.lapis(P(('M', X(s * 112 - 50), Y(h + 90)), ('L', X(s * 112 + 50), Y(h + 90)), ('L', X(s * 104 + 40), Y(h + 358)), ('L', X(s * 104 - 40), Y(h + 358)), ('Z',)), kertas('#242b31', .08, .05), by=9, bl=10, dalam=.3)
    for s in (-1, 1):
        V = lambda v: X(s * v); K.lapis(P(('M', V(2), Y(h - 40)), ('L', V(134), Y(h - 40)), ('C', V(176), Y(h - 6), V(206), Y(h + 50), V(198), Y(h + 104)), ('C', V(190), Y(h + 156), V(60), Y(h + 162), V(36), Y(h + 118)), ('C', V(20), Y(h + 84), V(6), Y(h + 40), V(2), Y(h - 40)), ('Z',)), kertas('#38434b', .08, .05), by=18, bl=18, ba=.85, tepi=.4, dalam=.24)
        K.datar(banyak(G(5, (V(60), Y(h + 118)), (V(100), Y(h + 134), V(150), Y(h + 132), V(180), Y(h + 108))), G(4, (V(120), Y(h + 10)), (V(140), Y(h + 40), V(146), Y(h + 60), V(142), Y(h + 84)))), kertas('#161b1f'), alpha=.55)
    return dict(kn_bp_duduk=K.jadi((NX, NY + h)))
def bapak_dipan(im, cam, x, s, t, **k):
    h = UK['bp']['hip'] * s; tempel(im, S['kn_bp_duduk'], dx=x - NX, dy=DUDUK - NY - UK['bp']['hip'], sx=s, cam=cam); return orang(im, cam, 'bp', (x, DUDUK - h), s, t, kaki=None, **k)
def bapak_baring(im, cam, t, m=0.0, air_=0.0):
    """Bapak berbaring di dipan: kepala di bantal, badan di bawah selimut, satu tangan jatuh ke luar"""
    g = .5 + .5 * math.sin(t * 5.2); pria(im, cam, 'bp', (222, 1048), .34, t, badan=False, rot=-math.pi / 2 + .02 * g, lirik=(8, -4), m=m, alis=1.3, sipit=.3, mulut='bp_murung'); air_ and kucur(im, cam, air_); tangan_jatuh(im, cam, t); tempel(im, S['kn_gunduk'], sy=1 + .05 * g, cam=cam)
def tangan_jatuh(im, cam, t): TG.tangan(im, cam, 'tp', (420 + 2 * math.sin(t * 1.6), 1150), .25, math.pi + .05 * math.sin(t * 1.6), .5, [.2, .24, .3, .36, .3], t, gerak=.6, potong=1420)
with basah(): pass                                              # dibuat saat dimuat, supaya cek_gerak.py (yang mengganti tempel) tidak gagal membuatnya
