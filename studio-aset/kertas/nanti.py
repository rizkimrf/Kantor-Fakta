"""CERITA 10 'Nanti Dijemput' (Jakarta 1997): Nenek yang ditinggal di terminal (hidup & hantu hitam-putih bercoret hitungan), gang, terminal, bangku.
Cacatnya punya sebab: wajahnya penuh coretan hitungan lima-lima karena setahun menghitung. Tanpa luka, tanpa darah."""
from sumur import *
from pagar import *
from benda_duka import kalender
from tokoh import _sandal
ABU = (.93, .99, 1.0)                                           # rona kertas foto lama (BGR)
def turus(xy, s=1.0, n=5, rot=0.0):
    """satu ikat hitungan: empat tegak, satu melintang"""
    c, q = math.cos(rot), math.sin(rot); R = lambda x, y: (xy[0] + s * (c * x - q * y), xy[1] + s * (q * x + c * y)); f = [G(4.6 * s, R(-18 + 12 * i, -22 + (i * 5) % 4), R(-19 + 12 * i, 22 - (i * 7) % 5)) for i in range(min(4, n))]; return banyak(*f, *([G(4.6 * s, R(-28, 14), R(28, -14))] if n > 4 else []))
def _abu(sp, k=1.0): im = sp['im'].astype(np.float32); g = im[:, :, :3] @ np.float32([.25, .45, .30]); im[:, :, :3] = np.clip(g[..., None] * np.float32(ABU) * k, 0, im[:, :, 3:]); return dict(im=im.astype(np.uint8), x=sp['x'], y=sp['y'], p=sp['p'])
def _tulisi(sp, daftar, warna_='#24211e', alpha=.86):
    K = Sprite(); K.datar(banyak(*[turus(*t) for t in daftar]), kertas(warna_, .05), kasar=1.0, alpha=alpha); t = K.jadi(sp['p']); im = sp['im'].copy(); a, b = t['x'] - sp['x'], t['y'] - sp['y']; h, w = t['im'].shape[:2]; y0, x0, y1, x1 = max(0, b), max(0, a), min(im.shape[0], b + h), min(im.shape[1], a + w); r = im[y0:y1, x0:x1].astype(np.float32); q = t['im'][y0 - b:y1 - b, x0 - a:x1 - a].astype(np.float32); m = r[:, :, 3:] / 255; al = q[:, :, 3:] / 255 * m; r[:, :, :3] = r[:, :, :3] * (1 - al) + q[:, :, :3] * m; im[y0:y1, x0:x1] = r.astype(np.uint8); return dict(sp, im=im)
CORET_N = [((336, 610), .92, 5, .03), ((258, 612), .74, 5, -.14), ((414, 612), .74, 5, .12), ((222, 800), .84, 5, .10), ((452, 800), .84, 5, -.08), ((262, 846), .66, 5, .2), ((412, 850), .66, 3, -.15), ((210, 742), .50, 5, .1), ((466, 742), .50, 5, 0)]
CORET_B = [((470, 668), .80, 5, .05), ((608, 668), .80, 5, -.05), ((436, 866), .86, 5, .1), ((646, 868), .86, 2, -.1)]
_NN = ('n_kepala', 'n_m0', 'n_m1', 'n_ms', 'n_pki', 'n_pka', 'n_kki', 'n_kka', 'tb_n', 'tk_n', 'tk_n_duduk', 'tl_n', 'tt_n_bulat', 'tt_n_buka'); _BB = ('bp_kepala', 'bp_m0', 'bp_m1', 'bp_murung', 'bp_pki', 'bp_pka', 'bp_kki', 'bp_kka', 'bp_alis', 'tb_bp', 'tk_bp', 'tk_bp_duduk', 'tl_bp', 'tt_bp_bulat', 'tt_bp_buka')
class pucat:
    """selama blok ini tokoh memakai versi hitam-putih bercoret hitungan"""
    def __init__(s, n='n'): s.k = _NN if n == 'n' else _BB; s.c = CORET_N if n == 'n' else CORET_B; s.a = n
    def __enter__(s):
        s.lama = {k: S[k] for k in s.k}
        for k in s.k:
            j = 'pucat_' + k
            if j not in S: q = _abu(s.lama[k], 1.06 if s.a == 'n' else 1.04); S[j] = _tulisi(q, s.c) if k.endswith('_kepala') else q
            S[k] = S[j]
    def __exit__(s, *a): S.update(s.lama)
