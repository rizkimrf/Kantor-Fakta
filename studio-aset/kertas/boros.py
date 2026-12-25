"""CERITA 9 'Boros' (Pekanbaru 1998): rumah malam hari dari luar, sakelar, tang & kabel, ember dan sandal kecil, Abang dari belakang (masih hidup), kaki Abang, lampu-lampu meja."""
from sumur import *
from tokoh import *
from benda_duka import *
import tangan as TG
from pemeran import _puter
from tokoh import _jalur
TG.daftar('ta', '#b3ac9f', '#5b554b', '#d3cdbf', .84, .92, lengan=.84); TG.daftar('tah', '#c39069', '#865b41', '#e2b295', .84, .92, lengan=.84)
JD = ((236, 1010), (416, 1010), (664, 1010), (844, 1010), (540, 690))   # tengah tiap jendela rumah (dunia); nomor 3 = kamar Kakek
@sprite('rumah', 'jd_nyala', 'jd_gelap')
def _rumah():
    o = {}; K = Sprite(); K.lapis(poli((40, 1560), (1040, 1552), (1040, 1980), (40, 1980)), kertas('#20261f', .10, .06), by=-8, bl=12, tepi=.2)
    K.lapis(kotak(120, 830, 840, 740), kertas('#4a4334', .07, .10), by=16, bl=22)
    for i in range(13): K.datar(G(4, (120 + i * 70, 834), (122 + i * 70, 1566)), kertas('#2c281f'), alpha=.55)
    K.lapis(poli((60, 850), (300, 560), (780, 556), (1020, 848), (1016, 884), (64, 886)), kertas('#5b2f26', .08, .12), by=18, bl=22)
    for j in range(5): y = 610 + j * 56; K.datar(G(5, (300 - j * 46, y), (780 + j * 46, y - 3)), kertas('#33180f'), alpha=.6)
    K.lapis(poli((430, 780), (440, 630), (540, 566), (640, 628), (650, 780)), kertas('#4a4334', .07, .10), by=10, bl=12); K.lapis(poli((408, 642), (540, 540), (672, 640), (660, 664), (540, 572), (420, 666)), kertas('#6d3a2d', .08, .1), by=8, bl=9)
    K.lapis(kotak(486, 1180, 108, 390, 5), kertas('#3a2417', .08, .16), by=8, bl=10); K.lapis(E(576, 1390, 7, 7), kertas('#a88a4c'), by=2, bl=3); K.lapis(kotak(440, 1556, 200, 34, 4), kertas('#5d574a', .08), by=7, bl=8); o['rumah'] = K.jadi((540, 1560))
    for nm, isi, tp in (('jd_gelap', '#11151a', '#2c2219'), ('jd_nyala', '#f2c56e', '#4c3722')):
        K = Sprite(); K.lapis(kotak(470, 860, 140, 200, 6), kertas(tp, .08, .14), by=8, bl=10); K.datar(kotak(482, 872, 116, 176), kertas(isi, .06)); 
        if nm == 'jd_nyala': K.datar(poli((482, 872), (520, 872), (496, 1048), (482, 1048)), kertas('#c98d45', .06), alpha=.65); K.datar(poli((598, 872), (560, 872), (584, 1048), (598, 1048)), kertas('#c98d45', .06), alpha=.65)
        K.datar(banyak(G(8, (540, 872), (540, 1048)), G(8, (482, 958), (598, 958))), kertas(tp)); o[nm] = K.jadi((540, 960))
    return o
@sprite('sk_plat', 'sk_atas', 'sk_bawah')
def _sakelar():
    o = {}; K = Sprite(); K.lapis(kotak(436, 826, 208, 268, 26), kertas('#cfc4a8', .05, .04), by=14, bl=16); K.lapis(kotak(454, 844, 172, 232, 18), kertas('#dcd2b8', .05), by=3, bl=4, ba=.4); K.lapis(kotak(500, 888, 80, 144, 10), kertas('#8d8266', .05), by=-3, bl=5, tepi=.1, dalam=.4); K.lapis(banyak(E(540, 862, 8, 8), E(540, 1058, 8, 8)), kertas('#8a7d5e'), by=2, bl=2); K.datar(E(478, 1000, 26, 40, .4), kertas('#8a7a5a', .06), alpha=.28); o['sk_plat'] = K.jadi((540, 960))
    for nm, y in (('sk_atas', 896), ('sk_bawah', 960)): K = Sprite(); K.lapis(kotak(508, y, 64, 64, 8), kertas('#efe6cd', .05), by=9 if nm == 'sk_atas' else 4, bl=9, ba=.7); K.datar(G(4, (518, y + 32), (562, y + 32)), kertas('#a59876')); o[nm] = K.jadi((540, 960))
    return o
