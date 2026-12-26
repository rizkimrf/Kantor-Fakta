"""CERITA 11 'Bukan Urusan Kita' (Surabaya 1996): pohon nangka di tepi gang, selokan dalam tanpa tutup, Kakek es lilin (hidup & hantu hitam-putih berdaun basah), termos, motor bebek.
Cacatnya punya sebab: daun nangka basah menempel di wajahnya karena tiga hari di dasar selokan. Tanpa luka, tanpa darah.
Denah gang (dilihat dari seberang jalan): tembok kampung di belakang, pohon nangka di kanan, selokan membujur di DEPAN pohon (tepi jalan bawah), bagian tanpa tutup tepat di bawah pohon."""
from nanti import *
import tokoh as _tk, nanti as _nt
from tangga import _lukis, _daf
from pemeran import _pria, _puter
from tokoh import _leher, _redup, _sandal
import tangan as TG
FOTO = (.96, .92, .86)
# ---------------------------------------------------------------- Kakek es lilin: es = hidup, eh = hantu
ES = dict(es=dict(kulit='#9c7152', gelap='#74523b', baju=('#a9a08a', '#7f8d86'), kerah='#c6bda4', celana='#5a5044', topi='#6c5a3c'), eh=dict(kulit='#b5afa2', gelap='#7b7569', baju=('#8f897d', '#6c665b'), kerah='#a49d90', celana='#5a554c', topi='#6e685d'))
for _n in ES: UK[_n] = dict(hip=440, bahu=(108, 68), L=(200, 194), kulit=ES[_n]['kulit'])
def _muka_es(n): q = ES[n]; o = _pria(n, q['kulit'], q['gelap'], pola(lurik(40, .3), *q['baju']), kertas(q['kerah']), 'putih', '', True); return {k: _nt._abu(v, 1.0) for k, v in o.items()} if n == 'eh' else o      # hantu: hitam-putih penuh, juga mulut dan kantung matanya
def _tubuh_es(n):
    q = ES[n]; b = 126; K = Sprite(); K.lapis(P(('M', X(-b), Y(78)), ('C', X(-b + 6), Y(30), X(-88), Y(16), X(-50), Y(12)), ('L', X(50), Y(12)), ('C', X(88), Y(16), X(b - 6), Y(30), X(b), Y(78)), ('C', X(b - 6), Y(220), X(b - 6), Y(340), X(b), Y(476)), ('C', X(70), Y(488), X(-70), Y(488), X(-b), Y(476)), ('C', X(-b + 6), Y(340), X(-b + 6), Y(220), X(-b), Y(78)), ('Z',)), pola(lurik(38, .3), *q['baju']), by=14, bl=16); _leher(K, _redup(q['kulit'], .82), 78); K.datar(G(4, (X(0), Y(90)), (X(0), Y(482))), kertas('#1d1713'), alpha=.5)
    for s in (-1, 1): K.lapis(P(('M', X(s * 42), Y(0)), ('C', X(s * 78), Y(30), X(s * 74), Y(120), X(s * 66), Y(250)), ('L', X(s * 26), Y(254)), ('C', X(s * 34), Y(140), X(s * 30), Y(70), X(s * 12), Y(34)), ('Z',)), kertas('#d8d2c0' if n == 'es' else '#c4beb0', .07, .05), by=6, bl=7); K.datar(banyak(*[G(4, (X(s * 28), Y(y)), (X(s * 66), Y(y - 3))) for y in (216, 230)]), kertas('#a8493c' if n == 'es' else '#77716a'), alpha=.8)      # handuk kecil di leher
    o = {f'tb_{n}': K.jadi((NX, NY + 440))}; K = Sprite(); h = 440; _sandal(K, (-56, 56), h + 498, q['kulit'])
    for s in (-1, 1): K.lapis(P(('M', X(s * 56 - 58), Y(h - 20)), ('L', X(s * 56 + 58), Y(h - 20)), ('L', X(s * 58 + 44), Y(h + 480)), ('L', X(s * 58 - 44), Y(h + 480)), ('Z',)), kertas(q['celana'], .08, .05), by=9, bl=10)
    o[f'tk_{n}'] = K.jadi((NX, NY + h)); K = Sprite(); L = 394; a, b, lg = 37, 25, .60 * L
    K.lapis(P(('M', X(-b - 5), Y(lg - 40)), ('L', X(b + 5), Y(lg - 40)), ('C', X(b + 3), Y(L * .8), X(b), Y(L * .9), X(b - 2), Y(L + 16)), ('L', X(-b + 2), Y(L + 16)), ('C', X(-b), Y(L * .9), X(-b - 3), Y(L * .8), X(-b - 5), Y(lg - 40)), ('Z',)), kertas(q['kulit'], .06, .03), by=9, bl=10, dalam=.28)
    e = a - (a - b - 5) * .6; K.lapis(P(('M', X(-a), Y(6)), ('C', X(-a), Y(-26), X(a), Y(-26), X(a), Y(6)), ('L', X(e + 3), Y(lg)), ('C', X(e * .4), Y(lg + 7), X(-e * .4), Y(lg + 7), X(-e - 3), Y(lg)), ('Z',)), pola(lurik(38, .3), *q['baju']), by=9, bl=10, dalam=.28); o[f'tl_{n}'] = K.jadi((NX, NY)); return o