def hantu_n(im, cam, xy, s, t, kepala=None, **k):
    with pucat(): return orang(im, cam, 'n', xy, s, t, kepala=kepala, **k)
def wajah_n(im, cam, xy, s, t, **k):
    with pucat(): nenek(im, cam, xy, s, t, badan=False, **k)
@sprite('tk_bp_duduk')
def _bp_duduk():
    K = Sprite(); h = UK['bp']['hip']; _sandal(K, (-66, 66), h + 398, UK['bp']['kulit'])
    for s in (-1, 1): K.lapis(P(('M', X(s * 66 - 50), Y(h + 90)), ('L', X(s * 66 + 50), Y(h + 90)), ('L', X(s * 66 + 42), Y(h + 384)), ('L', X(s * 66 - 42), Y(h + 384)), ('Z',)), kertas('#2d363d', .08, .05), by=9, bl=10)
    for s in (-1, 1): K.lapis(P(('M', X(s * 68 - 68), Y(h - 34)), ('L', X(s * 68 + 68), Y(h - 34)), ('C', X(s * 70 + 66), Y(h + 40), X(s * 70 + 62), Y(h + 116), X(s * 72 + 54), Y(h + 142)), ('L', X(s * 72 - 54), Y(h + 142)), ('C', X(s * 70 - 62), Y(h + 116), X(s * 70 - 66), Y(h + 40), X(s * 68 - 68), Y(h - 34)), ('Z',)), kertas('#323b42', .08, .05), by=14, bl=15, ba=.7)
    return dict(tk_bp_duduk=K.jadi((NX, NY + h)))
def bapak_duduk(im, cam, xy, s, t, **k): h = UK['bp']['hip'] * s; tempel(im, S['tk_bp_duduk'], dx=xy[0] - NX, dy=xy[1] + h - (NY + UK['bp']['hip']), sx=s, cam=cam, p=(NX, NY + UK['bp']['hip'])); return orang(im, cam, 'bp', xy, s, t, kaki=None, **k)
@sprite('n_blk')
def _n_belakang():
    """Nenek dari belakang: konde putih, selendang; poros pangkal leher (540, 1015)"""
    K = Sprite(); K.lapis(P(('M', 150, 1640), ('C', 150, 1260, 250, 1130, 440, 1080), ('L', 640, 1080), ('C', 830, 1130, 930, 1260, 930, 1640), ('Z',)), pola(parang(76), '#4a4744', '#77726a'), by=16, bl=20); K.lapis(poli((476, 950), (604, 950), (616, 1100), (464, 1100)), kertas('#8b857a'), by=6, bl=8)
    K.lapis(E(612, 512, 74, 60, .3), kertas('#c6c1b6', .08, .08), by=11, bl=13); K.datar(G(5, (560, 505), (590, 470, 640, 474, 664, 512)), kertas('#8b867e'), alpha=.75)   # sanggul di puncak kepala, sama dengan gambar depan
    K.lapis(P(('M', 540, 540), ('C', 400, 536, 352, 650, 360, 780), ('C', 366, 900, 430, 985, 540, 992), ('C', 650, 985, 714, 900, 720, 780), ('C', 728, 650, 680, 536, 540, 540), ('Z',)), kertas('#b9b4aa', .08, .08), by=14, bl=16)
    for a in (-120, -70, -20, 30, 80, 125): K.datar(G(5, (540 + a, 575 + abs(a) * .3), (540 + a * 1.1, 700, 540 + a * .7, 800, 540 + a * .25, 860)), kertas('#86817a'), alpha=.7)
    return dict(n_blk=K.jadi((540, 1015)))