def sakelar(im, cam, xy, s=1.0, nyala=True): c = di(cam, (540, 960), xy, s); tempel(im, S['sk_plat'], cam=c); tempel(im, S['sk_atas' if nyala else 'sk_bawah'], cam=c)
@sprite('tang', 'ember', 'sandal_anak', 'lampu_meja')
def _benda9():
    o = {}; K = Sprite()
    for s_ in (-1, 1): x_ = lambda v: 540 + s_ * v; K.lapis(P(('M', x_(6), 900), ('C', x_(34), 960, x_(70), 1040, x_(58), 1190), ('L', x_(30), 1192), ('C', x_(38), 1060, x_(10), 1000, x_(-14), 930), ('Z',)), kertas('#8c2f2a', .06, .06), by=7, bl=8); K.lapis(P(('M', x_(2), 906), ('L', x_(28), 880), ('L', x_(20), 800), ('L', x_(4), 782), ('Z',)), kertas('#9aa09e', .06, .08), by=5, bl=6)
    K.lapis(E(540, 908, 22, 22), kertas('#767d7b', .06), by=4, bl=5); o['tang'] = K.jadi((540, 1060)); K = Sprite()
    def tali(c): c.set_line_width(8); c.arc(540, 760, 104, math.pi, 2 * math.pi); c.stroke()
    K.lapis(tali, kertas('#8f9391', .06), by=5, bl=6); K.lapis(poli((430, 750), (650, 750), (620, 960), (460, 960)), kertas('#5f7f86', .07, .06), by=12, bl=14); K.lapis(E(540, 752, 112, 26), kertas('#7f9ea5', .05), by=4, bl=5, ba=.5); K.datar(E(540, 756, 94, 18), kertas('#1d2a2f'), alpha=.85); o['ember'] = K.jadi((540, 660)); K = Sprite()
    for x, r in ((492, -.16), (592, .20)): K.lapis(E(x, 960, 32, 66, r), kertas('#8a6b3a', .07, .06), by=8, bl=9); K.datar(E(x, 962, 24, 54, r), kertas('#a98a52', .06), alpha=.7); K.lapis(banyak(G(9, (x - 24, 962), (x, 924)), G(9, (x + 24, 962), (x, 924))), kertas('#b0322c', .05), by=4, bl=4)
    o['sandal_anak'] = K.jadi((540, 1020)); K = Sprite(); K.lapis(poli((530, 960), (550, 960), (554, 1140), (526, 1140)), kertas('#7a5230', .07, .12), by=6, bl=7); K.lapis(E(540, 1148, 74, 20), kertas('#6b4526', .07, .1), by=7, bl=8); K.lapis(poli((474, 820), (606, 820), (660, 978), (420, 978)), kertas('#e7cd96', .05, .05), by=9, bl=11); K.datar(banyak(G(4, (500, 824), (462, 974)), G(4, (540, 822), (540, 976)), G(4, (580, 824), (618, 974))), kertas('#b99557'), alpha=.6); o['lampu_meja'] = K.jadi((540, 1160)); return o
