"""TUJUH PIRING (video panjang 1): warung Nenek di seberang Stasiun Tegal, tamu-tamu 1998, piring, bangku."""
from lebar import *
from pemeran import _pria
BR_ = ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')
@sprite(*['ku_' + q for q in BR_])
def _kuli(): return _pria('ku', '#8d877b', '#645e54', pola(lurik(58, .22), '#6f6a60', '#57524a'), kertas('#7a7468'), 'jabrik', '')
@sprite(*['sb_' + q for q in BR_])
def _simbah(): return _pria('sb', '#a19b8f', '#736d62', pola(lurik(40, .34), '#7d776b', '#5b564c'), kertas('#8c8679'), 'putih', 'putih', True)
@sprite(*['tx_' + q for q in BR_])
def _tamu_b(): return _pria('tx', '#8a8478', '#625c52', pola(kawung(60), '#5b564e', '#726c61'), kertas('#4f4b44'), 'klimis', 'tipis')
@sprite(*['tc_' + q for q in BR_])
def _tamu_c(): return _pria('tc', '#979185', '#6b655a', pola(parang(66), '#67625a', '#7f796e'), kertas('#5a554d'), 'belah', 'tipis')
@sprite(*['bw_' + q for q in BR_])
def _bapak_basah(): return _pria('bw', '#a5a196', '#747067', pola(kawung(58), '#4b4d4d', '#5e605f'), kertas('#434646'), 'belah', '')
@sprite('wr_latar')
def _latar():
    """dalam warung: dinding papan, rak botol, jendela ke jalan, pintu bertirai kain ke kamar belakang (kanan)"""
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#2b3a36', .07, .06), ba=0, tepi=0, dalam=0); W_ = ['#3a4d47', '#354741', '#3f534c', '#32433e']
    for i in range(17): x = -170 + i * 136; K.lapis(poli((x, -110), (x + 132, -110), (x + 130, 860), (x + 2, 860)), kL(W_[i % 4], .07, .09), by=6, bl=8, ba=.5, tepi=.15, dalam=.16)
    K.lapis(poli((-180, 800), (2100, 792), (2100, 850), (-180, 858)), kL('#4b3526', .07, .13), by=8, bl=9)
    K.lapis(kotak(-200, 846, 2400, 330), kL('#4f3a2a', .08, .1), ba=0, tepi=.1, dalam=0)
    for i in range(-9, 11): K.datar(G(5, (960 + i * 118, 850), (960 + i * 236, 1180)), kL('#33241a'), alpha=.75)
    # jendela dengan bilah kayu, jalan malam di luar
    K.lapis(kotak(120, 150, 430, 380), kL('#5b3f2b', .07, .13), by=14, bl=16); K.datar(kotak(148, 178, 374, 324), kL('#131c24', .05)); K.datar(E(420, 262, 34, 34), kL('#cfc7ab', .05)); K.lapis(banyak(kotak(326, 178, 18, 324), kotak(148, 330, 374, 18)), kL('#5b3f2b', .07, .13), by=6, bl=7)
    # rak botol dan stoples
    K.lapis(poli((660, 392), (1250, 386), (1250, 418), (660, 424)), kL('#5d412c', .07, .14), by=12, bl=14)
    for x, h, w, c in ((700, 118, 34, '#6d8a70'), (752, 104, 36, '#8b5a34'), (812, 86, 66, '#a9b7ae'), (902, 122, 32, '#6d8a70'), (952, 76, 74, '#b8a98a'), (1046, 110, 34, '#8b5a34'), (1100, 88, 70, '#a9b7ae'), (1190, 116, 32, '#58745d')):
        K.lapis(P(('M', x, 392), ('L', x, 392 - h * .68), ('C', x, 392 - h * .86, x + w * .3, 392 - h * .84, x + w * .3, 392 - h), ('L', x + w * .7, 392 - h), ('C', x + w * .7, 392 - h * .84, x + w, 392 - h * .86, x + w, 392 - h * .68), ('L', x + w, 392), ('Z',)), kL(c, .06, .04), by=6, bl=7)
    # papan tulis hitungan
    K.lapis(kotak(790, 480, 330, 210, 4), kL('#6a4a30', .07, .12), by=12, bl=14); K.datar(kotak(808, 498, 294, 174), kL('#1f2826', .07))
    # pintu ke kamar belakang
    K.lapis(kotak(1452, 120, 372, 732), kL('#5b3f2b', .07, .13), by=12, bl=16); K.datar(kotak(1484, 152, 308, 700), kL('#0f0f12', .05)); return dict(wr_latar=K.jadi((960, 540)))
@sprite('wr_tirai_a', 'wr_tirai_b')
def _tirai():
    o = {}; mt = pL(kawung(70), '#6e3230', '#a7715a')
    for k, a, b in (('wr_tirai_a', 1470, 1648), ('wr_tirai_b', 1636, 1806)):
        K = Lebar(); g = (b - a) / 4; K.lapis(P(('M', a, 160), ('L', b, 160), ('C', b + 6, 400, b - 10, 640, b + 4, 822), *[('L', b - g * (i + .5), 838 - 12 * (i % 2)) for i in range(4)], ('L', a, 826), ('C', a + 8, 640, a - 8, 400, a, 160), ('Z',)), mt, by=10, bl=13)
        for i in range(1, 4): K.datar(G(5, (a + g * i, 164), (a + g * i + 6, 460, a + g * i - 8, 640, a + g * i + 2, 824)), kL('#43201f'), alpha=.6)
        o[k] = K.jadi(((a + b) / 2, 160))
    K = Lebar(); K.lapis(kotak(1444, 146, 388, 20, 9), kL('#8a6236', .08, .14), by=7, bl=8); o['wr_tirai_b_'] = K.jadi((1636, 156)); return {k: v for k, v in o.items() if k != 'wr_tirai_b_'}