LG = (742, 700)                                                 # lampu gang
@sprite('gang', 'tiang_gang', 'kertas_pesta')
def _gang():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#1b2531', .07, .04), ba=0, tepi=0, dalam=0)
    K.lapis(poli((-20, 1010), (-20, 760), (120, 700), (250, 770), (330, 730), (430, 800), (640, 806), (740, 742), (830, 770), (960, 690), (1110, 770), (1110, 1010)), kertas('#121920', .06), by=5, bl=9)
    K.lapis(poli((400, 1000), (680, 1000), (1130, 1960), (-50, 1960)), kertas('#454039', .10, .06), by=-4, bl=8, tepi=.15)
    for i, y in enumerate((1040, 1100, 1190, 1320, 1500, 1740)): d = (y - 1000) / 960; K.datar(G(4 + 3 * d, (400 - 450 * d, y), (680 + 450 * d, y + 6)), kertas('#242019'), alpha=.6)
    K.datar(P(('M', 512, 1000), ('L', 548, 1000), ('L', 610, 1960), ('L', 430, 1960), ('Z',)), kertas('#2f2b25'), alpha=.55)
    for (xa, xb, y0a, y0b, y1a, y1b, c, at) in ((-60, 214, 300, 640, 1960, 1390, '#5c5346', '#54291f'), (214, 350, 690, 800, 1390, 1108, '#4b5650', '#3f2f24'), (350, 404, 826, 880, 1108, 1002, '#5a4a3c', '#4a2a20'), (1140, 868, 260, 600, 1960, 1400, '#4d5a58', '#4f3324'), (868, 730, 660, 790, 1400, 1110, '#61523f', '#54291f'), (730, 676, 820, 880, 1110, 1000, '#48514d', '#3b2c22')):
        K.lapis(poli((xa, y0a), (xb, y0b), (xb, y1b), (xa, y1a)), kertas(c, .08, .08), by=12, bl=16); sg = 1 if xb > xa else -1; K.lapis(poli((xa, y0a - 40), (xb + sg * 26, y0b - 26), (xb + sg * 22, y0b + 10), (xa, y0a + 26)), kertas(at, .08, .12), by=10, bl=12)
        la = lambda u, v: (xa + (xb - xa) * u, (y0a + (y0b - y0a) * u) * (1 - v) + (y1a + (y1b - y1a) * u) * v); K.lapis(poli(la(.30, .26), la(.62, .27), la(.62, .54), la(.30, .55)), kertas('#14181b', .05), by=-4, bl=6, tepi=.2); K.datar(banyak(G(5, la(.46, .27), la(.46, .54)), G(5, la(.30, .40), la(.62, .40))), kertas('#33291f'))
        K.lapis(poli(la(.72, .42), la(.94, .43), la(.94, .985), la(.72, .985)), kertas('#33251c', .08, .12), by=5, bl=7)
    K.datar(G(4, (-20, 520), (240, 700, 420, 690, LG[0], 640)), kertas('#0d0f10')); K.datar(G(3, (1100, 440), (960, 640, 840, 660, LG[0], 646)), kertas('#0d0f10')); o = dict(gang=opak(K)); K = Sprite()
    K.lapis(poli((LG[0] - 9, 620), (LG[0] + 9, 620), (LG[0] + 13, 1136), (LG[0] - 13, 1136)), kertas('#4d4a45', .06, .08), by=7, bl=9); K.lapis(G(10, (LG[0], 650), (LG[0] - 40, 640, LG[0] - 80, 650, LG[0] - 92, 680)), kertas('#4d4a45'), by=5, bl=6); K.lapis(P(('M', LG[0] - 136, 706), ('C', LG[0] - 128, 672, LG[0] - 58, 672, LG[0] - 48, 706), ('Z',)), kertas('#6a675f', .06), by=5, bl=6); K.lapis(E(LG[0] - 92, 712, 22, 17), kertas('#ffe9b4', .03), by=1, bl=3); o['tiang_gang'] = K.jadi((540, 960)); K = Sprite(); r = np.random.default_rng(10)
    for i in range(46): x, y = r.uniform(60, 1020), r.uniform(1180, 1880); K.lapis(poli(*[(x + r.uniform(3, 13) * math.cos(a), y + r.uniform(2, 7) * math.sin(a)) for a in (0, 1.6, 3.1, 4.7)]), kertas(('#a6473c', '#c9a04c', '#d8cdb2', '#5f8a86')[i % 4], .05), by=2, bl=3, ba=.4)
    o['kertas_pesta'] = K.jadi((540, 960)); return o