for _n in ES:
    _s = str(ES[_n]) + _tk.inspect.getsource(_pria); _daf(f'esm_{_n}', (lambda n=_n: _muka_es(n)), [f'{_n}_{q}' for q in ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')], _s + 'm'); _daf(f'est_{_n}', (lambda n=_n: _tubuh_es(n)), [f'tb_{_n}', f'tk_{_n}', f'tl_{_n}'], _s + 't'); _daf(f'esg_{_n}', (lambda n=_n: _tk._tgn(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 'g')
def daun(K, x, y, s, rot, w_, lepek=True, urat='#2c2f22'):
    """satu daun nangka: lonjong tebal, tulang daun jelas"""
    c, q = math.cos(rot), math.sin(rot); R_ = lambda a, b: (x + s * (c * a - q * b), y + s * (q * a + c * b)); K.lapis(P(('M', *R_(0, 74)), ('C', *R_(-46, 40), *R_(-44, -36), *R_(0, -78)), ('C', *R_(44, -36), *R_(46, 40), *R_(0, 74)), ('Z',)), kertas(w_, .09, .05), by=4 if lepek else 9, bl=4 if lepek else 9, ba=.7, tepi=.45, dalam=.18); K.datar(banyak(G(3.4 * s + 1, R_(0, -70), R_(0, 96)), *[G(2 * s + .6, R_(0, 40 - 26 * i), R_(sg * 30, 22 - 26 * i)) for i in range(4) for sg in (-1, 1)]), kertas(urat), alpha=.6)
DB = ((428, 640, .92, -.55, '#59594d'), (640, 868, .86, .75, '#4f5046'), (462, 902, .62, -1.25, '#646357'), (610, 610, .56, 1.0, '#545549'))
@sprite('eh_daun', 'eh_basah', 'es_topi', 'eh_ms', 'es_ms', 'bp_daun')
def _daun_muka():
    """daun basah di wajah hantu (poros dagu 540,1015); topi kain; senyum"""
    o = {}; K = Sprite(); [daun(K, *q) for q in DB]; o['eh_daun'] = K.jadi((540, 1015)); K = Sprite(); K.datar(banyak(*[G(w, (x, y0), (x + 4, (y0 + y1) / 2, x - 4, (y0 + y1) / 2 + 20, x + 2, y1)) for x, y0, y1, w in ((400, 700, 800, 5), (508, 560, 640, 5), (676, 740, 850, 5), (560, 968, 1008, 5), (590, 560, 590, 4))]), kertas('#e9eef0'), alpha=.45); o['eh_basah'] = K.jadi((540, 1015))
    for k, a, b in (('es_topi', '#7a6440', '#5b4a2e'),): K = Sprite(); K.lapis(P(('M', 350, 640), ('C', 356, 500, 440, 446, 540, 446), ('C', 640, 446, 724, 500, 730, 640), ('C', 640, 610, 440, 610, 350, 640), ('Z',)), pola(kawung(40), a, b), by=10, bl=11); K.lapis(P(('M', 322, 650), ('C', 420, 600, 660, 600, 758, 650), ('C', 700, 676, 380, 676, 322, 650), ('Z',)), kertas(b, .07, .06), by=10, bl=10, tepi=.4); o[k] = K.jadi((540, 1015))
    for k, w_ in (('eh_ms', '#2a2723'), ('es_ms', '#4d2a26')): K = Sprite(); K.datar(G(7, (482, 944), (508, 974, 572, 974, 598, 944)), kertas(w_)); o[k] = K.jadi((540, 956))
    K = Sprite(); daun(K, 436, 652, .84, -.5, '#5d6a36'); daun(K, 640, 880, .74, .8, '#6d6a34'); o['bp_daun'] = K.jadi((540, 1015)); return o
def kakek_es(im, cam, n, xy, s, t, kepala=None, daun_=1.0, jaket=False, senyum=False, **k):
    """badan utuh Kakek es lilin; hantu memakai daun basah"""
    kp = dict(kepala or {}); kp.setdefault('sipit', .5); jk = k.pop('jaket_f', None); h = orang(im, cam, n, xy, s, t, kepala='kosong', **k); jaket and jaket_bahu(im, cam, xy, s); muka_es(im, cam, n, h['kepala'], s, t, daun_, senyum, **kp); return h
def muka_es(im, cam, n, xy, s, t, daun_=1.0, senyum=False, **kp):
    pria(im, cam, n, xy, s, t, badan=False, **({'mulut': n + '_ms'} if senyum else {'mulut': 'bp_murung'}), **kp); c = di(cam, (540, 1015), xy, s); r = kp.get('rot', 0) + .011 * halus(t, 1.2, 4)
    if n == 'eh': tempel(im, S['eh_basah'], rot=r, cam=c, alpha=daun_); tempel(im, S['eh_daun'], rot=r, cam=c, alpha=daun_)
    else: tempel(im, S['es_topi'], rot=r, cam=c)
# ---------------------------------------------------------------- benda: termos es lilin, jaket Rara, senter, sandal, motor bebek
@sprite('termos', 'jaket', 'jaket_bahu_', 'senter')
def _benda11():
    o = {}; K = Sprite(); K.lapis(lambda c: (c.set_line_width(20), c.move_to(424, 800), c.curve_to(430, 560, 650, 560, 656, 800), c.stroke()), kertas('#3a3027', .08), by=7, bl=8); K.lapis(kotak(410, 790, 260, 300, 34), kertas('#4a7f95', .07, .05), by=16, bl=18); K.lapis(kotak(400, 748, 280, 66, 16), kertas('#e2dcc8', .06, .05), by=8, bl=9, tepi=.5); K.lapis(kotak(426, 868, 228, 124, 6), kertas('#efe6cc', .05), by=4, bl=5, ba=.5); K.datar(np.maximum(tulis('ES', 540, 902, 58), tulis('LILIN', 540, 956, 58)), kertas('#a8332a'), kasar=.4); o['termos'] = K.jadi((540, 1092))
    K = Sprite(); K.lapis(P(('M', 448, 800), ('C', 480, 778, 600, 778, 632, 800), ('L', 700, 838), ('L', 676, 1000), ('L', 636, 990), ('L', 640, 1080), ('L', 440, 1080), ('L', 444, 990), ('L', 404, 1000), ('L', 380, 838), ('Z',)), pola(lurik(46, .28), '#b8433c', '#d9785f'), by=12, bl=14); K.lapis(P(('M', 486, 790), ('C', 510, 826, 570, 826, 594, 790), ('L', 612, 806), ('C', 580, 850, 500, 850, 468, 806), ('Z',)), kertas('#efe0b8'), by=4, bl=5); K.datar(G(5, (540, 838), (540, 1078)), kertas('#5c1f1c'), alpha=.8); K.lapis(banyak(*[E(554, y, 8, 8) for y in (880, 940, 1000)]), kertas('#efe0b8'), by=2, bl=3); o['jaket'] = K.jadi((540, 800))
    K = Sprite(); tx = pola(lurik(46, .28), '#b8433c', '#d9785f')                 # jaket kecil disampirkan di bahu orang dewasa (satuan badan, pangkal leher 540,300)
    K.lapis(P(('M', X(-52), Y(2)), ('C', X(-100), Y(10), X(-150), Y(34), X(-158), Y(96)), ('C', X(-160), Y(170), X(-150), Y(220), X(-140), Y(262)), ('C', X(-104), Y(276), X(-76), Y(270), X(-52), Y(262)), ('C', X(-62), Y(180), X(-46), Y(90), X(0), Y(74)), ('C', X(46), Y(90), X(62), Y(180), X(52), Y(262)), ('C', X(76), Y(270), X(104), Y(276), X(140), Y(262)), ('C', X(150), Y(220), X(160), Y(170), X(158), Y(96)), ('C', X(150), Y(34), X(100), Y(10), X(52), Y(2)), ('C', X(30), Y(40), X(-30), Y(40), X(-52), Y(2)), ('Z',)), tx, by=12, bl=13); K.lapis(P(('M', X(-56), Y(0)), ('C', X(-40), Y(56), X(40), Y(56), X(56), Y(0)), ('L', X(76), Y(14)), ('C', X(52), Y(84), X(-52), Y(84), X(-76), Y(14)), ('Z',)), kertas('#efe0b8', .06), by=4, bl=5); o['jaket_bahu_'] = K.jadi((NX, NY))
    K = Sprite(); K.lapis(poli((520, 960), (560, 960), (556, 1090), (524, 1090)), kertas('#8f9391', .06, .08), by=6, bl=7, tepi=.5); K.lapis(poli((500, 900), (580, 900), (562, 964), (518, 964)), kertas('#b7bab4', .06, .08), by=5, bl=6, tepi=.5); K.lapis(E(540, 898, 40, 11), kertas('#fff0c4', .03), by=1, bl=3, ba=.3); o['senter'] = K.jadi((540, 1030)); return o
def jaket_bahu(im, cam, xy, s): tempel(im, S['jaket_bahu_'], dx=xy[0] - NX, dy=xy[1] - NY, sx=s, cam=cam)
@sprite('mt_badan', 'mt_roda')
def _motor():
    """motor bebek 90-an tampak samping, muka ke kanan; roda di (330,1300) dan (760,1300), jari-jari 108"""
    o = {}; K = Sprite(); K.lapis(lambda c: (c.set_line_width(34), c.arc(540, 960, 92, 0, 6.2832), c.stroke()), kertas('#1d1b1a', .08), by=8, bl=9, tepi=.3); K.datar(banyak(*[G(4, (540 + 74 * math.cos(a), 960 + 74 * math.sin(a)), (540 - 74 * math.cos(a), 960 - 74 * math.sin(a))) for a in np.arange(6) * math.pi / 6]), kertas('#a7a9a3')); K.lapis(E(540, 960, 22, 22), kertas('#8f9391'), by=3, bl=4); o['mt_roda'] = K.jadi((540, 960)); K = Sprite()
    K.lapis(G(20, (330, 1300), (520, 1290)), kertas('#5b5f5e', .06), by=6, bl=7); K.lapis(G(22, (760, 1300), (712, 1120), (690, 1010)), kertas('#8f9391', .06, .06), by=7, bl=8, tepi=.4); K.lapis(P(('M', 466, 1230), ('C', 500, 1190, 610, 1190, 640, 1236), ('L', 622, 1318), ('L', 486, 1318), ('Z',)), kertas('#6e716e', .07, .08), by=8, bl=9); K.lapis(G(18, (470, 1330), (330, 1336), (236, 1326)), kertas('#a7a9a3', .06), by=6, bl=7, tepi=.4)
    K.lapis(P(('M', 236, 1112), ('C', 300, 1070, 420, 1086, 500, 1130), ('C', 560, 1164, 620, 1160, 668, 1108), ('L', 700, 1010), ('L', 742, 1020), ('C', 738, 1120, 700, 1210, 640, 1236), ('C', 560, 1230, 470, 1216, 420, 1200), ('C', 350, 1190, 280, 1170, 236, 1112), ('Z',)), kertas('#8c2f2a', .07, .07), by=14, bl=16, tepi=.45); K.lapis(P(('M', 640, 1170), ('C', 676, 1080, 700, 1030, 712, 1000), ('L', 760, 1010), ('C', 760, 1110, 730, 1220, 690, 1300), ('C', 660, 1290, 640, 1240, 640, 1170), ('Z',)), kertas('#d8d2c2', .06, .05), by=9, bl=10, tepi=.4)
    K.lapis(P(('M', 224, 1078), ('C', 300, 1040, 440, 1050, 512, 1090), ('C', 500, 1120, 420, 1118, 380, 1110), ('C', 320, 1106, 260, 1110, 224, 1078), ('Z',)), kertas('#1f1c1b', .08, .06), by=8, bl=9, tepi=.4); K.lapis(P(('M', 690, 1010), ('C', 690, 960, 740, 940, 776, 960), ('L', 780, 1016), ('C', 750, 1034, 710, 1030, 690, 1010), ('Z',)), kertas('#8c2f2a', .07), by=8, bl=9); K.lapis(E(778, 986, 17, 30), kertas('#fff0c4', .03), by=2, bl=4, ba=.4); K.lapis(G(16, (716, 960), (690, 916), (640, 912)), kertas('#26282a', .06), by=6, bl=7, tepi=.4); K.lapis(P(('M', 642, 1254), ('C', 690, 1180, 830, 1180, 880, 1262), ('L', 858, 1268), ('C', 810, 1206, 710, 1206, 664, 1268), ('Z',)), kertas('#8c2f2a', .07), by=7, bl=8); K.lapis(E(236, 1130, 14, 18), kertas('#d9542f'), by=3, bl=4); o['mt_badan'] = K.jadi((540, 1408)); return o
def motor(im, cam, xy, s, putar=0.0, rot=0.0, rebah=1.0):
    """xy = titik tanah di tengah; rebah 1 = tegak, .46 = tergeletak"""
    c = di(cam, (540, 1408), xy, s); a, b = math.cos(rot), math.sin(rot)
    for x in (330, 760): u, v = x - 540, 1300 - 1408; tempel(im, S['mt_roda'], dx=a * u - b * v, dy=1408 + (b * u + a * v) * rebah - 960, rot=putar + rot if rebah > .98 else rot, sy=rebah, cam=c)
    tempel(im, S['mt_badan'], rot=rot, sy=rebah, cam=c)
# ---------------------------------------------------------------- gang di bawah pohon nangka
JL = 1330                                                       # garis jalan tempat orang berdiri (dunia)
SL = (690, 1500)                                                # tengah lubang selokan
@sprite('nk_latar', 'nk_pohon', 'nk_tajuk')
def _gang_nangka():
    r = np.random.default_rng(11); K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#24344a', .07, .04), ba=0, tepi=0, dalam=0); K.lapis(E(214, 300, 74, 74), kertas('#e3dabb', .05), by=0, bl=30, ba=.0, tepi=.2, dalam=.1)
    for x, w, h, c, a in ((-60, 330, 330, '#2f3a42', '#4b2d26'), (230, 300, 270, '#35413f', '#3d2c26'), (800, 360, 330, '#303b43', '#4b2d26')):
        y0 = 1060 - h; K.lapis(kotak(x, y0, w, h + 40), kertas(c, .07, .07), by=8, bl=12); K.lapis(poli((x - 34, y0 + 20), (x + w * .5, y0 - 96), (x + w + 34, y0 + 20)), kertas(a, .08, .12), by=9, bl=11); K.lapis(kotak(x + w * .3, y0 + 90, 78, 96), kertas('#d59a4a' if x == 230 else '#161c20', .05), by=-3, bl=5); K.datar(banyak(G(6, (x + w * .3 + 39, y0 + 90), (x + w * .3 + 39, y0 + 186)), G(6, (x + w * .3, y0 + 138), (x + w * .3 + 78, y0 + 138))), kertas('#1c1712'))
    K.lapis(kotak(-20, 940, 1120, 330), kertas('#8b8371', .09, .05), by=8, bl=12, tepi=.4); K.lapis(kotak(-30, 918, 1140, 34), kertas('#a39a84', .08, .05), by=8, bl=9, tepi=.4)      # tembok kampung
    for x, y, w, h in ((60, 1040, 190, 92), (330, 1130, 150, 76), (900, 1010, 170, 100)):
        m = topeng(P(('M', x, y + 20), ('C', x + w * .3, y - 14, x + w * .7, y - 6, x + w, y + 24), ('C', x + w * 1.05, y + h * .7, x + w * .7, y + h, x + w * .4, y + h), ('C', x + w * .1, y + h * .95, x - 12, y + h * .6, x, y + 20), ('Z',)), 2.4); K.lapis(m, kertas('#5d3427', .08), by=-2, bl=4, kasar=0)      # plester terkelupas, bata terlihat
        for j in range(4):
            for i in range(-1, 5): K.lapis(kotak(x + i * 52 + (j % 2) * 26, y + j * 27 - 4, 47, 22, 2), kertas(('#94513a', '#84462f', '#a05c42')[(i + j) % 3], .1), by=2, bl=2, ba=.4, tepi=.2, potong=m)
    K.lapis(kotak(-20, 1246, 1120, 700), kertas('#57534a', .10, .05), by=-6, bl=10, tepi=.2, dalam=0); K.datar(banyak(*[E(r.uniform(0, 1080), r.uniform(1262, 1420), r.uniform(4, 13), r.uniform(2, 5)) for _ in range(60)]), kertas('#3f3c35'), alpha=.6)
    y = 1446; K.lapis(kotak(-20, y - 26, 1120, 34), kertas('#8d887a', .08, .05), by=8, bl=8, tepi=.5); K.lapis(kotak(-20, y + 6, 1120, 118), kertas('#0d0f10', .05), by=0, ba=0, tepi=0, dalam=0)                      # selokan membujur
    for x in (-130, 60, 250, 900, 1090): K.lapis(poli((x + 4, y - 4), (x + 182, y - 4), (x + 188, y + 112), (x - 4, y + 112)), kertas(('#7c776a', '#726d61')[(x // 10) % 2], .09, .05), by=8, bl=9, tepi=.4, dalam=.15); K.datar(banyak(G(6, (x + 60, y + 50), (x + 84, y + 50)), G(6, (x + 104, y + 50), (x + 128, y + 50))), kertas('#2b2924'))
    K.datar(P(('M', 446, y + 8), ('L', 896, y + 8), ('L', 896, y + 30), ('C', 760, y + 44, 600, y + 26, 446, y + 40), ('Z',)), kertas('#3a4136', .1), kasar=2, alpha=.8); K.lapis(kotak(-20, y + 116, 1120, 420), kertas('#4a4740', .10, .05), by=8, bl=9, tepi=.45, dalam=.05)
    for _ in range(16):
        x, y_ = r.uniform(300, 1060), r.uniform(1290, 1880)
        if 1420 < y_ < 1580: continue
        daun(K, x, y_, r.uniform(.24, .40), r.uniform(0, 6.28), ('#7c6a34', '#5e6a36', '#86592c')[int(r.integers(3))])
    o = dict(nk_latar=opak(K)); K = Sprite()
    K.lapis(P(('M', 716, 1340), ('C', 770, 1290, 782, 1200, 786, 1060), ('C', 790, 860, 770, 640, 800, 380), ('L', 960, 380), ('C', 944, 640, 962, 860, 968, 1060), ('C', 974, 1200, 1000, 1290, 1064, 1344), ('C', 1000, 1330, 960, 1340, 920, 1356), ('C', 880, 1336, 830, 1346, 800, 1360), ('C', 770, 1342, 744, 1338, 716, 1340), ('Z',)), kertas('#5a4534', .10, .05), by=16, bl=18, tepi=.4, dalam=.3); K.datar(banyak(*[G(5, (806 + i * 27, 420 + 30 * (i % 3)), (800 + i * 28, 760, 812 + i * 26, 980, 796 + i * 30, 1270 - 20 * (i % 2))) for i in range(6)]), kertas('#34271d'), alpha=.7)
    K.lapis(G(46, (820, 620), (700, 520), (560, 430)), kertas('#5a4534', .10, .05), by=9, bl=10)
    for x, y_, s in ((772, 800, 1.0), (964, 700, .84), (806, 980, .72), (640, 560, .80)):   # buah nangka menempel di batang & dahan
        K.lapis(G(11, (x, y_ - 104 * s), (x, y_ - 60 * s)), kertas('#4a3a28'), by=3, bl=4); m = topeng(E(x, y_ + 10 * s, 58 * s, 84 * s, .08), 1.8); K.lapis(m, kertas('#8c8a45', .10), by=11, bl=12, tepi=.4, dalam=.35, kasar=0); K.datar(banyak(*[E(x + i * 15 * s + (j % 2) * 7 * s, y_ - 60 * s + j * 15 * s, 3.4 * s, 3.4 * s) for i in range(-4, 5) for j in range(10)]) if 0 else banyak(*[E(x + i * 13 * s + (j % 2) * 6 * s, y_ - 54 * s + j * 15 * s, 3.2 * s, 3.2 * s) for j in range(10) for i in range(-3, 4) if (i * 13 / 50) ** 2 + ((j * 15 - 64) / 74) ** 2 < 1]), kertas('#4f4f24'), alpha=.75)
    o['nk_pohon'] = K.jadi((880, 1340)); K = Sprite()
    for i in range(120):
        a, q = r.uniform(0, 6.28), r.uniform(0, 1) ** .6; x, y_ = 800 + 470 * q * math.cos(a), 240 + 250 * q * math.sin(a); daun(K, x, y_, r.uniform(.8, 1.15), r.uniform(-.9, .9) + math.pi, ('#2f4230', '#38502f', '#2a3b2f', '#44582f')[i % 4], False, '#1b271a')
    o['nk_tajuk'] = K.jadi((880, 380)); return o
TR = (300, 1372, .50)                                           # termos es lilin: selalu di sini, ukuran sama di semua bidikan gang
def barang(im, cam):
    """milik Kakek yang tertinggal: termos di tepi gang dan sandal di bibir lubang; ada sejak adegan pertama, tidak pernah berpindah"""
    x, y, s = TR; tempel(im, S['termos'], dx=x - 540, dy=y - 1092, sx=s, rot=-.03, cam=cam); [tempel(im, S['dn_jatuh'], dx=x + a - 540, dy=y + b - 960, sx=z, sy=z * .8, rot=r, cam=cam) for a, b, z, r in ((-16, -157, .21, 1.2), (34, -161, .17, .3), (-50, 3, .22, 2.0), (50, 6, .20, 4.0))]
    tempel(im, S['sandal'], dx=812 - 540, dy=1420 - 940, sx=.34, sy=.30, rot=.1, cam=cam)
def gang_nangka(cam, t=0, angin=1.0, milik=True):
    im = kosong('nk_latar', cam); tempel(im, S['nk_pohon'], cam=cam); milik and barang(im, cam); tempel(im, S['nk_tajuk'], rot=.010 * angin * halus(t, 1.3, 2), cam=cam); return im
def daun_jatuh(im, cam, t, n=5, seed=2, area=(420, 1050, 420, 1360)):
    r = np.random.default_rng(seed)
    for i in range(n): x, ph, v = r.uniform(area[0], area[1]), r.uniform(0, 1), r.uniform(.20, .30); u = (t * v + ph) % 1; a = min(1, 8 * u, 8 * (1 - u)); tempel(im, S['dn_jatuh'], dx=x + 46 * math.sin(6 * u + i) - 540, dy=campur(area[2], area[3], u) - 960, sx=.36, sy=.36 * (.45 + .55 * abs(math.cos(5 * u + i))), rot=2.4 * u + i, cam=cam, alpha=a)
@sprite('dn_jatuh')
def _satu_daun(): K = Sprite(); daun(K, 540, 960, 1.0, 0, '#7c6a34', False); return dict(dn_jatuh=K.jadi((540, 960)))
# ---------------------------------------------------------------- dari DALAM selokan melihat ke atas: dua dinding bata berlumut, bibir beton, langit & tajuk
BB = 1010                                                       # tepi atas bibir selokan (telapak kaki orang di atas, dunia)
@sprite('sl_bulan')
def _bulan(): K = Sprite(); K.lapis(E(236, 250, 70, 70), kertas('#e3dabb', .05), by=0, ba=0, tepi=.2, dalam=.1); return dict(sl_bulan=K.jadi((236, 250)))
@sprite('sl_langit', 'sl_dinding', 'sl_dasar')
def _dalam_selokan():
    r = np.random.default_rng(5); K = Sprite(); K.lapis(kotak(-9, -9, W + 18, H + 18), kertas('#2b3d56', .07, .04), ba=0, tepi=0, dalam=0); K.lapis(P(('M', 830, 1100), ('C', 850, 700, 860, 400, 850, 120), ('L', 1010, 120), ('C', 1010, 500, 1020, 800, 1050, 1100), ('Z',)), kertas('#4a3a2d', .10, .05), by=10, bl=14)
    for i in range(64): a, q = r.uniform(0, 6.28), r.uniform(0, 1) ** .6; daun(K, 900 + 420 * q * math.cos(a), 90 + 210 * q * math.sin(a), r.uniform(.8, 1.1), r.uniform(-.9, .9) + math.pi, ('#2f4230', '#38502f', '#2a3b2f')[i % 3], False, '#1b271a')
    o = dict(sl_langit=opak(K)); K = Sprite(); K.lapis(kotak(-20, BB + 20, 1120, 1000), kertas('#2a2722', .07), ba=0, tepi=0, dalam=0)
    for j in range(8):
        for i in range(-1, 8): h = 74 + j * 9; y = BB + 66 + sum(74 + q * 9 for q in range(j)); w = 168; x = -60 + i * w + (j % 2) * 84; K.lapis(kotak(x + 4, y + 4, w - 9, h - 9, 4), kertas(('#5f4a3e', '#54433a', '#6a5245', '#4d443a')[int(r.integers(4))], .10, .05), by=5, bl=6, ba=.6, tepi=.25, dalam=.22)
    for x in range(-20, 1100, 96): l = r.uniform(50, 230); K.datar(P(('M', x - 40, BB + 40), ('L', x + 70, BB + 40), ('C', x + 46, BB + 40 + l * .5, x + 26, BB + 40 + l * .8, x + 12, BB + 40 + l), ('C', x + 2, BB + 40 + l * .7, x - 26, BB + 40 + l * .5, x - 40, BB + 40), ('Z',)), kertas('#43523a', .12), kasar=2.6, alpha=.8)
    K.lapis(kotak(-30, BB, 1140, 62), kertas('#918b7c', .09, .05), by=16, bl=16, ba=.8, tepi=.5); o['sl_dinding'] = K.jadi((540, BB)); K = Sprite(); K.lapis(P(('M', -30, 1720), ('C', 240, 1690, 700, 1700, 1110, 1716), ('L', 1110, 1980), ('L', -30, 1980), ('Z',)), kertas('#1d2322', .08, .05), by=-6, bl=14, tepi=.3)
    for i in range(16): daun(K, r.uniform(20, 1060), r.uniform(1735, 1900), r.uniform(.5, .8), r.uniform(0, 6.28), ('#5b5a34', '#4a5533', '#66502c')[i % 3])
    o['sl_dasar'] = K.jadi((540, 1720)); return o
def bata(cam):
    """dinding bata selokan memenuhi layar (bidikan dekat di dasar selokan)"""
    im = np.zeros((H, W, 3), np.uint8); [tempel(im, S['sl_dinding'], dy=d, cam=cam) for d in (450, -350, -1150)]; return im
def dari_selokan(cam, t, atas=None, dasar=True, bulan=1.0):
    """atas(im) menggambar orang yang berdiri di bibir selokan (telapak di BB, sebagian kakinya tertutup bibir)"""
    im = kosong('sl_langit', cam); tempel(im, S['sl_bulan'], cam=cam, alpha=bulan); tempel(im, S['termos'], dx=130 - 540, dy=BB + 30 - 1092, sx=TR[2], cam=cam); atas and atas(im); tempel(im, S['sl_dinding'], cam=cam); dasar and tempel(im, S['sl_dasar'], cam=cam); return im