@sprite('wr_meja', 'wr_bangku')
def _meja():
    K = Lebar(); K.lapis(poli((-180, 742), (1440, 736), (1480, 836), (-180, 846)), kL('#80593a', .08, .15), by=14, bl=18, tepi=.3); K.lapis(poli((-180, 842), (1480, 832), (1480, 884), (-180, 896)), kL('#5a3d28', .08, .15), by=12, bl=14)
    for x in (60, 700, 1370): K.lapis(poli((x, 890), (x + 62, 890), (x + 54, 1190), (x + 8, 1190)), kL('#4a3121', .08, .14), by=12, bl=14)
    o = dict(wr_meja=K.jadi((960, 790))); K = Lebar(); K.lapis(poli((-180, 968), (1420, 962), (1440, 1020), (-180, 1030)), kL('#6d4b32', .08, .15), by=12, bl=16); o['wr_bangku'] = K.jadi((960, 990)); return o
@sprite('wr_lampu')
def _lampu():
    K = Lebar(); K.lapis(G(5, (960, -160), (960, 60)), kL('#161211'), by=4, bl=4); K.lapis(poli((916, 56), (1004, 56), (1052, 118), (868, 118)), kL('#4b6a60', .07, .05), by=9, bl=10); K.lapis(E(960, 126, 30, 32), kL('#f6e6b8', .04), by=4, bl=5, tepi=.6, dalam=0); return dict(wr_lampu=K.jadi((960, -90)))
@sprite('pr_kosong', 'pr_nasi', 'pr_suap', 'sd_', 'koin')
def _piring():
    o = {}; F = lambda K: (K.lapis(E(540, 960, 150, 44), kertas('#d9d6c8', .05), by=10, bl=12), K.datar(E(540, 957, 118, 31), kertas('#c3c0b1', .05)), K.datar(G(4, (430, 948), (500, 926, 590, 926, 652, 948)), kertas('#6c8b94'), alpha=.7))
    for k in ('pr_kosong', 'pr_nasi', 'pr_suap'):
        K = Sprite(); F(K)
        if k != 'pr_kosong':
            K.lapis(P(('M', 444, 956), ('C', 450, 896, 500, 866, 544, 868), *([('C', 566, 870, 574, 888, 588, 890), ('C', 612, 892, 630, 926, 636, 956)] if k == 'pr_suap' else [('C', 596, 868, 632, 908, 638, 956)]), ('C', 590, 974, 490, 974, 444, 956), ('Z',)), kertas('#f0ebdc', .08), by=6, bl=8, dalam=.12)
            r = np.random.default_rng(3); K.datar(banyak(*[E(540 + r.uniform(-78, 78), 930 + r.uniform(-34, 24), 7, 3.4, r.uniform(-1, 1)) for _ in range(26)]), kertas('#cfc8b4'), alpha=.7); K.lapis(P(('M', 470, 950), ('C', 486, 912, 540, 916, 556, 948), ('C', 536, 966, 492, 966, 470, 950), ('Z',)), kertas('#dba646', .07), by=4, bl=5)
        o[k] = K.jadi((540, 980))
    K = Sprite(); K.lapis(banyak(E(540, 900, 21, 32), G(10, (540, 925), (540, 1040))), kertas('#b9bdb8', .06, .05), by=5, bl=6, tepi=.5); o['sd_'] = K.jadi((540, 1030)); K = Sprite(); K.lapis(E(540, 960, 34, 14), kertas('#b7a468', .07), by=5, bl=5, tepi=.6); K.datar(E(540, 958, 24, 8), kertas('#8f7f4c')); o['koin'] = K.jadi((540, 960)); return o

def meja_makan(im, cam, t, tamu, henti=0.0, piring=7):
    """tamu = daftar (tokoh, x, menunduk 0..1, makan 0..1); badannya di belakang meja"""
    tempel(im, S['wr_lampu'], rot=.014 * halus(t, .8), cam=cam)
    for i, (n, x, td, mk) in enumerate(tamu):
        nd = math.sin(t * 3.1 + i * 1.9) * mk * (1 - henti); pria(im, cam, n, (x, 636 + 16 * td + 5 * nd), .41, t + i * 1.7, lirik=(0, 14 * td), sipit=.55 + .85 * td, m=max(0, .55 * nd), rot=.05 * math.sin(i * 2.2) * td)
    tempel(im, S['wr_meja'], cam=cam)
    for i, (n, x, td, mk) in enumerate(tamu):
        tempel(im, S['pr_nasi' if mk else 'pr_suap'], dx=x + 8 - 540, dy=796 - 980, sx=.58, cam=cam)
        if mk: v = .5 + .5 * math.sin(t * 3.1 + i * 1.9) * (1 - henti); tempel(im, S['sd_'], dx=x + 48 - 540, dy=campur(770, 716, v) - 1030, sx=.62, rot=-.5 - .35 * v, cam=cam)
    return im