LT_ = ((190, 344), (540, 344), (890, 344))                       # tiga lampu neon terminal
@sprite('terminal', 'papan_tutup', 'neon', 'bangku', 'bungkusan', 'bis')
def _terminal():
    K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#3c4648', .07, .05), ba=0, tepi=0, dalam=0); K.lapis(kotak(-20, 420, 1120, 1010), kertas('#5b6862', .07, .05), by=0, bl=4)
    K.lapis(kotak(-20, 1050, 1120, 380), kertas('#37504f', .07, .06), by=0, bl=6, tepi=.2); K.lapis(kotak(-20, 1040, 1120, 18), kertas('#22302f', .05), by=4, bl=5)
    K.lapis(poli((-40, 150), (1120, 150), (1120, 300), (-40, 300)), kertas('#2b2f30', .08, .1), by=16, bl=20)
    for x in (30, 350, 670, 990): K.lapis(poli((x, 290), (x + 60, 290), (x + 42, 420), (x + 18, 420)), kertas('#3d3630', .08, .1), by=8, bl=9)
    K.lapis(kotak(640, 560, 360, 470, 6), kertas('#6a4a30', .08, .14), by=12, bl=14); K.lapis(kotak(668, 640, 304, 360), kertas('#777d78', .06, .05), by=-4, bl=7)
    for i in range(11): K.datar(G(5, (668, 660 + i * 32), (972, 658 + i * 32)), kertas('#3f4644'), alpha=.75)
    K.lapis(kotak(700, 568, 240, 62, 5), kertas('#e4d7b4', .05, .04), by=5, bl=6); K.datar(tulis('LOKET', 820, 600, 46), kertas('#8c2f2a'), kasar=.4)
    K.lapis(E(290, 660, 92, 92), kertas('#2d2a27', .06), by=11, bl=13); K.lapis(E(290, 660, 78, 78), kertas('#e6dcc2', .04), by=2, bl=3, tepi=0, dalam=.25); K.datar(banyak(*[G(6 if i % 3 == 0 else 3, (290 + 60 * math.sin(a), 660 - 60 * math.cos(a)), (290 + 69 * math.sin(a), 660 - 69 * math.cos(a))) for i, a in enumerate(np.arange(12) * math.pi / 6)], G(8, (290, 660), (283, 624)), G(5, (290, 660), (278, 602))), kertas('#2a221d'))
    for j, y in enumerate((1430, 1500, 1596, 1724, 1890)):
        K.lapis(kotak(-20, y, 1120, 190), kertas(('#6d6a60', '#67645b')[j % 2], .08, .05), by=0, bl=3, tepi=.12)
        for i in range(-6, 13): x = 540 + (i - 3) * (150 + j * 34); K.datar(G(4, (x, y), (540 + (i - 3) * (150 + (j + 1) * 34), y + 130)), kertas('#3c3a34'), alpha=.6)
    o = dict(terminal=opak(K)); K = Sprite(); K.lapis(kotak(430, 326, 220, 16, 4), kertas('#b7b9b0', .05), by=6, bl=7); K.lapis(kotak(440, 342, 200, 13, 6), kertas('#f6f2de', .03), by=2, bl=3); K.datar(banyak(G(4, (460, 326), (460, 280)), G(4, (620, 326), (620, 280))), kertas('#1c1e1f')); o['neon'] = K.jadi((540, 344)); K = Sprite(); K.lapis(poli((744, 790), (900, 780), (904, 852), (748, 862)), kertas('#e9dfc6', .05), by=5, bl=6); K.datar(tulis('TUTUP', 824, 821, 40, putar=-3), kertas('#2b2320'), kasar=.4); o['papan_tutup'] = K.jadi((824, 821)); K = Sprite()
    for x in (196, 846): K.lapis(poli((x, 1330), (x + 40, 1330), (x + 36, 1640), (x + 6, 1640)), kertas('#4a3120', .08, .12), by=8, bl=10)
    for i, y in enumerate((1060, 1130)): K.lapis(kotak(130, y, 820, 50, 6), kertas(('#7b5232', '#704a2c')[i], .08, .16), by=9, bl=11)
    for x in (190, 850): K.lapis(kotak(x, 1050, 34, 290, 4), kertas('#5a3a24', .08, .12), by=6, bl=8)
    K.lapis(poli((112, 1296), (968, 1296), (990, 1352), (90, 1352)), kertas('#80563a', .08, .16), by=6, bl=8); K.lapis(kotak(90, 1350, 900, 28, 4), kertas('#5f3f28', .08, .14), by=14, bl=16); o['bangku'] = K.jadi((540, 1640)); K = Sprite()
    K.lapis(P(('M', 420, 960), ('C', 392, 830, 440, 770, 540, 762), ('C', 640, 770, 690, 830, 660, 960), ('C', 600, 976, 480, 976, 420, 960), ('Z',)), pola(parang(60), '#6b3a34', '#b08a5e'), by=12, bl=14); K.lapis(banyak(P(('M', 540, 772), ('C', 500, 700, 450, 706, 462, 744), ('C', 470, 772, 510, 784, 540, 772), ('Z',)), P(('M', 540, 772), ('C', 580, 700, 632, 706, 620, 744), ('C', 610, 772, 570, 784, 540, 772), ('Z',))), pola(parang(60), '#7a463e', '#b08a5e'), by=6, bl=8); o['bungkusan'] = K.jadi((540, 966)); K = Sprite()
    K.lapis(kotak(-200, 700, 1500, 640, 40), kertas('#3d5a72', .06, .06), by=14, bl=18); K.lapis(kotak(-200, 1040, 1500, 70), kertas('#c9b27a', .06), by=2, bl=3)
    for i in range(6): K.lapis(kotak(-140 + i * 230, 770, 190, 200, 16), kertas('#d9b466', .05), by=-4, bl=7)
    for x in (80, 860): K.lapis(E(x, 1350, 110, 110), kertas('#17181a', .06), by=8, bl=10); K.lapis(E(x, 1350, 46, 46), kertas('#777a78', .06), by=3, bl=4)
    o['bis'] = K.jadi((540, 1460)); return o
def terminal(cam, u, nyala=(1, 1, 1), bis=None, bungkusan=(806, 1300), tutup=0.0):
    im = kosong('terminal', cam); tutup > .01 and tempel(im, S['papan_tutup'], cam=cam, alpha=tutup)
    for (x, y), a in zip(LT_, nyala): tempel(im, S['neon'], dx=x - 540, cam=cam)
    if bis is not None: tempel(im, S['bis'], dx=bis, cam=cam)
    tempel(im, S['bangku'], cam=cam); bungkusan and tempel(im, S['bungkusan'], dx=bungkusan[0] - 540, dy=bungkusan[1] - 966, sx=.62, cam=cam); return im
def sinar_neon(cam, nyala, k=1.0): return [(*layar(cam, x, y + 380), 640 * cam[0], .52 * a * k, (.95, 1.0, .92)) for (x, y), a in zip(LT_, nyala)]
def silau_neon(o, cam, nyala):
    for (x, y), a in zip(LT_, nyala):
        if a > .03: o = silau(o, *layar(cam, x, y + 4), 120 * cam[0], .34 * a, (210, 236, 236))
    return o