@sprite('ab_kaki', 'ah_punggung', 'ah_jari')
def _abang_badan():
    o = {}; K = Sprite()
    for s_ in (-1, 1): x_ = lambda v: 540 + s_ * v; K.lapis(P(('M', x_(24), 1560), ('L', x_(108), 1560), ('L', x_(98), 1846), ('L', x_(36), 1846), ('Z',)), kertas('#a8a194', .06, .04), by=8, bl=10); K.lapis(E(x_(72), 1862, 58, 24), kertas('#b1aa9c', .06), by=8, bl=9); K.datar(G(6, (x_(60), 1600), (x_(64), 1720), (x_(58), 1810)), kertas('#6d675c'), alpha=.4)
    K.lapis(poli((338, 1380), (742, 1380), (736, 1650), (556, 1652), (540, 1540), (524, 1652), (344, 1650)), kertas('#4a463f', .08, .06), by=12, bl=14); o['ab_kaki'] = K.jadi((540, 1400)); K = Sprite()   # Abang hidup dari belakang: baju kuning, celana pendek, rambut mangkok
    for s_ in (-1, 1): x_ = lambda v: 540 + s_ * v; K.lapis(P(('M', x_(24), 1480), ('L', x_(104), 1480), ('L', x_(92), 1800), ('L', x_(36), 1800), ('Z',)), kertas('#b98560', .06), by=8, bl=9); K.lapis(E(x_(64), 1812, 50, 20), kertas('#8a6b3a', .06), by=8, bl=8)
    K.lapis(poli((354, 1330), (726, 1330), (722, 1560), (552, 1562), (540, 1470), (528, 1562), (358, 1560)), kertas('#3b4a63', .07), by=11, bl=13)
    K.lapis(P(('M', 330, 1390), ('C', 322, 1220, 336, 1110, 390, 1066), ('C', 440, 1040, 640, 1040, 690, 1066), ('C', 744, 1110, 758, 1220, 750, 1390), ('Z',)), pola(rebung(84), '#a5752c', '#d2a04a'), by=14, bl=18); K.lapis(poli((488, 880), (592, 880), (600, 1056), (480, 1056)), kertas('#a2704d'), by=5, bl=6)
    for s_ in (-1, 1): K.lapis(E(540 + s_ * 182, 830, 30, 46, s_ * .12), kertas('#a87551'), by=7, bl=8)
    K.lapis(P(('M', 540, 500), ('C', 392, 494, 340, 610, 348, 740), ('C', 350, 830, 372, 900, 420, 930), *[('L', 420 + i * 24, 930 + (22 if i % 2 else 0)) for i in range(1, 10)], ('L', 660, 930), ('C', 708, 900, 730, 830, 732, 740), ('C', 740, 610, 688, 494, 540, 500), ('Z',)), kertas('#1f1b1a', .12, .16), by=12, bl=14)
    for a in ((536, 506, 440, 600, 424, 880), (540, 506, 500, 620, 494, 900), (544, 506, 590, 620, 590, 900), (548, 506, 650, 600, 660, 880)): K.datar(G(4, a[:2], (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#4a4240'), alpha=.75)
    for s_ in (-1, 1):                                          # 25 Des (temuan Dimas): lengan utuh dan kepalan di kiri-kanan badan; yang kanan memegang gagang ember (AHG)
        x_ = lambda v: 540 + s_ * v; K.lapis(P(('M', x_(190), 1220), ('C', x_(206), 1300, x_(208), 1360, x_(206), 1424), ('L', x_(254), 1424), ('C', x_(262), 1350, x_(262), 1290, x_(250), 1216), ('Z',)), kertas('#b98560', .06, .03), by=7, bl=9, dalam=.26)
        K.lapis(P(('M', x_(200), 1412), ('C', x_(186), 1440, x_(190), 1486, x_(216), 1496), ('C', x_(246), 1504, x_(272), 1484, x_(270), 1448), ('C', x_(268), 1424, x_(258), 1410, x_(240), 1406), ('Z',)), kertas('#b98560', .06, .03), by=6, bl=8, dalam=.24); K.datar(banyak(*[G(4, (x_(210 + 16 * i), 1452), (x_(212 + 16 * i), 1490)) for i in range(3)]), kertas('#86583c'), alpha=.6)
        K.lapis(P(('M', x_(138), 1066), ('C', x_(210), 1068, x_(250), 1110, x_(262), 1176), ('L', x_(276), 1262), ('C', x_(250), 1282, x_(206), 1284, x_(178), 1272), ('L', x_(166), 1180), ('Z',)), pola(rebung(84), '#a5752c', '#d2a04a'), by=10, bl=12, dalam=.28)
    o['ah_punggung'] = K.jadi((540, 1820)); K = Sprite()
    for i in range(4): K.lapis(G(19 - i, (746 + 15 * i, 1436), (744 + 15 * i, 1452, 748 + 15 * i, 1468, 750 + 14 * i, 1482)), kertas('#b98560', .06, .03), by=3, bl=4, ba=.5, dalam=.2)
    o['ah_jari'] = K.jadi((540, 1820)); return o
AHG = (770, 1462)                                               # titik genggam ember di tangan kanan Abang dari belakang (satuan ah_punggung, poros 540,1820)
def abang_ember(im, cam, xy, s, t):
    """Abang dari belakang, berjalan membawa ember: badan → gagang ember di telapak → jari menutup gagangnya. Embernya selalu ikut tangannya"""
    r = .02 * math.sin(t * 6); k = dict(cam=di(cam, (540, 1820), xy, s), rot=r); tempel(im, S['ah_punggung'], **k); dx, dy = AHG[0] - 540, AHG[1] - 1820; gx, gy = xy[0] + s * (dx * math.cos(r) - dy * math.sin(r)), xy[1] + s * (dx * math.sin(r) + dy * math.cos(r))
    tempel(im, S['ember'], cam=di(cam, (540, 660), (gx, gy), .40), rot=.06 * math.sin(t * 5)); tempel(im, S['ah_jari'], **k)
@sprite('jendela_dalam')
def _jendela_dalam():
    """jendela kamar dari dalam, besar: lubang 170-910 x 330-1330"""
    K = Sprite(); lub = topeng(kotak(170, 330, 740, 1000, 8)); K.lapis(kotak(-40, -40, W + 80, H + 80), kertas('#4a463a', .07, .08), ba=0, tepi=0, dalam=0, potong=1 - lub)
    for i in range(9): K.lapis(G(5, (i * 140 - 20, -40), (i * 140 - 16, 1960)), kertas('#2e2b22'), ba=0, tepi=0, dalam=0, alpha=.6, potong=1 - lub)
    K.lapis(kotak(130, 290, 820, 1080, 10), kertas('#6b4a2e', .08, .16), by=14, bl=18, potong=1 - lub); K.lapis(banyak(kotak(526, 330, 28, 1000), kotak(170, 806, 740, 28)), kertas('#6b4a2e', .08, .16), by=8, bl=9); K.lapis(poli((96, 1352), (984, 1346), (990, 1402), (90, 1408)), kertas('#7d5836', .08, .16), by=12, bl=14)
    kain = pola(rebung(84), '#6e2f33', '#a5674e')
    for s_ in (-1, 1): x_ = lambda v: 540 + s_ * v; K.lapis(P(('M', x_(470), 236), ('L', x_(300), 240), ('C', x_(330), 620, x_(352), 900, x_(420), 1130), ('L', x_(476), 1440), ('L', x_(560), 1440), ('L', x_(560), 236), ('Z',)), kain, by=14, bl=18)
    K.lapis(kotak(20, 214, 1040, 34, 15), kertas('#8a6236', .08, .14), by=9, bl=11); return dict(jendela_dalam=K.jadi((540, 830)))
AL = (202, 150)                                                 # lengan atas & bawah Abang (satuan Abang, dari dagu)
@sprite('dinding_pintu')
def _dinding_pintu():
    """potongan dinding dapur di kanan layar tempat sakelar lampu sumur menempel (di luarnya: sumur dan langit malam); poros (540, 960)"""
    K = Sprite(); K.lapis(poli((694, -60), (1140, -60), (1140, 1990), (694, 1990)), kertas('#4d4a3a', .09, .15), by=8, bl=22)
    for x in (836, 962, 1072): K.datar(G(5, (x, -60), (x - 4, 500, x + 5, 1200, x - 2, 1990)), kertas('#26251d'), alpha=.75)
    K.lapis(poli((672, -60), (728, -60), (732, 1990), (668, 1990)), kertas('#5e4631', .09, .15), by=8, bl=14); K.datar(G(3, (722, -60), (719, 700, 725, 1300, 722, 1990)), kertas('#33251a'), alpha=.6); return dict(dinding_pintu=K.jadi((540, 960)))
@sprite('ab_lengan', 'ab_jari_ki', 'kabel_utuh')
def _abang_lengan():
    """lengan lurus Abang (sumbu x 540, bahu y 300; dilengkungkan lentur()): lengan baju pendek bermotif sama dengan bajunya + lengan bawah; satu tangan penggenggam; kabel lampu yang belum dipotong"""
    o = {}; K = Sprite(); L = sum(AL); kl = '#b9b2a4'; x_, y_ = (lambda v: NX + v), (lambda v: NY + v)
    K.lapis(P(('M', x_(-30), y_(70)), ('L', x_(30), y_(70)), ('C', x_(32), y_(L * .6), x_(28), y_(L * .85), x_(25), y_(L + 14)), ('L', x_(-25), y_(L + 14)), ('C', x_(-28), y_(L * .85), x_(-32), y_(L * .6), x_(-30), y_(70)), ('Z',)), kertas(kl, .06, .03), by=9, bl=10, dalam=.28)
    K.lapis(P(('M', x_(-45), y_(12)), ('C', x_(-45), y_(-30), x_(45), y_(-30), x_(45), y_(12)), ('L', x_(51), y_(136)), ('C', x_(20), y_(147), x_(-20), y_(147), x_(-51), y_(136)), ('Z',)), pola(rebung(84), '#777165', '#a8a191'), by=9, bl=11, dalam=.28); K.datar(G(4, (x_(-49), y_(122)), (x_(-20), y_(133), x_(20), y_(133), x_(49), y_(122))), kertas('#5b554b'), alpha=.6); o['ab_lengan'] = K.jadi((NX, NY)); K = Sprite(); s = -1
    K.lapis(P(('M', 540 + s * 96, 1262), ('C', 540 + s * 116, 1300, 540 + s * 104, 1346, 540 + s * 74, 1360), ('C', 540 + s * 50, 1362, 540 + s * 34, 1340, 540 + s * 34, 1310), ('C', 540 + s * 34, 1276, 540 + s * 60, 1250, 540 + s * 96, 1262), ('Z',)), kertas(kl, .06, .03), by=6, bl=8, dalam=.26)
    for i, y in enumerate((1276, 1300, 1324, 1346)): K.lapis(G(23 - i, (540 + s * 66, y + 4), (540 + s * 30, y - 3, 540 + s * 12, y - 1, 540 - s * 26, y + 3)), kertas(kl, .06, .03), by=4, bl=5, ba=.55, dalam=.22)
    o['ab_jari_ki'] = K.jadi((540, 1300)); K = Sprite(); K.lapis(G(9, (540, 300), (545, 420, 535, 520, 540, 640)), kertas('#3a322b', .1), by=5, bl=5, ba=.6, tepi=.6); o['kabel_utuh'] = K.jadi((540, 300)); return o
def abang_lengan(im, cam, xy, s, k, ke, siku=None):
    """satu lengan: k = -1 kiri layar / +1 kanan layar; ke = pergelangan (satuan Abang dari dagu); siku 0 = lurus memendek"""
    pt, _, sk = _jalur((k * 150, 72), ke, *AL, -k if siku is None else siku, k); tempel(im, lentur(S['ab_lengan'], pt + (NX, NY), skala=sk), dx=xy[0] - NX, dy=xy[1] - NY, sx=s, cam=cam, p=(NX, NY))
def abang_bohlam(im, cam, xy, s, u, b=(0, 300), nyala=1.0, satu=False, sb=.684):
    """kedua tangan Abang menggenggam bohlam di depan badan (satu = hanya tangan kiri layar). Balikan: letak soket di dunia"""
    [abang_lengan(im, cam, xy, s, k, (b[0] + k * 72, b[1] + 12)) for k in ((-1,) if satu else (-1, 1))]; bx, by = xy[0] + b[0] * s, xy[1] + b[1] * s; bohlam_putus(im, cam, (bx, by), sb * s, u, nyala=nyala); tempel(im, S['ab_jari_ki' if satu else 'ab_jari'], dx=bx - 540, dy=by - 1300, sx=.737 * s, cam=cam); return bx, by
def abang_utuh(im, cam, xy, s=1.0, t=0, **k):
    """badan utuh, berdiri; xy = dagu"""
    tempel(im, S['ab_kaki'], dy=-14, cam=di(cam, (540, 1015), xy, s)); abang(im, cam, xy, s, t, **k)
def rumah(im, cam, u, nyala, t=0):
    """nyala = 5 angka 0..1 untuk tiap jendela JD"""
    tempel(im, S['rumah'], cam=cam)
    for i, (x, y) in enumerate(JD): k = dict(dx=x - 540, dy=y - 960, sx=1 if i < 4 else .72, cam=cam); tempel(im, S['jd_gelap'], **k); tempel(im, S['jd_nyala'], alpha=nyala[i], **k)
